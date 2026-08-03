# SECTION 16 - REAL PROJECT SQL TESTING (VALIDATION CATEGORIES)

> Real-world SQL validations testers run every day, with SQL queries and expected results.

---

## 16.1 Front-end vs Database Validation

**Scenario:** UI shows order total $1349.97 for order 9001. Verify the DB matches.

**Query:**
```sql
SELECT OrderID, TotalAmount FROM Orders WHERE OrderID = 9001;
```

**Expected:** TotalAmount = 1349.97 (matches UI).

**Extended (compute from items to catch hidden logic):**
```sql
SELECT o.OrderID, o.TotalAmount,
       SUM(oi.Quantity * oi.UnitPrice * (1 - oi.DiscountPct/100)) AS CalcTotal
FROM Orders o JOIN OrderItems oi ON o.OrderID = oi.OrderID
WHERE o.OrderID = 9001
GROUP BY o.OrderID, o.TotalAmount;
```

**Expected:** CalcTotal = TotalAmount. Any mismatch -> UI displays data the DB disagrees with -> defect.

**Tester checklist:**
- Login/registration data: DB password hash vs plaintext (never plaintext).
- Profile update: DB reflects the new values immediately.
- Balance/status displayed: matches the live DB value.
- List counts on UI: match `COUNT(*)`.

---

## 16.2 API Response vs Database Validation

**Scenario:** API `GET /api/customers/5001` returns `{"firstName":"Alice","tier":"Gold"}`. Verify against DB.

**Query:**
```sql
SELECT FirstName, CustomerTier FROM Customers WHERE CustomerID = 5001;
```

**Expected:** FirstName=Alice, CustomerTier=Gold.

**Advanced: full API->DB mapping validation for a list endpoint:**
```sql
-- Compare API response array against DB rows
SELECT CustomerID, FirstName, LastName, Email, CustomerTier
FROM Customers WHERE IsActive = 'Y'
ORDER BY CustomerID;
```

**Expected:** Each API record maps 1:1 to a DB row; field values identical; no extra/missing records.

**Defect example:** API returns `totalOrders: 3` but DB has 2 non-cancelled orders - API counting cancelled orders (bug).

---

## 16.3 Report Validation

**Scenario:** The "Monthly Sales Report" claims $3103.93 total sales for Jan-Apr 2024.

**Query (recompute the report):**
```sql
SELECT SUM(TotalAmount) AS ReportedTotal
FROM Orders
WHERE Status <> 'Cancelled';
```

**Expected:** Matches report number.

**Deep validation of a grouped report (month x status):**
```sql
SELECT MONTH(OrderDate) AS Mo, Status, COUNT(*) AS Cnt, SUM(TotalAmount) AS Amt
FROM Orders
GROUP BY MONTH(OrderDate), Status
ORDER BY Mo, Status;
```

**Expected:** Every group matches the report's cells.

**Defect example:** Report includes cancelled orders in revenue -> inflated figures.

---

## 16.4 Batch Job Validation

**Scenario:** Nightly job `usp_UpdatePolicyStatus` must mark expired policies as Expired.

**Validation queries (before / after run):**
```sql
-- Before: count active policies past end date
SELECT COUNT(*) FROM Policies WHERE EndDate < GETDATE() AND Status = 'Active';

-- Run the batch job

-- After: verify all are now Expired
SELECT COUNT(*) FROM Policies WHERE EndDate < GETDATE() AND Status = 'Active';  -- expect 0
SELECT COUNT(*) FROM Policies WHERE EndDate < GETDATE() AND Status = 'Expired'; -- expect = before count
```

**Expected:** Before count > 0, after active count = 0, after expired count = before count.

**Batch job test matrix:**
- Success run, re-run (idempotency), failure mid-run (partial processing), NULL data, empty input.
- Verify job logs and load timestamps.

---

## 16.5 Migration Validation

**Scenario:** 500k employees migrated from Legacy to New system.

**Validation queries:**
```sql
-- Count check
SELECT COUNT(*) FROM Legacy_Employees;
SELECT COUNT(*) FROM New_Employees;

-- Key comparison (both directions)
SELECT EmployeeID FROM Legacy_Employees
EXCEPT
SELECT EmployeeID FROM New_Employees;   -- missing in new

SELECT EmployeeID FROM New_Employees
EXCEPT
SELECT EmployeeID FROM Legacy_Employees;  -- extra in new

-- Field-level comparison on a sample
SELECT * FROM Legacy_Employees
EXCEPT
SELECT * FROM New_Employees;

-- Monetary sum check
SELECT SUM(Salary) FROM Legacy_Employees;
SELECT SUM(Salary) FROM New_Employees;

-- Referential integrity after migration
SELECT COUNT(*) FROM New_Employees e
LEFT JOIN New_Departments d ON e.DeptID = d.DeptID
WHERE d.DeptID IS NULL;
```

**Expected:** Counts equal, EXCEPT empty both ways, sums equal, no orphans.

---

## 16.6 Data Warehouse Validation

**Scenario:** DW fact table `Fact_Sales` loaded from OLTP `Orders`.

**Validation queries:**
```sql
-- Grain count reconciliation
SELECT COUNT(*) FROM Orders WHERE Status <> 'Cancelled';
SELECT SUM(LineCount) FROM Fact_Sales WHERE LoadDate = '2024-04-30';

-- Sum reconciliation
SELECT SUM(TotalAmount) FROM Orders WHERE Status <> 'Cancelled';
SELECT SUM(Revenue) FROM Fact_Sales;

-- Dimension lookup validity (surrogate keys)
SELECT COUNT(*) FROM Fact_Sales fs
LEFT JOIN Dim_Customer dc ON fs.CustomerKey = dc.CustomerKey
WHERE dc.CustomerKey IS NULL;

-- Slowly changing dimension (Type 2) history
SELECT CustomerKey, COUNT(*) AS Versions
FROM Dim_Customer GROUP BY CustomerKey HAVING COUNT(*) > 1;

-- Load audit
SELECT * FROM ETL_JobLog WHERE JobName = 'LoadFactSales' ORDER BY RunID DESC;
```

**Expected:** All reconciliations match; no orphan dimension keys.

---

## 16.7 Validation Query Cheat Sheet (by category)

| Validation | Query pattern |
|------------|---------------|
| Front-end vs DB | `SELECT col FROM table WHERE key = <UI value>` |
| API vs DB | `SELECT fields FROM table WHERE key IN (<API list>)` |
| Report | Recompute report logic from base tables |
| Batch job | Before/after state comparison |
| Migration | EXCEPT + COUNT + SUM + FK checks |
| DW | Grain count + measure sums + dimension keys + SCD |

---

# SECTION 17 - ADVANCED SQL TESTING

## 17.1 Performance Testing Queries

**Goal:** Measure query execution time and resource usage.

**Timing a query:**
```sql
-- SQL Server: enable timing
SET STATISTICS TIME ON;
SET STATISTICS IO ON;

SELECT * FROM Orders WHERE OrderDate >= '2024-01-01' AND OrderDate < '2024-02-01';

SET STATISTICS IO OFF;
SET STATISTICS TIME OFF;
```

**Expected output:** CPU time, elapsed time, logical reads. Flag queries that exceed SLA (e.g., > 3s on a report).

**Identify slow queries from cache (SQL Server):**
```sql
SELECT TOP 10 qs.total_elapsed_time/1000000 AS Seconds,
       SUBSTRING(st.text, (qs.statement_start_offset/2)+1,
                 ((CASE qs.statement_end_offset WHEN -1 THEN DATALENGTH(st.text)
                   ELSE qs.statement_end_offset END - qs.statement_start_offset)/2)+1) AS Query
FROM sys.dm_exec_query_stats qs
CROSS APPLY sys.dm_exec_sql_text(qs.sql_handle) st
ORDER BY qs.total_elapsed_time DESC;
```

## 17.2 Execution Plans

**Explanation:** The optimizer's step-by-step plan for a query.

**How to capture (SQL Server):**
```sql
-- Estimated plan only
SET SHOWPLAN_ALL ON;
SELECT * FROM Orders WHERE CustomerID = 5001;
SET SHOWPLAN_ALL OFF;

-- Actual plan
SET STATISTICS PROFILE ON;
SELECT * FROM Orders WHERE CustomerID = 5001;
SET STATISTICS PROFILE OFF;
```

**What a tester looks for:**
- Table Scan / Index Scan (vs Index Seek) -> missing index.
- Key Lookup -> non-covering index.
- Sort operators -> missing index on ORDER BY/GROUP BY.
- Spools -> re-scan of data.
- Estimated vs actual rows mismatch -> stale statistics.

## 17.3 Index Testing

**Scenario:** A slow query on Orders by CustomerID.

**Test before index:**
```sql
-- Enable actual execution plan, record logical reads/time
SELECT * FROM Orders WHERE CustomerID = 5001;
```

**Create recommended index:**
```sql
CREATE NONCLUSTERED INDEX IX_Orders_CustomerID ON Orders(CustomerID) INCLUDE (OrderDate, Status, TotalAmount);
```

**Test after index:** Same query - verify Index Seek, fewer logical reads, faster time.

**Index verification:**
```sql
EXEC sp_helpindex 'Orders';   -- list indexes
DBCC SHOW_STATISTICS('Orders', IX_Orders_CustomerID);  -- statistics health
```

## 17.4 Deadlock Testing

**Scenario:** Two sessions update the same rows in different order -> deadlock.

**Test setup (Session A and Session B):**
```sql
-- Session A
BEGIN TRANSACTION;
UPDATE Accounts SET Balance = Balance - 100 WHERE AccountID = 1;
WAITFOR DELAY '00:00:05';
UPDATE Accounts SET Balance = Balance + 100 WHERE AccountID = 3;
COMMIT;

-- Session B (concurrent)
BEGIN TRANSACTION;
UPDATE Accounts SET Balance = Balance - 100 WHERE AccountID = 3;
WAITFOR DELAY '00:00:05';
UPDATE Accounts SET Balance = Balance + 100 WHERE AccountID = 1;
COMMIT;
```

**Expected:** One session succeeds, the other fails with error 1205 (deadlock victim). System should not hang.

**Capture deadlocks (SQL Server):**
```sql
-- Extended events or
SELECT * FROM sys.dm_tran_locks WHERE request_session_id = <session_id>;
```

**Defect example:** Application does not handle deadlock retry -> transaction silently lost.

## 17.5 Concurrency Testing

**Goal:** Verify correct behavior with multiple simultaneous users.

**Lost update test:**
```sql
-- Session A reads balance = 1000
-- Session B reads balance = 1000
-- A writes balance = 1000 - 100 = 900
-- B writes balance = 1000 - 50  = 950  (lost update: should be 850)
```

**Prevention validation:** Run the test at isolation levels and verify:
- READ COMMITTED + optimistic concurrency -> version conflict error.
- SERIALIZABLE / row locks -> one waits, final value correct.

**Validation query:**
```sql
SELECT Balance FROM Accounts WHERE AccountID = 1;   -- should be 850 (correct final state)
```

**Expected:** No lost update; final balance reflects both transactions.

## 17.6 Transaction Testing

**Test the ACID properties:**
```sql
-- Atomicity: force failure mid-transaction
BEGIN TRANSACTION;
UPDATE Accounts SET Balance = Balance - 500 WHERE AccountID = 1;
INSERT INTO Transactions (TransactionID, AccountID, Amount, BalanceAfter, Status)
VALUES (99999, 1, 500, 0, 'Success');   -- force FK/validation failure here
ROLLBACK;
-- Verify no partial update
SELECT Balance FROM Accounts WHERE AccountID = 1;  -- unchanged
```

**Isolation test:** Verify a transaction's uncommitted changes are invisible to others (except READ UNCOMMITTED).

**Durability test:** Commit a transaction, restart the DB, verify data persisted.

## 17.7 Data Migration Testing

Covered in Section 16.5. Key additions:
```sql
-- Verify constraints exist after migration
SELECT COUNT(*) FROM INFORMATION_SCHEMA.TABLE_CONSTRAINTS WHERE TABLE_NAME = 'Employees';

-- Verify sequences/identity resumption
DBCC CHECKIDENT ('Employees', NORESEED);   -- shows next identity value
```

## 17.8 Database Security Testing

**Permission tests:**
```sql
-- Login as restricted user and attempt:
SELECT * FROM Employees;                     -- expect: permission denied
UPDATE Employees SET Salary = 1 WHERE EmployeeID = 1001;  -- expect: denied
EXEC usp_GetEmployeeByDept @DeptID = 10;     -- may be allowed for read role
```

**SQL injection tests (input to application, not raw SQL):**
- Payloads: `' OR '1'='1`, `'; DROP TABLE Employees; --`, `' UNION SELECT username, password FROM users --`
- Expected: parameterized queries prevent injection; error messages do not reveal SQL details.

**Sensitive data checks:**
```sql
-- Verify passwords hashed (NOT stored plaintext)
SELECT TOP 1 Password FROM Users;   -- expect hash format, never readable password
-- Verify PII masked in non-prod
SELECT SSN, CreditCard FROM Customers;  -- expect masked values in test env
```

**Audit / encryption validation:**
- Transparent Data Encryption enabled on sensitive databases.
- Audit logs capture who/when/what for sensitive operations.

---

# SECTION 18 - COMPLETE TESTER ROADMAP (Manual Tester to SQL Tester)

## 18.1 Overview

```
Manual Tester
     |
     | Week 1-2: SQL Fundamentals (reads, writes, joins)
     v
SQL Basics Tester
     |
     | Week 3-4: Testing methodology + validation queries
     v
SQL Tester (junior)
     |
     | Week 5-6: Procedures/triggers/functions testing + ETL
     v
SQL Tester (intermediate)
     |
     | Week 7-8: Performance, migration, security, advanced
     v
SQL Testing Specialist / ETL Tester / Data QA
```

## 18.2 30 DAY PLAN (Days 1-30)

| Days | Focus | Activities | Exit criteria |
|------|-------|-----------|---------------|
| 1-7 | SQL Basics | Install DB, load sample DB; learn SELECT, WHERE, ORDER BY, DISTINCT, CASE, LIMIT/TOP | Answer beginner Q1-Q30 confidently |
| 8-14 | Joins & Aggregation | INNER/LEFT/RIGHT/FULL/SELF/CROSS; GROUP BY, HAVING, SUM/AVG/COUNT/MAX/MIN | Solve exercises E1-E50 |
| 15-21 | Subqueries, CTEs, Functions | IN/EXISTS, correlated subqueries, CTE, window functions (ROW_NUMBER, RANK, LAG/LEAD) | Solve E51-E100 |
| 22-30 | DB objects & validation | Views, procs, triggers, temp tables; write validation queries (counts, duplicates, nulls, orphans) | Can test a basic module end-to-end |

**Daily practice schedule (30 min):**
1. 10 min: review yesterday's notes.
2. 15 min: write 5 queries by hand (no running).
3. 5 min: execute and compare.

## 18.3 60 DAY PLAN (Days 31-60)

| Days | Focus | Activities | Exit criteria |
|------|-------|-----------|---------------|
| 31-40 | Test case design | Write SQL test cases with all 12 columns; cover positive/negative/boundary | 50 test cases written |
| 41-48 | Data validation suite | Source-target, counts, duplicates, nulls, integrity, PK/FK, types, truncation | Can run full validation runbook |
| 49-55 | ETL concepts | Staging, transformation validation, reconciliation, SCD, incremental loads | Can test a simple ETL load |
| 56-60 | Defect management | Log defects in Jira with SQL evidence; write STAR stories | 5 STAR stories drafted |

**Daily practice schedule (45 min):**
1. 15 min: test case writing.
2. 20 min: execute on sample DB + log results.
3. 10 min: defect report practice.

## 18.4 90 DAY PLAN (Days 61-90)

| Days | Focus | Activities | Exit criteria |
|------|-------|-----------|---------------|
| 61-70 | Advanced testing | Performance queries, execution plans, index testing, transaction/concurrency | Can diagnose slow query |
| 71-78 | Migration & DW | Migration validation, DW reconciliation, security testing | Can validate migration |
| 79-85 | Real project simulation | Build a mini project (e.g., banking transfer) with full test documentation | Complete test summary report |
| 86-90 | Interview prep | 400-question bank, STAR answers, live query drills, mock interviews | Confident interview performance |

## 18.5 Interview Preparation Strategy

1. **Hands-on first:** Interviewers favor people who can solve live queries. Practice 5/day.
2. **Tester mindset answers:** Always relate SQL to testing ("I validate X by running Y").
3. **STAR stories:** 6 prepared stories (defect found, migration, performance, ETL, UI-vs-DB, concurrency).
4. **Know your DB deep:** pick SQL Server or MySQL as primary.
5. **Explain reasoning aloud** during live challenges.
6. **Portfolio:** bring your test case library, query library, sample DB, and summary reports.

## 18.6 Real Project Readiness Checklist

- [ ] Can write validation queries without references (count, dup, null, orphan).
- [ ] Can test stored procedures, functions, triggers with edge cases.
- [ ] Can compare source vs target using EXCEPT/joins.
- [ ] Can log a defect with SQL evidence and correct severity/priority.
- [ ] Can explain ETL testing (staging, transformation, reconciliation).
- [ ] Can read an execution plan and identify a missing index.
- [ ] Can run a UI vs DB and API vs DB validation.
- [ ] Can execute a migration/regression test suite.
- [ ] Has STAR answers ready for SQL testing scenarios.
- [ ] Understands the 30/60/90 day learning path and can keep growing.

## 18.7 Daily Practice Schedule (Summary)

| Time | Activity |
|------|----------|
| 07:30-08:00 | Write 5 queries by hand |
| 12:30-13:00 | Execute queries on sample DB |
| 18:30-19:00 | Test case writing / defect logging practice |
| 21:00-21:30 | Read 5 interview questions + review notes |
| Weekend | 1 full project simulation (banking/retail/insurance) |
