-- ============================================================================
-- SAMPLE DATABASE - SQL TESTING TRAINING PACKAGE
-- ----------------------------------------------------------------------------
-- Database : TrainingDB (works on SQL Server / PostgreSQL / MySQL with minor
--            syntax tweaks - comments note the differences)
-- Author   : QA Training Team
-- Purpose  : Reference database used by all test scenarios, test cases,
--            data validation examples and ETL exercises in this package.
-- Coverage : 13 tables, 100+ sample records
-- ============================================================================

-- ----------------------------------------------------------------------------
-- 1. DEPARTMENTS  (Employee Management / HRMS)
-- ----------------------------------------------------------------------------
CREATE TABLE Departments (
    DeptID          INT NOT NULL PRIMARY KEY,
    DeptName        VARCHAR(50) NOT NULL,
    Location        VARCHAR(50),
    ManagerID       INT NULL,          -- FK to Employees.EmployeeID (set later)
    Budget          DECIMAL(12,2)
);

INSERT INTO Departments (DeptID, DeptName, Location, ManagerID, Budget) VALUES
(10, 'IT',              'New York',  NULL, 500000.00),
(20, 'HR',              'Chicago',   NULL, 200000.00),
(30, 'Finance',         'New York',  NULL, 400000.00),
(40, 'Sales',           'Austin',    NULL, 350000.00),
(50, 'Operations',      'Denver',    NULL, 300000.00),
(60, 'Support',         'Chicago',   NULL, 150000.00),
(70, 'Research',        'Boston',    NULL, 600000.00),
(80, 'Marketing',       'Austin',    NULL, 250000.00);

-- ----------------------------------------------------------------------------
-- 2. EMPLOYEES  (Employee Management / HRMS)
-- ----------------------------------------------------------------------------
CREATE TABLE Employees (
    EmployeeID      INT NOT NULL PRIMARY KEY,
    FirstName       VARCHAR(50) NOT NULL,
    LastName        VARCHAR(50) NOT NULL,
    Email           VARCHAR(100),
    Phone           VARCHAR(20),
    HireDate        DATE,
    DeptID          INT REFERENCES Departments(DeptID),
    Salary          DECIMAL(10,2),
    CommissionPct   DECIMAL(5,2) DEFAULT 0.00,
    ManagerID       INT NULL,
    JobRole         VARCHAR(50),
    IsActive        CHAR(1) DEFAULT 'Y'
);

INSERT INTO Employees (EmployeeID, FirstName, LastName, Email, Phone, HireDate, DeptID, Salary, CommissionPct, ManagerID, JobRole, IsActive) VALUES
(1001, 'John',    'Smith',    'john.smith@company.com',    '555-0101', '2018-01-15', 10, 95000.00,  0.00, NULL,  'IT Manager',        'Y'),
(1002, 'Mary',    'Johnson',  'mary.johnson@company.com',  '555-0102', '2018-03-20', 10, 85000.00,  0.00, 1001, 'Senior Developer',  'Y'),
(1003, 'Robert',  'Williams', 'robert.williams@company.com','555-0103','2019-05-11', 10, 78000.00,  0.00, 1001, 'Developer',         'Y'),
(1004, 'Patricia','Brown',    'patricia.brown@company.com','555-0104', '2019-07-02', 10, 82000.00,  0.00, 1001, 'Database Admin',    'Y'),
(1005, 'James',   'Jones',    'james.jones@company.com',   '555-0105', '2020-02-18', 20, 65000.00,  0.00, NULL,  'HR Manager',        'Y'),
(1006, 'Jennifer','Garcia',   'jennifer.garcia@company.com','555-0106','2020-06-30', 20, 55000.00,  0.00, 1005, 'HR Executive',      'Y'),
(1007, 'Michael', 'Miller',   'michael.miller@company.com','555-0107', '2017-09-14', 30, 90000.00,  0.00, NULL,  'Finance Manager',   'Y'),
(1008, 'Linda',   'Davis',    'linda.davis@company.com',   '555-0108', '2018-11-25', 30, 72000.00,  0.00, 1007, 'Accountant',        'Y'),
(1009, 'Elizabeth','Rodriguez','elizabeth.rodriguez@company.com','555-0109','2016-04-05',40, 88000.00,  0.10, NULL,  'Sales Manager',     'Y'),
(1010, 'William', 'Martinez', 'william.martinez@company.com','555-0110','2019-10-21',40, 60000.00,  0.05, 1009, 'Sales Rep',         'Y'),
(1011, 'Barbara', 'Wilson',   'barbara.wilson@company.com','555-0111', '2021-01-08', 40, 58000.00,  0.04, 1009, 'Sales Rep',         'Y'),
(1012, 'David',   'Anderson', 'david.anderson@company.com','555-0112', '2020-08-19', 50, 70000.00,  0.00, NULL,  'Ops Manager',       'Y'),
(1013, 'Susan',   'Thomas',   'susan.thomas@company.com',  '555-0113', '2021-03-15', 50, 52000.00,  0.00, 1012, 'Operations Exec',   'Y'),
(1014, 'Joseph',  'Jackson',  'joseph.jackson@company.com','555-0114', '2022-04-22', 60, 48000.00,  0.00, NULL,  'Support Lead',      'Y'),
(1015, 'Margaret','White',    'margaret.white@company.com','555-0115', '2022-07-11', 60, 42000.00,  0.00, 1014, 'Support Analyst',   'Y'),
(1016, 'Thomas',  'Harris',   'thomas.harris@company.com', '555-0116', '2017-12-01', 70, 98000.00,  0.00, NULL,  'Research Manager',  'Y'),
(1017, 'Dorothy', 'Martin',   'dorothy.martin@company.com','555-0117', '2019-02-27', 70, 88000.00,  0.00, 1016, 'Research Analyst',  'Y'),
(1018, 'Charles', 'Thompson', 'charles.thompson@company.com','555-0118','2020-05-14', 80, 62000.00, 0.00, NULL, 'Marketing Manager', 'Y'),
(1019, 'Nancy',   'Garcia',   'nancy.garcia@company.com',  '555-0119', '2021-09-09', 80, 54000.00,  0.00, 1018, 'Marketing Exec',    'Y'),
(1020, 'Daniel',  'Martinez', 'daniel.martinez@company.com','555-0120','2023-01-16', 10, 68000.00,  0.00, 1001, 'Developer',         'Y'),
(1021, 'Karen',   'Robinson', 'karen.robinson@company.com','555-0121', '2023-04-03', 30, 60000.00,  0.00, 1007, 'Accountant',        'Y'),
(1022, 'Donna',   'Clark',    'donna.clark@company.com',   '555-0122', '2022-10-17', 40, 57000.00,  0.00, 1009, 'Sales Rep',         'Y'),
(1023, 'Paul',    'Lewis',    'paul.lewis@company.com',    '555-0123', '2019-08-26', 10, 76000.00,  0.00, 1001, 'Developer',         'Y'),
(1024, 'Mark',    'Lee',      'mark.lee@company.com',      '555-0124', '2021-11-29', 60, 45000.00,  0.00, 1014, 'Support Analyst',   'Y'),
(1025, 'Sandra',  'Walker',   'sandra.walker@company.com', '555-0125', '2018-05-07', 40, 63000.00,  0.06, 1009, 'Sales Rep',         'Y');

-- ----------------------------------------------------------------------------
-- 3. CUSTOMERS  (Retail / E-commerce)
-- ----------------------------------------------------------------------------
CREATE TABLE Customers (
    CustomerID      INT NOT NULL PRIMARY KEY,
    FirstName       VARCHAR(50) NOT NULL,
    LastName        VARCHAR(50) NOT NULL,
    Email           VARCHAR(100),
    Phone           VARCHAR(20),
    City            VARCHAR(50),
    State           VARCHAR(50),
    Country         VARCHAR(50),
    RegistrationDate DATE,
    CustomerTier    VARCHAR(20),      -- Gold / Silver / Bronze
    IsActive        CHAR(1) DEFAULT 'Y'
);

INSERT INTO Customers (CustomerID, FirstName, LastName, Email, Phone, City, State, Country, RegistrationDate, CustomerTier, IsActive) VALUES
(5001, 'Alice',   'Cooper',  'alice.cooper@email.com',   '555-2001', 'New York',  'NY', 'USA', '2019-02-11', 'Gold',   'Y'),
(5002, 'Bob',     'Marley',  'bob.marley@email.com',     '555-2002', 'Chicago',   'IL', 'USA', '2019-06-23', 'Silver', 'Y'),
(5003, 'Charlie', 'Brown',   'charlie.brown@email.com',  '555-2003', 'Austin',    'TX', 'USA', '2020-01-05', 'Bronze', 'Y'),
(5004, 'Diana',   'Prince',  'diana.prince@email.com',   '555-2004', 'Boston',    'MA', 'USA', '2020-04-18', 'Gold',   'Y'),
(5005, 'Edward',  'Norton',  'edward.norton@email.com',  '555-2005', 'Denver',    'CO', 'USA', '2020-09-30', 'Silver', 'Y'),
(5006, 'Fiona',   'Gallagher','fiona.gallagher@email.com','555-2006','Los Angeles','CA','USA','2021-03-12', 'Bronze', 'Y'),
(5007, 'George',  'Harrison','george.harrison@email.com','555-2007', 'Seattle',   'WA', 'USA', '2021-07-25', 'Silver', 'Y'),
(5008, 'Helen',   'Keller',  'helen.keller@email.com',   '555-2008', 'Miami',     'FL', 'USA', '2022-02-14', 'Gold',   'Y'),
(5009, 'Ian',     'Fleming', 'ian.fleming@email.com',    '555-2009', 'London',    'ENG','UK', '2022-08-08', 'Bronze', 'Y'),
(5010, 'Julia',   'Roberts', 'julia.roberts@email.com',  '555-2010', 'Toronto',   'ON', 'CAN','2023-01-20', 'Silver', 'Y'),
(5011, 'Kevin',   'Spacey',  'kevin.spacey@email.com',   '555-2011', 'New York',  'NY', 'USA', '2023-05-30', 'Bronze', 'Y'),
(5012, 'Laura',   'Croft',   'laura.croft@email.com',    '555-2012', 'London',    'ENG','UK', '2023-11-11', 'Gold',   'Y'),
(5013, 'Mike',    'Tyson',   'mike.tyson@email.com',     '555-2013', 'Las Vegas', 'NV', 'USA', '2020-12-01', 'Silver', 'N'),
(5014, 'Nina',    'Simone',  'nina.simone@email.com',    '555-2014', 'Paris',     'IDF','FR', '2021-06-19', 'Bronze', 'Y'),
(5015, 'Oscar',   'Wilde',   'oscar.wilde@email.com',    '555-2015', 'Dublin',    'D',  'IE', '2022-03-03', 'Silver', 'Y'),
(5016, 'Paula',   'Abdul',   'paula.abdul@email.com',    '555-2016', 'Chicago',   'IL', 'USA', '2023-08-17', 'Bronze', 'Y'),
(5017, 'Quentin', 'Tarantino','quentin.tarantino@email.com','555-2017','Austin',  'TX', 'USA', '2019-10-22', 'Gold',   'Y'),
(5018, 'Rachel',  'Green',   'rachel.green@email.com',   '555-2018', 'New York',  'NY', 'USA', '2021-04-06', 'Silver', 'Y'),
(5019, 'Steve',   'Jobs',    'steve.jobs@email.com',     '555-2019', 'Cupertino', 'CA', 'USA', '2018-07-15', 'Gold',   'Y'),
(5020, 'Tina',    'Turner',  'tina.turner@email.com',    '555-2020', 'Zurich',    'ZH', 'CH', '2023-02-28', 'Bronze', 'Y');

-- ----------------------------------------------------------------------------
-- 4. PRODUCTS  (Retail / E-commerce)
-- ----------------------------------------------------------------------------
CREATE TABLE Products (
    ProductID       INT NOT NULL PRIMARY KEY,
    ProductName     VARCHAR(100) NOT NULL,
    Category        VARCHAR(50),
    SubCategory     VARCHAR(50),
    UnitPrice       DECIMAL(10,2),
    CostPrice       DECIMAL(10,2),
    StockQty        INT,
    SupplierID      INT,
    IsDiscontinued  CHAR(1) DEFAULT 'N'
);

INSERT INTO Products (ProductID, ProductName, Category, SubCategory, UnitPrice, CostPrice, StockQty, SupplierID, IsDiscontinued) VALUES
(101, 'Laptop Pro 15',    'Electronics', 'Laptops',    1299.99, 950.00, 150, 9001, 'N'),
(102, 'Wireless Mouse',   'Electronics', 'Accessories', 24.99, 12.00, 800, 9001, 'N'),
(103, 'Mechanical Keyboard','Electronics','Accessories', 89.99, 45.00, 300, 9002, 'N'),
(104, '4K Monitor 27',    'Electronics', 'Monitors',    399.99, 250.00, 90,  9002, 'N'),
(105, 'USB-C Hub',        'Electronics', 'Accessories',  59.99, 30.00, 450, 9003, 'N'),
(106, 'Desk Chair',       'Furniture',   'Seating',      249.99, 140.00, 60, 9004, 'N'),
(107, 'Standing Desk',    'Furniture',   'Desks',        549.99, 320.00, 40, 9004, 'N'),
(108, 'Coffee Mug Set',   'Home',        'Kitchen',       19.99, 8.00,  1000, 9005, 'N'),
(109, 'LED Desk Lamp',    'Home',        'Lighting',      34.99, 18.00, 250, 9005, 'N'),
(110, 'Smart Phone 12',   'Electronics', 'Phones',        899.99, 600.00, 120, 9006, 'N'),
(111, 'Noise Cancelling Headphones','Electronics','Audio', 199.99, 110.00, 75, 9006, 'N'),
(112, 'Fitness Tracker',  'Electronics', 'Wearables',      99.99, 55.00, 210, 9006, 'N'),
(113, 'Backpack',         'Fashion',     'Bags',           49.99, 25.00, 380, 9007, 'N'),
(114, 'Sneakers',         'Fashion',     'Footwear',       79.99, 42.00, 150, 9008, 'N'),
(115, 'Water Bottle',     'Sports',      'Hydration',      15.99, 6.00,  950, 9009, 'N'),
(116, 'Yoga Mat',         'Sports',      'Fitness',        29.99, 14.00, 400, 9009, 'N'),
(117, 'Blender',          'Home',        'Appliances',     69.99, 38.00, 130, 9010, 'N'),
(118, 'Air Fryer',        'Home',        'Appliances',    129.99, 75.00, 85,  9010, 'N'),
(119, 'Gaming Console',   'Electronics', 'Gaming',        499.99, 360.00, 65,  9011, 'N'),
(120, 'External SSD 1TB', 'Electronics', 'Storage',       129.99, 80.00, 190, 9012, 'N');

-- ----------------------------------------------------------------------------
-- 5. ORDERS  (Retail / E-commerce)
-- ----------------------------------------------------------------------------
CREATE TABLE Orders (
    OrderID         INT NOT NULL PRIMARY KEY,
    CustomerID      INT REFERENCES Customers(CustomerID),
    OrderDate       DATE,
    ShipDate        DATE,
    Status          VARCHAR(20),      -- Pending / Shipped / Delivered / Cancelled
    TotalAmount     DECIMAL(12,2),
    PaymentMethod   VARCHAR(20)
);

INSERT INTO Orders (OrderID, CustomerID, OrderDate, ShipDate, Status, TotalAmount, PaymentMethod) VALUES
(9001, 5001, '2024-01-05', '2024-01-07', 'Delivered',  1349.97, 'Credit Card'),
(9002, 5002, '2024-01-08', '2024-01-10', 'Delivered',   114.98, 'PayPal'),
(9003, 5003, '2024-01-12', '2024-01-14', 'Delivered',    19.99, 'Credit Card'),
(9004, 5004, '2024-01-15', NULL,         'Pending',    1449.98, 'Debit Card'),
(9005, 5005, '2024-01-18', '2024-01-20', 'Delivered',   649.98, 'Credit Card'),
(9006, 5006, '2024-01-22', '2024-01-24', 'Delivered',   1099.97, 'PayPal'),
(9007, 5007, '2024-01-25', '2024-01-27', 'Delivered',    49.99, 'Credit Card'),
(9008, 5008, '2024-02-01', NULL,         'Shipped',     999.98, 'Credit Card'),
(9009, 5009, '2024-02-05', '2024-02-07', 'Delivered',   289.98, 'PayPal'),
(9010, 5010, '2024-02-09', '2024-02-11', 'Delivered',    59.99, 'Debit Card'),
(9011, 5011, '2024-02-12', NULL,         'Cancelled',     0.00, 'Credit Card'),
(9012, 5012, '2024-02-15', '2024-02-17', 'Delivered',  1899.98, 'Credit Card'),
(9013, 5001, '2024-02-18', '2024-02-20', 'Delivered',   129.99, 'PayPal'),
(9014, 5004, '2024-02-21', '2024-02-23', 'Delivered',    29.99, 'Credit Card'),
(9015, 5017, '2024-02-25', '2024-02-27', 'Delivered',    79.99, 'Debit Card'),
(9016, 5019, '2024-03-01', '2024-03-03', 'Delivered',  2599.98, 'Credit Card'),
(9017, 5013, '2024-03-04', NULL,         'Shipped',      34.99, 'Credit Card'),
(9018, 5018, '2024-03-07', '2024-03-09', 'Delivered',   699.98, 'PayPal'),
(9019, 5002, '2024-03-10', '2024-03-12', 'Delivered',    89.99, 'Credit Card'),
(9020, 5016, '2024-03-14', NULL,         'Pending',     249.99, 'Debit Card'),
(9021, 5010, '2024-03-18', '2024-03-20', 'Delivered',    99.99, 'Credit Card'),
(9022, 5015, '2024-03-21', '2024-03-23', 'Delivered',   999.98, 'PayPal'),
(9023, 5007, '2024-03-25', '2024-03-27', 'Delivered',   129.99, 'Credit Card'),
(9024, 5012, '2024-03-28', NULL,         'Pending',      15.99, 'PayPal'),
(9025, 5006, '2024-04-01', '2024-04-03', 'Delivered',   899.98, 'Credit Card');

-- ----------------------------------------------------------------------------
-- 6. ORDER ITEMS  (Order detail - many to many)
-- ----------------------------------------------------------------------------
CREATE TABLE OrderItems (
    OrderItemID     INT NOT NULL PRIMARY KEY,
    OrderID         INT REFERENCES Orders(OrderID),
    ProductID       INT REFERENCES Products(ProductID),
    Quantity        INT,
    UnitPrice       DECIMAL(10,2),
    DiscountPct     DECIMAL(5,2) DEFAULT 0.00
);

INSERT INTO OrderItems (OrderItemID, OrderID, ProductID, Quantity, UnitPrice, DiscountPct) VALUES
(1,  9001, 101, 1, 1299.99, 0.00),
(2,  9001, 102, 2,   24.99, 0.00),
(3,  9002, 103, 1,   89.99, 0.00),
(4,  9002, 105, 1,   59.99, 0.00),
(5,  9003, 108, 1,   19.99, 0.00),
(6,  9004, 104, 1,  399.99, 0.00),
(7,  9004, 101, 1, 1299.99, 0.00),
(8,  9005, 107, 1,  549.99, 0.00),
(9,  9005, 109, 1,   34.99, 0.00),
(10, 9006, 110, 1,  899.99, 0.00),
(11, 9006, 111, 1,  199.99, 0.00),
(12, 9007, 113, 1,   49.99, 0.00),
(13, 9008, 110, 1,  899.99, 0.00),
(14, 9008, 109, 1,   99.99, 0.00),
(15, 9009, 106, 1,  249.99, 0.00),
(16, 9009, 115, 1,   15.99, 0.00),
(17, 9009, 117, 1,   69.99, 0.00),
(18, 9010, 102, 1,   24.99, 0.00),
(19, 9012, 101, 1, 1299.99, 0.00),
(20, 9012, 112, 1,   99.99, 0.00),
(21, 9013, 120, 1,  129.99, 0.00),
(22, 9014, 116, 1,   29.99, 0.00),
(23, 9015, 114, 1,   79.99, 0.00),
(24, 9016, 101, 2, 1299.99, 0.00),
(25, 9017, 109, 1,   34.99, 0.00),
(26, 9018, 107, 1,  549.99, 0.00),
(27, 9018, 110, 1,  899.99, 0.00),
(28, 9019, 103, 1,   89.99, 0.00),
(29, 9020, 106, 1,  249.99, 0.00),
(30, 9021, 112, 1,   99.99, 0.00),
(31, 9022, 101, 1, 1299.99, 0.00),
(32, 9023, 120, 1,  129.99, 0.00),
(33, 9024, 115, 1,   15.99, 0.00),
(34, 9025, 110, 1,  899.99, 0.00);

-- ----------------------------------------------------------------------------
-- 7. PAYMENTS  (Retail / E-commerce / Banking)
-- ----------------------------------------------------------------------------
CREATE TABLE Payments (
    PaymentID       INT NOT NULL PRIMARY KEY,
    OrderID         INT REFERENCES Orders(OrderID),
    PaymentDate     DATE,
    Amount          DECIMAL(12,2),
    PaymentMethod   VARCHAR(20),
    Status          VARCHAR(20),      -- Success / Failed / Pending / Refunded
    TransactionRef  VARCHAR(50)
);

INSERT INTO Payments (PaymentID, OrderID, PaymentDate, Amount, PaymentMethod, Status, TransactionRef) VALUES
(7001, 9001, '2024-01-05', 1349.97, 'Credit Card', 'Success',  'TXN100001'),
(7002, 9002, '2024-01-08',  114.98, 'PayPal',      'Success',  'TXN100002'),
(7003, 9003, '2024-01-12',   19.99, 'Credit Card', 'Success',  'TXN100003'),
(7004, 9004, '2024-01-15', 1449.98, 'Debit Card',  'Pending',  'TXN100004'),
(7005, 9005, '2024-01-18',  649.98, 'Credit Card', 'Success',  'TXN100005'),
(7006, 9006, '2024-01-22', 1099.97, 'PayPal',      'Success',  'TXN100006'),
(7007, 9007, '2024-01-25',   49.99, 'Credit Card', 'Success',  'TXN100007'),
(7008, 9008, '2024-02-01',  999.98, 'Credit Card', 'Success',  'TXN100008'),
(7009, 9009, '2024-02-05',  289.98, 'PayPal',      'Success',  'TXN100009'),
(7010, 9010, '2024-02-09',   59.99, 'Debit Card',  'Success',  'TXN100010'),
(7011, 9011, '2024-02-12',    0.00, 'Credit Card', 'Refunded', 'TXN100011'),
(7012, 9012, '2024-02-15', 1899.98, 'Credit Card', 'Success',  'TXN100012'),
(7013, 9013, '2024-02-18',  129.99, 'PayPal',      'Success',  'TXN100013'),
(7014, 9014, '2024-02-21',   29.99, 'Credit Card', 'Success',  'TXN100014'),
(7015, 9015, '2024-02-25',   79.99, 'Debit Card',  'Success',  'TXN100015'),
(7016, 9016, '2024-03-01', 2599.98, 'Credit Card', 'Success',  'TXN100016'),
(7017, 9017, '2024-03-04',   34.99, 'Credit Card', 'Success',  'TXN100017'),
(7018, 9018, '2024-03-07',  699.98, 'PayPal',      'Success',  'TXN100018'),
(7019, 9019, '2024-03-10',   89.99, 'Credit Card', 'Success',  'TXN100019'),
(7020, 9020, '2024-03-14',  249.99, 'Debit Card',  'Pending',  'TXN100020'),
(7021, 9021, '2024-03-18',   99.99, 'Credit Card', 'Success',  'TXN100021'),
(7022, 9022, '2024-03-21',  999.98, 'PayPal',      'Success',  'TXN100022'),
(7023, 9023, '2024-03-25',  129.99, 'Credit Card', 'Success',  'TXN100023'),
(7024, 9024, '2024-03-28',   15.99, 'PayPal',      'Pending',  'TXN100024'),
(7025, 9025, '2024-04-01',  899.98, 'Credit Card', 'Success',  'TXN100025');

-- ----------------------------------------------------------------------------
-- 8. ACCOUNTS  (Banking)
-- ----------------------------------------------------------------------------
CREATE TABLE Accounts (
    AccountID       INT NOT NULL PRIMARY KEY,
    CustomerID      INT REFERENCES Customers(CustomerID),
    AccountNumber   VARCHAR(20) NOT NULL UNIQUE,
    AccountType     VARCHAR(20),      -- Savings / Current / Credit
    Currency        VARCHAR(3) DEFAULT 'USD',
    Balance         DECIMAL(15,2),
    Status          VARCHAR(15),      -- Active / Frozen / Closed
    OpenDate        DATE,
    BranchCode      VARCHAR(10)
);

INSERT INTO Accounts (AccountID, CustomerID, AccountNumber, AccountType, Currency, Balance, Status, OpenDate, BranchCode) VALUES
(1, 5001, 'ACC1000001', 'Savings',  'USD', 15250.50, 'Active', '2019-02-11', 'BR001'),
(2, 5001, 'ACC1000002', 'Current',  'USD', 4500.00,  'Active', '2019-03-01', 'BR001'),
(3, 5002, 'ACC1000003', 'Savings',  'USD', 850.75,   'Active', '2019-06-23', 'BR002'),
(4, 5003, 'ACC1000004', 'Savings',  'USD', 125.00,   'Active', '2020-01-05', 'BR003'),
(5, 5004, 'ACC1000005', 'Current',  'USD', 30500.00, 'Active', '2020-04-18', 'BR001'),
(6, 5005, 'ACC1000006', 'Savings',  'USD', 2100.40,  'Frozen', '2020-09-30', 'BR004'),
(7, 5006, 'ACC1000007', 'Savings',  'USD', 0.00,     'Active', '2021-03-12', 'BR005'),
(8, 5007, 'ACC1000008', 'Savings',  'USD', 980.00,   'Active', '2021-07-25', 'BR002'),
(9, 5008, 'ACC1000009', 'Credit',   'USD', -2450.00, 'Active', '2022-02-14', 'BR001'),
(10,5009, 'ACC1000010', 'Savings',  'USD', 5600.00,  'Active', '2022-08-08', 'BR006'),
(11,5010, 'ACC1000011', 'Current',  'USD', 12000.75, 'Active', '2023-01-20', 'BR005'),
(12,5011, 'ACC1000012', 'Savings',  'USD', 340.00,   'Closed', '2023-05-30', 'BR003'),
(13,5012, 'ACC1000013', 'Savings',  'USD', 7800.90,  'Active', '2023-11-11', 'BR001'),
(14,5013, 'ACC1000014', 'Savings',  'USD', 15.00,    'Frozen', '2020-12-01', 'BR005'),
(15,5014, 'ACC1000015', 'Current',  'USD', 900.00,   'Active', '2021-06-19', 'BR006'),
(16,5015, 'ACC1000016', 'Savings',  'USD', 4520.25,  'Active', '2022-03-03', 'BR002'),
(17,5016, 'ACC1000017', 'Savings',  'USD', 112.50,   'Active', '2023-08-17', 'BR003'),
(18,5017, 'ACC1000018', 'Current',  'USD', 25000.00, 'Active', '2019-10-22', 'BR001'),
(19,5018, 'ACC1000019', 'Savings',  'USD', 875.30,   'Active', '2021-04-06', 'BR002'),
(20,5019, 'ACC1000020', 'Credit',   'USD', -1200.00, 'Active', '2018-07-15', 'BR001');

-- ----------------------------------------------------------------------------
-- 9. TRANSACTIONS  (Banking)
-- ----------------------------------------------------------------------------
CREATE TABLE Transactions (
    TransactionID   INT NOT NULL PRIMARY KEY,
    AccountID       INT REFERENCES Accounts(AccountID),
    TransactionDate DATETIME,
    TransactionType VARCHAR(20),      -- Deposit / Withdrawal / Transfer / Payment
    Amount          DECIMAL(15,2),
    BalanceAfter    DECIMAL(15,2),
    Description     VARCHAR(200),
    Status          VARCHAR(15)       -- Success / Failed / Reversed
);

INSERT INTO Transactions (TransactionID, AccountID, TransactionDate, TransactionType, Amount, BalanceAfter, Description, Status) VALUES
(20001, 1, '2024-04-01 09:15:00', 'Deposit',    1000.00, 16250.50, 'Salary credit',       'Success'),
(20002, 1, '2024-04-02 10:30:00', 'Withdrawal', 200.00,  16050.50, 'ATM withdrawal',      'Success'),
(20003, 1, '2024-04-03 11:45:00', 'Transfer',   500.00,  15550.50, 'Transfer to ACC3',     'Success'),
(20004, 2, '2024-04-01 09:20:00', 'Payment',    750.00,  3750.00,  'Vendor payment',      'Success'),
(20005, 3, '2024-04-02 14:00:00', 'Deposit',    150.00,  1000.75,  'Cash deposit',        'Success'),
(20006, 3, '2024-04-03 15:10:00', 'Withdrawal', 100.00,  900.75,   'ATM withdrawal',      'Success'),
(20007, 5, '2024-04-01 09:05:00', 'Deposit',    5000.00, 35500.00, 'Business income',     'Success'),
(20008, 5, '2024-04-02 16:00:00', 'Transfer',   3000.00, 32500.00, 'Transfer to ACC6',     'Success'),
(20009, 6, '2024-04-01 10:00:00', 'Withdrawal', 50.00,   2050.40,  'ATM withdrawal',      'Failed'),
(20010, 8, '2024-04-03 12:30:00', 'Deposit',    220.00,  1200.00,  'Online transfer',     'Success'),
(20011, 9, '2024-04-01 13:45:00', 'Payment',    300.00,  -2750.00, 'Credit card payment', 'Success'),
(20012, 10,'2024-04-02 09:10:00', 'Deposit',    800.00,  6400.00,  'Salary credit',       'Success'),
(20013, 11,'2024-04-01 11:20:00', 'Withdrawal', 500.00,  11500.75, 'Cash withdrawal',     'Success'),
(20014, 11,'2024-04-03 15:55:00', 'Transfer',   1000.00, 10500.75, 'Transfer to ACC13',    'Success'),
(20015, 13,'2024-04-01 10:40:00', 'Deposit',    200.00,  8000.90,  'Online transfer',     'Success'),
(20016, 16,'2024-04-02 14:30:00', 'Withdrawal', 120.00,  4400.25,  'ATM withdrawal',      'Success'),
(20017, 18,'2024-04-01 09:50:00', 'Deposit',    2000.00, 27000.00, 'Invoice payment',     'Success'),
(20018, 18,'2024-04-03 16:20:00', 'Transfer',   1500.00, 25500.00, 'Transfer to ACC19',    'Success'),
(20019, 19,'2024-04-01 12:00:00', 'Deposit',    100.00,  975.30,   'Cash deposit',        'Success'),
(20020, 20,'2024-04-02 13:15:00', 'Payment',    250.00,  -1450.00, 'Credit card payment', 'Success');

-- ----------------------------------------------------------------------------
-- 10. POLICIES  (Insurance)
-- ----------------------------------------------------------------------------
CREATE TABLE Policies (
    PolicyID        INT NOT NULL PRIMARY KEY,
    CustomerID      INT REFERENCES Customers(CustomerID),
    PolicyNumber    VARCHAR(30) NOT NULL UNIQUE,
    PolicyType      VARCHAR(30),      -- Auto / Health / Life / Home
    Premium         DECIMAL(10,2),
    CoverageAmount  DECIMAL(15,2),
    StartDate       DATE,
    EndDate         DATE,
    Status          VARCHAR(15)       -- Active / Expired / Cancelled / Lapsed
);

INSERT INTO Policies (PolicyID, CustomerID, PolicyNumber, PolicyType, Premium, CoverageAmount, StartDate, EndDate, Status) VALUES
(10001, 5001, 'POL-AUTO-10001', 'Auto',    1200.00,  50000.00, '2023-05-01', '2024-05-01', 'Active'),
(10002, 5002, 'POL-HLT-10002',  'Health',  2400.00,  100000.00,'2023-08-15', '2024-08-15', 'Active'),
(10003, 5003, 'POL-LIF-10003',  'Life',    3000.00,  250000.00,'2022-01-10', '2042-01-10', 'Active'),
(10004, 5004, 'POL-HOM-10004',  'Home',    1500.00,  300000.00,'2023-03-20', '2024-03-20', 'Expired'),
(10005, 5005, 'POL-AUTO-10005', 'Auto',    900.00,   40000.00, '2023-11-01', '2024-11-01', 'Active'),
(10006, 5006, 'POL-HLT-10006',  'Health',  1800.00,  75000.00, '2022-07-01', '2023-07-01', 'Expired'),
(10007, 5007, 'POL-LIF-10007',  'Life',    5000.00,  500000.00,'2021-09-15', '2041-09-15', 'Active'),
(10008, 5008, 'POL-AUTO-10008', 'Auto',    1100.00,  45000.00, '2024-01-15', '2025-01-15', 'Active'),
(10009, 5009, 'POL-HOM-10009',  'Home',    2000.00,  400000.00,'2023-06-10', '2024-06-10', 'Cancelled'),
(10010, 5010, 'POL-HLT-10010',  'Health',  2600.00,  120000.00,'2024-02-01', '2025-02-01', 'Active'),
(10011, 5011, 'POL-AUTO-10011', 'Auto',    850.00,   35000.00, '2023-12-05', '2024-12-05', 'Lapsed'),
(10012, 5012, 'POL-LIF-10012',  'Life',    4500.00,  400000.00,'2020-04-20', '2040-04-20', 'Active'),
(10013, 5013, 'POL-HLT-10013',  'Health',  1500.00,  60000.00, '2024-03-01', '2025-03-01', 'Active'),
(10014, 5014, 'POL-HOM-10014',  'Home',    1750.00,  350000.00,'2022-10-01', '2023-10-01', 'Expired'),
(10015, 5015, 'POL-AUTO-10015', 'Auto',    1300.00,  55000.00, '2024-04-01', '2025-04-01', 'Active');

-- ----------------------------------------------------------------------------
-- 11. CLAIMS  (Insurance)
-- ----------------------------------------------------------------------------
CREATE TABLE Claims (
    ClaimID         INT NOT NULL PRIMARY KEY,
    PolicyID        INT REFERENCES Policies(PolicyID),
    ClaimNumber     VARCHAR(30) NOT NULL UNIQUE,
    ClaimDate       DATE,
    ClaimAmount     DECIMAL(12,2),
    ApprovedAmount  DECIMAL(12,2),
    Status          VARCHAR(20),      -- Submitted / In Review / Approved / Rejected / Paid
    IncidentDate    DATE
);

INSERT INTO Claims (ClaimID, PolicyID, ClaimNumber, ClaimDate, ClaimAmount, ApprovedAmount, Status, IncidentDate) VALUES
(1,  10001, 'CLM-2024-0001', '2024-02-10', 2500.00,  2200.00, 'Paid',      '2024-02-05'),
(2,  10002, 'CLM-2024-0002', '2024-02-18', 8000.00,  7500.00, 'Approved',  '2024-02-12'),
(3,  10003, 'CLM-2024-0003', '2024-02-25', 15000.00, 0.00,    'In Review', '2024-02-20'),
(4,  10005, 'CLM-2024-0004', '2024-03-02', 1200.00,  950.00,  'Paid',      '2024-02-28'),
(5,  10007, 'CLM-2024-0005', '2024-03-08', 50000.00, 0.00,    'Submitted', '2024-03-01'),
(6,  10008, 'CLM-2024-0006', '2024-03-15', 3000.00,  2700.00, 'Paid',      '2024-03-10'),
(7,  10010, 'CLM-2024-0007', '2024-03-20', 4200.00,  3800.00, 'Approved',  '2024-03-14'),
(8,  10012, 'CLM-2024-0008', '2024-03-25', 10000.00, 0.00,    'Rejected',  '2024-03-18'),
(9,  10013, 'CLM-2024-0009', '2024-04-01', 1800.00,  1600.00, 'Paid',      '2024-03-25'),
(10, 10015, 'CLM-2024-0010', '2024-04-05', 500.00,   450.00,  'Paid',      '2024-04-02');

-- ----------------------------------------------------------------------------
-- 12. STUDENTS  (Education)
-- ----------------------------------------------------------------------------
CREATE TABLE Students (
    StudentID       INT NOT NULL PRIMARY KEY,
    FirstName       VARCHAR(50) NOT NULL,
    LastName        VARCHAR(50) NOT NULL,
    Email           VARCHAR(100),
    Phone           VARCHAR(20),
    EnrollmentDate  DATE,
    City            VARCHAR(50),
    GPA             DECIMAL(3,2),
    DepartmentID    INT
);

INSERT INTO Students (StudentID, FirstName, LastName, Email, Phone, EnrollmentDate, City, GPA, DepartmentID) VALUES
(3001, 'Aarav',  'Sharma',  'aarav.sharma@college.edu',  '555-3001', '2022-08-01', 'Mumbai',    3.78, 1),
(3002, 'Meera',  'Patel',   'meera.patel@college.edu',   '555-3002', '2022-08-01', 'Ahmedabad', 3.45, 1),
(3003, 'Rahul',  'Verma',   'rahul.verma@college.edu',   '555-3003', '2022-08-01', 'Delhi',     2.95, 2),
(3004, 'Ananya', 'Iyer',    'ananya.iyer@college.edu',   '555-3004', '2023-08-01', 'Chennai',   3.90, 2),
(3005, 'Vikram', 'Singh',   'vikram.singh@college.edu',  '555-3005', '2023-08-01', 'Pune',      3.12, 3),
(3006, 'Priya',  'Nair',    'priya.nair@college.edu',    '555-3006', '2023-08-01', 'Kochi',     3.67, 3),
(3007, 'Rohan',  'Gupta',   'rohan.gupta@college.edu',   '555-3007', '2024-08-01', 'Jaipur',    2.80, 1),
(3008, 'Sneha',  'Reddy',   'sneha.reddy@college.edu',   '555-3008', '2024-08-01', 'Hyderabad', 3.55, 2),
(3009, 'Arjun',  'Kumar',   'arjun.kumar@college.edu',   '555-3009', '2024-08-01', 'Bangalore', 3.01, 3),
(3010, 'Kavya',  'Menon',   'kavya.menon@college.edu',   '555-3010', '2022-08-01', 'Trivandrum',3.88, 1),
(3011, 'Aditya', 'Joshi',   'aditya.joshi@college.edu',  '555-3011', '2023-08-01', 'Nagpur',    2.60, 3),
(3012, 'Divya',  'Kulkarni','divya.kulkarni@college.edu','555-3012', '2024-08-01', 'Pune',      3.42, 2);

-- ----------------------------------------------------------------------------
-- 13. COURSES  (Education)
-- ----------------------------------------------------------------------------
CREATE TABLE Courses (
    CourseID        INT NOT NULL PRIMARY KEY,
    CourseName      VARCHAR(100) NOT NULL,
    DepartmentID    INT,
    Credits         INT,
    Instructor      VARCHAR(100),
    Fees            DECIMAL(10,2)
);

INSERT INTO Courses (CourseID, CourseName, DepartmentID, Credits, Instructor, Fees) VALUES
(501, 'Database Fundamentals',  1, 4, 'Prof. Mehta',    1500.00),
(502, 'Operating Systems',      1, 3, 'Prof. Nair',     1200.00),
(503, 'Data Structures',        2, 4, 'Prof. Rao',      1600.00),
(504, 'Algorithms',             2, 3, 'Prof. Iyer',     1400.00),
(505, 'Business Statistics',    3, 3, 'Prof. Shah',     1100.00),
(506, 'Financial Accounting',   3, 4, 'Prof. Desai',    1500.00),
(507, 'Web Development',        1, 3, 'Prof. Mehta',    1300.00),
(508, 'Machine Learning',       2, 4, 'Prof. Rao',      2000.00);

-- ----------------------------------------------------------------------------
-- 14. ADMISSIONS  (Education - junction table)
-- ----------------------------------------------------------------------------
CREATE TABLE Admissions (
    AdmissionID     INT NOT NULL PRIMARY KEY,
    StudentID       INT REFERENCES Students(StudentID),
    CourseID        INT REFERENCES Courses(CourseID),
    AdmissionDate   DATE,
    Grade           VARCHAR(2),       -- A, A-, B+, B, C, F, NULL(ongoing)
    AttendancePct   DECIMAL(5,2)
);

INSERT INTO Admissions (AdmissionID, StudentID, CourseID, AdmissionDate, Grade, AttendancePct) VALUES
(4001, 3001, 501, '2022-08-15', 'A',  92.50),
(4002, 3001, 502, '2022-08-15', 'B+', 85.00),
(4003, 3002, 501, '2022-08-15', 'B',  78.30),
(4004, 3003, 503, '2022-08-15', 'B+', 82.00),
(4005, 3004, 503, '2023-08-15', 'A-', 91.00),
(4006, 3004, 504, '2023-08-15', 'A',  95.00),
(4007, 3005, 505, '2023-08-15', 'C',  65.40),
(4008, 3006, 506, '2023-08-15', 'A-', 88.70),
(4009, 3007, 501, '2024-08-15', NULL, NULL),
(4010, 3008, 503, '2024-08-15', NULL, NULL),
(4011, 3009, 505, '2024-08-15', NULL, NULL),
(4012, 3010, 502, '2022-08-15', 'A',  96.00),
(4013, 3011, 506, '2023-08-15', 'C+', 60.00),
(4014, 3012, 504, '2024-08-15', NULL, NULL),
(4015, 3003, 507, '2023-08-15', 'B',  80.00),
(4016, 3005, 508, '2024-08-15', NULL, NULL);

-- ----------------------------------------------------------------------------
-- 15. TELECOM: CALL DETAIL RECORDS (CDR)
-- ----------------------------------------------------------------------------
CREATE TABLE CDR (
    CDR_ID          INT NOT NULL PRIMARY KEY,
    SubscriberID    INT NOT NULL,
    CallDate        DATE,
    CallTime        TIME,
    DurationSeconds INT,
    CallType        VARCHAR(10),      -- Voice / SMS / Data
    CallDirection   VARCHAR(10),      -- Outgoing / Incoming
    DestinationNumber VARCHAR(20),
    DataUsageMB     DECIMAL(8,2),
    Cost            DECIMAL(8,4)
);

INSERT INTO CDR (CDR_ID, SubscriberID, CallDate, CallTime, DurationSeconds, CallType, CallDirection, DestinationNumber, DataUsageMB, Cost) VALUES
(1,  1001, '2024-04-01', '09:10:00', 120, 'Voice', 'Outgoing', '919810001001', 0.00,   0.60),
(2,  1001, '2024-04-01', '11:30:00',  45, 'Voice', 'Incoming', '919810001002', 0.00,   0.00),
(3,  1002, '2024-04-01', '08:00:00',   0, 'SMS',   'Outgoing', '919810001001', 0.00,   0.10),
(4,  1003, '2024-04-01', '18:45:00', 600, 'Voice', 'Outgoing', '919810001004', 0.00,   3.00),
(5,  1003, '2024-04-02', '20:00:00',   0, 'Data',  'Outgoing', '0',            1250.00, 5.00),
(6,  1004, '2024-04-02', '10:15:00', 300, 'Voice', 'Incoming', '919810001005', 0.00,   0.00),
(7,  1005, '2024-04-02', '12:00:00',   0, 'SMS',   'Outgoing', '919810001006', 0.00,   0.10),
(8,  1006, '2024-04-03', '09:30:00', 900, 'Voice', 'Outgoing', '919810001007', 0.00,   4.50),
(9,  1006, '2024-04-03', '22:00:00',   0, 'Data',  'Outgoing', '0',            2500.00, 10.00),
(10, 1007, '2024-04-03', '14:20:00', 150, 'Voice', 'Incoming', '919810001008', 0.00,   0.00),
(11, 1007, '2024-04-04', '07:55:00',   0, 'SMS',   'Outgoing', '919810001009', 0.00,   0.10),
(12, 1008, '2024-04-04', '16:40:00', 180, 'Voice', 'Outgoing', '919810001010', 0.00,   0.90),
(13, 1009, '2024-04-05', '19:05:00',   0, 'Data',  'Outgoing', '0',            800.00,  3.20),
(14, 1010, '2024-04-05', '10:50:00',  45, 'Voice', 'Outgoing', '919810001011', 0.00,   0.20);

-- ----------------------------------------------------------------------------
-- ETL TARGET TABLES (used in Section 8 - ETL Testing)
-- ----------------------------------------------------------------------------
-- DW_SALES_SUMMARY : aggregated target table
CREATE TABLE DW_SALES_SUMMARY (
    OrderYear       INT,
    OrderMonth      INT,
    Category        VARCHAR(50),
    TotalOrders     INT,
    TotalQty        INT,
    TotalSales      DECIMAL(15,2),
    TotalDiscount   DECIMAL(15,2),
    SourceCount     INT
);

-- STG_EMPLOYEES : staging table for migration tests
CREATE TABLE STG_EMPLOYEES (
    EmployeeID      INT,
    FullName        VARCHAR(120),
    Email           VARCHAR(100),
    DeptName        VARCHAR(50),
    HireYear        INT,
    Salary          DECIMAL(10,2),
    LoadDate        DATETIME,
    LoadStatus      VARCHAR(20)
);

-- ============================================================================
-- INDEXES (for performance testing scenarios)
-- ============================================================================
CREATE INDEX idx_emp_dept      ON Employees(DeptID);
CREATE INDEX idx_emp_mgr       ON Employees(ManagerID);
CREATE INDEX idx_ord_cust      ON Orders(CustomerID);
CREATE INDEX idx_ord_date      ON Orders(OrderDate);
CREATE INDEX idx_items_order   ON OrderItems(OrderID);
CREATE INDEX idx_pay_order     ON Payments(OrderID);
CREATE INDEX idx_acc_cust      ON Accounts(CustomerID);
CREATE INDEX idx_txn_acc_date  ON Transactions(AccountID, TransactionDate);
CREATE INDEX idx_pol_cust      ON Policies(CustomerID);
CREATE INDEX idx_clm_policy    ON Claims(PolicyID);
CREATE INDEX idx_adm_student   ON Admissions(StudentID);
CREATE INDEX idx_cdr_sub_date  ON CDR(SubscriberID, CallDate);

-- ============================================================================
-- UPDATE Departments.ManagerID now that Employees exist
-- ============================================================================
UPDATE Departments SET ManagerID = 1001 WHERE DeptID = 10;
UPDATE Departments SET ManagerID = 1005 WHERE DeptID = 20;
UPDATE Departments SET ManagerID = 1007 WHERE DeptID = 30;
UPDATE Departments SET ManagerID = 1009 WHERE DeptID = 40;
UPDATE Departments SET ManagerID = 1012 WHERE DeptID = 50;
UPDATE Departments SET ManagerID = 1014 WHERE DeptID = 60;
UPDATE Departments SET ManagerID = 1016 WHERE DeptID = 70;
UPDATE Departments SET ManagerID = 1018 WHERE DeptID = 80;

-- ============================================================================
-- VIEWS
-- ============================================================================
CREATE OR ALTER VIEW vw_EmployeeDetails AS
SELECT e.EmployeeID, e.FirstName, e.LastName, e.Email,
       d.DeptName, e.Salary, e.JobRole
FROM Employees e
JOIN Departments d ON e.DeptID = d.DeptID
WHERE e.IsActive = 'Y';

CREATE OR ALTER VIEW vw_OrderSummary AS
SELECT o.OrderID, c.FirstName + ' ' + c.LastName AS CustomerName,
       o.OrderDate, o.Status, o.TotalAmount
FROM Orders o
JOIN Customers c ON o.CustomerID = c.CustomerID;

-- ============================================================================
-- STORED PROCEDURE EXAMPLE
-- ============================================================================
CREATE OR ALTER PROCEDURE usp_GetEmployeeByDept
    @DeptID INT
AS
BEGIN
    SELECT EmployeeID, FirstName, LastName, Salary, JobRole
    FROM Employees
    WHERE DeptID = @DeptID AND IsActive = 'Y'
    ORDER BY Salary DESC;
END;

-- ============================================================================
-- FUNCTION EXAMPLE
-- ============================================================================
CREATE OR ALTER FUNCTION dbo.fn_CalculateTax (@Amount DECIMAL(12,2), @Rate DECIMAL(5,2))
RETURNS DECIMAL(12,2)
AS
BEGIN
    RETURN ROUND(@Amount * (@Rate / 100.0), 2);
END;

-- ============================================================================
-- TRIGGER EXAMPLE
-- ============================================================================
CREATE OR ALTER TRIGGER trg_AuditSalaryChanges
ON Employees
AFTER UPDATE
AS
BEGIN
    INSERT INTO Salary_Audit (EmployeeID, OldSalary, NewSalary, ChangedDate, ChangedBy)
    SELECT i.EmployeeID, d.Salary, i.Salary, GETDATE(), SYSTEM_USER
    FROM inserted i
    JOIN deleted d ON i.EmployeeID = d.EmployeeID
    WHERE i.Salary <> d.Salary;
END;

-- Audit table required by trigger above
CREATE TABLE Salary_Audit (
    AuditID     INT IDENTITY(1,1) PRIMARY KEY,
    EmployeeID  INT,
    OldSalary   DECIMAL(10,2),
    NewSalary   DECIMAL(10,2),
    ChangedDate DATETIME,
    ChangedBy   VARCHAR(100)
);

-- ============================================================================
-- END OF SCRIPT
-- ============================================================================
