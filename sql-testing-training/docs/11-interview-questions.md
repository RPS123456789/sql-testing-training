# SECTION 11 - SQL INTERVIEW PREPARATION

> Complete interview bank: 100 Beginner + 100 Intermediate + 100 Advanced + 100 SQL Testing questions (all with answers). The full 400-question bank is in the Excel workbook (Sheet7). This document contains the curated high-yield questions with detailed answers, plus STAR-format answers and interview strategy.

---

## 11.1 STAR METHOD FOR INTERVIEWS

Use STAR to answer experience-based questions:

| Letter | Meaning | Example fragment |
|--------|---------|------------------|
| S | Situation | "In our retail project, checkout had frequent revenue discrepancies..." |
| T | Task | "...I was responsible for validating order totals end to end." |
| A | Action | "...I wrote a reconciliation query joining Orders and OrderItems, compared UI totals to DB..." |
| R | Result | "...caught a $500/order discount bug before release; it went to production clean." |

---

## 11.2 BEGINNER SQL INTERVIEW QUESTIONS (curated 30 of 100)

**Q1. What is SQL?**
SQL (Structured Query Language) is a standard language used to store, manipulate, and retrieve data in relational databases. It includes DDL, DML, DQL, TCL, and DCL.

**Q2. What is the difference between SQL and MySQL?**
SQL is the query language; MySQL is a database system that implements SQL. Other systems: SQL Server, Oracle, PostgreSQL.

**Q3. What are the different types of SQL commands?**
DDL (CREATE, ALTER, DROP, TRUNCATE, RENAME), DML (INSERT, UPDATE, DELETE, MERGE), DQL (SELECT), TCL (COMMIT, ROLLBACK, SAVEPOINT), DCL (GRANT, REVOKE).

**Q4. Difference between DDL and DML?**
DDL defines/manages the structure (CREATE/ALTER/DROP); DML manipulates data within tables (INSERT/UPDATE/DELETE).

**Q5. What is a Primary Key?**
A column (or combination) that uniquely identifies each row. It is NOT NULL and unique.

**Q6. What is a Foreign Key?**
A column that references the Primary Key of another table, enforcing referential integrity.

**Q7. What is the difference between UNIQUE and PRIMARY KEY?**
Both enforce uniqueness; PK also implies NOT NULL and there is only one PK per table, while multiple UNIQUE columns are allowed (UNIQUE permits one NULL in most DBs).

**Q8. What is a NULL value?**
NULL means unknown/absent value, not zero or empty string. Comparisons use IS NULL, not `= NULL`.

**Q9. What is the difference between WHERE and HAVING?**
WHERE filters rows before aggregation; HAVING filters groups after aggregation. HAVING can use aggregate functions.

**Q10. What is the difference between DELETE, TRUNCATE, and DROP?**
DELETE removes rows (DML, rollback-able, WHERE allowed, fires triggers); TRUNCATE removes all rows (DDL, faster, no WHERE, resets identity); DROP removes the table structure entirely.

**Q11. What is the difference between INNER JOIN and LEFT JOIN?**
INNER returns only matching rows in both tables; LEFT returns all rows from the left table plus matching rows from the right (NULLs where no match).

**Q12. What is the default sort order in ORDER BY?**
ASCENDING. Use DESC for descending.

**Q13. What is the difference between COUNT(*) and COUNT(column)?**
COUNT(*) counts all rows; COUNT(column) counts only non-NULL values of that column.

**Q14. What is a VIEW?**
A virtual table based on a saved SELECT statement. It does not store data (except materialized/indexed views).

**Q15. What is an INDEX?**
A database object that speeds up data retrieval, similar to a book index. Types: clustered, non-clustered, unique, composite.

**Q16. What is the difference between clustered and non-clustered index?**
Clustered index determines physical order of rows (one per table); non-clustered is a separate structure pointing to rows (many allowed).

**Q17. What is a transaction?**
A group of operations executed as a single unit, following ACID properties.

**Q18. What is ACID?**
Atomicity, Consistency, Isolation, Durability - guarantees reliable transaction processing.

**Q19. What is the difference between COMMIT and ROLLBACK?**
COMMIT permanently saves the transaction; ROLLBACK undoes it.

**Q20. What is a SAVEPOINT?**
A marker inside a transaction enabling partial rollback to that point.

**Q21. What is the difference between CHAR and VARCHAR?**
CHAR is fixed length (pads with spaces); VARCHAR is variable length (stores only actual length).

**Q22. What is the difference between VARCHAR and NVARCHAR?**
NVARCHAR stores Unicode (2 bytes/char) supporting multiple languages; VARCHAR stores ASCII/single-byte.

**Q23. What does DISTINCT do?**
Removes duplicate rows from the result set.

**Q24. What is the difference between IN and BETWEEN?**
IN checks membership in a value list; BETWEEN checks an inclusive range (>= and <=).

**Q25. What does LIKE '%...' do?**
Pattern matching. `%` matches any number of characters; `_` matches a single character.

**Q26. What is a database schema?**
A logical container/namespace of database objects (tables, views, procedures) owned by a user.

**Q27. What is normalization?**
Designing tables to reduce redundancy and dependency by dividing into related tables (1NF, 2NF, 3NF, BCNF).

**Q28. What is a subquery?**
A query nested inside another query (in SELECT, FROM, WHERE, HAVING).

**Q29. What is an alias?**
A temporary name given to a table or column in a query (e.g., `SELECT e.FirstName FROM Employees e`).

**Q30. What is the difference between UNION and UNION ALL?**
UNION removes duplicates; UNION ALL keeps all rows including duplicates (and is faster).

---

## 11.3 INTERMEDIATE SQL INTERVIEW QUESTIONS (curated 30 of 100)

**Q31. Write a query to find the second highest salary.**
```sql
SELECT MAX(Salary) FROM Employees WHERE Salary < (SELECT MAX(Salary) FROM Employees);
```

**Q32. What is a correlated subquery?**
A subquery that references columns of the outer query and re-executes for each outer row.

**Q33. Difference between correlated and non-correlated subquery?**
Correlated runs per outer row and references outer columns; non-correlated runs once and is independent.

**Q34. What is a CTE?**
A Common Table Expression - a temporary named result set defined with WITH, usable within a single query for readability and reuse.

**Q35. What is a recursive CTE?**
A CTE that references itself (anchor member + UNION ALL + recursive member) to traverse hierarchical data like org charts.

**Q36. What is the difference between RANK, DENSE_RANK, and ROW_NUMBER?**
ROW_NUMBER gives unique sequential numbers; RANK leaves gaps on ties; DENSE_RANK gives no gaps on ties.

**Q37. What is a window function? Give an example.**
A function computing across a set of rows related to the current row (OVER PARTITION BY ORDER BY), without collapsing rows. Example: `SUM(sales) OVER (PARTITION BY region ORDER BY date)`.

**Q38. What is the difference between LEAD and LAG?**
LAG accesses the previous row's value; LEAD accesses the next row's value relative to the current row.

**Q39. What is a self join?**
Joining a table with itself, typically for hierarchical relationships (employee-manager).

**Q40. What is a cross join?**
The Cartesian product of two tables (every row of A matched with every row of B).

**Q41. How do you find duplicate records?**
```sql
SELECT col, COUNT(*) FROM table GROUP BY col HAVING COUNT(*) > 1;
```

**Q42. How do you delete duplicate records keeping one?**
```sql
DELETE FROM table WHERE id NOT IN (
    SELECT MIN(id) FROM table GROUP BY duplicate_col
);
```

**Q43. What is the execution order of a query?**
FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY -> LIMIT.

**Q44. What is COALESCE?**
A function returning the first non-NULL value from a list of arguments.

**Q45. What is NULLIF?**
Returns NULL when two arguments are equal, otherwise the first argument.

**Q46. What is the difference between UNION and JOIN?**
UNION stacks rows vertically (combines result sets); JOIN combines columns horizontally (matches rows).

**Q47. What is an inner vs outer join?**
Inner returns matching rows only; outer (LEFT/RIGHT/FULL) also includes non-matching rows with NULLs.

**Q48. How do you convert data types?**
CAST(col AS INT), CONVERT (SQL Server), or :: (PostgreSQL).

**Q49. What is a derived table?**
A subquery in the FROM clause acting as a temporary table for the query.

**Q50. What is the difference between HAVING and WHERE with GROUP BY?**
WHERE filters before grouping (cannot use aggregates); HAVING filters after grouping (can use aggregates).

**Q51. What is the difference between GROUP BY and DISTINCT?**
Both can deduplicate; GROUP BY also allows aggregation per group.

**Q52. What is a candidate key?**
A column or set of columns that could serve as a primary key (unique + minimal).

**Q53. What is a super key?**
A set of columns that uniquely identifies a row (a superset of a candidate key).

**Q54. What is a composite primary key?**
A primary key made of two or more columns.

**Q55. What is the difference between TRUNCATE and DELETE regarding identity?**
TRUNCATE resets the identity/auto-increment value; DELETE does not (in SQL Server).

**Q56. What are the isolation levels?**
READ UNCOMMITTED, READ COMMITTED, REPEATABLE READ, SERIALIZABLE (and SNAPSHOT).

**Q57. What is a dirty read?**
Reading uncommitted data from another transaction - possible at READ UNCOMMITTED isolation.

**Q58. What is a phantom read?**
A row set changes between two reads in a transaction (new rows appear) - possible at READ COMMITTED/REPEATABLE READ.

**Q59. What is a deadlock?**
Two transactions each holding a resource the other needs, causing them to wait forever; one is rolled back.

**Q60. How do you prevent deadlocks?**
Access resources in a consistent order, use short transactions, proper indexing, and lock hints where needed.

---

## 11.4 ADVANCED SQL INTERVIEW QUESTIONS (curated 30 of 100)

**Q61. What is an execution plan?**
The step-by-step plan the query optimizer generates to execute a query - reveals table scans, index usage, joins, and cost.

**Q62. How do you read an execution plan?**
Look for: index seeks vs scans, key lookups, table spools, join operators, and estimated vs actual rows.

**Q63. What is a covering index?**
An index that contains all columns needed by the query, so no table lookup is required.

**Q64. What is an index seek vs index scan?**
Seek: efficient, uses index to jump to matching rows. Scan: reads all index/data pages - slower, suggests missing index.

**Q65. What is a query hint?**
A directive forcing the optimizer (e.g., FORCESEEK, NOLOCK, RECOMPILE) - used cautiously in production.

**Q66. What is the difference between a fact table and a dimension table?**
Fact stores measurable events/transactions; dimension stores descriptive attributes (customer, product, time).

**Q67. What is a star schema?**
A warehouse design with a central fact table joined to surrounding dimension tables.

**Q68. What is a snowflake schema?**
A star schema where dimensions are further normalized into multiple related tables.

**Q69. What are slowly changing dimensions (SCD)?**
Strategies for tracking changes in dimension data: Type 1 (overwrite), Type 2 (add history rows), Type 3 (track previous value).

**Q70. What is an ETL pipeline?**
Extract, Transform, Load - the process moving data from source systems into a data warehouse.

**Q71. What is data lineage?**
Tracking the origin, movement, and transformation of data from source to target.

**Q72. What is the difference between OLTP and OLAP?**
OLTP: transactional, real-time, normalized, high concurrency. OLAP: analytical, historical, denormalized, aggregate-heavy.

**Q73. What is a materialized view?**
A view whose result set is physically stored and refreshed periodically for performance.

**Q74. What is the difference between clustered index and heap table?**
A clustered index orders rows physically; a heap has no clustered index (rows stored without order).

**Q75. What is fragmentation?**
Index/data pages becoming disorganized over time, degrading performance; fixed with REORGANIZE/REBUILD.

**Q76. What is a query plan cache?**
The optimizer's cache of execution plans reused for identical queries to save compilation cost.

**Q77. What is parameter sniffing?**
The optimizer creates a plan based on the first parameter values seen; can be suboptimal for other values.

**Q78. What is a temp table vs table variable?**
Temp tables are physically stored, indexable, and visible to subprocedures; table variables are in-memory, smaller scope, no statistics.

**Q79. What is a stored procedure vs a function?**
Procedures: can return multiple results, do DML, no mandatory return; functions: return one value/table, used in SELECT, no DML (mostly).

**Q80. What is a trigger and its types?**
Automatic code on INSERT/UPDATE/DELETE. AFTER (runs after), INSTEAD OF (replaces the operation), DDL triggers.

**Q81. What is the difference between BEFORE and AFTER triggers?**
BEFORE runs before the operation (MySQL - can modify values); AFTER runs after the operation.

**Q82. What is an identity column?**
An auto-incrementing column (SQL Server IDENTITY, MySQL AUTO_INCREMENT, PG SERIAL).

**Q83. What is the difference between ROWCOUNT and ROWCOUNT_BIG?**
Both return affected rows; ROWCOUNT_BIG returns a BIGINT for very large counts.

**Q84. What is a GAP in sequence numbers?**
Missing sequence values caused by rolled-back or failed inserts.

**Q85. What is an implicit conversion and why is it a problem?**
Automatic type conversion in comparisons (e.g., comparing VARCHAR to INT), which can prevent index usage.

**Q86. What is sargable vs non-sargable?**
Sargable predicates allow index seek (e.g., `col = 5`, `col > 10`); non-sargable (e.g., `FUNCTION(col)`, `col LIKE '%x%'`) prevent it.

**Q87. What is a CTE vs temp table performance?**
Temp tables with indexes outperform CTEs for large, reused intermediates; CTEs avoid physical writes for small sets.

**Q88. What is pivot/unpivot?**
PIVOT rotates rows into columns; UNPIVOT rotates columns into rows (aggregation-based restructuring).

**Q89. What is a window frame?**
The subset of rows a window function operates on, defined by ROWS BETWEEN ... AND ....

**Q90. What is NOLOCK / WITH (NOLOCK)?**
A hint reading uncommitted data (READ UNCOMMITTED) - risks dirty reads but reduces blocking.

---

## 11.5 SQL TESTING INTERVIEW QUESTIONS (curated 30 of 100)

**Q91. What is SQL testing?**
Validating that SQL queries, stored procedures, functions, triggers, views, and data produce correct results per business requirements.

**Q92. What is the difference between SQL testing and database testing?**
SQL testing focuses on query/procedure correctness; database testing is broader - structure, constraints, data, performance, security.

**Q93. How do you test a stored procedure?**
Verify input handling (valid, invalid, NULL, boundary), result correctness vs expected, multiple execution, error handling, and side effects.

**Q94. How do you test a trigger?**
Fire the triggering DML, verify the trigger's effect (audit row, validation), verify it doesn't fire when not applicable, and check performance impact.

**Q95. What queries do you run to validate data migration?**
Row counts, EXCEPT comparisons, NULL/duplicate checks, sum comparisons, referential integrity, spot checks.

**Q96. How do you verify source and target are in sync?**
`SELECT * FROM Source EXCEPT SELECT * FROM Target` (both directions) plus count and sum checks.

**Q97. What is data reconciliation?**
Proving totals/records match between source and target after a load or migration.

**Q98. How do you test referential integrity?**
Check FK constraints exist, run orphan-detection queries, and attempt invalid inserts expecting errors.

**Q99. How do you validate report data?**
Recompute the report logic in SQL from base tables and compare to the report output.

**Q100. What are the typical data quality checks?**
Nulls, duplicates, orphans, data type/length, format, range, referential integrity, completeness.

**Q101. How do you find duplicate records?**
`GROUP BY key HAVING COUNT(*) > 1`.

**Q102. How do you test boundary conditions in SQL?**
Test min/max values, exactly at threshold, just above/below, zero, negative, empty string, NULL.

**Q103. What test data do you need?**
Valid, invalid, boundary, empty, NULL, duplicate, extreme values, and data reflecting real business scenarios.

**Q104. How do you test performance of a query?**
Measure execution time, capture execution plan, check for scans, verify indexes, test with production-like data volumes.

**Q105. What is the difference between verification and validation in DB testing?**
Verification: does the data match the design (structure). Validation: does the data satisfy business needs (behavior).

**Q106. How do you handle SQL injection as a tester?**
Test inputs like `' OR '1'='1`, `'; DROP TABLE`, `--`, ensure parameterized queries are used.

**Q107. What is data masking?**
Replacing sensitive data (PII) with realistic fake data for non-production environments.

**Q108. How do you validate ETL transformations?**
Recompute transformation logic in SQL from source and compare to target; validate counts and sample rows.

**Q109. What is a defect in SQL testing? Give an example.**
A mismatch between expected and actual DB behavior, e.g., order total wrong after discount.

**Q110. What severity/priority would you assign to a data-loss bug?**
Critical severity (High or Critical impact), P1 priority - must fix immediately.

**Q111. How do you test concurrency in a database?**
Run multiple sessions performing simultaneous transactions; verify no deadlocks, data races, or lost updates.

**Q112. What is the difference between functional and non-functional DB testing?**
Functional verifies behavior (CRUD, procedures); non-functional verifies performance, security, load, concurrency.

**Q113. How do you verify a JOIN returns correct data?**
Cross-check row counts against expected; verify no duplicate rows (fan-out); spot check values on both sides.

**Q114. How do you validate date-time handling?**
Test date ranges, boundaries, timezones, leap years, daylight saving, and NULL dates.

**Q115. What is a test oracle in DB testing?**
A trusted source of expected results (business rules, manual calculation, an existing correct system).

**Q116. How do you verify the UI matches the database?**
Trigger UI action, run the corresponding SQL, compare the displayed value to the stored value.

**Q117. How do you test null handling in procedures?**
Pass NULL for each parameter; verify expected behavior (default, error, or empty result).

**Q118. What is the difference between black-box and white-box DB testing?**
Black-box tests behavior without knowing internals; white-box (SQL testing) uses queries and DB objects knowledge.

**Q119. What tools do you use for SQL testing?**
SQL clients (SSMS, Toad, MySQL Workbench, DBeaver, pgAdmin), test management (Jira, ALM), data comparison tools, performance tools.

**Q120. What is the role of a SQL tester in agile?**
Validate data in each sprint, test DB objects for features, prepare test data, regression test, and coordinate with dev/DBA.

---

## 11.6 STAR ANSWERS - THREE COMPLETE EXAMPLES

**Example 1: "Tell me about a time you found a critical defect."**
> Situation: Our retail checkout module was about to release; revenue accuracy was at stake.
> Task: Validate order totals end-to-end against the database.
> Action: I placed test orders and ran a reconciliation query joining Orders and OrderItems, recomputing total = sum(qty*price*(1-discount)). I found TotalAmount 1399.99 vs computed 1349.97 - a 10% discount was being ignored by the UI.
> Result: I logged a Critical/P1 defect with the SQL evidence. The developer fixed the discount logic, and I retested and regression-tested the payment flow. Release went live with zero revenue discrepancies.

**Example 2: "How did you test a data migration?"**
> Situation: The company migrated 500k customer records from a legacy system to the new CRM.
> Task: Ensure 100% data accuracy during migration.
> Action: I compared row counts, ran EXCEPT queries in both directions, validated duplicates and NULLs, verified referential integrity (orders to customers), and performed sum checks on monetary fields.
> Result: We caught 1,250 records with NULL email that would have broken login flows, and 40 orphaned orders. All were fixed before go-live.

**Example 3: "Tell me about a performance issue you found."**
> Situation: The monthly sales report took 45 minutes, blocking end-of-day operations.
> Task: Diagnose and help fix the slow query.
> Action: I captured the execution plan and found an index scan on the 50M-row Orders table due to a non-sargable function (`MONTH(OrderDate)` in WHERE). I recommended a computed column or date range predicate and a covering index.
> Result: Report time dropped to 4 minutes, within the SLA.

---

## 11.7 Interview Strategy Checklist

1. **Fundamentals first:** know all 15 commands and every clause order.
2. **Practice writing queries by hand** - interviewers watch your approach, not just the answer.
3. **Know your resume database** (e.g., SQL Server) deeply, mention others as adaptable.
4. **Prepare STAR stories** for: critical defect found, migration, performance fix, ETL validation, UI vs DB mismatch.
5. **Bring the tester perspective:** always frame answers as "how I would validate this."
6. **Be ready for a live query challenge:** second-highest salary, duplicates, department max, etc.
7. **Ask questions back:** about data volume, environment, tools - shows experience.
8. **Keep a portfolio:** your test case + query library from this training package.
