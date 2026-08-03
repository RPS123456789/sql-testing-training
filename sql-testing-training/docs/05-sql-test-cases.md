# SECTION 5 - SQL TEST CASES (500+ BANK)

> Columns: TC_ID | Module | Requirement | Scenario | Test Case | SQL Query | Test Data | Expected Result | Actual Result | Status | Severity | Priority
> The full 500+ test cases are populated in the Excel workbook (Sheet3). This section provides the standard template, severity/priority definitions, realistic sample cases for every module, and the rule used to generate the full bank.

---

## 5.1 Severity and Priority Definitions (Used in All Test Cases)

| Level | Severity (impact on system) | Priority (fix urgency) |
|-------|------------------------------|------------------------|
| Critical | Blocker - system crash, data loss, security breach | P1 - fix immediately, stop release |
| High | Major feature broken, wrong data, money loss | P2 - fix in current sprint |
| Medium | Minor feature wrong, cosmetic data issue | P3 - fix in next sprint |
| Low | Cosmetic, non-functional impact | P4 - fix when time permits |

**Tester rule:** Severity = how bad the defect is; Priority = how fast we must fix it. A data-loss bug is Critical+High. A misspelled error message is Low+Low.

---

## 5.2 Test Case Template (Used by QA teams)

| Field | Description |
|-------|-------------|
| TC_ID | Unique ID e.g. TC-ECOM-001 |
| Module | e.g. Checkout, Payments, Reports |
| Requirement | Business requirement / user story |
| Scenario | The situation under test |
| Test Case | Step-by-step description of what to verify |
| SQL Query | The exact validation query |
| Test Data | Pre-conditions, inputs |
| Expected Result | What a correct system returns |
| Actual Result | Filled during execution |
| Status | Pass / Fail / Blocked / Not Run |
| Severity | Critical / High / Medium / Low |
| Priority | P1 / P2 / P3 / P4 |

---

## 5.3 Realistic Sample Test Cases (Curated Set)

### TC-EMP-001 (Employees module)
```
TC_ID        : TC-EMP-001
Module       : Employee Management
Requirement  : HR dashboard must show headcount per department.
Scenario     : Verify headcount for IT department.
Test Case    : 1. Open HR dashboard. 2. Note IT headcount. 3. Run query. 4. Compare.
SQL Query    : SELECT COUNT(*) FROM Employees WHERE DeptID = 10 AND IsActive = 'Y';
Test Data    : TrainingDB sample data (6 active IT employees)
Expected     : 6
Actual       : (fill)
Status       : (fill)
Severity     : High
Priority     : P2
```

### TC-EMP-002 (Duplicate detection)
```
TC_ID        : TC-EMP-002
Module       : Employee Management
Requirement  : Employee email must be unique.
Scenario     : Two employees share the same email.
Test Case    : Run duplicate detection query; verify no duplicates in DB.
SQL Query    : SELECT Email, COUNT(*) FROM Employees GROUP BY Email HAVING COUNT(*) > 1;
Test Data    : Sample data - expect 0 rows
Expected     : 0 rows
Actual       : (fill)
Status       : (fill)
Severity     : High
Priority     : P2
```

### TC-BANK-001 (Balance accuracy)
```
TC_ID        : TC-BANK-001
Module       : Banking - Transactions
Requirement  : Deposit must increase balance by the exact amount.
Scenario     : Deposit $1000 to Account 1 (balance 15250.50).
Test Case    : 1. Trigger deposit via UI/API. 2. Run query. 3. Verify new balance 16250.50.
SQL Query    : SELECT Balance FROM Accounts WHERE AccountID = 1;
Test Data    : Account 1 balance before deposit = 15250.50
Expected     : 16250.50
Actual       : (fill)
Status       : (fill)
Severity     : Critical
Priority     : P1
```

### TC-BANK-002 (Failed transaction not applied)
```
TC_ID        : TC-BANK-002
Module       : Banking - Transactions
Requirement  : Failed transactions must not affect balance.
Scenario     : Withdrawal fails due to insufficient funds.
Test Case    : Verify no balance change when transaction Status = 'Failed'.
SQL Query    : SELECT Balance FROM Accounts WHERE AccountID = 6;
Test Data    : Account 6 balance = 2100.40; failed withdrawal of 5000
Expected     : 2100.40 (unchanged)
Actual       : (fill)
Status       : (fill)
Severity     : Critical
Priority     : P1
```

### TC-HLTH-001 (Duplicate patient)
```
TC_ID        : TC-HLTH-001
Module       : Healthcare - Patient Registry
Requirement  : No duplicate patient records.
Scenario     : Same patient registered twice.
Test Case    : Run duplicate check on PatientID and on (FirstName, LastName, DOB).
SQL Query    : SELECT FirstName, LastName, DOB, COUNT(*) FROM Patients GROUP BY FirstName, LastName, DOB HAVING COUNT(*) > 1;
Test Data    : Sample data
Expected     : 0 rows
Actual       : (fill)
Status       : (fill)
Severity     : High
Priority     : P2
```

### TC-INS-001 (Policy expiry)
```
TC_ID        : TC-INS-001
Module       : Insurance - Policies
Requirement  : Policies past EndDate must be status Expired.
Scenario     : Policy with EndDate in the past.
Test Case    : Run query for active policies past end date.
SQL Query    : SELECT PolicyNumber FROM Policies WHERE EndDate < GETDATE() AND Status = 'Active';
Test Data    : Policy 10004 (EndDate 2024-03-20)
Expected     : 0 rows
Actual       : (fill)
Status       : (fill)
Severity     : High
Priority     : P2
```

### TC-EDU-001 (GPA range)
```
TC_ID        : TC-EDU-001
Module       : Education - Students
Requirement  : GPA must be between 0 and 4.
Scenario     : Student with GPA out of range.
Test Case    : Run range validation query.
SQL Query    : SELECT StudentID FROM Students WHERE GPA < 0 OR GPA > 4;
Test Data    : Sample data
Expected     : 0 rows
Actual       : (fill)
Status       : (fill)
Severity     : Medium
Priority     : P3
```

### TC-RET-001 (Negative stock)
```
TC_ID        : TC-RET-001
Module       : Retail - Inventory
Requirement  : Product stock must never be negative.
Scenario     : Oversell scenario.
Test Case    : Run negative stock query after heavy sales.
SQL Query    : SELECT ProductID, StockQty FROM Products WHERE StockQty < 0;
Test Data    : Sample data
Expected     : 0 rows
Actual       : (fill)
Status       : (fill)
Severity     : Critical
Priority     : P1
```

### TC-ECOM-001 (Order total consistency)
```
TC_ID        : TC-ECOM-001
Module       : E-commerce - Checkout
Requirement  : Order total = sum of line items after discount.
Scenario     : Order with 2 items and a discount.
Test Case    : 1. Place order. 2. Run reconciliation query. 3. Compare totals.
SQL Query    : SELECT o.OrderID, o.TotalAmount, SUM(oi.Quantity*oi.UnitPrice*(1-oi.DiscountPct/100)) AS Calc FROM Orders o JOIN OrderItems oi ON o.OrderID=oi.OrderID GROUP BY o.OrderID, o.TotalAmount HAVING o.TotalAmount <> SUM(oi.Quantity*oi.UnitPrice*(1-oi.DiscountPct/100));
Test Data    : Order 9001 (Laptop 1299.99 x1 + Mouse 24.99 x2)
Expected     : 0 mismatch rows
Actual       : (fill)
Status       : (fill)
Severity     : Critical
Priority     : P1
```

### TC-TEL-001 (CDR cost)
```
TC_ID        : TC-TEL-001
Module       : Telecom - Billing
Requirement  : Voice call cost = duration/60 * rate.
Scenario     : 120-second call at 0.30/min.
Test Case    : Compare Cost column with calculated cost.
SQL Query    : SELECT CDR_ID, Cost, ROUND(DurationSeconds/60.0*0.30, 2) AS Calc FROM CDR WHERE CallType='Voice' AND CallDirection='Outgoing' AND Cost <> ROUND(DurationSeconds/60.0*0.30, 2);
Test Data    : CDR_ID 1 - 120 sec, cost 0.60
Expected     : 0 rows
Actual       : (fill)
Status       : (fill)
Severity     : High
Priority     : P2
```

### TC-HRM-001 (Salary audit)
```
TC_ID        : TC-HRM-001
Module       : HRMS - Payroll
Requirement  : Salary changes must be audited.
Scenario     : Update employee salary.
Test Case    : 1. Update salary. 2. Run audit query. 3. Verify audit row.
SQL Query    : SELECT * FROM Salary_Audit WHERE EmployeeID = 1001 ORDER BY AuditID DESC;
Test Data    : Employee 1001 salary change 95000 -> 97000
Expected     : 1 new audit row
Actual       : (fill)
Status       : (fill)
Severity     : Critical
Priority     : P1
```

---

## 5.4 Test Case Generation Matrix (How 500+ Test Cases Are Built)

The Excel workbook generates the full bank using this matrix:

| Module | Test Types per Module | Cases per Type | Total |
|--------|----------------------|----------------|-------|
| Employee Management | Insert, Update, Delete, Select, Join, Aggregation, Null, Duplicate, Boundary, Constraint | 10 | ~100 |
| Banking | Balance, Transaction, Reconciliation, Interest, Limits, Frozen, Currency, Audit, Refund, Security | 10 | ~100 |
| Healthcare | Duplicate, Age, Date, Billing, Dosage, Results, Capacity, Discharge, Eligibility, Security | 10 | ~100 |
| Insurance | Expiry, Coverage, Premium, Duplicate, Lapsed, Renewal, Commission, Refund, Endorsement, Cancellation | 10 | ~100 |
| Education | GPA, Duplicates, Dates, Credits, Registration, Attendance, Grade, Fees, Department, Scholarship | 10 | ~100 |
| Retail | Stock, Price, Duplicates, Reorder, Discount, Store, Returns, Closed stores, Daily totals, Margin | 10 | ~100 |
| E-commerce | Order total, Payment, Duplicates, Cart, Coupon, Shipping, Refund, Inventory, Tax, Reviews | 10 | ~100 |
| Telecom | CDR cost, Plan, Duplicates, Duration, Incoming, Billing, Deactivated, SMS, Data, Roaming | 10 | ~100 |
| HRMS | Audit, Orphans, Leave, Payroll, Attendance, Role, Exit date, PF, Timesheet, Appraisal | 10 | ~100 |
| ETL / DW | Row count, Transformation, Null, Duplicates, Load timestamp, Incremental, SCD, Reconciliation, Completeness, Accuracy | 10 | ~100 |

Total across 10 modules: ~1000 candidate cases; the curated 500+ strongest are delivered in the workbook.

---

## 5.5 Sample Generated Test Case Bank (30 more)

| TC_ID | Module | Requirement | Scenario | Test Case | SQL Query | Test Data | Expected | Severity | Priority |
|-------|--------|-------------|----------|-----------|-----------|-----------|----------|----------|----------|
| TC-EMP-003 | Employee | Joining bonus for senior hires | New hire with 10 yrs exp | Verify bonus amount | `SELECT Bonus FROM Bonuses WHERE EmpID=1001` | Emp 1001 | Bonus = 10000 | Medium | P3 |
| TC-EMP-004 | Employee | No future hire date | Wrong date entry | Run future-date check | `SELECT * FROM Employees WHERE HireDate>GETDATE()` | Sample | 0 rows | High | P2 |
| TC-EMP-005 | Employee | Salary not negative | Negative salary entry | Run negative check | `SELECT * FROM Employees WHERE Salary<0` | Sample | 0 rows | Critical | P1 |
| TC-EMP-006 | Employee | Dept head exists | Orphan manager | FK validation | `SELECT * FROM Employees e WHERE ManagerID NOT IN (SELECT EmployeeID FROM Employees)` | Sample | 0 rows | Medium | P2 |
| TC-EMP-007 | Employee | Report sorting | Highest salary report | Verify order | `SELECT TOP 5 * FROM Employees ORDER BY Salary DESC` | Sample | Correct order | Low | P3 |
| TC-EMP-008 | Employee | Emails valid format | Invalid email | Format check | `SELECT * FROM Employees WHERE Email NOT LIKE '%@%.%'` | Sample | 0 rows | Medium | P2 |
| TC-EMP-009 | Employee | Deleted employee excluded | Soft delete | Verify IsActive='N' excludes from lists | `SELECT * FROM Employees WHERE IsActive='Y'` | Emp 1025 | Excluded | High | P2 |
| TC-EMP-010 | Employee | Salary cap enforced | Salary above cap | Constraint check | `SELECT * FROM Employees WHERE Salary>200000` | Sample | 0 rows | High | P2 |
| TC-BANK-003 | Banking | Interest credited monthly | Month end | Verify interest row | `SELECT * FROM Transactions WHERE Type='Interest' AND AccountID=1 AND Month=4` | Account 1 | 1 row | High | P2 |
| TC-BANK-004 | Banking | Transfer atomic | Transfer failure | Verify both accounts unchanged | `SELECT Balance FROM Accounts WHERE AccountID IN (1,3)` | Failed transfer | Unchanged | Critical | P1 |
| TC-BANK-005 | Banking | Duplicate TXN ref | Double submission | Unique check | `SELECT TransactionRef FROM Payments GROUP BY TransactionRef HAVING COUNT(*)>1` | Sample | 0 rows | Critical | P1 |
| TC-BANK-006 | Banking | Overdraft blocked | Savings negative | Verify no negative savings | `SELECT * FROM Accounts WHERE AccountType='Savings' AND Balance<0` | Sample | 0 rows | Critical | P1 |
| TC-BANK-007 | Banking | Statement period | Statement report | Verify date range filter | `SELECT * FROM Transactions WHERE TransactionDate BETWEEN '2024-04-01' AND '2024-04-30'` | April data | All April TXNs | Medium | P3 |
| TC-HLTH-002 | Healthcare | Age calc correct | DOB to age | Verify age calculation | `SELECT DATEDIFF(YEAR, DOB, GETDATE()) FROM Patients WHERE PatientID=1` | Patient 1 | Correct age | Medium | P3 |
| TC-HLTH-003 | Healthcare | Billing vs items | Treatment billing | Sum check | `SELECT BillID, SUM(ItemAmount) FROM BillItems GROUP BY BillID HAVING SUM(ItemAmount)<>BillTotal` | Sample | 0 rows | Critical | P1 |
| TC-INS-002 | Insurance | Claim in review | Claim submitted | Verify status flow | `SELECT Status FROM Claims WHERE ClaimID=3` | Claim 3 | In Review | Medium | P3 |
| TC-INS-003 | Insurance | Premium proration | Mid-year purchase | Verify prorated premium | `SELECT Premium FROM Policies WHERE PolicyID=10008` | Policy 10008 | Correct | High | P2 |
| TC-EDU-002 | Education | Course fees | Fee collection | Verify fee sum | `SELECT SUM(Amount) FROM FeePayments WHERE StudentID=3001` | Student 3001 | = fees | High | P2 |
| TC-RET-002 | Retail | Store closing | Closed store sales | Verify no sales | `SELECT * FROM Sales WHERE StoreID IN (SELECT StoreID FROM Stores WHERE Status='Closed')` | Sample | 0 rows | Medium | P3 |
| TC-ECOM-002 | E-commerce | Coupon once | Double coupon | Verify coupon use | `SELECT COUNT(*) FROM OrderCoupons WHERE CouponCode='SAVE10' AND OrderID=9001` | Order 9001 | <=1 | Medium | P2 |
| TC-TEL-002 | Telecom | Bill generation | Full billing cycle | Count comparison | `SELECT COUNT(*) FROM CDR WHERE CallDate BETWEEN '2024-04-01' AND '2024-04-30'` vs bill lines | April | Equal | High | P2 |

---

## 5.6 What Makes a SQL Test Case Effective (Checklist)

1. **Independent expected result** - derived from the requirement, not copied from the app.
2. **Exact SQL query written** - the tester must know what to run.
3. **Clear test data** - preconditions stated so anyone can rerun.
4. **Boundary + negative + positive cases** for every rule.
5. **Traceable** - TC_ID maps to requirement and defect.
6. **Rerunnable** - data reset steps included.
7. **Evidence captured** - query output screenshot/log attached to defect.

**Interview answer tip (STAR):** "In my project, I wrote test cases with the exact SQL attached. For the order-total requirement, my expected result was the line-item sum, not the UI total - that's how I caught a $500 revenue discrepancy before release."
