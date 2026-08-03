# SECTION 8 - ETL TESTING FOR SQL TESTERS

> ETL = Extract, Transform, Load. A SQL tester's skills transfer directly to ETL testing. This section covers source validation, transformation validation, target validation, reconciliation, completeness, and accuracy - with SQL queries and sample source/target tables.

---

## 8.1 What is ETL?

ETL moves data from **source systems** (OLTP databases, files, APIs) into a **data warehouse / data mart** (OLAP) for reporting and analytics.

```
+------------------+    +------------------+    +------------------+
| SOURCE           |    | STAGING +        |    | TARGET           |
| (OLTP / files)   | -> | TRANSFORMATION   | -> | (DW / Data Mart) |
| Customers,Orders |    | (cleansing,      |    | DW_SALES_SUMMARY |
|                  |    |  joins, agg)     |    |                  |
+------------------+    +------------------+    +------------------+
```

**ETL testing checks each stage:**

| Stage | Validation |
|-------|-----------|
| Extract (source) | Are we reading the right data? Counts, completeness |
| Transform (staging) | Are business rules applied correctly? |
| Load (target) | Is the data in the right shape, counts and totals correct? |

---

## 8.2 Sample Source and Target Tables

**Source tables (OLTP):**

```sql
-- SOURCE: Sales orders (raw, per line)
CREATE TABLE Source_Sales (
    SaleID     INT PRIMARY KEY,
    OrderDate  DATE,
    ProductID  INT,
    ProductCat VARCHAR(50),
    Quantity   INT,
    UnitPrice  DECIMAL(10,2),
    DiscountPct DECIMAL(5,2)
);

INSERT INTO Source_Sales VALUES
(1, '2024-01-05', 101, 'Electronics', 1, 1299.99, 0.00),
(2, '2024-01-05', 102, 'Electronics', 2,   24.99, 0.00),
(3, '2024-01-12', 108, 'Home',        1,   19.99, 0.00),
(4, '2024-01-18', 107, 'Furniture',   1,  549.99, 0.00),
(5, '2024-02-01', 110, 'Electronics', 1,  899.99, 0.00),
(6, '2024-02-05', 106, 'Furniture',   1,  249.99, 0.00);
```

**Target table (Data warehouse - aggregated monthly by category):**

```sql
CREATE TABLE Target_Sales_Summary (
    OrderYear   INT,
    OrderMonth  INT,
    Category    VARCHAR(50),
    TotalOrders INT,
    TotalQty    INT,
    TotalSales  DECIMAL(15,2),
    TotalDiscount DECIMAL(15,2)
);
```

**Expected load after transformation:**
```
OrderYear  OrderMonth  Category     TotalOrders  TotalQty  TotalSales   TotalDiscount
2024       1           Electronics  2            3         1349.97      0.00
2024       1           Home         1            1           19.99      0.00
2024       1           Furniture    1            1          549.99      0.00
2024       2           Electronics  1            1          899.99      0.00
2024       2           Furniture    1            1          249.99      0.00
```

---

## 8.3 Source Validation

**Scenario:** Confirm the source extraction captured the correct data.

**Queries:**
```sql
-- Row count check
SELECT COUNT(*) AS SrcCount FROM Source_Sales;

-- No NULLs in business keys
SELECT COUNT(*) FROM Source_Sales WHERE SaleID IS NULL OR OrderDate IS NULL;

-- No duplicate source keys
SELECT SaleID, COUNT(*) FROM Source_Sales GROUP BY SaleID HAVING COUNT(*) > 1;

-- Sum of source amounts
SELECT SUM(Quantity * UnitPrice) AS TotalAmount FROM Source_Sales;
```

**Expected outcome:**
```
SrcCount      : 6
Null rows     : 0
Duplicates    : 0
TotalAmount   : 3103.93
```

**Defect examples:** ETL job read from a staging copy instead of production source (row count mismatch); source rows skipped because of NULL join keys.

---

## 8.4 Transformation Validation

**Scenario:** Verify business rules are correctly applied (aggregation by month + category).

**Query (recompute the transformation in SQL):**
```sql
-- Recreate expected aggregation from source
SELECT YEAR(OrderDate) AS OrderYear,
       MONTH(OrderDate) AS OrderMonth,
       ProductCat AS Category,
       COUNT(*) AS TotalOrders,
       SUM(Quantity) AS TotalQty,
       SUM(Quantity * UnitPrice * (1 - DiscountPct/100)) AS TotalSales,
       SUM(Quantity * UnitPrice * DiscountPct/100) AS TotalDiscount
FROM Source_Sales
GROUP BY YEAR(OrderDate), MONTH(OrderDate), ProductCat
ORDER BY OrderYear, OrderMonth, Category;
```

**Compare to target:**
```sql
-- Full comparison of transformation output vs target
SELECT * FROM (
    SELECT YEAR(OrderDate) AS OrderYear,
           MONTH(OrderDate) AS OrderMonth,
           ProductCat AS Category,
           COUNT(*) AS TotalOrders,
           SUM(Quantity) AS TotalQty,
           SUM(Quantity * UnitPrice * (1 - DiscountPct/100)) AS TotalSales,
           SUM(Quantity * UnitPrice * DiscountPct/100) AS TotalDiscount
    FROM Source_Sales
    GROUP BY YEAR(OrderDate), MONTH(OrderDate), ProductCat
) AS Expected
EXCEPT
SELECT OrderYear, OrderMonth, Category, TotalOrders, TotalQty, TotalSales, TotalDiscount
FROM Target_Sales_Summary;
```

**Expected outcome:** 0 rows (transformation matches target exactly).

**Defect examples:** Discount calculated after tax instead of before; category mapped incorrectly (Home vs Home & Garden); month boundary uses local vs UTC time -> mis-grouping.

---

## 8.5 Target Validation

**Scenario:** Target data is complete, correctly typed, and unique.

**Queries:**
```sql
-- Target row count matches expected aggregation rows
SELECT COUNT(*) FROM Target_Sales_Summary;

-- No NULLs in target keys/measures
SELECT COUNT(*) FROM Target_Sales_Summary
WHERE OrderYear IS NULL OR Category IS NULL OR TotalSales IS NULL;

-- No duplicate grain (year, month, category)
SELECT OrderYear, OrderMonth, Category, COUNT(*)
FROM Target_Sales_Summary
GROUP BY OrderYear, OrderMonth, Category
HAVING COUNT(*) > 1;

-- Measures are not negative
SELECT * FROM Target_Sales_Summary WHERE TotalSales < 0 OR TotalQty < 0;
```

**Expected outcome:** Count = 5, no NULLs, no duplicates, no negatives.

**Defect examples:** Duplicate grain rows (load ran twice without truncate); NULL category aggregated under 'Unknown' incorrectly.

---

## 8.6 Data Reconciliation

**Scenario:** Prove end-to-end totals balance from source to target.

**Queries:**
```sql
-- Grand total: source revenue vs target total sales
SELECT SUM(Quantity * UnitPrice * (1 - DiscountPct/100)) AS SourceRevenue
FROM Source_Sales;

SELECT SUM(TotalSales) AS TargetRevenue FROM Target_Sales_Summary;

-- Row-level count reconciliation
SELECT COUNT(*) AS SourceRows FROM Source_Sales;
SELECT SUM(TotalOrders) AS TargetOrderLines FROM Target_Sales_Summary;
```

**Expected outcome:**
```
SourceRevenue   : 3103.93
TargetRevenue   : 3103.93   -> EQUAL
SourceRows      : 6
TargetOrderLines: 6         -> EQUAL
```

**Defect examples:** Target revenue missing discount impact; row count mismatch due to aggregation granularity (line vs order).

---

## 8.7 Data Completeness

**Scenario:** No source records lost in the pipeline.

**Queries:**
```sql
-- Sum of order lines in target must equal source rows
SELECT
    (SELECT COUNT(*) FROM Source_Sales) AS SrcLines,
    (SELECT SUM(TotalOrders) FROM Target_Sales_Summary) AS TgtLines;

-- Verify every source date/month present in target
SELECT DISTINCT YEAR(OrderDate) AS Yr, MONTH(OrderDate) AS Mo
FROM Source_Sales
EXCEPT
SELECT DISTINCT OrderYear, OrderMonth FROM Target_Sales_Summary;

-- Verify every source category present in target
SELECT DISTINCT ProductCat FROM Source_Sales
EXCEPT
SELECT DISTINCT Category FROM Target_Sales_Summary;
```

**Expected outcome:** Line counts equal; month and category EXCEPT queries return 0 rows.

**Defect examples:** Records dropped because filter applied too early (e.g., excluding cancelled orders when business wanted them counted).

---

## 8.8 Data Accuracy

**Scenario:** Spot-check actual row values, not just counts.

**Queries:**
```sql
-- Spot check a specific product line
SELECT * FROM Target_Sales_Summary WHERE Category = 'Electronics' AND OrderMonth = 1;

-- Manual calculation check for one group
-- Electronics Jan: (1 x 1299.99) + (2 x 24.99) = 1349.97  [matches 1349.97]

-- Verify date precision (dates truncated to month as designed)
SELECT OrderYear, OrderMonth FROM Target_Sales_Summary;  -- no day component

-- Check totals within tolerance (0.01 rounding)
SELECT Category,
       ABS(SUM(TotalSales) -
           (SELECT SUM(Quantity*UnitPrice*(1-DiscountPct/100))
            FROM Source_Sales s2 WHERE s2.ProductCat = Target_Sales_Summary.Category)) AS Diff
FROM Target_Sales_Summary
GROUP BY Category
HAVING ABS(SUM(TotalSales) -
           (SELECT SUM(Quantity*UnitPrice*(1-DiscountPct/100))
            FROM Source_Sales s2 WHERE s2.ProductCat = Target_Sales_Summary.Category)) > 0.01;
```

**Expected outcome:** Values match manual math; no group differs by more than 0.01.

**Defect examples:** Rounding to whole dollars instead of 2 decimals; wrong grain (order-level instead of line-level).

---

## 8.9 ETL Test Case Bank (SQL queries for each case)

| ETL Test Case | Validation | SQL |
|---------------|-----------|-----|
| ETLC-001 Source count | Extract count | `SELECT COUNT(*) FROM Source_Sales` |
| ETLC-002 Target count | Load count | `SELECT SUM(TotalOrders) FROM Target_Sales_Summary` |
| ETLC-003 Null keys | Keys not NULL | `SELECT COUNT(*) FROM Source_Sales WHERE SaleID IS NULL` |
| ETLC-004 Duplicate grain | No dup rows | `GROUP BY grain HAVING COUNT(*)>1` |
| ETLC-005 Transformation | Recompute vs target | EXCEPT comparison |
| ETLC-006 Grand total | Revenue balance | SUM source == SUM target |
| ETLC-007 Date range | Only expected period | `WHERE OrderDate < '2024-01-01'` -> 0 rows |
| ETLC-008 Category mapping | Mapping correct | source cat vs target cat EXCEPT |
| ETLC-009 Load timestamp | Audit column set | `SELECT * WHERE LoadDate IS NULL` |
| ETLC-010 Incremental load | Only new records | Compare key ranges |
| ETLC-011 SCD Type 2 | History preserved | Row count per dimension key |
| ETLC-012 Sorting | Grain sorted | ORDER BY comparison |
| ETLC-013 Rounding | 2-decimal precision | `WHERE Amount != ROUND(Amount,2)` |
| ETLC-014 Data type | Types match | INFORMATION_SCHEMA check |
| ETLC-015 Re-run idempotency | Truncate+reload | Two runs equal |

**Incremental load test query:**
```sql
-- Load only records newer than last load watermark
SELECT * FROM Source_Sales
WHERE OrderDate > (SELECT LastWatermark FROM ETL_Watermarks WHERE JobName = 'SalesDaily');
-- Verify target contains exactly these new keys, old keys untouched
```

**SCD Type 2 test query:**
```sql
-- Employee dimension with history
SELECT EmployeeID, COUNT(*) AS VersionCount
FROM Target_Dim_Employee
GROUP BY EmployeeID
HAVING COUNT(*) > 1;   -- valid if type-2 history is by design
```

---

## 8.10 ETL Testing Interview Q&A

| Question | Answer |
|----------|--------|
| What is the difference between ETL testing and database testing? | ETL testing validates the data movement pipeline (extract->transform->load); database testing validates the DB layer of an application. |
| How do you validate a transformation? | Re-implement the transformation rule in SQL against the source and compare to the target with EXCEPT/MINUS or joins. |
| What is a data warehouse? | A system that stores consolidated, historical data from multiple sources for reporting/analytics (typically star/snowflake schema). |
| What are SCDs? | Slowly Changing Dimensions - strategies to handle dimension changes (Type 1 overwrite, Type 2 keep history, Type 3 track previous). |
| What is a fact table and dimension table? | Fact = measurable events (sales, transactions); Dimension = descriptive attributes (customer, product, time). |
| How do you test incremental loads? | Verify watermark logic: only records after the last run are loaded, no duplicates, no missing. |
| What tools have you used for ETL testing? | SQL clients + Informatica/SSIS/Talend job monitoring, and data comparison tools (querying both sides). |
| What is data reconciliation? | Proving source totals equal target totals after the load. |
| How do you test for data loss? | Row count and key-set comparison (EXCEPT) between source and target. |
| What is a staging table? | Intermediate table where raw data is loaded before transformation/cleaning. |
