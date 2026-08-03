# SECTION 3 - COMPLETE SQL QUERIES (Beginner to Expert)

> Every topic includes: Explanation | Syntax | Sample tables | Sample records | Query examples | Expected outputs | Real project scenarios
> Sample data references the TrainingDB package (`data/sample_database.sql`).

---

## 3.1 SELECT, WHERE, ORDER BY

**Explanation:**
- `SELECT` - chooses columns to return.
- `WHERE` - filters rows before grouping/sorting (row-level filter).
- `ORDER BY` - sorts the result (ASC default, DESC descending). Can sort by multiple columns.

**Syntax:**
```sql
SELECT [DISTINCT] col1, col2
FROM table
WHERE condition
ORDER BY col1 [ASC|DESC], col2 [ASC|DESC];
```

**Sample data (Employees):**

| EmployeeID | FirstName | Salary | DeptID | HireDate |
|-----------|-----------|--------|--------|----------|
| 1001 | John | 95000 | 10 | 2018-01-15 |
| 1002 | Mary | 85000 | 10 | 2018-03-20 |
| 1005 | James | 65000 | 20 | 2020-02-18 |
| 1007 | Michael | 90000 | 30 | 2017-09-14 |
| 1009 | Elizabeth | 88000 | 40 | 2016-04-05 |

**Query examples:**
```sql
-- All employees in IT dept
SELECT EmployeeID, FirstName, Salary
FROM Employees
WHERE DeptID = 10;

-- Salaries above 85000, sorted highest first
SELECT FirstName, Salary
FROM Employees
WHERE Salary > 85000
ORDER BY Salary DESC;

-- Sort by department then by name
SELECT DeptID, FirstName, Salary
FROM Employees
ORDER BY DeptID ASC, FirstName ASC;
```

**Expected output (query 2):**
```
FirstName    Salary
John         95000.00
Michael      90000.00
Elizabeth    88000.00
```

**Real project scenario:** Verify the "High Earners Report" shows only employees above the 85000 threshold in correct order.

**Interview question:** In what order are WHERE and ORDER BY executed? - WHERE executes before ORDER BY (FROM -> WHERE -> SELECT -> ORDER BY).

---

## 3.2 DISTINCT

**Explanation:** Removes duplicate rows from the result. Returns unique values for the selected columns.

**Syntax:**
```sql
SELECT DISTINCT column1, column2 FROM table;
```

**Query example:**
```sql
-- Unique departments employees belong to
SELECT DISTINCT DeptID FROM Employees;

-- Unique (DeptID, JobRole) combos
SELECT DISTINCT DeptID, JobRole FROM Employees;
```

**Expected output (query 1):**
```
DeptID
10
20
30
40
50
60
70
80
```

**Real project scenario:** Verify a dropdown list on UI shows unique values only - run DISTINCT and compare to the UI options.

**Interview question:** What is the difference between DISTINCT and GROUP BY? - DISTINCT removes duplicates without aggregation; GROUP BY groups rows for aggregation. `SELECT DISTINCT col` = `SELECT col GROUP BY col`.

---

## 3.3 GROUP BY, HAVING

**Explanation:**
- `GROUP BY` - groups rows that have the same values in specified columns, enabling per-group aggregation.
- `HAVING` - filters groups after aggregation (like WHERE but for groups).

**Syntax:**
```sql
SELECT col, COUNT(*), SUM(col), AVG(col)
FROM table
WHERE row_filter
GROUP BY col
HAVING group_filter;
```

**Query examples:**
```sql
-- Employee count per department
SELECT DeptID, COUNT(*) AS EmpCount
FROM Employees
GROUP BY DeptID;

-- Departments with more than 2 employees
SELECT DeptID, COUNT(*) AS EmpCount
FROM Employees
GROUP BY DeptID
HAVING COUNT(*) > 2;

-- Average salary per dept where average > 70000
SELECT DeptID, AVG(Salary) AS AvgSalary
FROM Employees
GROUP BY DeptID
HAVING AVG(Salary) > 70000;
```

**Expected output (query 1):**
```
DeptID  EmpCount
10      6
20      2
30      3
40      5
50      2
60      3
70      2
80      2
```

**Real project scenario:** Validate the HR headcount report per department; compare group counts to the dashboard.

**Interview question:** WHERE vs HAVING? - WHERE filters individual rows before grouping; HAVING filters groups after aggregation. HAVING can use aggregate functions, WHERE cannot.

---

## 3.4 CASE

**Explanation:** IF-THEN-ELSE logic inside a query. Used for conditional calculations, labels, and data bucketing. Supports multiple WHEN branches.

**Syntax:**
```sql
CASE
    WHEN condition1 THEN result1
    WHEN condition2 THEN result2
    ELSE result_default
END
```

**Query example:**
```sql
SELECT FirstName, Salary,
    CASE
        WHEN Salary >= 90000 THEN 'High'
        WHEN Salary >= 70000 THEN 'Medium'
        ELSE 'Low'
    END AS SalaryBand
FROM Employees
ORDER BY Salary DESC;
```

**Expected output (sample):**
```
FirstName   Salary     SalaryBand
John        95000.00   High
Michael     90000.00   High
Elizabeth   88000.00   Medium
Mary        85000.00   Medium
James       65000.00   Low
```

**Real project scenario:** Verify the "Salary Band" column in a report classifies employees correctly per business rules.

**Interview question:** Can CASE be used in WHERE and GROUP BY? - Yes, it can be used anywhere an expression is allowed.

---

## 3.5 COALESCE, NULLIF, IS NULL, IS NOT NULL

**Explanation:**
- `COALESCE(a, b, c, ...)` - returns the first non-NULL value from the list.
- `NULLIF(a, b)` - returns NULL if a equals b, otherwise returns a. Used to avoid divide-by-zero or flag sentinel values.
- `IS NULL` / `IS NOT NULL` - NULL filters. NULL is unknown, so you cannot use `= NULL`.

**Syntax:**
```sql
SELECT COALESCE(column, replacement) FROM table;
SELECT NULLIF(a, b) FROM table;
SELECT * FROM table WHERE column IS NULL;
SELECT * FROM table WHERE column IS NOT NULL;
```

**Query examples:**
```sql
-- Replace NULL commission with 0 for salary computation
SELECT FirstName, COALESCE(CommissionPct, 0) AS Comm FROM Employees;

-- Find orders not yet shipped
SELECT OrderID, OrderDate FROM Orders WHERE ShipDate IS NULL;

-- Find policies with an end date set
SELECT PolicyNumber FROM Policies WHERE EndDate IS NOT NULL;

-- Avoid division by zero using NULLIF
SELECT TotalAmount / NULLIF(Quantity, 0) AS UnitPrice_Calc FROM OrderItems;
```

**Expected output (query 2):**
```
OrderID   OrderDate
9004      2024-01-15
9008      2024-02-01
9011      2024-02-12
...
```

**Real project scenario:** Validate "Pending shipment" report lists exactly the orders with NULL ShipDate.

**Interview question:** What is the difference between COALESCE and ISNULL? - ISNULL is SQL Server-only and accepts 2 args; COALESCE is ANSI standard and accepts multiple args. NULLIF is used to convert a specific value to NULL.

**Tester trap:** `WHERE col = NULL` never returns rows - must use `IS NULL`.

---

## 3.6 LIKE, IN, NOT IN, BETWEEN, EXISTS, NOT EXISTS

### LIKE
**Explanation:** Pattern matching. `%` = any characters, `_` = single character.

**Query examples:**
```sql
-- Names starting with 'Jo'
SELECT FirstName FROM Employees WHERE FirstName LIKE 'Jo%';

-- Names with 'an' anywhere
SELECT FirstName FROM Employees WHERE FirstName LIKE '%an%';

-- 4-character names ending with 'n' (e.g., John, Susan)
SELECT FirstName FROM Employees WHERE FirstName LIKE '____n';
```

### IN / NOT IN
**Explanation:** Value list membership test.

```sql
-- Employees in specific departments
SELECT FirstName, DeptID FROM Employees WHERE DeptID IN (10, 30);

-- Employees NOT in IT or HR
SELECT FirstName, DeptID FROM Employees WHERE DeptID NOT IN (10, 20);

-- Use with subquery
SELECT FirstName FROM Employees
WHERE DeptID IN (SELECT DeptID FROM Departments WHERE Budget > 250000);
```

**Expected output (IN query):**
```
FirstName   DeptID
John        10
Mary        10
Robert      10
Patricia    10
Michael     30
Linda       30
Karen       30
Paul        10
Daniel      10
```

### BETWEEN
**Explanation:** Range filter (inclusive).

```sql
-- Salaries between 60000 and 90000
SELECT FirstName, Salary FROM Employees
WHERE Salary BETWEEN 60000 AND 90000;

-- Equivalent: Salary >= 60000 AND Salary <= 90000
```

### EXISTS / NOT EXISTS
**Explanation:** Tests existence of rows from a subquery. TRUE if subquery returns at least one row. More efficient than IN for large sets and handles NULLs correctly.

```sql
-- Customers who have placed orders
SELECT c.FirstName, c.LastName
FROM Customers c
WHERE EXISTS (SELECT 1 FROM Orders o WHERE o.CustomerID = c.CustomerID);

-- Customers who have never placed an order
SELECT c.FirstName, c.LastName
FROM Customers c
WHERE NOT EXISTS (SELECT 1 FROM Orders o WHERE o.CustomerID = c.CustomerID);
```

**Expected output (NOT EXISTS):**
```
FirstName   LastName
Ian         Fleming
Kevin       Spacey
Mike        Tyson
...
```

**Real project scenario:** Verify "Customers with no orders" in the marketing report exactly matches NOT EXISTS output.

**Interview question:** IN vs EXISTS? - IN compares values and can fail on NULLs in the list; EXISTS is a boolean check, typically faster when the subquery is large, and handles NULLs safely.

---

## 3.7 JOINS

### 3.7.1 INNER JOIN
**Explanation:** Returns only rows with matching keys in both tables.

```sql
SELECT e.FirstName, d.DeptName
FROM Employees e
INNER JOIN Departments d ON e.DeptID = d.DeptID;
```

**Expected output (sample):**
```
FirstName  DeptName
John       IT
Mary       IT
James      HR
Michael    Finance
Elizabeth  Sales
```

### 3.7.2 LEFT JOIN
**Explanation:** Returns all rows from the left table plus matching rows from the right table; unmatched right columns are NULL.

```sql
-- All customers with their order count (including those with 0 orders)
SELECT c.CustomerID, c.FirstName, COUNT(o.OrderID) AS OrderCount
FROM Customers c
LEFT JOIN Orders o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.FirstName;
```

### 3.7.3 RIGHT JOIN
**Explanation:** Returns all rows from the right table plus matches from the left; unmatched left columns are NULL. (Less commonly used; LEFT JOIN is conventional.)

```sql
SELECT e.FirstName, d.DeptName
FROM Employees e
RIGHT JOIN Departments d ON e.DeptID = d.DeptID;
```

### 3.7.4 FULL OUTER JOIN
**Explanation:** Returns all rows from both tables; unmatched sides are NULL. Finds orphaned records on either side.

```sql
-- Match customers to accounts including those with no account and accounts with no customer
SELECT c.CustomerID, a.AccountID, a.Balance
FROM Customers c
FULL OUTER JOIN Accounts a ON c.CustomerID = a.CustomerID;
```

### 3.7.5 SELF JOIN
**Explanation:** Joins a table with itself. Typically used for hierarchical data (manager-employee).

```sql
-- Employee with their manager name
SELECT e.FirstName AS Employee, m.FirstName AS Manager
FROM Employees e
LEFT JOIN Employees m ON e.ManagerID = m.EmployeeID;
```

**Expected output (sample):**
```
Employee   Manager
John       NULL
Mary       John
Robert     John
James      NULL
...
```

### 3.7.6 CROSS JOIN
**Explanation:** Cartesian product - every row of A matched with every row of B. Used rarely (e.g., generating combinations).

```sql
-- All possible size/color combinations (if two small tables)
SELECT p.ProductName, s.SizeName
FROM Products p
CROSS JOIN (SELECT 'S' AS SizeName UNION SELECT 'M' UNION SELECT 'L') s;
```

**Join comparison table:**

| Join | Rows returned |
|------|---------------|
| INNER | Only matching rows in both |
| LEFT | All left + matches from right |
| RIGHT | All right + matches from left |
| FULL | All rows from both |
| SELF | Same table joined to itself (depends on join type) |
| CROSS | A x B cartesian product |

**Interview question:** How do you find orphan records? - LEFT JOIN with `WHERE right.key IS NULL`, or NOT EXISTS.

---

## 3.8 SUBQUERIES

**Explanation:** A query nested inside another query. Can be in SELECT, FROM, WHERE, HAVING clauses.

**Types:**
- Scalar subquery - returns single value.
- Row subquery - returns one row.
- Table subquery - returns a result set (used in FROM / IN / EXISTS).

**Query examples:**
```sql
-- Scalar: employees earning more than the average salary
SELECT FirstName, Salary
FROM Employees
WHERE Salary > (SELECT AVG(Salary) FROM Employees);

-- In FROM (derived table): dept-level average
SELECT d.DeptName, a.AvgSal
FROM (SELECT DeptID, AVG(Salary) AS AvgSal FROM Employees GROUP BY DeptID) a
JOIN Departments d ON a.DeptID = d.DeptID;

-- In SELECT: show salary vs company max
SELECT FirstName, Salary,
       (SELECT MAX(Salary) FROM Employees) AS CompanyMax
FROM Employees;
```

**Real project scenario:** Verify "Employees above company average" report.

---

## 3.9 CORRELATED SUBQUERIES

**Explanation:** A subquery that references columns of the outer query, so it re-executes for each row of the outer query. Slower but powerful for row-by-row comparisons.

**Query example:**
```sql
-- Employees whose salary is above their own department's average
SELECT e.FirstName, e.Salary, e.DeptID
FROM Employees e
WHERE e.Salary > (
    SELECT AVG(Salary)
    FROM Employees d
    WHERE d.DeptID = e.DeptID
);
```

**Expected output (sample):**
```
FirstName   Salary      DeptID
Patricia    82000.00    10
Jennifer    55000.00    20
Michael     90000.00    30
...
```

**Interview question:** Correlated vs non-correlated subquery? - Correlated references outer columns and runs per outer row; non-correlated runs once and is usually faster.

---

## 3.10 CTE (Common Table Expression)

**Explanation:** A temporary named result set defined within a single query using `WITH`. Improves readability and reusability within the statement.

**Syntax:**
```sql
WITH cte_name AS (
    SELECT ... FROM ... WHERE ...
)
SELECT ... FROM cte_name ...;
```

**Query example:**
```sql
WITH SalesByCustomer AS (
    SELECT CustomerID, SUM(TotalAmount) AS TotalSpend
    FROM Orders
    WHERE Status <> 'Cancelled'
    GROUP BY CustomerID
)
SELECT c.FirstName, c.LastName, s.TotalSpend
FROM SalesByCustomer s
JOIN Customers c ON s.CustomerID = c.CustomerID
ORDER BY s.TotalSpend DESC;
```

**Expected output (top rows):**
```
FirstName   LastName    TotalSpend
Steve       Jobs        2599.98
Laura       Croft       1899.98
Quentin     Tarantino   79.99
...
```

**Real project scenario:** Validate the "Top customers by spend" dashboard using the same CTE logic.

---

## 3.11 RECURSIVE CTE

**Explanation:** A CTE that references itself to traverse hierarchical/recursive data (org charts, product categories, network paths).

**Syntax:**
```sql
WITH RecursiveCTE AS (
    SELECT anchor_row -- initial rows
    UNION ALL
    SELECT child FROM table JOIN RecursiveCTE ON parent = child
)
SELECT * FROM RecursiveCTE;
```

**Query example (org hierarchy):**
```sql
WITH EmpHierarchy AS (
    SELECT EmployeeID, FirstName, ManagerID, 0 AS Level
    FROM Employees
    WHERE ManagerID IS NULL
    UNION ALL
    SELECT e.EmployeeID, e.FirstName, e.ManagerID, h.Level + 1
    FROM Employees e
    JOIN EmpHierarchy h ON e.ManagerID = h.EmployeeID
)
SELECT EmployeeID, FirstName, Level
FROM EmpHierarchy
ORDER BY Level;
```

**Expected output (sample):**
```
EmployeeID   FirstName    Level
1001         John         0
1005         James        0
1009         Elizabeth    0
1002         Mary         1
1003         Robert       1
1010         William      1
...
```

**Interview question:** Recursive CTE structure? - Anchor member (base) + UNION ALL + recursive member that joins back to the CTE. Termination when no new rows match.

---

## 3.12 VIEWS

**Explanation:** A saved query acting as a virtual table. Simplifies complex joins, restricts sensitive columns, and provides a consistent interface. Does not store data itself (mostly).

**Syntax:**
```sql
CREATE OR ALTER VIEW view_name AS
SELECT columns FROM tables WHERE condition;
```

**Query example:**
```sql
-- Test that view returns correct data
SELECT * FROM vw_EmployeeDetails WHERE DeptName = 'IT';

-- Verify view doesn't expose salary for restricted users
SELECT * FROM vw_EmployeeDetails WHERE Salary IS NOT NULL; -- if salary hidden, check definition
```

**Expected output:** IT employees with all visible columns.

**Real project scenario:** Test a view used by SSRS report - confirm row count and column mapping.

**Interview question:** View vs table? - View is virtual (no physical storage except materialized/indexed views); table stores data. Views are not updatable in many complex cases.

---

## 3.13 INDEXES

**Explanation:** Database structures that speed up data retrieval (like a book index). Types: clustered (orders physical data), non-clustered (separate structure with pointer), unique, composite, covering.

**Syntax:**
```sql
CREATE INDEX idx_name ON table (column);
CREATE UNIQUE INDEX idx_email ON Employees (Email);
CREATE INDEX idx_composite ON Orders (CustomerID, OrderDate);
```

**Testing queries:**
```sql
-- Check indexes on a table
-- SQL Server:
EXEC sp_helpindex 'Employees';
-- MySQL:
SHOW INDEX FROM Employees;
-- PG:
SELECT * FROM pg_indexes WHERE tablename = 'employees';

-- Check if query uses the index (execution plan)
SET SHOWPLAN_ALL ON;   -- SQL Server
SELECT * FROM Employees WHERE DeptID = 10;
SET SHOWPLAN_ALL OFF;
```

**Expected output:** Index metadata + execution plan showing index seek/scan.

**Interview question:** Clustered vs non-clustered index? - Clustered sorts and stores rows physically (one per table); non-clustered is a separate structure pointing to rows (multiple allowed).

---

## 3.14 STORED PROCEDURES

**Explanation:** Saved, reusable SQL blocks with input/output parameters and business logic. Testers must validate input handling, logic, return sets, and error handling.

**Syntax:**
```sql
CREATE OR ALTER PROCEDURE proc_name
    @param1 INT
AS
BEGIN
    SELECT ... FROM ... WHERE col = @param1;
END;
```

**Testing queries:**
```sql
-- Execute with valid input
EXEC usp_GetEmployeeByDept @DeptID = 10;

-- Execute with NULL (edge case)
EXEC usp_GetEmployeeByDept @DeptID = NULL;

-- Execute with non-existent value
EXEC usp_GetEmployeeByDept @DeptID = 999;
```

**Expected output:** Valid = IT employees; NULL = empty or error depending on logic; 999 = empty set.

**Interview question:** Procedure vs function? - Procedures can have side effects (DML), multiple result sets, no return value requirement; functions return a single value/table, can be used in SELECT, and cannot perform DML (in most DBs).

---

## 3.15 FUNCTIONS

**Explanation:** Reusable logic returning a single value (scalar) or a table. Used inside queries.

**Syntax:**
```sql
CREATE OR ALTER FUNCTION fn_Name(@param1 DECIMAL)
RETURNS DECIMAL
AS
BEGIN
    RETURN expression;
END;
```

**Testing queries:**
```sql
-- Scalar function in SELECT
SELECT ProductID, ProductName,
       dbo.fn_CalculateTax(UnitPrice, 18) AS TaxAmount
FROM Products;

-- Boundary value test
SELECT dbo.fn_CalculateTax(0, 18) AS TaxOnZero;
SELECT dbo.fn_CalculateTax(NULL, 18) AS TaxOnNull;   -- depends on NULL handling
SELECT dbo.fn_CalculateTax(100, 0) AS ZeroRate;
```

**Expected output:**
```
ProductID   ProductName       TaxAmount
101         Laptop Pro 15     234.00
102         Wireless Mouse    4.50
...
```

**Real project scenario:** Validate GST calculation function across price boundaries and tax rates.

---

## 3.16 TRIGGERS

**Explanation:** Automatic code that fires on INSERT/UPDATE/DELETE (and sometimes DDL). Used for auditing, validation, cascading, and enforcing complex rules.

**Types:** AFTER (FOR) and INSTEAD OF triggers; row-level and statement-level.

**Testing queries:**
```sql
-- Trigger: trg_AuditSalaryChanges writes to Salary_Audit on salary updates
-- Test 1: update salary
UPDATE Employees SET Salary = 100000 WHERE EmployeeID = 1001;

-- Test 2: verify audit row created
SELECT * FROM Salary_Audit WHERE EmployeeID = 1001;

-- Test 3: update a different column, should NOT create audit row
UPDATE Employees SET Phone = '555-9999' WHERE EmployeeID = 1001;
SELECT COUNT(*) AS AuditRows FROM Salary_Audit WHERE EmployeeID = 1001;
```

**Expected output:** Test 2 shows 1 audit row (Old 95000 -> New 100000); Test 3 count stays 1 (no trigger fire for phone change).

**Interview question:** AFTER vs INSTEAD OF trigger? - AFTER runs after the operation completes; INSTEAD OF replaces the operation entirely (used on views and for complex logic).

---

## 3.17 TEMP TABLES

**Explanation:** Temporary tables exist during a session/connection for intermediate processing. `#temp` (SQL Server, session), `##temp` (global), `temp table` in memory (MySQL), CTE/derived tables as alternatives.

**Syntax:**
```sql
-- SQL Server / PostgreSQL / MySQL
CREATE TEMPORARY TABLE #TempSales AS
SELECT CustomerID, SUM(TotalAmount) AS Total
FROM Orders GROUP BY CustomerID;

-- Use it
SELECT * FROM #TempSales WHERE Total > 1000;
DROP TABLE #TempSales;  -- cleanup
```

**Query example (SQL Server):**
```sql
CREATE TABLE #HighValueOrders (
    OrderID INT, CustomerID INT, TotalAmount DECIMAL(12,2)
);
INSERT INTO #HighValueOrders
SELECT OrderID, CustomerID, TotalAmount FROM Orders WHERE TotalAmount > 500;

SELECT COUNT(*) AS HighValueCount FROM #HighValueOrders;
```

**Expected output:** Count of orders above 500 (see data: 9001=1349.97, 9004=1449.98, 9005=649.98, 9006=1099.97, 9008=999.98, 9012=1899.98, 9016=2599.98, 9018=699.98, 9022=999.98, 9025=899.98 -> 10 rows).

**Interview question:** Temp table vs CTE vs derived table? - Temp tables are physically created and indexable; CTE is a named subquery (readability, no physical storage); derived table is a subquery in FROM (no reuse across the query). Choose temp table when the intermediate result is large/reused.

---

## 3.18 WINDOW FUNCTIONS

**Explanation:** Perform calculations across a set of rows related to the current row, without collapsing rows (unlike GROUP BY). Paired with `OVER (PARTITION BY ... ORDER BY ...)`.

### ROW_NUMBER()
Assigns a unique sequential number per partition.

```sql
-- Number employees per department by salary (highest = 1)
SELECT FirstName, DeptID, Salary,
       ROW_NUMBER() OVER (PARTITION BY DeptID ORDER BY Salary DESC) AS RowNum
FROM Employees;
```

**Tester use case:** Find duplicate records - number rows per key and filter RowNum > 1.

### RANK() and DENSE_RANK()
RANK leaves gaps on ties; DENSE_RANK does not.

```sql
SELECT FirstName, DeptID, Salary,
       RANK()       OVER (ORDER BY Salary DESC) AS Rnk,
       DENSE_RANK() OVER (ORDER BY Salary DESC) AS DRnk
FROM Employees;
```

| FirstName | Salary | Rnk | DRnk |
|-----------|--------|-----|------|
| Thomas | 98000 | 1 | 1 |
| John | 95000 | 2 | 2 |
| Michael | 90000 | 3 | 3 |
| Elizabeth | 88000 | 4 | 4 |
| ... | ... | ... | ... |

### LEAD() and LAG()
Access the next / previous row's value relative to current row.

```sql
-- Month-over-month order amount change
SELECT OrderDate, SUM(TotalAmount) AS DailySales,
       LAG(SUM(TotalAmount)) OVER (ORDER BY OrderDate) AS PrevDaySales
FROM Orders
WHERE Status <> 'Cancelled'
GROUP BY OrderDate;
```

### FIRST_VALUE() and LAST_VALUE()
First / last value in a window frame.

```sql
-- Highest salary in each department next to every employee
SELECT FirstName, DeptID, Salary,
       FIRST_VALUE(Salary) OVER (PARTITION BY DeptID ORDER BY Salary DESC) AS DeptTopSalary,
       LAST_VALUE(Salary)  OVER (PARTITION BY DeptID ORDER BY Salary DESC
                                 ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS DeptBottomSalary
FROM Employees;
```

**Interview question:** ROW_NUMBER vs RANK vs DENSE_RANK? - ROW_NUMBER always unique; RANK gaps on ties; DENSE_RANK no gaps.

---

## 3.19 AGGREGATION - SUM, AVG, COUNT, MAX, MIN

**Explanation:** Aggregate functions summarize groups of rows. They ignore NULLs (except COUNT(*)).

| Function | Returns | NULL handling |
|----------|---------|---------------|
| SUM(col) | Total | Ignores NULL |
| AVG(col) | Average | Ignores NULL |
| COUNT(*) | Row count | Counts all rows |
| COUNT(col) | Non-NULL values | Ignores NULL |
| MAX(col) | Maximum | Ignores NULL |
| MIN(col) | Minimum | Ignores NULL |

**Query examples:**
```sql
-- Overall stats
SELECT COUNT(*) AS EmpCount,
       SUM(Salary) AS TotalSalary,
       AVG(Salary) AS AvgSalary,
       MAX(Salary) AS MaxSalary,
       MIN(Salary) AS MinSalary
FROM Employees
WHERE IsActive = 'Y';

-- Per department
SELECT DeptID,
       COUNT(*) AS EmpCount,
       SUM(Salary) AS TotalSalary,
       AVG(Salary) AS AvgSalary
FROM Employees
GROUP BY DeptID;
```

**Expected output (overall):**
```
EmpCount  TotalSalary    AvgSalary   MaxSalary   MinSalary
25        1755000.00     70200.00    98000.00    42000.00
```

**Real project scenario:** Validate payroll summary report against SUM of salaries; mismatch = defect.

**Interview question:** COUNT(*) vs COUNT(1) vs COUNT(col)? - COUNT(*) and COUNT(1) are functionally the same (count rows); COUNT(col) counts non-NULL values of the column only.

---

## 3.20 STRING, DATE, MATH FUNCTIONS (Quick Reference)

```sql
-- Strings
SELECT UPPER(FirstName), LOWER(LastName), LEN(FirstName), LEFT(FirstName, 3), RIGHT(LastName, 3)
FROM Employees;
-- SQL Server: LEN / MySQL & PG: LENGTH

-- Substring and position
SELECT SUBSTRING(Email, 1, 5) FROM Employees;
SELECT CHARINDEX('@', Email) FROM Employees;   -- position of @ (SQL Server)
SELECT POSITION('@' IN Email) FROM Employees;  -- PG

-- Date functions
SELECT GETDATE() AS Now;              -- SQL Server
SELECT YEAR(HireDate), MONTH(HireDate), DATEDIFF(YEAR, HireDate, GETDATE()) AS Years
FROM Employees;

-- Math
SELECT ROUND(123.456, 2), CEILING(4.2), FLOOR(4.8), ABS(-7), POWER(2,3);
```

**Tester use case:** Validate age = DATEDIFF between birth date and today, or month-over-month report periods.

---

## 3.21 QUERY EXECUTION ORDER (Memorize for interviews)

```
1. FROM         (including JOINs)   - source data
2. WHERE                            - row filter
3. GROUP BY                         - create groups
4. HAVING                           - filter groups
5. SELECT                           - pick columns, compute expressions
6. ORDER BY                         - sort result
7. LIMIT / OFFSET                   - pagination
```

**Classic trap:** You cannot use a column alias from SELECT inside WHERE because WHERE runs before SELECT.

---

## 3.22 PRACTICAL TESTER QUERY LIBRARY (Must-Have Set)

These are the validation queries every SQL tester keeps handy:

```sql
-- 1. Row count (source vs target reconciliation)
SELECT COUNT(*) FROM SourceTable;
SELECT COUNT(*) FROM TargetTable;

-- 2. Find duplicates
SELECT key_col, COUNT(*)
FROM table
GROUP BY key_col
HAVING COUNT(*) > 1;

-- 3. NULL checks
SELECT COUNT(*) FROM table WHERE important_col IS NULL;

-- 4. Orphan records (FK violation candidates)
SELECT * FROM child_table c
LEFT JOIN parent_table p ON c.parent_id = p.id
WHERE p.id IS NULL;

-- 5. Column comparison between two tables (MINUS / EXCEPT)
-- SQL Server:
SELECT * FROM TableA
EXCEPT
SELECT * FROM TableB;

-- 6. Compare totals
SELECT SUM(amount) FROM Orders WHERE status = 'Delivered';

-- 7. Recent records
SELECT TOP 10 * FROM table ORDER BY created_date DESC;

-- 8. Boundary value check
SELECT * FROM Orders WHERE TotalAmount = 0;

-- 9. Check constraint violations (negative values)
SELECT * FROM Products WHERE UnitPrice < 0;

-- 10. Date range filter
SELECT * FROM Orders WHERE OrderDate >= '2024-01-01' AND OrderDate < '2024-02-01';
```

---

## 3.23 INTERVIEW QUERY PRACTICE - 15 Classic Questions with Solutions

1. **Second highest salary:**
```sql
SELECT MAX(Salary) FROM Employees WHERE Salary < (SELECT MAX(Salary) FROM Employees);
-- Or with ROW_NUMBER
SELECT Salary FROM (SELECT Salary, ROW_NUMBER() OVER (ORDER BY Salary DESC) rn FROM Employees) t WHERE rn = 2;
```

2. **Nth highest (generic):**
```sql
SELECT DISTINCT Salary FROM Employees e1
WHERE (n-1) = (SELECT COUNT(DISTINCT Salary) FROM Employees e2 WHERE e2.Salary > e1.Salary);
```

3. **Department with max employees:**
```sql
SELECT TOP 1 DeptID, COUNT(*) AS Cnt
FROM Employees GROUP BY DeptID ORDER BY Cnt DESC;
```

4. **Customers with no orders:**
```sql
SELECT * FROM Customers c
WHERE NOT EXISTS (SELECT 1 FROM Orders o WHERE o.CustomerID = c.CustomerID);
```

5. **Employees earning more than their manager:**
```sql
SELECT e.FirstName AS Emp, m.FirstName AS Mgr, e.Salary AS EmpSal, m.Salary AS MgrSal
FROM Employees e
JOIN Employees m ON e.ManagerID = m.EmployeeID
WHERE e.Salary > m.Salary;
```

6. **Duplicate emails:**
```sql
SELECT Email, COUNT(*) FROM Employees GROUP BY Email HAVING COUNT(*) > 1;
```

7. **Top 3 salaries per department:**
```sql
SELECT DeptID, FirstName, Salary FROM (
    SELECT DeptID, FirstName, Salary,
           ROW_NUMBER() OVER (PARTITION BY DeptID ORDER BY Salary DESC) rn
    FROM Employees
) t WHERE rn <= 3;
```

8. **Total revenue per customer with only delivered orders:**
```sql
SELECT CustomerID, SUM(TotalAmount) AS Revenue
FROM Orders
WHERE Status = 'Delivered'
GROUP BY CustomerID;
```

9. **Month-over-month growth:**
```sql
SELECT DATEPART(MONTH, OrderDate) AS Mo,
       SUM(TotalAmount) AS Sales,
       LAG(SUM(TotalAmount)) OVER (ORDER BY DATEPART(MONTH, OrderDate)) AS PrevSales
FROM Orders GROUP BY DATEPART(MONTH, OrderDate);
```

10. **Average salary excluding top and bottom 1:**
```sql
SELECT AVG(Salary) FROM Employees
WHERE Salary NOT IN (
    SELECT TOP 1 Salary FROM Employees ORDER BY Salary DESC
) AND Salary NOT IN (
    SELECT TOP 1 Salary FROM Employees ORDER BY Salary ASC
);
```

11. **Pivot departments into columns (count by dept):**
```sql
SELECT
  SUM(CASE WHEN DeptID = 10 THEN 1 ELSE 0 END) AS IT_Count,
  SUM(CASE WHEN DeptID = 20 THEN 1 ELSE 0 END) AS HR_Count
FROM Employees;
```

12. **Find records changed within last 30 days:**
```sql
SELECT * FROM Orders WHERE OrderDate >= DATEADD(DAY, -30, GETDATE());
```

13. **Running total:**
```sql
SELECT OrderDate, TotalAmount,
       SUM(TotalAmount) OVER (ORDER BY OrderDate) AS RunningTotal
FROM Orders WHERE Status = 'Delivered';
```

14. **Percentage share per dept:**
```sql
SELECT DeptID, COUNT(*) AS Cnt,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS Pct
FROM Employees GROUP BY DeptID;
```

15. **First and last order per customer:**
```sql
SELECT CustomerID,
       MIN(OrderDate) AS FirstOrder,
       MAX(OrderDate) AS LastOrder,
       COUNT(*) AS TotalOrders
FROM Orders GROUP BY CustomerID;
```
