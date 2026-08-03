# SECTION 10 - REAL-TIME PROJECT EXAMPLES

> End-to-end SQL testing examples from five domains: Banking, Insurance, Retail, Healthcare, Telecom. Each shows: Requirement | Database tables | Testing approach | Queries executed | Defects found.

---

## 10.1 Banking Project - Fund Transfer Module

**Requirement:**
"When a customer transfers funds to another account, both accounts must update atomically. If either account is invalid, frozen, or has insufficient balance, the transfer must fail with no partial updates. Every transfer must produce an audit record."

**Database tables:**
- Accounts (AccountID, AccountNumber, AccountType, Balance, Status, Currency)
- Transactions (TransactionID, AccountID, TransactionDate, TransactionType, Amount, BalanceAfter, Description, Status)
- Transfer_Audit (AuditID, FromAccount, ToAccount, Amount, Timestamp, Status)

**Testing approach:**

| Phase | Activity |
|-------|----------|
| 1. Data setup | Create two accounts with known balances (A=1000, B=500) |
| 2. Positive test | Transfer 200 from A to B -> A=800, B=700 |
| 3. Negative tests | Insufficient balance, frozen account, invalid account, same-account transfer |
| 4. Boundary test | Transfer exactly the balance, transfer 0.01, transfer with 2 decimals |
| 5. Atomicity test | Force failure mid-transfer -> verify no partial update |
| 6. Audit test | Verify Transfer_Audit row for each attempt |
| 7. Concurrency test | Two simultaneous transfers from same account |

**Queries executed:**
```sql
-- Before state
SELECT AccountID, Balance FROM Accounts WHERE AccountID IN (1, 3);

-- Execute transfer (via UI/API)

-- After state
SELECT AccountID, Balance FROM Accounts WHERE AccountID IN (1, 3);

-- Transaction history
SELECT * FROM Transactions WHERE AccountID IN (1, 3) AND TransactionType='Transfer';

-- Audit trail
SELECT * FROM Transfer_Audit WHERE FromAccount = 1 ORDER BY AuditID DESC;

-- Insufficient funds: verify no change
SELECT Balance FROM Accounts WHERE AccountID = 4;  -- expect unchanged after failed 10000 transfer

-- Frozen account
SELECT Balance FROM Accounts WHERE AccountID = 6;  -- expect unchanged (frozen)
```

**Expected results:**
- Positive: A 1000->800, B 500->700; 2 transactions with Status Success; audit row present.
- Insufficient funds: balances unchanged; transaction Status Failed; audit row logged.
- Same-account transfer: rejected by validation.

**Defects found (examples):**
- DEF-B-1: Transfer deducts source but credit to target fails -> money disappeared (Critical).
- DEF-B-2: Failed transfer still created a transaction row with Status Success -> double risk.
- DEF-B-3: Audit record missing for failed attempts -> compliance violation.

---

## 10.2 Insurance Project - Claims Processing

**Requirement:**
"A policyholder can submit a claim after an incident. The claim must be validated against policy coverage, claim amount cannot exceed coverage, and the claim status must flow: Submitted -> In Review -> Approved/Rejected -> Paid. Paid claims must generate a payment record equal to ApprovedAmount."

**Database tables:**
- Policies (PolicyID, PolicyNumber, PolicyType, Premium, CoverageAmount, StartDate, EndDate, Status)
- Claims (ClaimID, PolicyID, ClaimNumber, ClaimDate, ClaimAmount, ApprovedAmount, Status, IncidentDate)
- ClaimPayments (PaymentID, ClaimID, Amount, PaymentDate)

**Testing approach:**
- Validate policy active before claim accepted.
- Validate ClaimAmount <= CoverageAmount.
- Verify status transition sequence and that no state is skipped.
- Verify ClaimPayments.Amount == Claims.ApprovedAmount for Paid claims.
- Verify claim cannot be submitted for a lapsed/expired policy.
- Verify rejected claims have no payment.

**Queries executed:**
```sql
-- Claims exceeding coverage (should be 0)
SELECT c.ClaimNumber, c.ApprovedAmount, p.CoverageAmount
FROM Claims c JOIN Policies p ON c.PolicyID = p.PolicyID
WHERE c.ApprovedAmount > p.CoverageAmount;

-- Claims on inactive policies
SELECT c.ClaimNumber FROM Claims c
JOIN Policies p ON c.PolicyID = p.PolicyID
WHERE p.Status IN ('Expired','Cancelled','Lapsed');

-- Paid amount matches approved
SELECT cp.ClaimID, cp.Amount, c.ApprovedAmount
FROM ClaimPayments cp JOIN Claims c ON cp.ClaimID = c.ClaimID
WHERE cp.Amount <> c.ApprovedAmount;

-- Rejected claims with payment (should be 0)
SELECT c.ClaimID FROM Claims c JOIN ClaimPayments cp ON c.ClaimID = cp.ClaimID
WHERE c.Status = 'Rejected';

-- Claims without valid incident date
SELECT * FROM Claims WHERE IncidentDate IS NULL OR IncidentDate > ClaimDate;
```

**Defects found (examples):**
- DEF-I-1: Claim approved above coverage limit (Critical).
- DEF-I-2: Claim on lapsed policy accepted by UI (High).
- DEF-I-3: Paid amount rounded to 2 decimals but approved stored with 4 -> 0.01 variance across 5000 claims.

---

## 10.3 Retail Project - Inventory and Sales Reconciliation

**Requirement:**
"Daily sales report must match the database. Product stock must never be negative. Store-wise totals must equal the sum of line items. Returns must never exceed original sale amounts."

**Database tables:**
- Products, Sales (sale header), SaleItems, Returns, Stores

**Testing approach:**
- Daily report validation: SUM(SaleItems) vs report.
- Negative stock detection after high-volume sale days.
- Store-wise aggregation.
- Return vs sale reconciliation.
- Reorder alert validation.

**Queries executed:**
```sql
-- Daily sales total vs report
SELECT CAST(SaleDate AS DATE) AS D, SUM(Quantity * UnitPrice) AS Total
FROM SaleItems GROUP BY CAST(SaleDate AS DATE)
ORDER BY D;

-- Negative stock
SELECT ProductID, StockQty FROM Products WHERE StockQty < 0;

-- Store-wise totals
SELECT StoreID, SUM(Quantity * UnitPrice) AS StoreTotal
FROM Sales s JOIN SaleItems si ON s.SaleID = si.SaleID
GROUP BY StoreID;

-- Returns exceeding sale
SELECT r.SaleID, SUM(r.Amount) AS ReturnTotal, s.TotalAmount
FROM Returns r JOIN Sales s ON r.SaleID = s.SaleID
GROUP BY r.SaleID, s.TotalAmount
HAVING SUM(r.Amount) > s.TotalAmount;

-- Reorder alerts generated for low stock
SELECT ProductID FROM Products WHERE StockQty <= 10;
```

**Defects found (examples):**
- DEF-R-1: Store 5 sales not included in daily report (report query missed store filter).
- DEF-R-2: Product 104 went to -5 stock after a bulk order (oversell).
- DEF-R-3: Return approved for an amount greater than the original sale.

---

## 10.4 Healthcare Project - Patient Billing

**Requirement:**
"Every patient visit must generate an accurate bill based on treatment items performed. A patient must have exactly one active registration. Discharge dates must be after admission dates. Bills must not be created for patients without insurance eligibility."

**Database tables:**
- Patients, Visits, TreatmentItems, Bills, BillItems, InsuranceEligibility

**Testing approach:**
- Duplicate patient detection.
- Bill total = sum of bill items.
- Insurance eligibility check before billing.
- Date sanity checks (admission vs discharge).
- Treatment item pricing vs master price list.

**Queries executed:**
```sql
-- Duplicate patients
SELECT FirstName, LastName, DOB, COUNT(*)
FROM Patients GROUP BY FirstName, LastName, DOB HAVING COUNT(*) > 1;

-- Bill total vs items
SELECT b.BillID, b.TotalAmount, SUM(bi.Amount) AS Calc
FROM Bills b JOIN BillItems bi ON b.BillID = bi.BillID
GROUP BY b.BillID, b.TotalAmount
HAVING b.TotalAmount <> SUM(bi.Amount);

-- Discharge before admission
SELECT VisitID FROM Visits WHERE DischargeDate < AdmissionDate;

-- Billed without eligibility
SELECT b.BillID FROM Bills b
JOIN Visits v ON b.VisitID = v.VisitID
LEFT JOIN InsuranceEligibility ie ON v.PatientID = ie.PatientID AND ie.IsEligible = 'Y'
WHERE ie.PatientID IS NULL;

-- Treatment priced correctly
SELECT t.TreatmentID, t.ChargedAmount, m.Price
FROM TreatmentItems t JOIN MasterPrice m ON t.TreatmentCode = m.TreatmentCode
WHERE t.ChargedAmount <> m.Price;
```

**Defects found (examples):**
- DEF-H-1: Patient registered twice -> two bills for one surgery.
- DEF-H-2: Bill total hardcoded at 0 when insurance covers (should show patient portion).
- DEF-H-3: Treatment charged at 2019 price instead of current 2024 price.

---

## 10.5 Telecom Project - Billing Cycle Validation

**Requirement:**
"At month end, the billing system must generate one bill per subscriber covering all CDRs in the period. Call costs must match the tariff: voice = minutes x rate, SMS = fixed 0.10, data = MB x rate. Unlimited plans must not be charged for data. The total bill must equal the sum of all CDR costs."

**Database tables:**
- Subscribers, CDR, TariffPlans, Bills, BillLines

**Testing approach:**
- CDR cost correctness per call type.
- Bill contains all CDRs of the period.
- Bill total = sum of bill lines = sum of CDR costs.
- Unlimited plan exemption.
- No CDRs for deactivated subscribers.
- Duplicate CDR detection (double billing).

**Queries executed:**
```sql
-- Voice cost validation
SELECT CDR_ID, DurationSeconds, Cost,
       ROUND(DurationSeconds / 60.0 * 0.30, 2) AS Calc
FROM CDR WHERE CallType='Voice' AND CallDirection='Outgoing'
HAVING Cost <> ROUND(DurationSeconds / 60.0 * 0.30, 2);

-- Unlimited plan data exemption
SELECT c.SubscriberID, c.DataUsageMB, c.Cost
FROM CDR c JOIN Subscribers s ON c.SubscriberID = s.SubscriberID
WHERE s.Plan = 'Unlimited' AND c.CallType='Data' AND c.Cost > 0;

-- Bill completeness (every CDR has a bill line)
SELECT c.CDR_ID FROM CDR c
LEFT JOIN BillLines bl ON c.CDR_ID = bl.CDR_ID
WHERE bl.BillLineID IS NULL;

-- Duplicate CDR (double billing)
SELECT CDR_ID, COUNT(*) FROM CDR GROUP BY CDR_ID HAVING COUNT(*) > 1;

-- Bill total = sum of lines
SELECT b.BillID, b.TotalAmount, SUM(bl.Amount) AS Calc
FROM Bills b JOIN BillLines bl ON b.BillID = bl.BillID
GROUP BY b.BillID, b.TotalAmount
HAVING b.TotalAmount <> SUM(bl.Amount);

-- Deactivated subscriber still billed
SELECT bl.BillLineID FROM BillLines bl
JOIN CDR c ON bl.CDR_ID = c.CDR_ID
JOIN Subscribers s ON c.SubscriberID = s.SubscriberID
WHERE s.Status = 'Deactivated';
```

**Defects found (examples):**
- DEF-T-1: 120-second call billed 0.72 instead of 0.60 (rate applied to seconds not minutes).
- DEF-T-2: Unlimited subscribers charged for data usage.
- DEF-T-3: Duplicate CDR from file re-load -> customers billed twice for the same call.

---

## 10.6 Test Summary Report Template (Deliverable)

After testing a release, SQL testers produce a summary like this:

```
TEST SUMMARY REPORT
Project: Retail Sales Platform | Release: R2.3 | Cycle: SIT Cycle 2

Coverage:
  Features tested          : 6
  SQL test cases executed  : 180
  SQL test cases passed    : 164
  SQL test cases failed    : 16

Defects:
  Total logged             : 12
  Critical                 : 3
  High                     : 5
  Medium                   : 3
  Low                      : 1
  Open                     : 2
  Fixed & verified         : 10

Data validation coverage:
  Record counts            : 100% (12/12 checks)
  Referential integrity    : 100%
  Null / duplicates        : 100%
  Reconciliation totals    : 90% (2 order stores pending)

Key findings:
  1. Order total mismatch when discount applied (DEF-001) - fixed.
  2. Negative stock for product 104 (DEF-R-2) - fix pending.
  3. Daily report missing store 5 (DEF-R-1) - fixed.

Exit criteria: 96% pass rate achieved; no open Critical defects.
Recommendation: Proceed to UAT.
```
