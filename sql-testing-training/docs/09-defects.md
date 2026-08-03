# SECTION 9 - DEFECTS IN SQL TESTING (100+ BANK)

> Every defect includes: Title | Description | Root Cause | SQL used | Expected Result | Actual Result | Defect Severity | Defect Priority
> The full 100+ defects are delivered in the Excel workbook (Sheet6). This section explains defect lifecycle, severity/priority, Jira workflow, and provides a detailed bank.

---

## 9.1 Defect Life Cycle in SQL Testing

```
New -> Open -> In Progress -> (Fixed) -> Retest -> Verified -> Closed
                                  \-> Rejected / Not a Bug / Duplicate / Deferred
```

**Standard fields in a Jira defect:**

| Field | Example |
|-------|---------|
| Summary | Order total does not match sum of line items |
| Description | Steps + expected vs actual + SQL evidence |
| Environment | SIT / UAT, DB version |
| Steps to Reproduce | 1. Place order 2. Run query 3. Compare |
| SQL Query | the validation query |
| Expected Result | 1349.97 |
| Actual Result | 1399.99 |
| Severity | Critical |
| Priority | P1 |
| Attachments | query output screenshot, log |
| Component | Checkout / Database |
| Assignee | Developer name |
| Labels | Regression, Data |

---

## 9.2 Defect Severity vs Priority (Recap)

- **Severity:** Impact on the system (Critical/High/Medium/Low).
- **Priority:** Urgency to fix (P1/P2/P3/P4).
- SQL defects involving wrong money, data loss, or security are almost always Critical+High.

---

## 9.3 Detailed Defect Examples (Curated)

### DEF-001: Order total mismatch
```
Title        : Order Total does not equal sum of line items after discount
Description  : When placing an order with multiple items and a discount, the
               Orders.TotalAmount is calculated by the UI without applying the
               per-item discount, causing a revenue discrepancy.
Root Cause   : UI hardcodes total = sum(qty*price) and ignores DiscountPct;
               stored procedure usp_PlaceOrder uses the UI-passed value.
SQL used     :
    SELECT o.OrderID, o.TotalAmount,
           SUM(oi.Quantity*oi.UnitPrice*(1-oi.DiscountPct/100)) AS Calc
    FROM Orders o JOIN OrderItems oi ON o.OrderID=oi.OrderID
    GROUP BY o.OrderID, o.TotalAmount
    HAVING o.TotalAmount <> SUM(oi.Quantity*oi.UnitPrice*(1-oi.DiscountPct/100));
Expected     : 0 mismatch rows (TotalAmount == Calc)
Actual       : 1 row: OrderID 9001, TotalAmount 1399.99, Calc 1349.97
Severity     : Critical
Priority     : P1
```

### DEF-002: Product stock not decremented
```
Title        : Placing an order does not decrement product stock
Description  : After a successful order, Products.StockQty remains unchanged.
Root Cause   : Missing UPDATE statement in the transaction after order insert.
SQL used     :
    SELECT p.ProductID, p.StockQty FROM Products p WHERE p.ProductID = 101;
    -- before order: 150, after order of qty 1: still 150
Expected     : 149
Actual       : 150
Severity     : Critical
Priority     : P1
```

### DEF-003: Duplicate customer records
```
Title        : Same customer registered twice with different IDs
Description  : Double click on Register creates two customer rows.
Root Cause   : No unique constraint on (FirstName, LastName, Email) and
               front-end double-submit not blocked.
SQL used     :
    SELECT FirstName, LastName, Email, COUNT(*)
    FROM Customers GROUP BY FirstName, LastName, Email HAVING COUNT(*) > 1;
Expected     : 0 rows
Actual       : 1 row: Alice Cooper alice.cooper@email.com appears 2 times
Severity     : High
Priority     : P2
```

### DEF-004: BalanceAfter incorrect in transactions
```
Title        : Transaction BalanceAfter does not match account balance
Description  : For account 1, after a $1000 deposit, BalanceAfter shows 15050.50
               instead of 16250.50 (computed from stale balance).
Root Cause   : Stored procedure reads balance before committing previous txn.
SQL used     :
    SELECT t.TransactionID, t.Amount, t.BalanceAfter, a.Balance
    FROM Transactions t JOIN Accounts a ON t.AccountID = a.AccountID
    WHERE a.AccountID = 1 ORDER BY t.TransactionDate;
Expected     : BalanceAfter = previous BalanceAfter + Amount
Actual       : BalanceAfter is $200 short
Severity     : Critical
Priority     : P1
```

### DEF-005: Policy status not updated to Expired
```
Title        : Policies past EndDate still show Active status
Description  : Insurance portal shows policy 10004 (EndDate 2024-03-20) as
               Active although the date has passed.
Root Cause   : Batch job that updates status has wrong WHERE (EndDate <= date
               minus 1 day) and never runs for the boundary.
SQL used     :
    SELECT PolicyNumber, Status, EndDate FROM Policies
    WHERE EndDate < GETDATE() AND Status = 'Active';
Expected     : 0 rows
Actual       : 2 rows: 10004, 10006
Severity     : High
Priority     : P2
```

### DEF-006: Approved claim exceeds coverage
```
Title        : Claim approved amount exceeds policy coverage
Description  : Claim CLM-2024-0008 approved for more than CoverageAmount.
Root Cause   : Approval workflow lacks a check against coverage limits.
SQL used     :
    SELECT c.ClaimNumber, c.ApprovedAmount, p.CoverageAmount
    FROM Claims c JOIN Policies p ON c.PolicyID = p.PolicyID
    WHERE c.ApprovedAmount > p.CoverageAmount;
Expected     : 0 rows
Actual       : 1 row over limit
Severity     : Critical
Priority     : P1
```

### DEF-007: Negative stock after oversell
```
Title        : Product stock becomes negative
Description  : Selling more than available inventory results in negative StockQty.
Root Cause   : No CHECK constraint or business validation on stock.
SQL used     :
    SELECT ProductID, ProductName, StockQty FROM Products WHERE StockQty < 0;
Expected     : 0 rows
Actual       : 1 row: Product 104 StockQty -5
Severity     : Critical
Priority     : P1
```

### DEF-008: Failed transaction applied to balance
```
Title        : Failed withdrawal still reduces account balance
Description  : A withdrawal with Status='Failed' was reflected in the balance.
Root Cause   : Balance update not guarded by transaction status check.
SQL used     :
    SELECT a.Balance FROM Accounts a WHERE a.AccountID = 6;
Expected     : 2100.40
Actual       : 1600.40
Severity     : Critical
Priority     : P1
```

### DEF-009: Salary update not audited
```
Title        : Salary change does not create audit record
Description  : Updating employee salary does not insert into Salary_Audit.
Root Cause   : Trigger trg_AuditSalaryChanges not present in the environment.
SQL used     :
    UPDATE Employees SET Salary = 97000 WHERE EmployeeID = 1001;
    SELECT * FROM Salary_Audit WHERE EmployeeID = 1001;
Expected     : 1 new audit row
Actual       : 0 rows
Severity     : High
Priority     : P2
```

### DEF-010: Phone numbers losing leading zeros
```
Title        : Phone numbers stored as INT lose leading zeros
Description  : Phone '0555-0000' stored as 5550000.
Root Cause   : Wrong column data type (INT instead of VARCHAR).
SQL used     :
    SELECT Phone FROM Employees WHERE Phone NOT LIKE '555-%';
Expected     : 0 rows
Actual       : Phone values without formatting, leading zeros dropped
Severity     : Medium
Priority     : P3
```

---

## 9.4 Defect Bank (Compact - 90 more)

| ID | Title | Root Cause | SQL used | Expected | Actual | Sev | Pri |
|----|-------|-----------|----------|----------|--------|-----|-----|
| DEF-011 | Delivered order without successful payment | Status flow allows shipping before payment | `SELECT o.OrderID FROM Orders o LEFT JOIN Payments p ON o.OrderID=p.OrderID WHERE o.Status='Delivered' AND (p.Status IS NULL OR p.Status<>'Success')` | 0 rows | 3 rows | Critical | P1 |
| DEF-012 | Duplicate order inserted on retry | No idempotency key | `SELECT OrderID FROM Orders GROUP BY OrderID HAVING COUNT(*)>1` | 0 | 2 | High | P2 |
| DEF-013 | Cancel order doesn't restore stock | Missing stock reversal | Compare stock before/after cancel | Restored | Not restored | High | P2 |
| DEF-014 | Tax calculated on discounted amount incorrectly | Rule: tax on pre-discount price | TotalAmount check with tax | Correct | Off by 10% | Critical | P1 |
| DEF-015 | NULL CommissionPct breaks salary calc | Missing COALESCE | `SELECT AVG(Salary+COALESCE(CommissionPct,0)*Salary) FROM Employees` | Correct | NULL result | High | P2 |
| DEF-016 | Orphan OrderItems (no Order) | Data deleted from parent without cascade | LEFT JOIN check | 0 | 4 | High | P2 |
| DEF-017 | End-of-day balance report unbalanced | Opening+credits-debits <> closing | Reconciliation query | Balanced | Diff $50 | Critical | P1 |
| DEF-018 | Monthly report missing first day | Date range uses > instead of >= | `WHERE OrderDate > '2024-01-01'` | Includes 01-01 | Missing | High | P2 |
| DEF-019 | Duplicate CDR records | ETL loaded file twice | `GROUP BY CDR_ID HAVING COUNT(*)>1` | 0 | 12 | High | P2 |
| DEF-020 | Incoming calls charged | Wrong direction filter | `SELECT * FROM CDR WHERE CallDirection='Incoming' AND Cost>0` | 0 | 6 | High | P2 |
| DEF-021 | Unlimited plan customers charged for data | Plan flag not joined | Cost check | 0 | 2 | High | P2 |
| DEF-022 | GPA stored above 4 | No check constraint | `SELECT * FROM Students WHERE GPA>4` | 0 | 1 | Medium | P3 |
| DEF-023 | Course fee paid but no admission record | Two systems out of sync | Fee vs Admissions | Aligned | Missing | High | P2 |
| DEF-024 | Employee with future hire date | Data entry error not validated | `SELECT * FROM Employees WHERE HireDate>GETDATE()` | 0 | 1 | Medium | P3 |
| DEF-025 | Deactivated customer can still order | Login check missing | `SELECT * FROM Orders o JOIN Customers c ... WHERE c.IsActive='N'` | 0 | 2 | High | P2 |
| DEF-026 | Refund exceeds payment amount | No validation | `SELECT * FROM Refunds r JOIN Payments p ... WHERE r.Amount>p.Amount` | 0 | 1 | Critical | P1 |
| DEF-027 | Claim paid twice | No dedupe on ClaimID | `SELECT ClaimID, SUM(Amount) FROM ClaimPayments GROUP BY ClaimID HAVING SUM(Amount)>ApprovedAmount` | 0 | 1 | Critical | P1 |
| DEF-028 | Expired policy renewed automatically | Renewal job missing status check | Policies renewal query | Only active | Expired renewed | High | P2 |
| DEF-029 | Salary over budget per dept | No budget guard | `SELECT d.DeptID, d.Budget, SUM(e.Salary) FROM Departments d JOIN Employees e ... GROUP BY ... HAVING SUM(e.Salary)>d.Budget` | 0 | 1 | High | P2 |
| DEF-030 | Employee count includes resigned | IsActive filter missing | Headcount query | Active only | Includes resigned | Medium | P3 |
| DEF-031 | Transaction date in future | Clock skew | `SELECT * FROM Transactions WHERE TransactionDate>GETDATE()` | 0 | 3 | Low | P4 |
| DEF-032 | Account number duplicate | No unique index | `SELECT AccountNumber FROM Accounts GROUP BY AccountNumber HAVING COUNT(*)>1` | 0 | 1 | Critical | P1 |
| DEF-033 | Frozen account processed transaction | Status check missing | `SELECT t.* FROM Transactions t JOIN Accounts a ... WHERE a.Status='Frozen' AND t.Status='Success'` | 0 | 1 | Critical | P1 |
| DEF-034 | SMS billed twice | Double CDR insert | COUNT SMS per subscriber | Correct | 2x | High | P2 |
| DEF-035 | Attendance exceeds 100% | No check | `SELECT * FROM Admissions WHERE AttendancePct>100` | 0 | 1 | Medium | P3 |
| DEF-036 | Grade assigned before course completion | Logic gap | `SELECT * FROM Admissions WHERE Grade IS NOT NULL AND AttendancePct IS NULL` | 0 | 5 | Medium | P3 |
| DEF-037 | Customer tier not upgraded after spend threshold | Loyalty job missing | Tier vs spend comparison | Upgraded | Stale | Medium | P3 |
| DEF-038 | Product price negative | Data entry | `SELECT * FROM Products WHERE UnitPrice<0` | 0 | 1 | High | P2 |
| DEF-039 | Discount > 100% on line item | No check | `SELECT * FROM OrderItems WHERE DiscountPct>100` | 0 | 1 | Critical | P1 |
| DEF-040 | Payment amount differs from order total | Split payment bug | `SELECT o.OrderID, o.TotalAmount, SUM(p.Amount) FROM Orders o JOIN Payments p ... WHERE o.Status='Delivered' GROUP BY ... HAVING o.TotalAmount<>SUM(p.Amount)` | 0 | 2 | Critical | P1 |
| DEF-041 | View returns duplicate rows | View join missing distinct grain | `SELECT * FROM vw_OrderSummary WHERE OrderID=9001` | 1 | 2 | Medium | P3 |
| DEF-042 | Stored proc fails on NULL input | No NULL handling | `EXEC usp_GetEmployeeByDept @DeptID=NULL` | Empty | Error 500 | Medium | P3 |
| DEF-043 | Stored proc returns wrong sorting | ORDER BY missing | `EXEC usp_GetEmployeeByDept @DeptID=10` | Salary desc | Unsorted | Low | P4 |
| DEF-044 | Function returns NULL on zero input | Division by zero | `SELECT dbo.fn_CalcTax(0,18)` | 0.00 | NULL | Medium | P3 |
| DEF-045 | Trigger not firing on delete | AFTER DELETE missing | Delete employee -> audit | Audit row | None | High | P2 |
| DEF-046 | Cascade delete removes wrong records | FK cascade misconfigured | Delete dept -> check children | Only intended | All depts | Critical | P1 |
| DEF-047 | Whitespace in names | No trim | `SELECT * FROM Employees WHERE FirstName<>LTRIM(RTRIM(FirstName))` | 0 | 3 | Low | P4 |
| DEF-048 | Case-sensitive duplicate emails | Collation issue | `SELECT LOWER(Email) FROM Employees GROUP BY LOWER(Email) HAVING COUNT(*)>1` | 0 | 2 | Medium | P3 |
| DEF-049 | Money rounding to nearest dollar | Wrong data type precision | `SELECT * FROM Payments WHERE Amount<>ROUND(Amount,2)` | 0 | 1 | High | P2 |
| DEF-050 | Wrong currency exchange rate applied | Stale rate table | Currency conversion check | Correct | Off | Critical | P1 |
| DEF-051 | Batch job runs twice (duplicate load) | No job lock | Re-run count | Single | Duplicated | High | P2 |
| DEF-052 | Batch job missing records (timeout) | Job failed silently | Source vs target count | Equal | -500 | High | P2 |
| DEF-053 | NULL shipped date but status Delivered | Status/date inconsistency | `SELECT * FROM Orders WHERE Status='Delivered' AND ShipDate IS NULL` | 0 | 1 | Medium | P3 |
| DEF-054 | Negative TotalAmount order | Refund stored as negative order | `SELECT * FROM Orders WHERE TotalAmount<0` | 0 | 1 | Medium | P3 |
| DEF-055 | Duplicate product category entries | Data entry | `SELECT Category FROM Products GROUP BY Category HAVING COUNT(*)>1` | 0 | 1 | Low | P4 |
| DEF-056 | Employee assigned to deleted department | No FK | Orphan check | 0 | 1 | High | P2 |
| DEF-057 | Policy holder underage for product | Age eligibility not validated | `SELECT * FROM Policies WHERE DATEDIFF(YEAR,DOB,StartDate)<18` | 0 | 1 | High | P2 |
| DEF-058 | Commission exceeds 30% cap | No check | `SELECT * FROM Agents WHERE CommissionPct>30` | 0 | 1 | Medium | P3 |
| DEF-059 | Student enrolled in two courses at same time | Schedule conflict not checked | Admissions overlap | 0 | 1 | Medium | P3 |
| DEF-060 | Fee payment less than course fee accepted | Partial payment as full | `SELECT * FROM FeePayments WHERE Amount<CourseFee AND Status='Paid'` | 0 | 1 | High | P2 |
| DEF-061 | Store sales total excludes tax | Report bug | SUM vs report | Equal | Off | High | P2 |
| DEF-062 | Return created for non-purchased product | No purchase check | Returns vs Orders | 0 | 1 | High | P2 |
| DEF-063 | Employee leave balance wrong after approval | No update on approval | `SELECT BalanceDays FROM LeaveBalances` | Correct | Off | High | P2 |
| DEF-064 | Payroll includes resigned employee | Status filter missing | `SELECT * FROM Payroll p JOIN Employees e ... WHERE e.Status='Resigned'` | 0 | 2 | Critical | P1 |
| DEF-065 | Overtime hours negative | Data entry | `SELECT * FROM Timesheets WHERE OT_Hours<0` | 0 | 1 | Medium | P3 |
| DEF-066 | Same timesheet entry twice | No unique (emp,date) | `GROUP BY EmpID,Date HAVING COUNT(*)>1` | 0 | 1 | Medium | P3 |
| DEF-067 | Appraisal score 6 out of 5 | No check | `SELECT * FROM Appraisals WHERE Score>5` | 0 | 1 | Low | P4 |
| DEF-068 | Customer city/state mismatch | No referential lookup | `SELECT * FROM Customers c LEFT JOIN ZipCodes z ... WHERE z.City<>c.City` | 0 | 2 | Low | P4 |
| DEF-069 | Shipment date before order date | Logic gap | `SELECT * FROM Orders WHERE ShipDate<OrderDate` | 0 | 1 | High | P2 |
| DEF-070 | Subscription renewal double-charged | No dedupe | Renewal payments count | 1 | 2 | Critical | P1 |
| DEF-071 | Card expiry not validated | Business validation missing | Payments with expired card | Rejected | Accepted | Critical | P1 |
| DEF-072 | Negative inventory in warehouse transfer | Overshoot | `SELECT * FROM StockTransfers WHERE Qty>SourceStock` | 0 | 1 | High | P2 |
| DEF-073 | Warehouse A and B stock mismatch | Transfer not atomic | Before/after compare | Balanced | Off | Critical | P1 |
| DEF-074 | Report shows cancelled orders as revenue | Filter missing | `SELECT * FROM Reports WHERE Status<>'Cancelled'` | Excluded | Included | High | P2 |
| DEF-075 | Dashboard count vs DB count mismatch | Different query logic | Count compare | Equal | Off | Medium | P3 |
| DEF-076 | Data loaded from wrong date range | Watermark bug | Date range check | Correct | Off by 1 day | High | P2 |
| DEF-077 | Target table has extra column NULL | Schema mismatch | `SELECT * FROM Target WHERE ExtraCol IS NULL` | N/A | All NULL | Medium | P3 |
| DEF-078 | Encoding issue (special chars garbled) | Wrong charset | `SELECT * FROM Customers WHERE FirstName LIKE '%?'` | Clean | Garbled | Medium | P3 |
| DEF-079 | Timezone shifts order dates | UTC vs local | OrderDate check | Local | Shifted | High | P2 |
| DEF-080 | Duplicate claim number | No unique | `SELECT ClaimNumber FROM Claims GROUP BY ClaimNumber HAVING COUNT(*)>1` | 0 | 1 | High | P2 |
| DEF-081 | Refund processed without original payment | No FK to payment | `SELECT * FROM Refunds WHERE PaymentID IS NULL` | 0 | 1 | High | P2 |
| DEF-082 | Account opened for minor | Age check missing | `SELECT * FROM Accounts a JOIN Customers c ... WHERE DATEDIFF(YEAR,c.DOB,GETDATE())<18` | 0 | 1 | High | P2 |
| DEF-083 | Frozen account login allowed | Security gap | Account status on login | Blocked | Allowed | Critical | P1 |
| DEF-084 | Customer sees other customer data | Missing partition key | Cross-customer query | Isolated | Leak | Critical | P1 |
| DEF-085 | Unauthorized user can query salary table | Missing GRANT controls | `SELECT * FROM Employees` as qa_user | Denied | Returned | Critical | P1 |
| DEF-086 | Password stored in plain text | No hashing | Column check | Hashed | Plain | Critical | P1 |
| DEF-087 | Audit log tampered by same user | No immutability | Audit table update attempt | Blocked | Allowed | High | P2 |
| DEF-088 | Duplicate nomination for election | No unique | `GROUP BY VoterID, ElectionID HAVING COUNT(*)>1` | 0 | 1 | High | P2 |
| DEF-089 | Leave approval by unauthorized manager | Missing authorization | Approval query | Blocked | Allowed | High | P2 |
| DEF-090 | Machine learning input has NULL target | Data quality | `SELECT COUNT(*) FROM ML_Input WHERE Target IS NULL` | 0 | 500 | High | P2 |
| DEF-091 | Insurance renewal premium not recomputed | Stale premium | Renewal premium check | New | Old | High | P2 |
| DEF-092 | Claim incident date after claim date | Logic gap | `SELECT * FROM Claims WHERE IncidentDate>ClaimDate` | 0 | 1 | Low | P4 |
| DEF-093 | Product reorder alert not generated | Reorder job missing | `SELECT * FROM Products WHERE StockQty<=ReorderPoint` vs alert log | Alert | None | Medium | P3 |
| DEF-094 | Same coupon used multiple times | No usage limit | `SELECT COUNT(*) FROM OrderCoupons WHERE Coupon='WELCOME10'` | <=1/user | Multiple | Medium | P3 |
| DEF-095 | Duplicate cart items | No unique (cart,product) | `GROUP BY CartID,ProductID HAVING COUNT(*)>1` | 0 | 2 | Low | P4 |
| DEF-096 | Bulk data load skipped NULL rows | Loader default behavior | Source vs target NULLs | Kept | Dropped | High | P2 |
| DEF-097 | Aggregates wrong due to join fan-out | One-to-many join | DISTINCT before join | Correct | Inflated | High | P2 |
| DEF-098 | Report duplicates rows from self-join | Join condition missing | Report query review | Unique | Duplicated | Medium | P3 |
| DEF-099 | Max salary shown as average | Column mapping swapped | `SELECT MAX(Salary) FROM Employees` vs report | 98000 | 70200 | High | P2 |
| DEF-100 | Zero-division error in report | No NULLIF | `SELECT SUM(A)/NULLIF(SUM(B),0) FROM ...` | Clean | Error | Medium | P3 |

---

## 9.5 Writing a Great SQL Defect (Checklist)

1. **Title** states the impact clearly: "Order total does not match line items after discount".
2. **Steps to reproduce** include the exact SQL and data state.
3. **Expected vs Actual** numbers included (evidence).
4. **Root cause** proposed (helps developer).
5. **Severity/Priority** justified.
6. **Attachments** - query output, screenshot of UI, log snippet.
7. **Environment** - SIT/UAT, DB, build number.

**STAR interview example (defect):**
> Situation: We were validating the checkout module for a release.
> Task: Verify order totals against the database.
> Action: I placed an order with a 10% coupon and ran a reconciliation query joining Orders and OrderItems. I found TotalAmount 1399.99 vs computed 1349.97.
> Result: Logged a Critical/P1 defect; the developer fixed the discount logic and we retested, preventing a $500 revenue loss per large order in production.
