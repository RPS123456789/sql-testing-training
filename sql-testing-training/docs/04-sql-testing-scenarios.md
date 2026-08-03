# SECTION 4 - SQL TESTING SCENARIOS (300+ BANK)

> Every scenario includes: Business Requirement | Tables involved | Test objective | SQL query | Expected result | Validation steps | Defect examples
> A compact **Scenario Bank** follows the methodology; the full 300+ scenario rows are in the Excel workbook (Sheet4) of this package.

---

## 4.1 How to Read and Use These Scenarios

Each scenario follows a standard structure used in real QA projects:

```
SCN-<Domain>-<Number>
Business Requirement : what the business/user wants
Tables involved      : which tables the test touches
Test objective       : what we are proving
SQL query            : the validation query to execute
Expected result      : what a correct system produces
Validation steps     : how the tester executes and compares
Defect examples      : what could go wrong (candidate defects)
```

**How to write your own scenario (interview-ready method):**
1. Start from the requirement statement.
2. Identify the tables and the relationship (JOIN keys).
3. Decide the metric to validate (count, sum, filter, transform).
4. Write the query the way the business logic describes.
5. Define expected output from the business rule (not from the app).
6. List what could fail - those become defect candidates.

---

## 4.2 SAMPLE SCENARIOS - FULLY DETAILED

### EMP-MGT-001: Employee count per department
```
Business Requirement : HR dashboard shows headcount per department.
Tables involved      : Employees, Departments
Test objective       : Verify the headcount shown for each department matches DB.
SQL query            :
    SELECT d.DeptName, COUNT(e.EmployeeID) AS HeadCount
    FROM Departments d
    LEFT JOIN Employees e ON d.DeptID = e.DeptID AND e.IsActive = 'Y'
    GROUP BY d.DeptName
    ORDER BY d.DeptName;
Expected result      : 8 department rows; counts match the HR screen exactly.
Validation steps     :
    1. Run the query.
    2. Compare each row to the HR dashboard value.
    3. Verify a department with no employees shows 0 (LEFT JOIN) not missing.
Defect examples      :
    - Dashboard shows 0 for IT but query shows 6 (dashboard bug / wrong filter).
    - Inactive employees counted in headcount (IsActive filter missing).
```

### EMP-MGT-002: Duplicate employee emails
```
Business Requirement : Each employee must have a unique email address.
Tables involved      : Employees
Test objective       : Detect duplicate email addresses.
SQL query            :
    SELECT Email, COUNT(*) AS Cnt
    FROM Employees
    GROUP BY Email
    HAVING COUNT(*) > 1;
Expected result      : 0 rows (no duplicates).
Validation steps     :
    1. Run query; if rows return, log defect with the duplicate emails.
    2. Confirm with developers whether duplicates are possible by design.
Defect examples      : Two active employees share the same email -> password reset confusion.
```

### BANK-001: Account balance after transaction
```
Business Requirement : After a deposit of $1000, the account balance must increase by exactly $1000.
Tables involved      : Accounts, Transactions
Test objective       : Verify BalanceAfter in Transactions equals Accounts.Balance sequence.
SQL query            :
    SELECT a.AccountID, a.Balance AS CurrentBalance,
           t.TransactionID, t.Amount, t.TransactionType, t.BalanceAfter
    FROM Accounts a
    JOIN Transactions t ON a.AccountID = t.AccountID
    WHERE a.AccountID = 1 AND t.TransactionType = 'Deposit'
    ORDER BY t.TransactionDate;
Expected result      : Latest BalanceAfter equals Accounts.Balance (16250.50 after 1000 deposit on 15250.50).
Validation steps     :
    1. Pick a known account with a clean transaction history.
    2. Run the join query.
    3. Verify BalanceAfter = previous BalanceAfter + Amount for deposits.
Defect examples      : BalanceAfter wrong by $1 due to rounding; missing transaction not reflected in balance.
```

### BANK-002: Total debits vs credits reconciliation
```
Business Requirement : End-of-day report must balance: opening balance + credits - debits = closing balance.
Tables involved      : Accounts, Transactions
Test objective       : Reconcile transaction totals against account balances.
SQL query            :
    SELECT a.AccountID,
           SUM(CASE WHEN t.TransactionType IN ('Deposit','Transfer') AND t.Status='Success' THEN t.Amount ELSE 0 END) AS Credits,
           SUM(CASE WHEN t.TransactionType IN ('Withdrawal','Payment') AND t.Status='Success' THEN t.Amount ELSE 0 END) AS Debits,
           MIN(a.Balance) AS ReportedBalance
    FROM Accounts a
    JOIN Transactions t ON a.AccountID = t.AccountID
    GROUP BY a.AccountID;
Expected result      : For each account, ReportedBalance = opening + credits - debits.
Defect examples      : Failed transactions counted in totals -> balance mismatch.
```

### HLTH-001: Patients admitted in last 7 days
```
Business Requirement : Daily report lists patients admitted in the last 7 days.
Tables involved      : Patients, Admissions (healthcare)
Test objective       : Verify the date filter returns the correct patients.
SQL query            :
    SELECT PatientID, PatientName, AdmissionDate
    FROM Patients
    WHERE AdmissionDate >= DATEADD(DAY, -7, GETDATE());
Expected result      : Only patients admitted within the window.
Defect examples      : Boundary bug - exactly 7 days ago missing due to > vs >=.
```

### HLTH-002: Duplicate medical records
```
Business Requirement : A patient must not have two active registration records.
Tables involved      : Patients
Test objective       : Find duplicate PatientIDs / duplicate patient names.
SQL query            :
    SELECT PatientID, COUNT(*) FROM Patients GROUP BY PatientID HAVING COUNT(*) > 1;
Expected result      : 0 rows.
Defect examples      : Same patient registered twice -> double billing in claims.
```

### INS-001: Expired policies still showing active
```
Business Requirement : Insurance portal must auto-mark policies as Expired after EndDate passes.
Tables involved      : Policies
Test objective       : Verify status for policies whose EndDate < today.
SQL query            :
    SELECT PolicyNumber, Status, EndDate
    FROM Policies
    WHERE EndDate < GETDATE() AND Status = 'Active';
Expected result      : 0 rows (no active policy past its end date).
Defect examples      : Policies remain Active after expiry -> incorrect renewal alerts.
```

### INS-002: Claims approved amount not exceeding coverage
```
Business Requirement : Approved claim amount must never exceed policy coverage.
Tables involved      : Claims, Policies
Test objective       : Detect claims where ApprovedAmount > CoverageAmount.
SQL query            :
    SELECT c.ClaimNumber, c.ApprovedAmount, p.CoverageAmount
    FROM Claims c
    JOIN Policies p ON c.PolicyID = p.PolicyID
    WHERE c.ApprovedAmount > p.CoverageAmount;
Expected result      : 0 rows.
Defect examples      : Approver could approve beyond coverage -> financial exposure.
```

### EDU-001: Students with GPA above college average
```
Business Requirement : Scholarship report lists students above the college average GPA.
Tables involved      : Students
Test objective       : Verify the list matches students with GPA > AVG(GPA).
SQL query            :
    SELECT StudentID, FirstName, LastName, GPA
    FROM Students
    WHERE GPA > (SELECT AVG(GPA) FROM Students);
Expected result      : Only above-average students listed.
Defect examples      : Report uses fixed threshold instead of computed average.
```

### RET-001: Product stock should not go negative
```
Business Requirement : System must prevent selling more than available stock.
Tables involved      : Products, OrderItems
Test objective       : Verify no order caused negative stock.
SQL query            :
    SELECT p.ProductID, p.ProductName, p.StockQty
    FROM Products p
    WHERE p.StockQty < 0;
Expected result      : 0 rows.
Defect examples      : Oversell allowed -> negative stock on UI.
```

### ECOM-001: Order total matches sum of line items
```
Business Requirement : Order total must equal sum of (qty * unit price - discount) of its items.
Tables involved      : Orders, OrderItems
Test objective       : Verify TotalAmount consistency.
SQL query            :
    SELECT o.OrderID, o.TotalAmount,
           SUM(oi.Quantity * oi.UnitPrice * (1 - oi.DiscountPct/100)) AS CalcTotal
    FROM Orders o
    JOIN OrderItems oi ON o.OrderID = oi.OrderID
    GROUP BY o.OrderID, o.TotalAmount
    HAVING o.TotalAmount <> SUM(oi.Quantity * oi.UnitPrice * (1 - oi.DiscountPct/100));
Expected result      : 0 rows (every order total matches items).
Defect examples      : Order total hardcoded by UI, ignores item discounts.
```

### ECOM-002: Unpaid order marked delivered
```
Business Requirement : Orders cannot be Delivered before payment Success.
Tables involved      : Orders, Payments
Test objective       : Detect delivered orders without successful payment.
SQL query            :
    SELECT o.OrderID, o.Status, p.Status AS PaymentStatus
    FROM Orders o
    LEFT JOIN Payments p ON o.OrderID = p.OrderID
    WHERE o.Status = 'Delivered' AND (p.Status IS NULL OR p.Status <> 'Success');
Expected result      : 0 rows.
Defect examples      : Order shipped without payment -> revenue leakage.
```

### TEL-001: CDR billing calculation correctness
```
Business Requirement : Voice call cost = duration / 60 * rate per minute, rounded to 2 decimals.
Tables involved      : CDR
Test objective       : Verify Cost column matches calculated cost.
SQL query            :
    SELECT CDR_ID, DurationSeconds, Cost,
           ROUND(DurationSeconds / 60.0 * 0.30, 2) AS CalcCost
    FROM CDR
    WHERE CallType = 'Voice' AND CallDirection = 'Outgoing'
    HAVING Cost <> ROUND(DurationSeconds / 60.0 * 0.30, 2);
Expected result      : 0 rows.
Defect examples      : 120s call billed at 0.72 instead of 0.60 -> billing dispute.
```

### TEL-002: Data usage over plan limit not charged extra
```
Business Requirement : Customers on unlimited data plan must not be charged for data usage.
Tables involved      : CDR, Subscribers
Test objective       : Verify unlimited-plan subscribers have DataUsage cost = 0.
SQL query            :
    SELECT c.SubscriberID, c.DataUsageMB, c.Cost
    FROM CDR c
    JOIN Subscribers s ON c.SubscriberID = s.SubscriberID
    WHERE s.Plan = 'Unlimited' AND c.CallType = 'Data' AND c.Cost > 0;
Expected result      : 0 rows.
Defect examples      : Unlimited customers overcharged for data.
```

### HRM-001: Salary update must be audited
```
Business Requirement : Any salary change must create an audit trail record.
Tables involved      : Employees, Salary_Audit
Test objective       : Verify trigger writes audit row on salary update.
SQL query            :
    UPDATE Employees SET Salary = 97000 WHERE EmployeeID = 1001;
    SELECT * FROM Salary_Audit WHERE EmployeeID = 1001 ORDER BY AuditID DESC;
Expected result      : 1 new audit row with OldSalary=95000, NewSalary=97000.
Defect examples      : Trigger missing -> no audit trail (compliance violation).
```

### HRM-002: Active employees without a valid department
```
Business Requirement : Every active employee must belong to an existing department.
Tables involved      : Employees, Departments
Test objective       : Find orphan employee records.
SQL query            :
    SELECT e.EmployeeID, e.FirstName, e.DeptID
    FROM Employees e
    LEFT JOIN Departments d ON e.DeptID = d.DeptID
    WHERE d.DeptID IS NULL;
Expected result      : 0 rows.
Defect examples      : Deleted department leaves employees orphaned.
```

---

## 4.3 SCENARIO BANK (Compact) - 100+ Quick Reference Scenarios

The following compact scenarios are the building blocks; the Excel workbook expands the full 300+ rows across 8 domains.

### Employee Management System (EMP-MGT)

| ID | Test objective | SQL (condensed) | Expected |
|----|---------------|-----------------|----------|
| EMP-MGT-01 | Headcount per dept matches dashboard | `SELECT DeptID, COUNT(*) FROM Employees GROUP BY DeptID` | Matches UI |
| EMP-MGT-02 | No duplicate emails | `SELECT Email FROM Employees GROUP BY Email HAVING COUNT(*)>1` | 0 rows |
| EMP-MGT-03 | No NULL emails for active employees | `SELECT * FROM Employees WHERE IsActive='Y' AND Email IS NULL` | 0 rows |
| EMP-MGT-04 | No negative salary | `SELECT * FROM Employees WHERE Salary < 0` | 0 rows |
| EMP-MGT-05 | Employee's manager exists | `SELECT * FROM Employees e WHERE ManagerID IS NOT NULL AND NOT EXISTS(SELECT 1 FROM Employees m WHERE m.EmployeeID=e.ManagerID)` | 0 rows |
| EMP-MGT-06 | No future hire dates | `SELECT * FROM Employees WHERE HireDate > GETDATE()` | 0 rows |
| EMP-MGT-07 | Total salary per dept matches payroll | `SELECT DeptID, SUM(Salary) FROM Employees WHERE IsActive='Y' GROUP BY DeptID` | Matches payroll |
| EMP-MGT-08 | Dept budget not exceeded by sum of salaries | `SELECT d.DeptID, d.Budget, SUM(e.Salary) TotalSal FROM Departments d JOIN Employees e ON e.DeptID=d.DeptID GROUP BY d.DeptID,d.Budget HAVING SUM(e.Salary)>d.Budget` | 0 rows |
| EMP-MGT-09 | Top earner report correct | `SELECT TOP 5 * FROM Employees ORDER BY Salary DESC` | Correct order |
| EMP-MGT-10 | Employees joined this year | `SELECT * FROM Employees WHERE YEAR(HireDate)=YEAR(GETDATE())` | Matches joiners report |
| EMP-MGT-11 | Manager cannot be their own manager | `SELECT * FROM Employees WHERE EmployeeID=ManagerID` | 0 rows |
| EMP-MGT-12 | Commission only for sales dept | `SELECT * FROM Employees WHERE CommissionPct>0 AND DeptID<>40` | 0 rows |
| EMP-MGT-13 | Phone number format valid | `SELECT * FROM Employees WHERE Phone NOT LIKE '555-%'` | 0 rows |
| EMP-MGT-14 | No duplicate FirstName+LastName in same dept | `SELECT FirstName,LastName,DeptID FROM Employees GROUP BY FirstName,LastName,DeptID HAVING COUNT(*)>1` | 0 rows |
| EMP-MGT-15 | View returns same count as base tables | `SELECT COUNT(*) FROM vw_EmployeeDetails` vs `SELECT COUNT(*) FROM Employees WHERE IsActive='Y'` | Equal |

### Banking Domain (BANK)

| ID | Test objective | SQL (condensed) | Expected |
|----|---------------|-----------------|----------|
| BANK-01 | Deposit increases balance by amount | BalanceAfter check on Transactions | Correct |
| BANK-02 | Withdrawal decreases balance by amount | BalanceAfter check on Transactions | Correct |
| BANK-03 | Balance never negative (no overdraft) | `SELECT * FROM Accounts WHERE AccountType='Savings' AND Balance<0` | 0 rows |
| BANK-04 | Failed transaction not applied to balance | Compare Status='Failed' rows with balance history | Not applied |
| BANK-05 | Duplicate account numbers | `SELECT AccountNumber FROM Accounts GROUP BY AccountNumber HAVING COUNT(*)>1` | 0 rows |
| BANK-06 | Customer with closed account still gets statements | Statement generation logic | Only active |
| BANK-07 | Interest calculation correct | `SELECT Balance * 0.04/12 AS Monthly FROM Accounts` | Matches system |
| BANK-08 | Transfer debits sender and credits receiver | Both accounts' BalanceAfter | Both correct |
| BANK-09 | Frozen account cannot transact | `SELECT * FROM Transactions t JOIN Accounts a ON t.AccountID=a.AccountID WHERE a.Status='Frozen'` | 0 new |
| BANK-10 | Daily withdrawal limit enforced | Compare sums against limit | Enforced |
| BANK-11 | No orphan transactions | `SELECT t.* FROM Transactions t LEFT JOIN Accounts a ON t.AccountID=a.AccountID WHERE a.AccountID IS NULL` | 0 rows |
| BANK-12 | Currency consistency | `SELECT * FROM Accounts WHERE Currency<>'USD'` | Only allowed |
| BANK-13 | End of day balance report | Opening+credits-debits=closing | Balanced |
| BANK-14 | Duplicate transaction reference | `SELECT TransactionRef FROM Payments GROUP BY TransactionRef HAVING COUNT(*)>1` | 0 rows |
| BANK-15 | Refund returns money to account | Compare refund row with balance | Reflected |

### Healthcare Domain (HLTH)

| ID | Test objective | SQL (condensed) | Expected |
|----|---------------|-----------------|----------|
| HLTH-01 | No duplicate patient registrations | GROUP BY PatientID HAVING COUNT>1 | 0 rows |
| HLTH-02 | Patient age computed correctly | `DATEDIFF(YEAR, DOB, GETDATE())` | Matches UI |
| HLTH-03 | No future appointments | `SELECT * FROM Appointments WHERE ApptDate > GETDATE() + 90` | 0 rows |
| HLTH-04 | Appointment linked to valid doctor/patient | FK orphan checks | 0 rows |
| HLTH-05 | Billing matches treatment items | Sum of billing items vs total | Equal |
| HLTH-06 | Prescriptions within valid dosage range | Check constraint validation | In range |
| HLTH-07 | Lab results not NULL for completed tests | `SELECT * FROM LabResults WHERE Status='Completed' AND ResultValue IS NULL` | 0 rows |
| HLTH-08 | No duplicate prescription IDs | GROUP BY HAVING | 0 rows |
| HLTH-09 | Ward occupancy not exceeding capacity | `SELECT WardID, COUNT(*) FROM Admissions GROUP BY WardID HAVING COUNT(*) > Capacity` | 0 rows |
| HLTH-10 | Patient discharge date not before admission | `SELECT * WHERE DischargeDate < AdmissionDate` | 0 rows |
| HLTH-11 | Emergency admissions flagged correctly | Compare flag vs department | Consistent |
| HLTH-12 | Insurance eligibility verified at admission | Join with Policies | Valid |
| HLTH-13 | No sensitive data unmasked for unauthorized users | Security test with restricted login | Error |
| HLTH-14 | Appointment reminder list correct (48h) | Date window query | Correct list |
| HLTH-15 | Doctor assigned to patient on each visit | FK check on Visit.DoctorID | Valid |

### Insurance Domain (INS)

| ID | Test objective | SQL (condensed) | Expected |
|----|---------------|-----------------|----------|
| INS-01 | No active policy with EndDate < today | `SELECT * FROM Policies WHERE EndDate<GETDATE() AND Status='Active'` | 0 rows |
| INS-02 | Claim amount <= coverage | Join Claims-Policies check | 0 rows |
| INS-03 | Premium paid == premium billed | Payments vs Policies.Premium | Equal |
| INS-04 | No duplicate policy numbers | GROUP BY HAVING | 0 rows |
| INS-05 | No claim for lapsed policy | `SELECT c.* FROM Claims c JOIN Policies p ON c.PolicyID=p.PolicyID WHERE p.Status='Lapsed'` | 0 rows |
| INS-06 | Coverage positive | `SELECT * FROM Policies WHERE CoverageAmount<=0` | 0 rows |
| INS-07 | Renewal premium calculation correct | Compare renewal formula | Correct |
| INS-08 | No claim approved without documents | `SELECT * FROM Claims WHERE Status='Approved' AND DocsReceived='N'` | 0 rows |
| INS-09 | Agent commission % within limits | Check constraint | Valid |
| INS-10 | Policy holder age within eligibility | `DATEDIFF(YEAR, DOB, PolicyStart)` | In range |
| INS-11 | No double payment of same claim | `SELECT ClaimID FROM ClaimPayments GROUP BY ClaimID HAVING SUM(Amount)>ApprovedAmount` | 0 rows |
| INS-12 | Endorsement changes reflected in policy | Compare old/new policy values | Updated |
| INS-13 | No policies without an agent | LEFT JOIN orphan check | 0 rows |
| INS-14 | Sum assured vs premium ratio within product rules | Ratio validation | In range |
| INS-15 | Policy cancellation refunds prorated premium | Refund calc | Correct |

### Education Domain (EDU)

| ID | Test objective | SQL (condensed) | Expected |
|----|---------------|-----------------|----------|
| EDU-01 | GPA between 0 and 4 | `SELECT * FROM Students WHERE GPA<0 OR GPA>4` | 0 rows |
| EDU-02 | No duplicate student roll numbers | GROUP BY HAVING | 0 rows |
| EDU-03 | Enrollment date not future | `SELECT * FROM Students WHERE EnrollmentDate>GETDATE()` | 0 rows |
| EDU-04 | Course credits positive | `SELECT * FROM Courses WHERE Credits<=0` | 0 rows |
| EDU-05 | Student registered in at most N courses/semester | Count Admissions per student | <= limit |
| EDU-06 | Attendance % between 0-100 | `SELECT * FROM Admissions WHERE AttendancePct>100` | 0 rows |
| EDU-07 | Grade assigned only to completed courses | `SELECT * FROM Admissions WHERE Grade IS NOT NULL AND AttendancePct IS NULL` | 0 rows |
| EDU-08 | Course fees positive | `SELECT * FROM Courses WHERE Fees<=0` | 0 rows |
| EDU-09 | No duplicate course admissions | GROUP BY StudentID,CourseID HAVING | 0 rows |
| EDU-10 | Department head assigned for each dept | LEFT JOIN orphan | 0 rows |
| EDU-11 | Students above class average GPA | GPA > AVG | Correct list |
| EDU-12 | Instructor teaches only in their department | Cross-check dept | Consistent |
| EDU-13 | Failed students list correct (GPA<2.0) | `SELECT * FROM Students WHERE GPA<2.0` | Correct list |
| EDU-14 | Fee payment sum matches course fee | Payments vs Fees | Equal |
| EDU-15 | Scholarship recipients below eligibility GPA | `SELECT * WHERE Scholarship='Y' AND GPA<3.5` | 0 rows |

### Retail Domain (RET)

| ID | Test objective | SQL (condensed) | Expected |
|----|---------------|-----------------|----------|
| RET-01 | Stock never negative | `SELECT * FROM Products WHERE StockQty<0` | 0 rows |
| RET-02 | Unit price >= cost price | `SELECT * FROM Products WHERE UnitPrice<CostPrice` | 0 rows |
| RET-03 | No duplicate product names | GROUP BY HAVING | 0 rows |
| RET-04 | Reorder point triggers alert correctly | `SELECT * FROM Products WHERE StockQty<=ReorderPoint` | Correct list |
| RET-05 | Discount % within 0-100 | `SELECT * FROM OrderItems WHERE DiscountPct<0 OR DiscountPct>100` | 0 rows |
| RET-06 | Store-wise sales total correct | `SELECT StoreID,SUM(Amount) FROM Sales GROUP BY StoreID` | Matches report |
| RET-07 | Return amount <= original sale amount | Join returns-sales | 0 rows |
| RET-08 | No sales in closed store | `SELECT * FROM Sales WHERE StoreID IN (closed list)` | 0 rows |
| RET-09 | Daily sales report totals match | Sum by date | Match |
| RET-10 | Employee discount within allowed % | Check | In range |
| RET-11 | No negative quantities sold | `SELECT * FROM OrderItems WHERE Quantity<0` | 0 rows |
| RET-12 | Price of item on old receipt = current price? | Compare historical vs current | Correct rule |
| RET-13 | Stock transfer between stores updates both | Source dec, dest inc | Balanced |
| RET-14 | No orphan order items | LEFT JOIN Orders | 0 rows |
| RET-15 | Margin percentage positive | `(UnitPrice-CostPrice)/UnitPrice*100` | >0 |

### E-commerce Domain (ECOM)

| ID | Test objective | SQL (condensed) | Expected |
|----|---------------|-----------------|----------|
| ECOM-01 | Order total == sum of line items | HAVING mismatch query | 0 rows |
| ECOM-02 | Delivered order has successful payment | LEFT JOIN check | 0 rows |
| ECOM-03 | No duplicate orders | `SELECT OrderID FROM Orders GROUP BY OrderID HAVING COUNT(*)>1` | 0 rows |
| ECOM-04 | Cart expiry removes pending items | `SELECT * FROM CartItems WHERE AddedAt < GETDATE()-30 AND Status='Pending'` | Cleaned |
| ECOM-05 | Coupon applied once per order | COUNT coupon usage | <=1 |
| ECOM-06 | Shipping charge based on weight/zone correct | Compare calculation | Correct |
| ECOM-07 | No negative totals | `SELECT * FROM Orders WHERE TotalAmount<0` | 0 rows |
| ECOM-08 | Cancelled order returns stock | `UPDATE ... StockQty` | Stock restored |
| ECOM-09 | Payment amount == order total | Join Payments-Orders | Equal |
| ECOM-10 | Refund <= paid amount | `SELECT * FROM Refunds r JOIN Payments p ON r.PaymentID=p.PaymentID WHERE r.Amount>p.Amount` | 0 rows |
| ECOM-11 | Wishlist product exists | FK check | Valid |
| ECOM-12 | No orders for inactive customers | `SELECT o.* FROM Orders o JOIN Customers c ON o.CustomerID=c.CustomerID WHERE c.IsActive='N'` | 0 rows |
| ECOM-13 | Review only for purchased products | Join Reviews-Orders | Verified |
| ECOM-14 | Inventory decremented on checkout | Before/after stock comparison | Decremented |
| ECOM-15 | Tax calculation per state correct | Compare tax formula | Correct |

### Telecom Domain (TEL)

| ID | Test objective | SQL (condensed) | Expected |
|----|---------------|-----------------|----------|
| TEL-01 | CDR cost = duration * rate | HAVING mismatch | 0 rows |
| TEL-02 | Unlimited plan not charged for data | Join plan check | 0 rows |
| TEL-03 | No duplicate CDR records | GROUP BY CDR_ID HAVING | 0 rows |
| TEL-04 | Call duration not negative | `SELECT * FROM CDR WHERE DurationSeconds<0` | 0 rows |
| TEL-05 | Incoming calls free | `SELECT * FROM CDR WHERE CallDirection='Incoming' AND Cost>0` | 0 rows |
| TEL-06 | Subscriber billed total matches sum of CDR | Join bill-CDR | Equal |
| TEL-07 | No CDR for deactivated subscriber | `SELECT * FROM CDR c LEFT JOIN Subscribers s ... WHERE s.Status='Deactivated'` | 0 rows |
| TEL-08 | SMS cost correct | Cost=0.10 per SMS | Correct |
| TEL-09 | Data usage MB positive | `SELECT * FROM CDR WHERE DataUsageMB<0` | 0 rows |
| TEL-10 | Roaming surcharge applied | Compare roaming rows | Applied |
| TEL-11 | Bill generation includes all CDR of period | COUNT comparison | Equal |
| TEL-12 | No future-dated CDR | `SELECT * FROM CDR WHERE CallDate>GETDATE()` | 0 rows |
| TEL-13 | Top-up amount credited to balance | Compare recharge vs balance | Credited |
| TEL-14 | Number porting preserves balance | Before/after porting | Preserved |
| TEL-15 | Unlimited plan data speed flag correct | Plan vs speed flag | Consistent |

### HRMS Domain (HRM)

| ID | Test objective | SQL (condensed) | Expected |
|----|---------------|-----------------|----------|
| HRM-01 | Salary update audited | Trigger test | Audit row |
| HRM-02 | No orphan employees | LEFT JOIN Departments | 0 rows |
| HRM-03 | Leave balance not negative | `SELECT * FROM LeaveBalances WHERE BalanceDays<0` | 0 rows |
| HRM-04 | No duplicate employee IDs | PK enforced | 0 rows |
| HRM-05 | Attendance % matches timesheet | Compare attendance vs timesheet | Match |
| HRM-06 | Payroll gross = basic+allowances-deductions | Summation check | Equal |
| HRM-07 | No employee without a role/job title | `SELECT * FROM Employees WHERE JobRole IS NULL` | 0 rows |
| HRM-08 | Exit date not before hire date | `SELECT * WHERE ExitDate<HireDate` | 0 rows |
| HRM-09 | Provident fund % within rules | Check | In range |
| HRM-10 | No duplicate timesheet entries | GROUP BY EmpID,Date HAVING | 0 rows |
| HRM-11 | Appraisal score between 1-5 | `SELECT * FROM Appraisals WHERE Score<1 OR Score>5` | 0 rows |
| HRM-12 | Manager from same department | Join check | Consistent |
| HRM-13 | Training records for all new hires | LEFT JOIN Training | Completed |
| HRM-14 | No negative allowances | `SELECT * WHERE Allowance<0` | 0 rows |
| HRM-15 | Resigned employees not in active payroll | `SELECT * FROM Payroll p JOIN Employees e ... WHERE e.Status='Resigned'` | 0 rows |

> **Note:** The Excel workbook (Sheet4) contains the full 300+ scenario rows with every field populated, expanding the banks above across all 8 domains with variations (positive, negative, boundary, performance, security scenarios).

---

## 4.4 How to Expand 15 Scenarios into 300+ (Methodology)

For each domain bank above, each row is expanded into ~25 scenarios by varying the test type:

| Test type variation | Example |
|--------------------|---------|
| Positive | Stock count matches expected |
| Negative | Stock went negative |
| Boundary | Exactly at reorder point |
| Performance | Query returns within 3 seconds |
| Security | Unauthorized user cannot query |
| Data quality | NULL, duplicate, orphan, format |
| Integration | Two-module data consistency |
| Regression | Previous behavior still correct |
| Migration | Data moved correctly to new schema |
| Reconciliation | Source vs target totals match |

This gives: 8 domains x 15 core scenarios x ~25 variations = 300+ unique scenarios.

---

## 4.5 Real Project Scenario Sheet (Template)

When working on a live project, document scenarios in this sheet format:

| Field | Value |
|-------|-------|
| Scenario ID | SCN-ECOM-042 |
| Feature / Module | Checkout |
| Requirement ID | REQ-CHK-015 |
| Business Requirement | Order total = items + tax - discount |
| Precondition | Product with known price, tax rate 18%, coupon 10% |
| Test Data | Product 101 @1299.99, qty 2, coupon 10%, tax 18% |
| SQL Query | `SELECT o.TotalAmount, (SUM(oi.Quantity*oi.UnitPrice)*(1-0.10)*1.18) Calc FROM Orders o JOIN OrderItems oi ON o.OrderID=oi.OrderID WHERE o.OrderID=9001 GROUP BY o.TotalAmount` |
| Expected Result | Calc == TotalAmount |
| Actual Result | (fill at execution) |
| Status | (Pass/Fail/Blocked) |
| Defect ID | (if failed) |
