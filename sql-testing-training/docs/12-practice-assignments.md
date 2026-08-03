# SECTION 12 - PRACTICE ASSIGNMENTS (200 EXERCISES)

> 50 Beginner + 50 Intermediate + 50 Advanced + 50 Expert exercises with answers.
> All exercises use the TrainingDB sample database (`data/sample_database.sql`).
> The Excel workbook (Sheet8) also contains these exercises with an answer column.

---

## 12.1 BEGINNER EXERCISES (1-50) with Answers

**E1.** Select all employees.
```sql
SELECT * FROM Employees;
```

**E2.** Select first name, last name, salary of all employees.
```sql
SELECT FirstName, LastName, Salary FROM Employees;
```

**E3.** Select employees in department 10.
```sql
SELECT * FROM Employees WHERE DeptID = 10;
```

**E4.** Select employees with salary greater than 70000.
```sql
SELECT * FROM Employees WHERE Salary > 70000;
```

**E5.** Order employees by salary descending.
```sql
SELECT * FROM Employees ORDER BY Salary DESC;
```

**E6.** Order employees by department then by name.
```sql
SELECT * FROM Employees ORDER BY DeptID, FirstName;
```

**E7.** Count total employees.
```sql
SELECT COUNT(*) FROM Employees;
```

**E8.** Count employees in each department.
```sql
SELECT DeptID, COUNT(*) FROM Employees GROUP BY DeptID;
```

**E9.** Find maximum salary.
```sql
SELECT MAX(Salary) FROM Employees;
```

**E10.** Find minimum salary.
```sql
SELECT MIN(Salary) FROM Employees;
```

**E11.** Find average salary.
```sql
SELECT AVG(Salary) FROM Employees;
```

**E12.** Find total salary cost.
```sql
SELECT SUM(Salary) FROM Employees;
```

**E13.** List distinct department IDs.
```sql
SELECT DISTINCT DeptID FROM Employees;
```

**E14.** Employees whose name starts with 'J'.
```sql
SELECT * FROM Employees WHERE FirstName LIKE 'J%';
```

**E15.** Employees with salary between 50000 and 80000.
```sql
SELECT * FROM Employees WHERE Salary BETWEEN 50000 AND 80000;
```

**E16.** Employees in department 10 or 30.
```sql
SELECT * FROM Employees WHERE DeptID IN (10, 30);
```

**E17.** Employees not in department 10.
```sql
SELECT * FROM Employees WHERE DeptID NOT IN (10);
```

**E18.** Employees with no manager (top-level).
```sql
SELECT * FROM Employees WHERE ManagerID IS NULL;
```

**E19.** Employees with a commission.
```sql
SELECT * FROM Employees WHERE CommissionPct > 0;
```

**E20.** Total employees per department, sorted by count.
```sql
SELECT DeptID, COUNT(*) AS Cnt FROM Employees GROUP BY DeptID ORDER BY Cnt DESC;
```

**E21.** Employees hired after 2020.
```sql
SELECT * FROM Employees WHERE HireDate > '2020-01-01';
```

**E22.** Employees hired in 2021.
```sql
SELECT * FROM Employees WHERE YEAR(HireDate) = 2021;
```

**E23.** Products in Electronics category.
```sql
SELECT * FROM Products WHERE Category = 'Electronics';
```

**E24.** Products priced above 100.
```sql
SELECT * FROM Products WHERE UnitPrice > 100;
```

**E25.** Count of products per category.
```sql
SELECT Category, COUNT(*) FROM Products GROUP BY Category;
```

**E26.** Customers in USA.
```sql
SELECT * FROM Customers WHERE Country = 'USA';
```

**E27.** Customers in New York or Chicago.
```sql
SELECT * FROM Customers WHERE City IN ('New York', 'Chicago');
```

**E28.** Count active customers.
```sql
SELECT COUNT(*) FROM Customers WHERE IsActive = 'Y';
```

**E29.** Orders with status Delivered.
```sql
SELECT * FROM Orders WHERE Status = 'Delivered';
```

**E30.** Orders placed in January 2024.
```sql
SELECT * FROM Orders WHERE OrderDate >= '2024-01-01' AND OrderDate < '2024-02-01';
```

**E31.** Total order amount per status.
```sql
SELECT Status, SUM(TotalAmount) FROM Orders GROUP BY Status;
```

**E32.** Order items for order 9001.
```sql
SELECT * FROM OrderItems WHERE OrderID = 9001;
```

**E33.** Payments with success status.
```sql
SELECT * FROM Payments WHERE Status = 'Success';
```

**E34.** Sum of successful payments.
```sql
SELECT SUM(Amount) FROM Payments WHERE Status = 'Success';
```

**E35.** Accounts of type Savings.
```sql
SELECT * FROM Accounts WHERE AccountType = 'Savings';
```

**E36.** Accounts with balance above 5000.
```sql
SELECT * FROM Accounts WHERE Balance > 5000;
```

**E37.** Count of active accounts.
```sql
SELECT COUNT(*) FROM Accounts WHERE Status = 'Active';
```

**E38.** Transactions of type Deposit.
```sql
SELECT * FROM Transactions WHERE TransactionType = 'Deposit';
```

**E39.** Sum of deposits.
```sql
SELECT SUM(Amount) FROM Transactions WHERE TransactionType = 'Deposit';
```

**E40.** Active policies.
```sql
SELECT * FROM Policies WHERE Status = 'Active';
```

**E41.** Policies expiring in 2024.
```sql
SELECT * FROM Policies WHERE YEAR(EndDate) = 2024;
```

**E42.** Paid claims.
```sql
SELECT * FROM Claims WHERE Status = 'Paid';
```

**E43.** Students with GPA above 3.5.
```sql
SELECT * FROM Students WHERE GPA > 3.5;
```

**E44.** Courses with 4 credits.
```sql
SELECT * FROM Courses WHERE Credits = 4;
```

**E45.** Students enrolled in 2024.
```sql
SELECT * FROM Students WHERE YEAR(EnrollmentDate) = 2024;
```

**E46.** CDR voice calls.
```sql
SELECT * FROM CDR WHERE CallType = 'Voice';
```

**E47.** CDR outgoing calls.
```sql
SELECT * FROM CDR WHERE CallDirection = 'Outgoing';
```

**E48.** Sum of CDR data usage.
```sql
SELECT SUM(DataUsageMB) FROM CDR WHERE CallType = 'Data';
```

**E49.** Employees with salary not null and email not null.
```sql
SELECT * FROM Employees WHERE Salary IS NOT NULL AND Email IS NOT NULL;
```

**E50.** Show employees sorted by hire date oldest first.
```sql
SELECT * FROM Employees ORDER BY HireDate ASC;
```

---

## 12.2 INTERMEDIATE EXERCISES (51-100) with Answers

**E51.** Employees with department names (JOIN).
```sql
SELECT e.FirstName, d.DeptName FROM Employees e JOIN Departments d ON e.DeptID = d.DeptID;
```

**E52.** Count employees per department name.
```sql
SELECT d.DeptName, COUNT(e.EmployeeID) AS Cnt
FROM Departments d LEFT JOIN Employees e ON d.DeptID = e.DeptID
GROUP BY d.DeptName;
```

**E53.** Employees earning above their department average (correlated subquery).
```sql
SELECT e.FirstName, e.Salary
FROM Employees e
WHERE e.Salary > (SELECT AVG(Salary) FROM Employees d WHERE d.DeptID = e.DeptID);
```

**E54.** Departments with more than 3 employees (HAVING).
```sql
SELECT DeptID, COUNT(*) AS Cnt FROM Employees GROUP BY DeptID HAVING COUNT(*) > 3;
```

**E55.** Second highest salary.
```sql
SELECT MAX(Salary) FROM Employees WHERE Salary < (SELECT MAX(Salary) FROM Employees);
```

**E56.** Employees with no orders (customers who never ordered).
```sql
SELECT * FROM Customers c WHERE NOT EXISTS (SELECT 1 FROM Orders o WHERE o.CustomerID = c.CustomerID);
```

**E57.** Customers with their total spend.
```sql
SELECT c.CustomerID, c.FirstName, COALESCE(SUM(o.TotalAmount),0) AS Spend
FROM Customers c LEFT JOIN Orders o ON c.CustomerID = o.CustomerID
WHERE o.Status <> 'Cancelled' OR o.Status IS NULL
GROUP BY c.CustomerID, c.FirstName;
```

**E58.** Top 5 customers by spend.
```sql
SELECT TOP 5 c.FirstName, c.LastName, SUM(o.TotalAmount) AS Spend
FROM Customers c JOIN Orders o ON c.CustomerID = o.CustomerID
WHERE o.Status <> 'Cancelled'
GROUP BY c.FirstName, c.LastName
ORDER BY Spend DESC;
```

**E59.** Product with the highest unit price.
```sql
SELECT TOP 1 * FROM Products ORDER BY UnitPrice DESC;
```

**E60.** Employees with their manager name (self join).
```sql
SELECT e.FirstName AS Employee, m.FirstName AS Manager
FROM Employees e LEFT JOIN Employees m ON e.ManagerID = m.EmployeeID;
```

**E61.** Salary band classification using CASE.
```sql
SELECT FirstName, Salary,
  CASE WHEN Salary >= 90000 THEN 'High'
       WHEN Salary >= 70000 THEN 'Medium'
       ELSE 'Low' END AS Band
FROM Employees;
```

**E62.** Orders with customer names and status.
```sql
SELECT o.OrderID, c.FirstName, c.LastName, o.Status, o.TotalAmount
FROM Orders o JOIN Customers c ON o.CustomerID = c.CustomerID;
```

**E63.** Find duplicate emails.
```sql
SELECT Email, COUNT(*) FROM Employees GROUP BY Email HAVING COUNT(*) > 1;
```

**E64.** Month-wise order count.
```sql
SELECT MONTH(OrderDate) AS Mo, COUNT(*) AS Cnt FROM Orders GROUP BY MONTH(OrderDate) ORDER BY Mo;
```

**E65.** Average order value per customer.
```sql
SELECT CustomerID, AVG(TotalAmount) AS AOV
FROM Orders WHERE Status <> 'Cancelled' GROUP BY CustomerID;
```

**E66.** Products never ordered.
```sql
SELECT * FROM Products p WHERE NOT EXISTS (SELECT 1 FROM OrderItems oi WHERE oi.ProductID = p.ProductID);
```

**E67.** Orders with total above average order total.
```sql
SELECT * FROM Orders WHERE TotalAmount > (SELECT AVG(TotalAmount) FROM Orders WHERE Status <> 'Cancelled');
```

**E68.** Employees hired between two dates.
```sql
SELECT * FROM Employees WHERE HireDate BETWEEN '2019-01-01' AND '2020-12-31';
```

**E69.** List orders and payment status together.
```sql
SELECT o.OrderID, o.Status AS OrderStatus, p.Status AS PayStatus, p.Amount
FROM Orders o LEFT JOIN Payments p ON o.OrderID = p.OrderID;
```

**E70.** Account balances grouped by type.
```sql
SELECT AccountType, COUNT(*), SUM(Balance) FROM Accounts GROUP BY AccountType;
```

**E71.** Total claims by status.
```sql
SELECT Status, COUNT(*), SUM(ClaimAmount) FROM Claims GROUP BY Status;
```

**E72.** Policies per type.
```sql
SELECT PolicyType, COUNT(*) FROM Policies GROUP BY PolicyType;
```

**E73.** Students with courses (many-to-many join).
```sql
SELECT s.FirstName, c.CourseName
FROM Students s JOIN Admissions a ON s.StudentID = a.StudentID
JOIN Courses c ON a.CourseID = c.CourseID;
```

**E74.** Student count per course.
```sql
SELECT c.CourseName, COUNT(a.StudentID) AS Cnt
FROM Courses c LEFT JOIN Admissions a ON c.CourseID = a.CourseID
GROUP BY c.CourseName;
```

**E75.** Data usage per subscriber.
```sql
SELECT SubscriberID, SUM(DataUsageMB) AS TotalMB FROM CDR GROUP BY SubscriberID;
```

**E76.** Calls over 5 minutes.
```sql
SELECT * FROM CDR WHERE DurationSeconds > 300;
```

**E77.** Customers registered in 2021 or later.
```sql
SELECT * FROM Customers WHERE RegistrationDate >= '2021-01-01';
```

**E78.** Total sales per category.
```sql
SELECT p.Category, SUM(oi.Quantity * oi.UnitPrice) AS Sales
FROM OrderItems oi JOIN Products p ON oi.ProductID = p.ProductID
GROUP BY p.Category;
```

**E79.** Orders not yet shipped.
```sql
SELECT * FROM Orders WHERE ShipDate IS NULL AND Status <> 'Cancelled';
```

**E80.** Employee with the longest tenure.
```sql
SELECT TOP 1 * FROM Employees ORDER BY HireDate ASC;
```

**E81.** Department with highest total salary.
```sql
SELECT TOP 1 DeptID, SUM(Salary) AS Total FROM Employees GROUP BY DeptID ORDER BY Total DESC;
```

**E82.** Running total of order amounts.
```sql
SELECT OrderDate, TotalAmount,
       SUM(TotalAmount) OVER (ORDER BY OrderDate) AS RunningTotal
FROM Orders WHERE Status = 'Delivered';
```

**E83.** Number employees per job role.
```sql
SELECT JobRole, COUNT(*) FROM Employees GROUP BY JobRole;
```

**E84.** Products with low stock (< 100).
```sql
SELECT * FROM Products WHERE StockQty < 100;
```

**E85.** Gold tier customers with orders.
```sql
SELECT DISTINCT c.FirstName, c.LastName FROM Customers c
JOIN Orders o ON c.CustomerID = o.CustomerID
WHERE c.CustomerTier = 'Gold';
```

**E86.** Average claim amount per policy type.
```sql
SELECT p.PolicyType, AVG(c.ClaimAmount) AS AvgClaim
FROM Claims c JOIN Policies p ON c.PolicyID = p.PolicyID
GROUP BY p.PolicyType;
```

**E87.** Payments pending for more than 5 days.
```sql
SELECT * FROM Payments WHERE Status = 'Pending' AND DATEDIFF(DAY, PaymentDate, GETDATE()) > 5;
```

**E88.** Employees whose salary equals department max.
```sql
SELECT e.FirstName, e.Salary, e.DeptID
FROM Employees e
WHERE e.Salary = (SELECT MAX(Salary) FROM Employees d WHERE d.DeptID = e.DeptID);
```

**E89.** Customers with more than 2 orders.
```sql
SELECT CustomerID, COUNT(*) AS Cnt FROM Orders GROUP BY CustomerID HAVING COUNT(*) > 2;
```

**E90.** Product sales with discount impact.
```sql
SELECT p.ProductName, SUM(oi.Quantity * oi.UnitPrice * oi.DiscountPct / 100) AS DiscountGiven
FROM OrderItems oi JOIN Products p ON oi.ProductID = p.ProductID
GROUP BY p.ProductName;
```

**E91.** Employees by department and job role.
```sql
SELECT DeptID, JobRole, COUNT(*) FROM Employees GROUP BY DeptID, JobRole;
```

**E92.** Non-active customers who have orders.
```sql
SELECT c.CustomerID, c.FirstName FROM Customers c
JOIN Orders o ON c.CustomerID = o.CustomerID
WHERE c.IsActive = 'N';
```

**E93.** Total revenue by month with revenue > threshold.
```sql
SELECT MONTH(OrderDate) AS Mo, SUM(TotalAmount) AS Rev
FROM Orders WHERE Status <> 'Cancelled'
GROUP BY MONTH(OrderDate)
HAVING SUM(TotalAmount) > 1000;
```

**E94.** First order date for each customer.
```sql
SELECT CustomerID, MIN(OrderDate) AS FirstOrder FROM Orders GROUP BY CustomerID;
```

**E95.** Order with the highest number of items.
```sql
SELECT TOP 1 OrderID, SUM(Quantity) AS Qty FROM OrderItems GROUP BY OrderID ORDER BY Qty DESC;
```

**E96.** Customers who spent more than 1000.
```sql
SELECT CustomerID, SUM(TotalAmount) AS Spend
FROM Orders WHERE Status <> 'Cancelled'
GROUP BY CustomerID HAVING SUM(TotalAmount) > 1000;
```

**E97.** Departments with no employees.
```sql
SELECT d.DeptName FROM Departments d
LEFT JOIN Employees e ON d.DeptID = e.DeptID
WHERE e.EmployeeID IS NULL;
```

**E98.** Products ordered at least once with total qty.
```sql
SELECT p.ProductName, SUM(oi.Quantity) AS Qty
FROM Products p JOIN OrderItems oi ON p.ProductID = oi.ProductID
GROUP BY p.ProductName;
```

**E99.** Claims approved percentage per policy.
```sql
SELECT p.PolicyNumber,
       COUNT(*) AS TotalClaims,
       SUM(CASE WHEN c.Status IN ('Approved','Paid') THEN 1 ELSE 0 END) AS Approved
FROM Policies p JOIN Claims c ON p.PolicyID = c.PolicyID
GROUP BY p.PolicyNumber;
```

**E100.** Employees and their department with salary > 80000.
```sql
SELECT e.FirstName, d.DeptName, e.Salary
FROM Employees e JOIN Departments d ON e.DeptID = d.DeptID
WHERE e.Salary > 80000;
```

---

## 12.3 ADVANCED EXERCISES (101-150) with Answers

**E101.** Top 3 salaries per department (window function).
```sql
SELECT DeptID, FirstName, Salary FROM (
  SELECT DeptID, FirstName, Salary,
         ROW_NUMBER() OVER (PARTITION BY DeptID ORDER BY Salary DESC) rn
  FROM Employees
) t WHERE rn <= 3;
```

**E102.** Rank employees by salary with ties.
```sql
SELECT FirstName, Salary,
       RANK() OVER (ORDER BY Salary DESC) AS Rnk
FROM Employees;
```

**E103.** Month-over-month sales growth.
```sql
SELECT MONTH(OrderDate) AS Mo,
       SUM(TotalAmount) AS Sales,
       LAG(SUM(TotalAmount)) OVER (ORDER BY MONTH(OrderDate)) AS PrevSales
FROM Orders WHERE Status <> 'Cancelled'
GROUP BY MONTH(OrderDate);
```

**E104.** Customer retention: customers who ordered in both Jan and Feb.
```sql
SELECT CustomerID FROM Orders WHERE MONTH(OrderDate)=1
INTERSECT
SELECT CustomerID FROM Orders WHERE MONTH(OrderDate)=2;
```

**E105.** Sales percentage share per category.
```sql
SELECT Category, SUM(Qty*Price) AS Sales,
       ROUND(100.0 * SUM(Qty*Price) / SUM(SUM(Qty*Price)) OVER (), 2) AS Pct
FROM ...
GROUP BY Category;
```

**E106.** Recursive CTE for org hierarchy.
```sql
WITH EmpHierarchy AS (
  SELECT EmployeeID, FirstName, ManagerID, 0 AS Lvl FROM Employees WHERE ManagerID IS NULL
  UNION ALL
  SELECT e.EmployeeID, e.FirstName, e.ManagerID, h.Lvl + 1
  FROM Employees e JOIN EmpHierarchy h ON e.ManagerID = h.EmployeeID
)
SELECT * FROM EmpHierarchy;
```

**E107.** Pivot: employee count by dept as columns.
```sql
SELECT
  SUM(CASE WHEN DeptID=10 THEN 1 ELSE 0 END) AS IT,
  SUM(CASE WHEN DeptID=20 THEN 1 ELSE 0 END) AS HR,
  SUM(CASE WHEN DeptID=30 THEN 1 ELSE 0 END) AS Fin
FROM Employees;
```

**E108.** Find gaps in order IDs (missing sequence).
```sql
WITH ids AS (SELECT OrderID FROM Orders)
SELECT a.OrderID + 1 AS GapStart
FROM ids a
LEFT JOIN ids b ON b.OrderID = a.OrderID + 1
WHERE b.OrderID IS NULL;
```

**E109.** Customers ordering in consecutive months.
```sql
SELECT DISTINCT CustomerID FROM (
  SELECT CustomerID, MONTH(OrderDate) Mo,
         LAG(MONTH(OrderDate)) OVER (PARTITION BY CustomerID ORDER BY OrderDate) PrevMo
  FROM Orders
) t WHERE PrevMo = Mo - 1;
```

**E110.** Median salary.
```sql
SELECT AVG(Salary) FROM (
  SELECT Salary, ROW_NUMBER() OVER (ORDER BY Salary) rn,
         COUNT(*) OVER () cnt
  FROM Employees
) t WHERE rn IN ((cnt+1)/2, (cnt+2)/2);
```

**E111.** Employees who earn more than all IT employees' average but less than max.
```sql
SELECT * FROM Employees
WHERE Salary > (SELECT AVG(Salary) FROM Employees WHERE DeptID=10)
  AND Salary < (SELECT MAX(Salary) FROM Employees WHERE DeptID=10);
```

**E112.** Products ordered more than their stock.
```sql
SELECT p.ProductID, p.ProductName, p.StockQty,
       SUM(oi.Quantity) AS OrderedQty
FROM Products p JOIN OrderItems oi ON p.ProductID = oi.ProductID
GROUP BY p.ProductID, p.ProductName, p.StockQty
HAVING SUM(oi.Quantity) > p.StockQty;
```

**E113.** Departments above company average salary.
```sql
SELECT DeptID, AVG(Salary) AS AvgSal
FROM Employees GROUP BY DeptID
HAVING AVG(Salary) > (SELECT AVG(Salary) FROM Employees);
```

**E114.** Second order per customer.
```sql
SELECT CustomerID, OrderID FROM (
  SELECT CustomerID, OrderID, OrderDate,
         ROW_NUMBER() OVER (PARTITION BY CustomerID ORDER BY OrderDate) rn
  FROM Orders
) t WHERE rn = 2;
```

**E115.** Customer with largest single order.
```sql
SELECT TOP 1 c.FirstName, c.LastName, o.TotalAmount
FROM Orders o JOIN Customers c ON o.CustomerID = c.CustomerID
ORDER BY o.TotalAmount DESC;
```

**E116.** Running total per customer.
```sql
SELECT CustomerID, OrderDate, TotalAmount,
       SUM(TotalAmount) OVER (PARTITION BY CustomerID ORDER BY OrderDate) AS RunTotal
FROM Orders WHERE Status = 'Delivered';
```

**E117.** Find employees with the same salary as the HR manager.
```sql
SELECT * FROM Employees WHERE Salary = (SELECT Salary FROM Employees WHERE JobRole='HR Manager');
```

**E118.** List orders where payment amount differs from order total.
```sql
SELECT o.OrderID, o.TotalAmount, p.Amount
FROM Orders o JOIN Payments p ON o.OrderID = p.OrderID
WHERE o.TotalAmount <> p.Amount AND o.Status <> 'Cancelled';
```

**E119.** First and last transaction per account.
```sql
SELECT AccountID, MIN(TransactionDate) AS FirstTxn, MAX(TransactionDate) AS LastTxn
FROM Transactions GROUP BY AccountID;
```

**E120.** Accounts with no transactions.
```sql
SELECT * FROM Accounts a
WHERE NOT EXISTS (SELECT 1 FROM Transactions t WHERE t.AccountID = a.AccountID);
```

**E121.** Month with highest sales.
```sql
SELECT TOP 1 MONTH(OrderDate) AS Mo, SUM(TotalAmount) AS Rev
FROM Orders WHERE Status <> 'Cancelled'
GROUP BY MONTH(OrderDate) ORDER BY Rev DESC;
```

**E122.** Compare department budgets to salary spend.
```sql
SELECT d.DeptName, d.Budget, SUM(e.Salary) AS Spend
FROM Departments d JOIN Employees e ON d.DeptID = e.DeptID
GROUP BY d.DeptName, d.Budget
HAVING SUM(e.Salary) > d.Budget;
```

**E123.** Products with price higher than category average.
```sql
SELECT p.ProductName, p.UnitPrice FROM Products p
WHERE p.UnitPrice > (SELECT AVG(UnitPrice) FROM Products c WHERE c.Category = p.Category);
```

**E124.** Customers active more than 3 years.
```sql
SELECT * FROM Customers WHERE DATEDIFF(YEAR, RegistrationDate, GETDATE()) > 3;
```

**E125.** Total data usage by call direction.
```sql
SELECT CallDirection, SUM(DataUsageMB) FROM CDR GROUP BY CallDirection;
```

**E126.** Students who failed (GPA < 2.0).
```sql
SELECT * FROM Students WHERE GPA < 2.0;
```

**E127.** Courses with no students.
```sql
SELECT * FROM Courses c
WHERE NOT EXISTS (SELECT 1 FROM Admissions a WHERE a.CourseID = c.CourseID);
```

**E128.** Employee count including those who left (soft delete check).
```sql
SELECT IsActive, COUNT(*) FROM Employees GROUP BY IsActive;
```

**E129.** Orders between two amounts.
```sql
SELECT * FROM Orders WHERE TotalAmount BETWEEN 500 AND 1000 AND Status <> 'Cancelled';
```

**E130.** Claims paid amount ratio.
```sql
SELECT ClaimID, ClaimAmount, ApprovedAmount,
       ROUND(100.0 * ApprovedAmount / NULLIF(ClaimAmount,0), 2) AS PayRatio
FROM Claims;
```

**E131.** Employees whose name has exactly 4 letters.
```sql
SELECT * FROM Employees WHERE LEN(FirstName) = 4;
```

**E132.** Products discontinued but still in stock.
```sql
SELECT * FROM Products WHERE IsDiscontinued = 'Y' AND StockQty > 0;
```

**E133.** Policy holders with claims.
```sql
SELECT DISTINCT c.FirstName, c.LastName FROM Customers c
JOIN Policies p ON c.CustomerID = p.CustomerID
JOIN Claims cl ON cl.PolicyID = p.PolicyID;
```

**E134.** Total commission payable.
```sql
SELECT SUM(Salary * CommissionPct) AS Commission FROM Employees;
```

**E135.** Emails with domain 'company.com'.
```sql
SELECT * FROM Employees WHERE Email LIKE '%@company.com';
```

**E136.** Orders shipped within 2 days of order.
```sql
SELECT * FROM Orders WHERE DATEDIFF(DAY, OrderDate, ShipDate) <= 2;
```

**E137.** Highest paid employee per role.
```sql
SELECT JobRole, FirstName, Salary FROM (
  SELECT JobRole, FirstName, Salary,
         ROW_NUMBER() OVER (PARTITION BY JobRole ORDER BY Salary DESC) rn
  FROM Employees
) t WHERE rn = 1;
```

**E138.** Average items per order.
```sql
SELECT AVG(Qty) FROM (SELECT OrderID, SUM(Quantity) AS Qty FROM OrderItems GROUP BY OrderID) t;
```

**E139.** Customer tiers distribution.
```sql
SELECT CustomerTier, COUNT(*) FROM Customers GROUP BY CustomerTier;
```

**E140.** CDR cost per subscriber per day.
```sql
SELECT SubscriberID, CallDate, SUM(Cost) AS DayCost FROM CDR GROUP BY SubscriberID, CallDate;
```

**E141.** Departments and their manager names.
```sql
SELECT d.DeptName, e.FirstName AS ManagerName
FROM Departments d LEFT JOIN Employees e ON d.ManagerID = e.EmployeeID;
```

**E142.** Employees with the same manager.
```sql
SELECT ManagerID, COUNT(*) AS TeamSize FROM Employees WHERE ManagerID IS NOT NULL GROUP BY ManagerID;
```

**E143.** Products that are profitable (margin > 50%).
```sql
SELECT ProductName, UnitPrice, CostPrice,
       ROUND(100.0 * (UnitPrice - CostPrice) / UnitPrice, 2) AS MarginPct
FROM Products WHERE (UnitPrice - CostPrice) > 0.5 * UnitPrice;
```

**E144.** Total value of current stock.
```sql
SELECT SUM(StockQty * UnitPrice) AS InventoryValue FROM Products;
```

**E145.** Orders per customer with average.
```sql
SELECT CustomerID, COUNT(*) AS Cnt, AVG(TotalAmount) AS AvgTotal
FROM Orders GROUP BY CustomerID;
```

**E146.** Verify referential integrity (orders to customers).
```sql
SELECT o.OrderID FROM Orders o LEFT JOIN Customers c ON o.CustomerID = c.CustomerID
WHERE c.CustomerID IS NULL;
```

**E147.** Duplicate payments for same order.
```sql
SELECT OrderID, COUNT(*) FROM Payments GROUP BY OrderID HAVING COUNT(*) > 1;
```

**E148.** Transactions per account sorted by time.
```sql
SELECT AccountID, TransactionID, TransactionDate, Amount
FROM Transactions ORDER BY AccountID, TransactionDate;
```

**E149.** Sum of balances for frozen accounts.
```sql
SELECT SUM(Balance) FROM Accounts WHERE Status = 'Frozen';
```

**E150.** Customer lifetime value ranking.
```sql
SELECT c.CustomerID, c.FirstName,
       RANK() OVER (ORDER BY SUM(o.TotalAmount) DESC) AS Rank
FROM Customers c JOIN Orders o ON c.CustomerID = o.CustomerID
WHERE o.Status <> 'Cancelled'
GROUP BY c.CustomerID, c.FirstName;
```

---

## 12.4 EXPERT EXERCISES (151-200) with Answers

**E151.** Moving 3-day average of sales.
```sql
SELECT OrderDate, TotalAmount,
       AVG(TotalAmount) OVER (ORDER BY OrderDate ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS MovingAvg
FROM Orders WHERE Status = 'Delivered';
```

**E152.** Detect duplicate full rows in a table.
```sql
SELECT * FROM Orders WHERE OrderID IN (
  SELECT OrderID FROM (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY OrderID, CustomerID, OrderDate, TotalAmount ORDER BY OrderID) rn
    FROM Orders
  ) t WHERE rn > 1
);
```

**E153.** Difference between consecutive employee hires.
```sql
SELECT HireDate,
       DATEDIFF(DAY, LAG(HireDate) OVER (ORDER BY HireDate), HireDate) AS DaysGap
FROM Employees;
```

**E154.** Pivot order counts by month (columns = months).
```sql
SELECT
  SUM(CASE WHEN MONTH(OrderDate)=1 THEN 1 ELSE 0 END) AS Jan,
  SUM(CASE WHEN MONTH(OrderDate)=2 THEN 1 ELSE 0 END) AS Feb,
  SUM(CASE WHEN MONTH(OrderDate)=3 THEN 1 ELSE 0 END) AS Mar,
  SUM(CASE WHEN MONTH(OrderDate)=4 THEN 1 ELSE 0 END) AS Apr
FROM Orders;
```

**E155.** Rolling 12-month window (conceptual).
```sql
SELECT OrderDate, TotalAmount,
       SUM(TotalAmount) OVER (ORDER BY OrderDate ROWS BETWEEN 11 PRECEDING AND CURRENT ROW) AS Rolling12
FROM Orders;
```

**E156.** Percentile (90th) of order totals.
```sql
SELECT TOP 1 TotalAmount FROM (
  SELECT TotalAmount, PERCENT_RANK() OVER (ORDER BY TotalAmount) p
  FROM Orders WHERE Status <> 'Cancelled'
) t WHERE p >= 0.9 ORDER BY p;
```

**E157.** Weighted average price per product.
```sql
SELECT p.ProductName,
       SUM(oi.Quantity * oi.UnitPrice) / SUM(oi.Quantity) AS WeightedAvg
FROM OrderItems oi JOIN Products p ON oi.ProductID = p.ProductID
GROUP BY p.ProductName;
```

**E158.** Customer who ordered every product category.
```sql
SELECT c.CustomerID FROM Customers c
WHERE (SELECT COUNT(DISTINCT p.Category) FROM Products p)
      =
      (SELECT COUNT(DISTINCT p2.Category)
       FROM Orders o JOIN OrderItems oi ON o.OrderID = oi.OrderID
       JOIN Products p2 ON oi.ProductID = p2.ProductID
       WHERE o.CustomerID = c.CustomerID);
```

**E159.** Consecutive days with sales (islands problem - gap detection).
```sql
WITH days AS (
  SELECT DISTINCT OrderDate FROM Orders WHERE Status='Delivered'
), grp AS (
  SELECT OrderDate,
         DATEADD(DAY, -ROW_NUMBER() OVER (ORDER BY OrderDate), OrderDate) AS Grp
  FROM days
)
SELECT MIN(OrderDate) AS IslandStart, MAX(OrderDate) AS IslandEnd, COUNT(*) AS Len
FROM grp GROUP BY Grp;
```

**E160.** Employees with 2+ promotions (salary increases).
```sql
SELECT EmployeeID FROM (
  SELECT EmployeeID, Salary,
         LAG(Salary) OVER (PARTITION BY EmployeeID ORDER BY HireDate) PrevSal
  FROM Salary_Audit
) t WHERE Salary > PrevSal GROUP BY EmployeeID HAVING COUNT(*) >= 2;
```

**E161.** Balanced distribution check (variance in dept headcounts).
```sql
SELECT DeptID, COUNT(*) AS Cnt,
       AVG(COUNT(*)) OVER () AS AvgCnt
FROM Employees GROUP BY DeptID;
```

**E162.** Query using EXCEPT to verify two tables match.
```sql
SELECT * FROM Orders EXCEPT SELECT * FROM Orders_Backup;
```

**E163.** Recursive CTE to find all employees under a given manager.
```sql
WITH Subtree AS (
  SELECT EmployeeID, FirstName, ManagerID FROM Employees WHERE ManagerID = 1001
  UNION ALL
  SELECT e.EmployeeID, e.FirstName, e.ManagerID
  FROM Employees e JOIN Subtree s ON e.ManagerID = s.EmployeeID
)
SELECT * FROM Subtree;
```

**E164.** Find the department with the largest salary spread.
```sql
SELECT TOP 1 DeptID, MAX(Salary) - MIN(Salary) AS Spread
FROM Employees GROUP BY DeptID ORDER BY Spread DESC;
```

**E165.** Sessionization: gap between consecutive orders > 30 days.
```sql
SELECT OrderID, CustomerID, OrderDate,
       DATEDIFF(DAY, LAG(OrderDate) OVER (PARTITION BY CustomerID ORDER BY OrderDate), OrderDate) AS GapDays
FROM Orders
HAVING DATEDIFF(DAY, LAG(OrderDate) OVER (PARTITION BY CustomerID ORDER BY OrderDate), OrderDate) > 30;
```

**E166.** Data quality: emails not matching standard format.
```sql
SELECT * FROM Employees WHERE Email NOT LIKE '%_@_%._%';
```

**E167.** Verifying no negative balances for savings accounts.
```sql
SELECT * FROM Accounts WHERE AccountType = 'Savings' AND Balance < 0;
```

**E168.** Cross-validation: order totals vs payments (drill-down).
```sql
SELECT o.OrderID, o.TotalAmount, SUM(p.Amount) AS Paid
FROM Orders o JOIN Payments p ON o.OrderID = p.OrderID
GROUP BY o.OrderID, o.TotalAmount
HAVING o.TotalAmount <> SUM(p.Amount) AND o.Status <> 'Cancelled';
```

**E169.** Top contributor per department (by salary).
```sql
SELECT DeptID, FirstName, Salary FROM (
  SELECT DeptID, FirstName, Salary,
         RANK() OVER (PARTITION BY DeptID ORDER BY Salary DESC) rnk
  FROM Employees
) t WHERE rnk = 1;
```

**E170.** Data lineage spot check: source vs target for a sample key.
```sql
SELECT * FROM Source_Orders WHERE OrderID = 9001
EXCEPT
SELECT * FROM Target_Orders WHERE OrderID = 9001;
```

**E171.** Find orphaned records (children without parents) in 3-table chain.
```sql
SELECT oi.OrderItemID FROM OrderItems oi
LEFT JOIN Orders o ON oi.OrderID = o.OrderID
LEFT JOIN Customers c ON o.CustomerID = c.CustomerID
WHERE o.OrderID IS NULL OR c.CustomerID IS NULL;
```

**E172.** Inventory aging: items not sold in 90 days.
```sql
SELECT p.ProductID, p.ProductName FROM Products p
WHERE NOT EXISTS (
  SELECT 1 FROM OrderItems oi JOIN Orders o ON oi.OrderID = o.OrderID
  WHERE oi.ProductID = p.ProductID AND o.OrderDate > DATEADD(DAY, -90, GETDATE())
);
```

**E173.** Sum of amounts by quarter.
```sql
SELECT DATEPART(QUARTER, OrderDate) AS Q, SUM(TotalAmount) AS Rev
FROM Orders WHERE Status <> 'Cancelled'
GROUP BY DATEPART(QUARTER, OrderDate);
```

**E174.** Employees whose salary changed more than 10% in an update.
```sql
SELECT EmployeeID FROM Salary_Audit
WHERE NewSalary > OldSalary * 1.10;
```

**E175.** Compare current stock with sum of sales to validate integrity.
```sql
SELECT p.ProductID, p.StockQty + COALESCE(s.SoldQty, 0) AS ImpliedTotal, p.StockQty AS CurrentStock
FROM Products p
LEFT JOIN (SELECT ProductID, SUM(Quantity) AS SoldQty FROM OrderItems GROUP BY ProductID) s
  ON p.ProductID = s.ProductID;
```

**E176.** Identify duplicate claim payments.
```sql
SELECT ClaimID, COUNT(*), SUM(Amount)
FROM ClaimPayments GROUP BY ClaimID HAVING COUNT(*) > 1;
```

**E177.** Validate referential integrity of policy-claim link.
```sql
SELECT c.ClaimID FROM Claims c LEFT JOIN Policies p ON c.PolicyID = p.PolicyID
WHERE p.PolicyID IS NULL;
```

**E178.** Find transactions out of balance for each account (running).
```sql
SELECT AccountID, TransactionDate, Amount, BalanceAfter,
       SUM(Amount) OVER (PARTITION BY AccountID ORDER BY TransactionDate) AS RunningCalc
FROM Transactions;
```

**E179.** Cross-check: total coverage issued vs sum of policies.
```sql
SELECT SUM(CoverageAmount) AS TotalCoverage FROM Policies WHERE Status = 'Active';
```

**E180.** Student attendance below 75% (not eligible for exams).
```sql
SELECT s.FirstName, s.LastName, a.AttendancePct
FROM Admissions a JOIN Students s ON a.StudentID = s.StudentID
WHERE a.AttendancePct < 75;
```

**E181.** Data validation: policy start date before end date.
```sql
SELECT * FROM Policies WHERE StartDate > EndDate;
```

**E182.** Rank products by sales with no gaps.
```sql
SELECT ProductName, DENSE_RANK() OVER (ORDER BY SUM(Qty) DESC) AS Drnk
FROM OrderItems oi JOIN Products p ON oi.ProductID = p.ProductID
GROUP BY ProductName;
```

**E183.** First and last purchase per product.
```sql
SELECT ProductID, MIN(OrderDate) AS FirstSold, MAX(OrderDate) AS LastSold
FROM OrderItems oi JOIN Orders o ON oi.OrderID = o.OrderID
GROUP BY ProductID;
```

**E184.** Weekly sales summary.
```sql
SELECT DATEPART(WEEK, OrderDate) AS Wk, SUM(TotalAmount) AS Rev
FROM Orders WHERE Status <> 'Cancelled'
GROUP BY DATEPART(WEEK, OrderDate);
```

**E185.** Customers with exactly one order.
```sql
SELECT CustomerID FROM Orders GROUP BY CustomerID HAVING COUNT(*) = 1;
```

**E186.** Employee vs department average difference.
```sql
SELECT e.FirstName, e.Salary, d.AvgSal, e.Salary - d.AvgSal AS Diff
FROM Employees e
JOIN (SELECT DeptID, AVG(Salary) AS AvgSal FROM Employees GROUP BY DeptID) d
  ON e.DeptID = d.DeptID;
```

**E187.** Flag data anomalies: order total 0 but items exist.
```sql
SELECT o.OrderID FROM Orders o
JOIN OrderItems oi ON o.OrderID = oi.OrderID
WHERE o.TotalAmount = 0 GROUP BY o.OrderID;
```

**E188.** Claim processing time (submitted to paid).
```sql
SELECT ClaimID,
       DATEDIFF(DAY, ClaimDate, ISNULL(PaidDate, GETDATE())) AS ProcessDays
FROM Claims;
```

**E189.** Top 10% customers by spend.
```sql
WITH ranks AS (
  SELECT CustomerID, SUM(TotalAmount) Spend,
         NTILE(10) OVER (ORDER BY SUM(TotalAmount) DESC) AS Tile
  FROM Orders WHERE Status <> 'Cancelled'
  GROUP BY CustomerID
)
SELECT * FROM ranks WHERE Tile = 1;
```

**E190.** Validate no order in the future.
```sql
SELECT * FROM Orders WHERE OrderDate > GETDATE();
```

**E191.** SCD-style: count employees by hire year.
```sql
SELECT YEAR(HireDate) AS Yr, COUNT(*) FROM Employees GROUP BY YEAR(HireDate);
```

**E192.** Detect transactions with negative amounts.
```sql
SELECT * FROM Transactions WHERE Amount < 0 AND TransactionType NOT IN ('Payment','Withdrawal');
```

**E193.** Inventory: total stock value by category.
```sql
SELECT Category, SUM(StockQty * CostPrice) AS StockValue
FROM Products GROUP BY Category;
```

**E194.** Correlation check: high-spend customers and tier.
```sql
SELECT c.CustomerTier, AVG(o.TotalAmount) AS AvgOrder
FROM Customers c JOIN Orders o ON c.CustomerID = o.CustomerID
WHERE o.Status <> 'Cancelled'
GROUP BY c.CustomerTier;
```

**E195.** Employees without commission but in sales (anomaly).
```sql
SELECT * FROM Employees WHERE DeptID = 40 AND CommissionPct = 0 AND IsActive = 'Y';
```

**E196.** Verify every department has a manager.
```sql
SELECT d.DeptName FROM Departments d WHERE d.ManagerID IS NULL;
```

**E197.** Multi-column duplicate detection.
```sql
SELECT FirstName, LastName, HireDate, COUNT(*)
FROM Employees GROUP BY FirstName, LastName, HireDate HAVING COUNT(*) > 1;
```

**E198.** Cross-system: orders vs payments reconciliation summary.
```sql
SELECT (SELECT COUNT(*) FROM Orders) AS Orders,
       (SELECT COUNT(*) FROM Payments) AS Payments,
       (SELECT COUNT(*) FROM Orders WHERE Status='Delivered') AS Delivered;
```

**E199.** Data completeness: missing months in sales.
```sql
WITH months AS (
  SELECT 1 Mo UNION SELECT 2 UNION SELECT 3 UNION SELECT 4
)
SELECT m.Mo FROM months m
LEFT JOIN (SELECT DISTINCT MONTH(OrderDate) Mo FROM Orders) o ON m.Mo = o.Mo
WHERE o.Mo IS NULL;
```

**E200.** Full outer join to find mismatched account balances vs transaction totals.
```sql
SELECT COALESCE(a.AccountID, t.AccountID) AS AccountID,
       a.Balance,
       t.CalcBalance
FROM Accounts a
FULL OUTER JOIN (
  SELECT AccountID, SUM(
    CASE WHEN TransactionType IN ('Deposit') THEN Amount
         WHEN TransactionType IN ('Withdrawal','Payment') THEN -Amount
         ELSE 0 END) AS CalcBalance
  FROM Transactions WHERE Status = 'Success'
  GROUP BY AccountID
) t ON a.AccountID = t.AccountID
WHERE a.Balance IS DISTINCT FROM t.CalcBalance;
```

---

## 12.5 How to Practice (Daily Routine)

1. Load the sample database.
2. Attempt 5 exercises from a section WITHOUT looking at answers.
3. Run your attempt, compare with expected.
4. Fix mistakes and re-run.
5. Once fluent, time yourself - interviewers expect speed.
6. Progress: Beginner (week 1-2) -> Intermediate (week 3-4) -> Advanced (week 5-6) -> Expert (week 7-8).
