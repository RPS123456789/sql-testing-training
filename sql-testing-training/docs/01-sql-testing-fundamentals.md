# SECTION 1 - SQL TESTING FUNDAMENTALS

> Training module for Manual Testers transitioning to SQL Testing / Database Testing.
> Author: QA Training Team | Level: Beginner

---

## 1.1 What is SQL Testing?

**Definition:**
SQL Testing is the process of validating that the SQL queries, stored procedures, functions, triggers, views, and database objects used by an application return correct results and behave as per the business requirement.

A SQL Tester writes and executes SQL queries to verify that the data layer of an application is correct. The tester does NOT just check the UI - they go behind the screen and verify the data.

**Core principle:** "What you see on the screen must match what is stored in the database, and what is stored in the database must match what the business expected."

**What is tested:**
| What | Example |
|------|---------|
| Query correctness | Does `SELECT SUM(amount) FROM payments` return the right total? |
| Stored Procedures | Does `usp_GetEmployeeByDept(10)` return only IT employees? |
| Functions | Does `fn_CalculateTax(100, 18)` return 18.00? |
| Triggers | Does updating salary create an audit record? |
| Data Integrity | Are there duplicate customers? |
| Joins & relationships | Does the report join correctly? |

**Practical Example:**
A tester sees on the UI that "Total Sales = $12,340". As a SQL Tester, you verify:

```sql
SELECT SUM(TotalAmount) AS Total_Sales
FROM Orders
WHERE Status <> 'Cancelled';
```

If the query returns $12,340, the UI and DB match (PASS). If it returns $11,900, there is a defect.

---

## 1.2 What is Database Testing?

**Definition:**
Database Testing is the broader discipline of verifying the entire database layer: schema, tables, constraints, indexes, data, transactions, backup/restore, performance, security, and the SQL objects (queries, procedures, triggers) that operate on the data.

**Database testing can be broken into three main types:**

1. **Structural Testing** - Validates schema objects
   - Table and column existence
   - Data types and sizes
   - Constraints (PK, FK, unique, check, not null)
   - Default values
   - Indexes

2. **Functional Testing** - Validates business behavior
   - CRUD operations (Create, Read, Update, Delete)
   - Stored procedure results
   - Trigger behavior
   - Data transformation logic

3. **Non-Functional Testing** - Validates quality attributes
   - Performance (query execution time)
   - Load/concurrency testing
   - Security (permissions, SQL injection, data masking)
   - Data migration integrity

**Difference between UI testing and DB testing:**

| UI Testing | Database Testing |
|------------|------------------|
| Tests the front-end screens | Tests the data layer |
| Checks look, feel, behavior | Checks data correctness, integrity |
| Cannot detect data corruption | Detects wrong/missing/duplicate data |
| Only sees what the developer exposed | Sees the complete raw data |
| Cannot test data from other channels | Can test data inserted by API, batch jobs, ETL |

---

## 1.3 Difference between Functional Testing and SQL Testing

| Aspect | Functional Testing | SQL Testing |
|--------|--------------------|-------------|
| Focus | Application behavior / features | Data correctness & database objects |
| Interface | UI (screens, buttons, forms) | SQL queries against the DB |
| Scope | Business flows, navigation, usability | Queries, procedures, triggers, data integrity |
| Finds | UI bugs, flow defects | Data defects, logic defects in DB layer |
| Tools | Selenium, QTP/UFT, manual clicks | SQL clients (SSMS, Toad, MySQL Workbench, DBeaver) |
| When | After each build/feature | Backend validation, data migration, reports |
| Skill | Test case design, domain knowledge | SQL writing, database concepts |

**Example:**
- Functional tester: "Enter 5 in the quantity field, click Add to Cart, verify cart shows 5 items."
- SQL tester: "Verify the `OrderItems.Quantity = 5` was saved, `Products.StockQty` was reduced by 5, and `Orders.TotalAmount` = 5 x unit price."

Both are needed. The functional tester validates the flow; the SQL tester validates that the flow is backed by correct data.

---

## 1.4 Difference between SQL Testing and ETL Testing

| Aspect | SQL Testing | ETL Testing |
|--------|-------------|-------------|
| Scope | Application database (OLTP) | Data warehouse / data lake (OLAP) |
| Data volume | Small to medium | Large (millions of records) |
| Focus | CRUD operations, business logic | Data movement from source to target |
| Testing stages | Single database | Source -> Staging -> Transformation -> Target |
| Key validations | Constraints, joins, query output | Record counts, transformation rules, reconciliation |
| Tools | SQL clients | ETL tools (Informatica, SSIS, Talend), SQL, data comparison tools |
| Time horizon | Real-time transactions | Batch jobs (nightly, weekly) |
| Example | Verify order amount stored correctly | Verify nightly job moved 1.2M records correctly with 15% tax applied |

**When is SQL testing part of ETL testing?**
Almost always. ETL testers run SQL on source and target to validate that the transformation rules were applied correctly. A strong SQL tester has a natural path into ETL testing.

---

## 1.5 Why SQL Testing is Important?

1. **Data is the core asset** - Wrong data = wrong business decisions, financial loss, regulatory penalties.
2. **UI can hide bugs** - Data corruption is often invisible on screen but devastating in reports.
3. **Regulatory compliance** - Banking (SOX), Healthcare (HIPAA), Insurance (IRDA) require data accuracy and auditability.
4. **Reports & analytics depend on data** - A dashboard is only as good as the data behind it.
5. **Catches backend defects early** - Fixing data issues in production is 100x more expensive than in testing.
6. **Data migration & integration safety** - Moving from legacy to new systems must be validated.
7. **Security & privacy** - Ensures unauthorized data access is prevented and sensitive data is masked.
8. **High demand skill** - Companies actively recruit SQL testers because most defects originate in the data layer.

**Real-world impact example:**
A banking app showed "Balance: $500" on screen but the database had "Balance: $50" due to a rounding bug in the stored procedure. 400 customers were affected before SQL testing caught it. The defect was found because the tester compared UI balance to `Accounts.Balance`.

---

## 1.6 Roles and Responsibilities of SQL Tester

| Responsibility | Details |
|----------------|---------|
| Requirement Analysis | Understand business rules and data requirements |
| Test Data Preparation | Create/source valid, invalid, boundary test data |
| SQL Query Design | Write queries to validate data and business logic |
| Database Object Testing | Test stored procedures, functions, triggers, views |
| Data Integrity Testing | Verify PK/FK/unique/check/not-null constraints |
| Data Migration Testing | Validate data moved correctly between environments |
| ETL/Report Validation | Verify data warehouse loads and report output |
| Defect Reporting | Log data defects in Jira/ALM with SQL evidence |
| Documentation | Maintain test cases, traceability matrix, test data |
| Performance Validation | Check slow queries, indexes, execution plans |
| Collaboration | Work with developers, DBAs, and data analysts |

**Typical day of a SQL tester:**
1. Morning - check the latest build's database changes / new scripts.
2. Prepare or refresh test data for the environment.
3. Execute SQL test cases against new/updated procedures.
4. Execute regression SQL queries (counts, sums, joins).
5. Verify UI vs DB for the features under test.
6. Log defects with the failing query + expected vs actual output.
7. Retest fixed defects (regression).

---

## 1.7 SQL Testing Life Cycle

The life cycle follows a structured testing process:

```
Requirement Analysis
       |
       v
Test Planning & Strategy
       |
       v
Test Data Preparation
       |
       v
Test Case / Query Design
       |
       v
Test Execution
       |
       v
Defect Reporting & Tracking
       |
       v
Regression & Retesting
       |
       v
Test Sign-off & Closure
```

**Phase details:**

| Phase | Activities |
|-------|-----------|
| 1. Requirement Analysis | Study BRD/FRD, identify tables, data rules |
| 2. Test Planning | Define scope, environment, test data strategy, exit criteria |
| 3. Test Data Preparation | Create baseline data; store SQL data setup scripts |
| 4. Test Design | Write test cases + the exact SQL to validate each |
| 5. Test Execution | Run queries, capture actual results, compare to expected |
| 6. Defect Tracking | Log defects in Jira with SQL evidence and severity |
| 7. Regression | Re-run all validations after fixes/deployments |
| 8. Closure | Test summary report, sign-off, lessons learned |

---

## 1.8 Real-Time Project Workflow

In a typical agile project, the SQL tester works like this:

```
Sprint Planning -> Developer codes feature + writes SQL objects
        -> Developer deploys to SIT (System Integration Testing) environment
        -> Tester receives feature
        -> Tester reviews SQL scripts delivered by developer
        -> Tester prepares test data
        -> Tester executes functional (UI) + SQL (backend) test cases
        -> Defects logged -> Developer fixes -> Tester retests
        -> Data validation across environments (UAT -> Prod smoke)
```

**Concrete workflow example (Retail e-commerce order module):**

1. **Requirement:** "When a customer places an order, the order, order items, payment, and product stock must all update together."
2. **Developer delivers:** New tables + stored procedure `usp_PlaceOrder`.
3. **SQL Tester reviews:**
   - Schema: do all columns exist with correct types?
   - Are FK constraints present?
4. **Test data prep:** Create a test customer, products with known stock.
5. **Execute:** Place an order via UI, then run:

```sql
-- Validate order inserted
SELECT * FROM Orders WHERE CustomerID = 5001;
-- Validate order items
SELECT * FROM OrderItems WHERE OrderID = 9001;
-- Validate payment
SELECT * FROM Payments WHERE OrderID = 9001;
-- Validate stock reduced
SELECT ProductName, StockQty FROM Products WHERE ProductID = 101;
```

6. **Cross-validate:** UI total vs `Orders.TotalAmount`.
7. **Result:** If stock didn't reduce, log a defect: "Placing order does not decrement product stock."
8. **Retest after fix** and regression-test the payment flow.

---

## 1.9 Database Architecture Explanation

**Three-tier architecture in real projects:**

```
+----------------+       +----------------+       +----------------+
| Presentation   | <---> | Application    | <---> | Data Layer     |
| Layer          |       | Layer          |       | (Database)     |
| (UI screens)   |       | (APIs/Services)|       | (Tables/Procs) |
+----------------+       +----------------+       +----------------+
```

**Relational database core concepts a tester must know:**

| Concept | Explanation |
|---------|-------------|
| Table | Collection of rows (records) and columns (fields) |
| Row / Record | Single entry in a table |
| Column / Field | Single attribute of a record |
| Primary Key (PK) | Uniquely identifies each row; no NULLs |
| Foreign Key (FK) | Links a table to another table's PK; enforces referential integrity |
| Unique Key | Ensures all values in a column are distinct (allows one NULL in some DBs) |
| Check Constraint | Validates values against a condition |
| Not Null | Column must have a value |
| Index | Speeds up data retrieval (like a book index) |
| View | Virtual table - a saved SELECT statement |
| Stored Procedure | Reusable saved SQL block with input/output parameters |
| Trigger | Automatically runs on INSERT/UPDATE/DELETE events |
| Transaction | Group of operations that succeed or fail together (ACID) |
| Schema | Container of database objects (namespace) |
| Normalization | Design process to reduce redundancy (1NF, 2NF, 3NF) |

**ACID properties of transactions:**

| Property | Meaning | Tester implication |
|----------|---------|--------------------|
| Atomicity | All or nothing | Partial updates are a defect |
| Consistency | DB stays valid | Constraints always enforced |
| Isolation | Concurrent transactions don't interfere | Test with parallel sessions |
| Durability | Committed data survives | Data persists after restart |

**Database server architecture (SQL Server example):**
- Instance -> Databases -> Schemas -> Tables/Views/Procs/Functions/Triggers
- Data files (.mdf) + Log files (.ldf)
- Buffer pool / cache, execution plans, transaction log

**Tester tip:** Always know which environment you are connected to (Dev/SIT/UAT/Prod). Never run write operations on production without explicit permission.

---

## 1.10 Common Databases in Projects

### 1.10.1 SQL Server (Microsoft)

| Item | Detail |
|------|--------|
| Vendor | Microsoft |
| Type | Relational (RDBMS) |
| Language | T-SQL |
| Client tool | SQL Server Management Studio (SSMS) |
| Common in | Banking, insurance, enterprise applications (often with .NET) |
| Key features | Stored procedures, triggers, views, SSIS for ETL, Reporting Services (SSRS) |
| Syntax notes | `GETDATE()`, `TOP n`, `IDENTITY(1,1)`, `VARCHAR(n)`, `N'text'` for unicode, `SELECT ... FROM ... WITH (NOLOCK)` |

**Sample:**
```sql
SELECT TOP 5 FirstName, Salary FROM Employees ORDER BY Salary DESC;
SELECT GETDATE() AS Today;
```

### 1.10.2 Oracle

| Item | Detail |
|------|--------|
| Vendor | Oracle |
| Type | Relational (RDBMS) |
| Language | PL/SQL |
| Client tool | SQL Developer, Toad, SQL*Plus |
| Common in | Telecom, banking, government, large-scale enterprise |
| Key features | PL/SQL packages, materialized views, sequences, partitions, RAC |
| Syntax notes | `ROWNUM`, `SYSDATE`, `VARCHAR2(n)`, `NVL(col, 0)`, sequences (`NEXTVAL`), `FETCH FIRST n ROWS ONLY` (12c+) |

**Sample:**
```sql
SELECT * FROM employees WHERE ROWNUM <= 5 ORDER BY salary DESC;
SELECT NVL(commission_pct, 0) FROM employees;
```

### 1.10.3 MySQL

| Item | Detail |
|------|--------|
| Vendor | Oracle (open source) |
| Type | Relational (RDBMS) |
| Client tool | MySQL Workbench, command line |
| Common in | Web applications, e-commerce, startups, LAMP/MEAN stacks |
| Key features | InnoDB engine (transactions, FK), MyISAM (no FK), performance schema |
| Syntax notes | `LIMIT n`, `NOW()`, `AUTO_INCREMENT`, backticks for identifiers, `IFNULL()` |

**Sample:**
```sql
SELECT * FROM employees ORDER BY salary DESC LIMIT 5;
SELECT IFNULL(commission_pct, 0) FROM employees;
```

### 1.10.4 PostgreSQL

| Item | Detail |
|------|--------|
| Vendor | Open source |
| Type | Object-relational |
| Client tool | pgAdmin, DBeaver, psql |
| Common in | Modern web apps, analytics, fintech, startups |
| Key features | Strong data types (JSON, arrays), window functions, CTEs, extensions (PostGIS) |
| Syntax notes | `LIMIT n`, `NOW()`, `SERIAL`, `ILIKE`, `COALESCE()`, `DISTINCT ON` |

**Sample:**
```sql
SELECT * FROM employees ORDER BY salary DESC LIMIT 5;
SELECT COALESCE(commission_pct, 0) FROM employees;
```

### Comparison table

| Feature | SQL Server | Oracle | MySQL | PostgreSQL |
|---------|-----------|--------|-------|------------|
| Vendor | Microsoft | Oracle | Oracle (OSS) | PostgreSQL Global Dev Group |
| Query language | T-SQL | PL/SQL | SQL | PL/pgSQL |
| Limit rows | `TOP n` | `ROWNUM` / `FETCH FIRST` | `LIMIT n` | `LIMIT n` |
| Current date | `GETDATE()` | `SYSDATE` | `NOW()` | `NOW()` |
| Auto increment | `IDENTITY(1,1)` | Sequence | `AUTO_INCREMENT` | `SERIAL` |
| Null handling | `ISNULL()` | `NVL()` | `IFNULL()` | `COALESCE()` |
| String concat | `+` | `||` | `CONCAT()` | `||` |
| Transactions | Yes | Yes | InnoDB only | Yes |
| Licensing | Paid | Paid | Free/Paid (MySQL Enterprise) | Free |

**Tester guidance:**
- Learn one database deeply (start with SQL Server or MySQL - most common in QA jobs).
- Understand that ~80% of SQL is identical across all four. The remaining 20% is syntax differences in the table above.
- Interviewers ask: "Which database have you worked on?" Answer with the one you know, and mention the others you can adapt to quickly.

---

## 1.11 Setting Up Your Practice Environment

1. **Install a database:**
   - SQL Server Express (free) + SSMS, or
   - MySQL Community Server + MySQL Workbench, or
   - PostgreSQL + pgAdmin.
2. **Load the sample database** from `data/sample_database.sql` of this package.
3. **Open a query editor** and run your first validation:

```sql
SELECT COUNT(*) AS TotalEmployees FROM Employees;
```

**Expected output:**
```
TotalEmployees
--------------
25
```

4. **Create a personal test query library** - save every query you use for validation.

---

## Section 1 - Quick Interview Q&A

| Question | Answer |
|----------|--------|
| What is the difference between SQL testing and database testing? | SQL testing validates queries and DB objects; database testing is the broader discipline (structure, function, performance, security). |
| Why do we test the database when UI testing passes? | UI can display correct-looking data while the stored data is wrong; reports and other systems consume raw DB data. |
| What are the three types of database testing? | Structural, Functional, Non-functional (performance/security). |
| What is ACID? | Atomicity, Consistency, Isolation, Durability - guarantees of reliable transactions. |
| Name four databases used in projects. | SQL Server, Oracle, MySQL, PostgreSQL. |
| What does a SQL tester do daily? | Prepare data, run validation queries, test procs/triggers, verify UI vs DB, log defects, regression test. |
| Which is better to learn first for QA? | Start with SQL Server or MySQL; both are widely used and have free versions. |
