# SECTION 2 - COMPLETE SQL COMMANDS TRAINING

> Every command includes: Definition | Syntax | Sample table | Sample data | Example queries | Expected output | Interview questions

---

## 2.0 SQL Command Categories Overview

```
SQL
|
|-- DDL  (Data Definition Language)  - CREATE, ALTER, DROP, TRUNCATE, RENAME
|-- DML  (Data Manipulation Language)- INSERT, UPDATE, DELETE, MERGE
|-- DQL  (Data Query Language)       - SELECT
|-- TCL  (Transaction Control)       - COMMIT, ROLLBACK, SAVEPOINT
|-- DCL  (Data Control Language)     - GRANT, REVOKE
```

| Category | Purpose | Auto-commit? | Tester usage |
|----------|---------|--------------|--------------|
| DDL | Define/modify schema | Implicit commit in most DBs | Setup tables, verify schema |
| DML | Manipulate rows | Depends on session settings | Prepare data, test updates |
| DQL | Retrieve data | n/a | **The main testing tool** |
| TCL | Manage transactions | Explicit | Test rollback/commit behavior |
| DCL | Manage permissions | Implicit | Security testing |

**Golden rule for testers:** DDL and DML change data permanently. Before running on shared environments, confirm with your team. On test environments you can set an explicit `BEGIN TRANSACTION` to allow rollback:

```sql
BEGIN TRANSACTION;
UPDATE Employees SET Salary = Salary * 1.1;
SELECT * FROM Employees;
ROLLBACK TRANSACTION;   -- undo if not intended
```

---

## 2.1 DDL COMMANDS

### 2.1.1 CREATE

**Definition:** Creates a new database object - table, view, index, procedure, function, database.

**Syntax:**
```sql
-- Table
CREATE TABLE table_name (
    column1 datatype [constraints],
    column2 datatype [constraints],
    ...
    [table-level constraints]
);

-- Database
CREATE DATABASE database_name;

-- Index
CREATE INDEX idx_name ON table_name (column1, column2);

-- View
CREATE VIEW view_name AS SELECT ...;

-- Procedure
CREATE PROCEDURE proc_name @param datatype AS BEGIN ... END;
```

**Sample table:**
```sql
CREATE TABLE Products (
    ProductID   INT NOT NULL PRIMARY KEY,
    ProductName VARCHAR(100) NOT NULL,
    Category    VARCHAR(50),
    UnitPrice   DECIMAL(10,2) CHECK (UnitPrice >= 0),
    StockQty    INT DEFAULT 0,
    IsActive    CHAR(1) DEFAULT 'Y'
);
```

**Sample data:**
```sql
INSERT INTO Products VALUES
(101, 'Laptop Pro 15', 'Electronics', 1299.99, 150, 'Y'),
(102, 'Wireless Mouse', 'Electronics', 24.99, 800, 'Y');
```

**Example query:**
```sql
SELECT ProductID, ProductName, UnitPrice, StockQty FROM Products;
```

**Expected output:**
```
ProductID  ProductName        UnitPrice   StockQty
101        Laptop Pro 15      1299.99     150
102        Wireless Mouse     24.99       800
```

**Interview questions:**
1. What is the difference between CREATE and INSERT? - CREATE defines the object (DDL); INSERT adds data to a table (DML).
2. Can you create a table with the same name twice? - No, you get an error unless IF NOT EXISTS is used (supported in MySQL/PG) or you drop it first.
3. What constraints can you define at CREATE time? - PRIMARY KEY, FOREIGN KEY, UNIQUE, CHECK, NOT NULL, DEFAULT.

---

### 2.1.2 ALTER

**Definition:** Modifies the structure of an existing object - add/drop columns, change data types, add constraints.

**Syntax:**
```sql
ALTER TABLE table_name ADD column_name datatype;
ALTER TABLE table_name DROP COLUMN column_name;
ALTER TABLE table_name ALTER COLUMN column_name datatype;          -- SQL Server
ALTER TABLE table_name MODIFY COLUMN column_name datatype;         -- MySQL
ALTER TABLE table_name ALTER COLUMN column_name TYPE datatype;     -- PostgreSQL
ALTER TABLE table_name ADD CONSTRAINT constraint_name PRIMARY KEY (col);
ALTER TABLE table_name ADD CONSTRAINT fk_name FOREIGN KEY (col) REFERENCES other(col);
ALTER TABLE table_name RENAME COLUMN old_col TO new_col;
```

**Sample table:**
```sql
CREATE TABLE Customers (
    CustomerID INT NOT NULL,
    FullName   VARCHAR(50)
);
```

**Sample data:**
```sql
INSERT INTO Customers VALUES (5001, 'Alice Cooper');
```

**Example queries (each changes structure):**
```sql
-- Add a new column
ALTER TABLE Customers ADD Email VARCHAR(100);

-- Add NOT NULL to an existing column (must be empty/NULL-free first)
ALTER TABLE Customers ALTER COLUMN CustomerID INT NOT NULL;

-- Add primary key
ALTER TABLE Customers ADD CONSTRAINT pk_customers PRIMARY KEY (CustomerID);

-- Add a check constraint
ALTER TABLE Customers ADD CONSTRAINT chk_name CHECK (FullName IS NOT NULL);

-- Add a default
ALTER TABLE Customers ADD CONSTRAINT df_city DEFAULT 'New York' FOR City;
```

**Verify after ALTER:**
```sql
-- View the schema of the table
EXEC sp_help 'Customers';              -- SQL Server
DESC Customers;                        -- MySQL
\d Customers                           -- PostgreSQL
```

**Expected output (schema shows):** CustomerID (INT, PK), FullName (VARCHAR 50), Email (VARCHAR 100), City (VARCHAR with default 'New York').

**Interview questions:**
1. Can ALTER TABLE add a NOT NULL column to a table with existing rows? - Not directly with data present unless you provide a DEFAULT value.
2. What is the difference between ALTER and UPDATE? - ALTER changes structure (DDL); UPDATE changes data (DML).
3. How do you rename a column? - `ALTER TABLE ... RENAME COLUMN old TO new;` (PostgreSQL) / `EXEC sp_rename` (SQL Server) / `CHANGE` (MySQL).

---

### 2.1.3 DROP

**Definition:** Permanently deletes an object (table, view, database, index) from the database. Cannot be rolled back (in most DBs).

**Syntax:**
```sql
DROP TABLE table_name;
DROP VIEW view_name;
DROP DATABASE database_name;
DROP INDEX index_name ON table_name;   -- SQL Server / MySQL
DROP INDEX index_name;                 -- PostgreSQL
DROP PROCEDURE proc_name;
```

**Sample table:**
```sql
CREATE TABLE Temp_Backup AS SELECT * FROM Products;   -- temporary copy
```

**Example query:**
```sql
DROP TABLE Temp_Backup;
```

**Verify:**
```sql
SELECT * FROM Temp_Backup;
-- ERROR: Invalid object name 'Temp_Backup'.
```

**Expected output:** Error message because the object no longer exists.

**Interview questions:**
1. Difference between DROP and TRUNCATE? - DROP removes the table structure + data permanently; TRUNCATE removes all rows but keeps the table structure.
2. Can you recover a dropped table? - Not by default; requires backup/restore or recycle bin (Oracle).
3. Is DROP a DDL or DML command? - DDL.

**Tester warning:** Never DROP objects on shared/UAT environments without written approval. Use DROP only on your own test schema or after taking a backup.

---

### 2.1.4 TRUNCATE

**Definition:** Removes all rows from a table but keeps the table structure, constraints, and indexes. Fast operation because it does not log individual row deletions. Cannot be used with WHERE.

**Syntax:**
```sql
TRUNCATE TABLE table_name;
```

**Sample table:**
```sql
CREATE TABLE Staging_Customers (CustomerID INT, FullName VARCHAR(50));
INSERT INTO Staging_Customers VALUES (1,'A'),(2,'B'),(3,'C');
SELECT COUNT(*) FROM Staging_Customers;  -- 3
```

**Example query:**
```sql
TRUNCATE TABLE Staging_Customers;
```

**Expected output:**
```
Command completed successfully.
SELECT COUNT(*) FROM Staging_Customers;   -- 0
```

**Difference table:**

| Attribute | DELETE | TRUNCATE |
|-----------|--------|----------|
| Category | DML | DDL |
| WHERE clause | Allowed | Not allowed |
| Speed | Slow (row by row + log) | Fast (deallocates pages) |
| Rollback | Possible within transaction | Possible only in transaction-aware DBs (SQL Server/PG yes, MySQL InnoDB yes) |
| Triggers | Fires row triggers | Does not fire triggers (in most DBs) |
| Identity/sequence | Continues | Resets (SQL Server) |
| Table structure | Retained | Retained |
| Locks | Row/page locks | Table lock (SchemaModification) |

**Interview questions:**
1. Why is TRUNCATE faster than DELETE? - It deallocates whole data pages in one operation instead of logging/removing each row.
2. Can we TRUNCATE a table referenced by a foreign key? - No in SQL Server/MySQL if FK references it; you must delete child rows first or disable the constraint.
3. What happens to auto-increment after TRUNCATE? - It resets to the seed value (SQL Server).

---

### 2.1.5 RENAME

**Definition:** Changes the name of an existing database object (table, column, database).

**Syntax (varies by DB):**
```sql
-- SQL Server (sp_rename)
EXEC sp_rename 'old_table', 'new_table';
EXEC sp_rename 'table.old_col', 'new_col', 'COLUMN';

-- MySQL
RENAME TABLE old_table TO new_table;
ALTER TABLE table_name RENAME COLUMN old_col TO new_col;

-- PostgreSQL
ALTER TABLE old_table RENAME TO new_table;
ALTER TABLE table_name RENAME COLUMN old_col TO new_col;

-- Oracle
ALTER TABLE old_table RENAME TO new_table;
ALTER TABLE table_name RENAME COLUMN old_col TO new_col;
```

**Sample table:**
```sql
CREATE TABLE CustomerData (CustomerID INT, Name VARCHAR(50));
```

**Example query:**
```sql
-- SQL Server
EXEC sp_rename 'CustomerData', 'Customers_Master';

-- MySQL / PG / Oracle
ALTER TABLE CustomerData RENAME TO Customers_Master;
```

**Verify:**
```sql
SELECT * FROM Customers_Master;   -- works
SELECT * FROM CustomerData;       -- error: invalid object name
```

**Expected output:** Old name invalid, new name valid.

**Interview questions:**
1. What happens to dependent objects (views/procedures) when you rename a table? - They may break; they reference the old name. You must update dependent object definitions.
2. RENAME is DDL or DML? - DDL.

---

## 2.2 DML COMMANDS

### 2.2.1 INSERT

**Definition:** Adds new rows to a table. Can insert a single row, multiple rows, or rows selected from another table.

**Syntax:**
```sql
-- Single row
INSERT INTO table_name (col1, col2) VALUES (val1, val2);

-- Multiple rows (SQL Server 2008+ / MySQL / PG / Oracle)
INSERT INTO table_name (col1, col2) VALUES
(val1a, val2a),
(val1b, val2b);

-- Insert from another table
INSERT INTO table_name (col1, col2)
SELECT col1, col2 FROM source_table WHERE condition;
```

**Sample table:**
```sql
CREATE TABLE Departments (
    DeptID   INT NOT NULL PRIMARY KEY,
    DeptName VARCHAR(50) NOT NULL,
    Budget   DECIMAL(12,2)
);
```

**Sample data:**
```sql
-- Single row
INSERT INTO Departments (DeptID, DeptName, Budget) VALUES (10, 'IT', 500000.00);

-- Multiple rows
INSERT INTO Departments (DeptID, DeptName, Budget) VALUES
(20, 'HR', 200000.00),
(30, 'Finance', 400000.00);

-- Insert by selecting (copying from a backup table)
INSERT INTO Departments (DeptID, DeptName, Budget)
SELECT DeptID, DeptName, Budget FROM Departments_Backup WHERE DeptID > 30;
```

**Example query:**
```sql
SELECT * FROM Departments ORDER BY DeptID;
```

**Expected output:**
```
DeptID  DeptName    Budget
10      IT          500000.00
20      HR          200000.00
30      Finance     400000.00
...
```

**Interview questions:**
1. What happens if you omit a NOT NULL column in INSERT? - Error: cannot insert NULL into the NOT NULL column.
2. What is the difference between INSERT and INSERT INTO ... SELECT? - INSERT adds literal values; INSERT...SELECT copies data from another table/query.
3. What is SELECT INTO? - Creates a new table with the result set (SQL Server). `INSERT INTO ... SELECT` inserts into an existing table.

**Tester use case:** Data setup scripts for test environments.

---

### 2.2.2 UPDATE

**Definition:** Modifies existing rows. Always use WHERE; without WHERE it updates ALL rows.

**Syntax:**
```sql
UPDATE table_name
SET column1 = value1, column2 = value2
WHERE condition;
```

**Sample table:**
```sql
CREATE TABLE Products (ProductID INT PRIMARY KEY, ProductName VARCHAR(50), UnitPrice DECIMAL(10,2), StockQty INT);
INSERT INTO Products VALUES
(101, 'Laptop', 1299.99, 150),
(102, 'Mouse',  24.99, 800),
(103, 'Keyboard', 89.99, 300);
```

**Example queries:**
```sql
-- Update single column for one row
UPDATE Products SET UnitPrice = 1349.99 WHERE ProductID = 101;

-- Update multiple columns
UPDATE Products
SET UnitPrice = UnitPrice * 1.05, StockQty = StockQty + 10
WHERE Category = 'Electronics';

-- Update using a subquery (set price = average price)
UPDATE Products
SET UnitPrice = (SELECT AVG(UnitPrice) FROM Products)
WHERE ProductID = 103;
```

**Example query to verify:**
```sql
SELECT ProductID, ProductName, UnitPrice, StockQty FROM Products ORDER BY ProductID;
```

**Expected output (after first UPDATE):**
```
ProductID  ProductName    UnitPrice   StockQty
101        Laptop         1349.99     150
102        Mouse          24.99       800
103        Keyboard       89.99       300
```

**Interview questions:**
1. What happens if you run UPDATE without WHERE? - Every row is updated.
2. Can you use a subquery in UPDATE SET? - Yes.
3. How do you avoid updating wrong rows? - Always SELECT first with the same WHERE, verify the row count, then UPDATE within a transaction.

**Tester use case:** Simulate changes (price hikes, promotions) then verify UI reflects them.

---

### 2.2.3 DELETE

**Definition:** Removes rows from a table based on a condition. DML - can be rolled back within a transaction.

**Syntax:**
```sql
DELETE FROM table_name WHERE condition;
DELETE FROM table_name;   -- deletes all rows (but slower than TRUNCATE)
```

**Sample table:**
```sql
CREATE TABLE Customers (CustomerID INT PRIMARY KEY, FullName VARCHAR(50), IsActive CHAR(1));
INSERT INTO Customers VALUES
(5001,'Alice Cooper','Y'),
(5002,'Bob Marley','Y'),
(5003,'Charlie Brown','N');
```

**Example queries:**
```sql
-- Delete a single record
DELETE FROM Customers WHERE CustomerID = 5003;

-- Delete records matching a condition
DELETE FROM Customers WHERE IsActive = 'N';

-- Delete with subquery (inactive customers who have no orders)
DELETE FROM Customers
WHERE CustomerID NOT IN (SELECT DISTINCT CustomerID FROM Orders);
```

**Verify:**
```sql
SELECT * FROM Customers;
```

**Expected output (after both deletes):**
```
CustomerID  FullName      IsActive
5001        Alice Cooper  Y
5002        Bob Marley    Y
```

**Interview questions:**
1. Difference between DELETE and TRUNCATE? - DELETE is DML (row by row, can rollback, fires triggers, supports WHERE); TRUNCATE is DDL (all rows, no WHERE, faster, resets identity).
2. Can you DELETE rows from a parent table that has child records? - Only if ON DELETE CASCADE is defined, or you delete children first, else FK violation.
3. What is ON DELETE CASCADE? - Deleting a parent row automatically deletes child rows.

**Tester use case:** Clean test data, simulate customer deactivation and verify referential behavior.

---

### 2.2.4 MERGE

**Definition:** Combines INSERT, UPDATE, and DELETE in one statement based on a source vs target comparison (UPSERT). Commonly used in ETL and data synchronization.

**Syntax (SQL Server):**
```sql
MERGE target_table AS T
USING source_table AS S
ON T.key = S.key
WHEN MATCHED THEN
    UPDATE SET T.col = S.col
WHEN NOT MATCHED BY TARGET THEN
    INSERT (key, col) VALUES (S.key, S.col)
WHEN NOT MATCHED BY SOURCE THEN
    DELETE;
```

**Sample tables:**
```sql
CREATE TABLE Target_Products (ProductID INT PRIMARY KEY, ProductName VARCHAR(50), UnitPrice DECIMAL(10,2));
INSERT INTO Target_Products VALUES (101,'Laptop',1299.99),(102,'Mouse',24.99);

CREATE TABLE Source_Products (ProductID INT PRIMARY KEY, ProductName VARCHAR(50), UnitPrice DECIMAL(10,2));
INSERT INTO Source_Products VALUES
(101,'Laptop Pro 15',1399.99),   -- exists -> update
(102,'Mouse',24.99),              -- exists, no change
(103,'Keyboard',89.99);           -- new -> insert
```

**Example query:**
```sql
MERGE Target_Products AS T
USING Source_Products AS S
ON T.ProductID = S.ProductID
WHEN MATCHED AND (T.ProductName <> S.ProductName OR T.UnitPrice <> S.UnitPrice) THEN
    UPDATE SET T.ProductName = S.ProductName, T.UnitPrice = S.UnitPrice
WHEN NOT MATCHED BY TARGET THEN
    INSERT (ProductID, ProductName, UnitPrice) VALUES (S.ProductID, S.ProductName, S.UnitPrice);
```

**Verify:**
```sql
SELECT * FROM Target_Products ORDER BY ProductID;
```

**Expected output:**
```
ProductID  ProductName     UnitPrice
101        Laptop Pro 15   1399.99   <- updated
102        Mouse           24.99     <- unchanged
103        Keyboard        89.99     <- inserted
```

**Interview questions:**
1. What is MERGE also called? - UPSERT (update or insert).
2. When is MERGE used? - Data synchronization, ETL incremental loads, SCD (slowly changing dimensions).
3. What error does MERGE throw if duplicates exist? - "The MERGE statement attempted to UPDATE or DELETE the same row more than once" - source must be unique on the join key.
4. MERGE is DML or DDL? - DML.

**Tester use case:** Verify incremental ETL loads correctly update/insert/delete the target.

---

## 2.3 DQL COMMAND - SELECT

**Definition:** Retrieves data from one or more tables. The most important command for a tester - your primary validation tool.

**Syntax:**
```sql
SELECT [DISTINCT] column1, column2, [aggregate] 
FROM table1
[JOIN table2 ON condition]
[WHERE condition]
[GROUP BY column]
[HAVING condition]
[ORDER BY column [ASC|DESC]]
[LIMIT n];          -- MySQL/PG (SQL Server uses TOP, Oracle uses ROWNUM/FETCH)
```

**Sample table:**
```sql
CREATE TABLE Employees (EmployeeID INT PRIMARY KEY, FirstName VARCHAR(50), Salary DECIMAL(10,2), DeptID INT);
INSERT INTO Employees VALUES
(1001,'John',95000,10),
(1002,'Mary',85000,10),
(1003,'James',65000,20),
(1004,'Linda',72000,30);
```

**Example queries:**
```sql
-- All columns, all rows
SELECT * FROM Employees;

-- Selected columns with filter
SELECT FirstName, Salary FROM Employees WHERE DeptID = 10;

-- Filter + sort
SELECT FirstName, Salary FROM Employees WHERE Salary > 70000 ORDER BY Salary DESC;

-- Aggregate
SELECT DeptID, COUNT(*) AS EmpCount, AVG(Salary) AS AvgSalary
FROM Employees GROUP BY DeptID;
```

**Expected outputs:**
```
-- Query 3
FirstName  Salary
John       95000.00
Mary       85000.00
Linda      72000.00

-- Query 4
DeptID  EmpCount  AvgSalary
10      2         90000.00
20      1         65000.00
30      1         72000.00
```

**Interview questions:**
1. Execution order of SELECT statement? - FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY -> LIMIT.
2. What is the difference between WHERE and HAVING? - WHERE filters rows before aggregation; HAVING filters groups after aggregation.
3. What is the difference between `SELECT *` and `SELECT columns`? - `*` returns all columns (slower, fragile); explicit columns are faster and clearer.

---

## 2.4 TCL COMMANDS

### 2.4.1 COMMIT

**Definition:** Permanently saves all changes made in the current transaction to the database. After COMMIT, changes cannot be rolled back.

**Syntax:**
```sql
BEGIN TRANSACTION;
...DML statements...
COMMIT;   -- or COMMIT TRANSACTION; / COMMIT WORK;
```

**Sample:**
```sql
BEGIN TRANSACTION;
UPDATE Accounts SET Balance = Balance - 500 WHERE AccountID = 1;
UPDATE Accounts SET Balance = Balance + 500 WHERE AccountID = 3;
COMMIT;
```

**Verify:**
```sql
SELECT AccountID, Balance FROM Accounts WHERE AccountID IN (1,3);
```

**Expected output:** Balances permanently changed (Account1 reduced, Account3 increased).

**Interview questions:**
1. Can you ROLLBACK after COMMIT? - No.
2. What is implicit commit? - Some statements (DDL in most DBs) commit automatically.

---

### 2.4.2 ROLLBACK

**Definition:** Undoes all changes made since the last COMMIT or BEGIN TRANSACTION. Restores the database to the state at the start of the transaction.

**Syntax:**
```sql
BEGIN TRANSACTION;
...DML statements...
ROLLBACK;   -- or ROLLBACK TRANSACTION;
```

**Sample:**
```sql
BEGIN TRANSACTION;
DELETE FROM Customers WHERE CustomerID = 5005;
SELECT COUNT(*) FROM Customers;     -- shows reduced count
ROLLBACK;
SELECT COUNT(*) FROM Customers;     -- back to original count
```

**Expected output:**
```
Before rollback count: 19 (if originally 20)
After rollback count:  20
```

**Interview questions:**
1. When would a tester use ROLLBACK? - After running UPDATE/DELETE test data to keep environment clean.
2. What happens if the system crashes before COMMIT? - All uncommitted changes are rolled back automatically (Durability + Atomicity).

---

### 2.4.3 SAVEPOINT

**Definition:** A marker within a transaction that lets you roll back only to that point instead of the entire transaction. Useful in long, multi-step transactions.

**Syntax (SQL Server: SAVE TRANSACTION; Oracle/MySQL/PG: SAVEPOINT):**
```sql
BEGIN TRANSACTION;
UPDATE Accounts SET Balance = Balance - 100 WHERE AccountID = 1;
SAVE TRANSACTION sp_after_deduction;     -- SQL Server
UPDATE Accounts SET Balance = Balance - 50 WHERE AccountID = 1;
ROLLBACK TRANSACTION sp_after_deduction; -- undo only the second update
COMMIT;                                   -- first update stays
```

**Sample sequence:**
```sql
BEGIN TRANSACTION;
INSERT INTO Logs (Msg) VALUES ('Step 1');
SAVE TRANSACTION step1;
INSERT INTO Logs (Msg) VALUES ('Step 2 - faulty');
ROLLBACK TRANSACTION step1;    -- removes 'Step 2 - faulty', keeps 'Step 1'
COMMIT;
```

**Interview questions:**
1. What is the benefit of SAVEPOINT? - Partial rollback; you don't lose the whole transaction.
2. Difference between ROLLBACK and ROLLBACK TO SAVEPOINT? - ROLLBACK undoes the entire transaction; ROLLBACK TO SAVEPOINT undoes only the changes after the savepoint.

**Tester use case:** Verify that failed steps within a transaction do not affect previously saved steps.

---

## 2.5 DCL COMMANDS

### 2.5.1 GRANT

**Definition:** Gives permissions to a database user/role to perform operations (SELECT, INSERT, UPDATE, DELETE, EXECUTE, etc.).

**Syntax:**
```sql
GRANT permission ON object TO user_or_role;
GRANT SELECT ON Employees TO test_user;
GRANT SELECT, INSERT, UPDATE ON Employees TO dev_user;
GRANT EXECUTE ON usp_GetEmployeeByDept TO report_reader;
GRANT ALL PRIVILEGES ON DatabaseName.* TO 'app_user'@'localhost';
```

**Sample:**
```sql
CREATE LOGIN qa_user WITH PASSWORD = 'P@ssw0rd123';
CREATE USER qa_user FOR LOGIN qa_user;
GRANT SELECT ON Employees TO qa_user;
GRANT SELECT ON Departments TO qa_user;
```

**Verify:**
```sql
-- Check effective permissions
-- SQL Server:
EXEC sp_helprotect 'Employees';
-- PostgreSQL:
SELECT * FROM information_schema.role_table_grants WHERE table_name='employees';
```

**Interview questions:**
1. What is the difference between GRANT and REVOKE? - GRANT gives rights; REVOKE removes them.
2. What is the principle of least privilege? - Users get only the minimum permissions needed.

### 2.5.2 REVOKE

**Definition:** Removes previously granted permissions from a user or role.

**Syntax:**
```sql
REVOKE permission ON object FROM user_or_role;
REVOKE SELECT ON Employees FROM qa_user;
```

**Sample:**
```sql
REVOKE SELECT ON Employees FROM qa_user;
```

**Verify (expect error when qa_user tries to read):**
```sql
-- Login as qa_user and run:
SELECT * FROM Employees;
-- ERROR: The SELECT permission was denied on the object 'Employees'.
```

**Interview questions:**
1. What is the difference between REVOKE and DENY (SQL Server)? - REVOKE removes a granted right; DENY explicitly forbids access and takes precedence over GRANT.
2. Can a REVOKEd user still access the object? - No, unless they have rights via a role that still holds the permission.

**Tester use case:** Security testing - verify unauthorized users cannot read/write sensitive data.

---

## 2.6 Section Summary - Cheat Sheet

| Command | Category | Purpose | Rollback possible? |
|---------|----------|---------|--------------------|
| CREATE | DDL | Create object | No |
| ALTER | DDL | Modify structure | No |
| DROP | DDL | Delete object | No |
| TRUNCATE | DDL | Delete all rows | Sometimes (in txn) |
| RENAME | DDL | Rename object | No |
| INSERT | DML | Add rows | Yes (in txn) |
| UPDATE | DML | Modify rows | Yes (in txn) |
| DELETE | DML | Remove rows | Yes (in txn) |
| MERGE | DML | UPSERT | Yes (in txn) |
| SELECT | DQL | Retrieve data | n/a |
| COMMIT | TCL | Save transaction | n/a |
| ROLLBACK | TCL | Undo transaction | n/a |
| SAVEPOINT | TCL | Partial rollback point | n/a |
| GRANT | DCL | Give permissions | No |
| REVOKE | DCL | Remove permissions | No |
