# SECTION 7 - DATA VALIDATION TESTING

> Every validation type includes: Scenario | Query | Validation logic | Expected outcome

Data validation is the core of SQL testing. Testers run validation queries to prove the data is complete, accurate, consistent, and follows business rules.

---

## 7.1 Source to Target Validation

**Scenario:** Data is migrated or loaded from a source database to a target database. Verify every record and every field landed correctly.

**Query (record-level comparison using EXCEPT/MINUS):**
```sql
-- Records in source not present in target
SELECT * FROM Source_Employees
EXCEPT
SELECT * FROM Target_Employees;

-- Records in target not present in source
SELECT * FROM Target_Employees
EXCEPT
SELECT * FROM Source_Employees;
```

**Query (key-only comparison - faster for large tables):**
```sql
SELECT EmployeeID FROM Source_Employees
EXCEPT
SELECT EmployeeID FROM Target_Employees;
```

**Validation logic:** Both EXCEPT queries must return 0 rows.

**Expected outcome:** No rows in either EXCEPT result = source and target match.

**Defect examples:**
- Target missing records (extraction truncated).
- Target has extra records (duplicate load / no truncation before load).
- Column values differ (transformation bug).

---

## 7.2 Record Count Validation

**Scenario:** Verify row counts between source and target after a load.

**Query:**
```sql
SELECT COUNT(*) AS SourceCount FROM Source_Orders;
SELECT COUNT(*) AS TargetCount FROM Target_Orders;
```

**Validation logic:** SourceCount must equal TargetCount (for full loads). For incremental loads, target = existing + new - deleted.

**Expected outcome:** Both counts equal.

**Defect examples:**
- Count mismatch -> data lost or duplicated during load.
- Nulls excluded incorrectly in one count (`COUNT(col)` vs `COUNT(*)`).

---

## 7.3 Duplicate Record Validation

**Scenario:** Detect duplicate records that should be unique.

**Query:**
```sql
-- Duplicate by business key
SELECT CustomerID, COUNT(*) AS Cnt
FROM Customers
GROUP BY CustomerID
HAVING COUNT(*) > 1;

-- Duplicate by full row
SELECT CustomerID, FirstName, LastName, Email, COUNT(*) AS Cnt
FROM Customers
GROUP BY CustomerID, FirstName, LastName, Email
HAVING COUNT(*) > 1;

-- Duplicate with window function (to identify actual rows)
SELECT * FROM (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY CustomerID ORDER BY RegistrationDate) AS rn
    FROM Customers
) t WHERE rn > 1;
```

**Validation logic:** Business-key duplicates must be 0.

**Expected outcome:** 0 rows.

**Defect examples:** Duplicate customers created by double form submission -> double billing, wrong analytics.

---

## 7.4 Null Validation

**Scenario:** Columns that are required must never contain NULL.

**Query:**
```sql
-- Required column NULL count
SELECT COUNT(*) AS NullCount
FROM Employees
WHERE Email IS NULL;

-- Records with NULL in critical columns
SELECT * FROM Orders
WHERE CustomerID IS NULL OR OrderDate IS NULL OR TotalAmount IS NULL;
```

**Validation logic:** COUNT must be 0 for mandatory columns.

**Expected outcome:** 0 NULLs in required columns.

**Defect examples:** Order placed without CustomerID -> orphan orders; mandatory field bypassed by direct DB insert.

---

## 7.5 Data Integrity Validation

**Scenario:** Values must be internally consistent across columns and tables.

**Query examples:**
```sql
-- Order total = sum of items
SELECT o.OrderID, o.TotalAmount,
       SUM(oi.Quantity * oi.UnitPrice * (1 - oi.DiscountPct/100)) AS CalcTotal
FROM Orders o
JOIN OrderItems oi ON o.OrderID = oi.OrderID
GROUP BY o.OrderID, o.TotalAmount
HAVING o.TotalAmount <> SUM(oi.Quantity * oi.UnitPrice * (1 - oi.DiscountPct/100));

-- Balance consistency: last BalanceAfter = current balance
SELECT a.AccountID, a.Balance,
       (SELECT TOP 1 BalanceAfter FROM Transactions t
        WHERE t.AccountID = a.AccountID ORDER BY TransactionDate DESC) AS LastBalanceAfter
FROM Accounts a
WHERE a.Status = 'Active'
HAVING a.Balance <> (SELECT TOP 1 BalanceAfter FROM Transactions t
                     WHERE t.AccountID = a.AccountID ORDER BY TransactionDate DESC);
```

**Validation logic:** No mismatch rows.

**Expected outcome:** 0 rows for both checks.

**Defect examples:** UI computes totals differently from DB; stored procedure writes inconsistent balance.

---

## 7.6 Referential Integrity Validation

**Scenario:** Foreign key relationships must be valid - every child references an existing parent.

**Query:**
```sql
-- Orphan order items (no parent order)
SELECT oi.OrderItemID
FROM OrderItems oi
LEFT JOIN Orders o ON oi.OrderID = o.OrderID
WHERE o.OrderID IS NULL;

-- Generic pattern: orphan check via NOT EXISTS
SELECT * FROM Payments p
WHERE NOT EXISTS (SELECT 1 FROM Orders o WHERE o.OrderID = p.OrderID);
```

**Validation logic:** All FK values must exist in the parent table.

**Expected outcome:** 0 orphan rows.

**Defect examples:** Data deleted from parent without cascade; ETL loads child before parent.

---

## 7.7 Primary Key Validation

**Scenario:** Primary key values must be unique and non-NULL.

**Query:**
```sql
-- NULL in PK
SELECT COUNT(*) FROM Employees WHERE EmployeeID IS NULL;

-- Duplicate PK
SELECT EmployeeID, COUNT(*) FROM Employees GROUP BY EmployeeID HAVING COUNT(*) > 1;

-- Verify PK constraint exists
-- SQL Server:
SELECT kc.name FROM sys.key_constraints kc
JOIN sys.tables t ON kc.parent_object_id = t.object_id
WHERE t.name = 'Employees' AND kc.type = 'PK';
```

**Validation logic:** No NULL, no duplicates, constraint present.

**Expected outcome:** 0 NULLs, 0 duplicates, PK constraint exists.

**Defect examples:** Application code inserts duplicate IDs bypassing DB; PK missing on target table after migration.

---

## 7.8 Foreign Key Validation

**Scenario:** FK constraint must exist and be enforced.

**Query:**
```sql
-- Verify FK constraint exists (SQL Server)
SELECT fk.name AS FKName, OBJECT_NAME(fk.parent_object_id) AS ChildTable,
       OBJECT_NAME(fk.referenced_object_id) AS ParentTable
FROM sys.foreign_keys fk;

-- Test enforcement: try inserting a child with invalid parent
INSERT INTO OrderItems (OrderItemID, OrderID, ProductID, Quantity)
VALUES (999, 99999, 101, 1);
-- Expect: FOREIGN KEY constraint failed error
```

**Validation logic:** Constraint present; invalid insert rejected.

**Expected outcome:** Insert fails with FK error.

**Defect examples:** FK dropped in migration -> orphan data accumulates; FK without cascade causes deletes to fail silently.

---

## 7.9 Data Type Validation

**Scenario:** Values must match the declared data type, length, precision, and scale.

**Query:**
```sql
-- Check column definitions
-- SQL Server:
SELECT COLUMN_NAME, DATA_TYPE, CHARACTER_MAXIMUM_LENGTH, NUMERIC_PRECISION, NUMERIC_SCALE
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'Products';

-- Find numeric column holding non-numeric-like data (e.g., phone stored as number loses leading zeros)
SELECT Phone FROM Employees WHERE Phone NOT LIKE '555-%';

-- Check decimal precision (more than 2 decimals)
SELECT * FROM Payments WHERE Amount != ROUND(Amount, 2);

-- Length violation (values longer than defined size get truncated)
SELECT * FROM Employees WHERE LEN(FirstName) > 50;
```

**Validation logic:** All rows conform to declared types/lengths.

**Expected outcome:** No violations.

**Defect examples:** Phone numbers lose leading zeros (stored as INT); amounts with 3+ decimals after rounding bug; text truncated to column size.

---

## 7.10 Data Truncation Validation

**Scenario:** Ensure long text values are not silently truncated when written to a fixed-size column.

**Query:**
```sql
-- Simulate: insert a 60-char string into a 50-char column
INSERT INTO Employees (EmployeeID, FirstName, LastName, Email, Phone, HireDate, DeptID, Salary)
VALUES (9999, 'ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOPQRSTUVWXYZ', 'Test', 'a@b.com', '555-0000', GETDATE(), 10, 50000);

-- Verify what was actually stored (length check)
SELECT FirstName, LEN(FirstName) AS StoredLen FROM Employees WHERE EmployeeID = 9999;

-- Cleanup test row
DELETE FROM Employees WHERE EmployeeID = 9999;
```

**Validation logic:** Stored length == original length, or insert fails with truncation error (depending on DB/ANSI_WARNINGS).

**Expected outcome:** In strict mode, insert error OR stored value equals input (no silent data loss).

**Defect examples:** Addresses, comments, and descriptions truncated -> data loss invisible to UI.

**Truncation test matrix:**

| Input length | Column size | Strict mode (SQL Server ANSI_WARNINGS ON) | Non-strict (OFF) | MySQL strict |
|--------------|-------------|-------------------------------------------|------------------|--------------|
| 40 chars | 50 | Success | Success | Success |
| 50 chars | 50 | Success | Success | Success |
| 60 chars | 50 | Error 2628 (truncation) | Silent truncate | Error 1406 |

---

## 7.11 Complete Data Validation Test Script (Runbook)

Professional testers keep a reusable validation script. Here is one covering all checks:

```sql
-- ==========================================
-- DATA VALIDATION RUNBOOK - ORDERS MODULE
-- ==========================================

-- 1. Record count
SELECT COUNT(*) AS ExpectedRows FROM Source_Orders;
SELECT COUNT(*) AS ActualRows FROM Target_Orders;

-- 2. Duplicates
SELECT OrderID, COUNT(*) FROM Target_Orders GROUP BY OrderID HAVING COUNT(*) > 1;

-- 3. Null checks
SELECT COUNT(*) FROM Target_Orders WHERE CustomerID IS NULL OR TotalAmount IS NULL;

-- 4. Integrity (total = items)
SELECT o.OrderID, o.TotalAmount,
       SUM(oi.Quantity*oi.UnitPrice*(1-oi.DiscountPct/100)) AS Calc
FROM Target_Orders o JOIN OrderItems oi ON o.OrderID=oi.OrderID
GROUP BY o.OrderID, o.TotalAmount
HAVING o.TotalAmount <> SUM(oi.Quantity*oi.UnitPrice*(1-oi.DiscountPct/100));

-- 5. Referential integrity (orphan customers)
SELECT o.OrderID FROM Target_Orders o
LEFT JOIN Customers c ON o.CustomerID=c.CustomerID
WHERE c.CustomerID IS NULL;

-- 6. PK validation
SELECT OrderID FROM Target_Orders GROUP BY OrderID HAVING COUNT(*) > 1;

-- 7. Data type validation (negative amounts)
SELECT * FROM Target_Orders WHERE TotalAmount < 0;

-- 8. Date sanity
SELECT * FROM Target_Orders WHERE OrderDate > ShipDate;

-- 9. Source-target reconciliation summary
SELECT 'Count' AS Check, (SELECT COUNT(*) FROM Source_Orders) AS Src,
       (SELECT COUNT(*) FROM Target_Orders) AS Tgt;

-- 10. Column-level comparison (EXCEPT)
SELECT OrderID, CustomerID, TotalAmount FROM Source_Orders
EXCEPT
SELECT OrderID, CustomerID, TotalAmount FROM Target_Orders;
```

**Expected outcome:** All checks return clean results; any mismatch is logged as a defect with the exact check number and query output.

---

## 7.12 Validation Summary Table

| Validation | Query pattern | Pass criteria |
|------------|---------------|---------------|
| Source-Target | `SELECT * FROM Src EXCEPT SELECT * FROM Tgt` | 0 rows |
| Record count | `COUNT(*)` both sides | Equal |
| Duplicate | `GROUP BY key HAVING COUNT(*)>1` | 0 rows |
| Null | `WHERE col IS NULL` | 0 rows (mandatory) |
| Data integrity | `HAVING total <> SUM(items)` | 0 rows |
| Referential | `LEFT JOIN ... WHERE parent IS NULL` | 0 rows |
| Primary key | `GROUP BY pk HAVING COUNT(*)>1`, `pk IS NULL` | 0 rows |
| Foreign key | constraint + invalid insert test | error raised |
| Data type | `INFORMATION_SCHEMA` + pattern checks | no violations |
| Truncation | insert long value, measure LEN | no silent loss |
