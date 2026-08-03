"""Generate the professional Word training document."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

import data_bank as db

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output", "SQL_Testing_Training_Guide.docx")

NAVY = RGBColor(0x1F, 0x4E, 0x79)
GRAY = RGBColor(0x40, 0x40, 0x40)


def add_toc_field(doc):
    para = doc.add_paragraph()
    run = para.add_run()
    fldChar = OxmlElement('w:fldChar')
    fldChar.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText')
    instrText.set(qn('xml:space'), 'preserve')
    instrText.text = 'TOC \\o "1-2" \\h \\z \\u'
    fldChar2 = OxmlElement('w:fldChar')
    fldChar2.set(qn('w:fldCharType'), 'separate')
    t = OxmlElement('w:t')
    t.text = "Right-click and choose 'Update Field' to generate the Table of Contents."
    fldChar3 = OxmlElement('w:fldChar')
    fldChar3.set(qn('w:fldCharType'), 'end')
    r_el = run._r
    r_el.append(fldChar)
    r_el.append(instrText)
    r_el.append(fldChar2)
    r_el.append(t)
    r_el.append(fldChar3)


def add_page_number_footer(doc):
    section = doc.sections[0]
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    fldChar1 = OxmlElement('w:fldChar'); fldChar1.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText'); instrText.set(qn('xml:space'), 'preserve')
    instrText.text = "PAGE"
    fldChar2 = OxmlElement('w:fldChar'); fldChar2.set(qn('w:fldCharType'), 'end')
    r = run._r
    r.append(fldChar1); r.append(instrText); r.append(fldChar2)


def add_code(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.font.name = 'Courier New'
    run.font.size = Pt(8.5)
    run.font.color.rgb = RGBColor(0x0B, 0x50, 0x43)
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:fill'), 'F2F2F2')
    p._p.get_or_add_pPr().append(shd)


def add_bullets(doc, items):
    for it in items:
        p = doc.add_paragraph(it, style='List Bullet')
        p.paragraph_format.space_after = Pt(2)


def add_data_table(doc, headers, rows, max_rows=15, widths=None, font_size=8):
    data = rows[:max_rows]
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = 'Light Grid Accent 1'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = str(h)
        for para in hdr[i].paragraphs:
            for run in para.runs:
                run.font.bold = True
                run.font.size = Pt(font_size)
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for row in data:
        cells = table.add_row().cells
        vals = [str(v) for v in row] + [''] * len(headers)
        for i in range(len(headers)):
            cells[i].text = vals[i]
            for para in cells[i].paragraphs:
                for run in para.runs:
                    run.font.size = Pt(font_size)
    if widths:
        for i, w in enumerate(widths):
            for row in table.rows:
                row.cells[i].width = Inches(w)
    if len(data) < len(rows):
        p = doc.add_paragraph(f"... showing {len(data)} of {len(rows)} rows (full data in the Excel workbook).")
        p.runs[0].font.italic = True
        p.runs[0].font.size = Pt(9)


def h1(doc, text):
    doc.add_heading(text, level=1)


def h2(doc, text):
    doc.add_heading(text, level=2)


def h3(doc, text):
    doc.add_heading(text, level=3)


def para(doc, text, bold=False, size=10):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.font.bold = bold
    return p


def build():
    doc = Document()

    # base style
    style = doc.styles['Normal']
    style.font.name = 'Calibri'
    style.font.size = Pt(10)

    # ---------- Cover page ----------
    for _ in range(6):
        doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("SQL TESTING TRAINING PACKAGE")
    run.font.size = Pt(30)
    run.font.bold = True
    run.font.color.rgb = NAVY

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Complete End-to-End SQL & Database Testing Guide")
    run.font.size = Pt(16)
    run.font.color.rgb = GRAY

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Beginner to Expert | Manual Tester to SQL Tester")
    run.font.size = Pt(12)
    run.font.color.rgb = GRAY

    doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Sections 1-18 | Sample Database | 500+ Test Cases | 300+ Scenarios\n"
                    "100+ Defects | 400 Interview Questions | 200 Exercises | ETL & Data Warehouse")
    run.font.size = Pt(11)

    doc.add_page_break()

    # ---------- TOC ----------
    doc.add_heading("Table of Contents", level=1)
    add_toc_field(doc)
    doc.add_page_break()

    add_page_number_footer(doc)

    # ==================================================================
    # SECTION 1
    # ==================================================================
    h1(doc, "SECTION 1 - SQL TESTING FUNDAMENTALS")
    para(doc, "SQL Testing is the process of validating that SQL queries, stored procedures, functions, triggers, views and database objects return correct results per business requirements. Database Testing is the broader discipline covering structure, function, performance and security of the entire data layer.", size=10)
    h2(doc, "1.1 SQL Testing vs Database Testing")
    para(doc, "SQL testing validates the queries and database objects. Database testing is the complete validation of schema, constraints, data, transactions, performance and security. UI testing checks screens; SQL testing checks that the data behind the screen is correct.")
    h2(doc, "1.2 Functional vs SQL vs ETL Testing")
    add_data_table(doc,
        ["Aspect", "Functional Testing", "SQL Testing", "ETL Testing"],
        [
            ["Focus", "Application behavior/UI", "Data correctness & DB objects", "Data movement to warehouse"],
            ["Interface", "Screens, forms", "SQL queries", "ETL jobs + SQL on source/target"],
            ["Scope", "Features & flows", "Queries, procedures, triggers", "Extract, transform, load"],
            ["Data volume", "Small sample", "Small to medium", "Millions of rows"],
        ], max_rows=10, widths=[1.1, 2.2, 2.2, 2.2])
    h2(doc, "1.3 Why SQL Testing is Important")
    add_bullets(doc, [
        "Data is the core business asset - wrong data means wrong decisions and financial loss.",
        "UI can hide data corruption - reports and integrations read raw database data.",
        "Regulatory compliance (SOX, HIPAA, IRDA) requires auditable, accurate data.",
        "Catching data defects early is far cheaper than fixing them in production.",
        "High demand - most serious defects originate in the data layer.",
    ])
    h2(doc, "1.4 SQL Tester Roles & Life Cycle")
    para(doc, "Responsibilities: requirement analysis, test data preparation, SQL query design, testing stored procedures/functions/triggers, data integrity, migration, ETL and report validation, defect reporting with SQL evidence.")
    add_data_table(doc,
        ["Life Cycle Phase", "Key Activities"],
        [
            ["Requirement Analysis", "Study BRD/FRD, identify tables and data rules"],
            ["Test Planning", "Scope, environment, test data strategy, exit criteria"],
            ["Test Data Preparation", "Create baseline and boundary data"],
            ["Test Design", "Write test cases with the exact validation SQL"],
            ["Test Execution", "Run queries, capture and compare actual results"],
            ["Defect Tracking", "Log data defects in Jira/ALM with SQL evidence"],
            ["Regression", "Re-run all validations after fixes"],
            ["Closure", "Test summary report and sign-off"],
        ], max_rows=10, widths=[1.8, 4.9])
    h2(doc, "1.5 Database Architecture & ACID")
    add_data_table(doc,
        ["ACID", "Meaning", "Tester Implication"],
        [
            ["Atomicity", "All-or-nothing transactions", "Partial updates are defects"],
            ["Consistency", "DB stays valid", "Constraints always enforced"],
            ["Isolation", "Concurrent transactions do not interfere", "Test with parallel sessions"],
            ["Durability", "Committed data survives", "Data persists after restart"],
        ], max_rows=10, widths=[1.2, 2.6, 3.0])
    h2(doc, "1.6 Common Databases")
    add_data_table(doc,
        ["Database", "Vendor", "Language", "Common In", "Key Syntax Notes"],
        [
            ["SQL Server", "Microsoft", "T-SQL", "Banking, enterprise", "TOP n, GETDATE(), IDENTITY"],
            ["Oracle", "Oracle", "PL/SQL", "Telecom, banking", "ROWNUM, SYSDATE, NVL"],
            ["MySQL", "Oracle (OSS)", "SQL", "E-commerce, web", "LIMIT, NOW(), AUTO_INCREMENT"],
            ["PostgreSQL", "Open source", "PL/pgSQL", "Fintech, analytics", "LIMIT, NOW(), SERIAL"],
        ], max_rows=10, widths=[1.2, 1.2, 1.0, 1.5, 2.4])

    # ==================================================================
    # SECTION 2
    # ==================================================================
    h1(doc, "SECTION 2 - COMPLETE SQL COMMANDS TRAINING")
    para(doc, "All 15 SQL commands grouped into DDL, DML, DQL, TCL and DCL. Each includes definition, syntax, example and use case.")
    add_data_table(doc,
        ["Command", "Category", "Definition", "Syntax", "Use Case", "Example"],
        db.SQL_COMMANDS, max_rows=15, widths=[1.0, 0.9, 2.4, 2.3, 2.0, 1.8])
    h2(doc, "2.1 Command Category Overview")
    add_data_table(doc,
        ["Category", "Purpose", "Commands", "Rollback possible?"],
        [
            ["DDL", "Define/modify schema", "CREATE, ALTER, DROP, TRUNCATE, RENAME", "No"],
            ["DML", "Manipulate data", "INSERT, UPDATE, DELETE, MERGE", "Yes (in transaction)"],
            ["DQL", "Retrieve data", "SELECT", "n/a"],
            ["TCL", "Manage transactions", "COMMIT, ROLLBACK, SAVEPOINT", "n/a"],
            ["DCL", "Manage permissions", "GRANT, REVOKE", "No"],
        ], max_rows=10, widths=[1.0, 2.4, 2.8, 1.8])

    # ==================================================================
    # SECTION 3
    # ==================================================================
    h1(doc, "SECTION 3 - COMPLETE SQL QUERIES")
    para(doc, "Beginner to expert query reference: SELECT, WHERE, ORDER BY, GROUP BY, HAVING, DISTINCT, CASE, COALESCE, NULLIF, IS NULL, LIKE, IN, BETWEEN, EXISTS, all joins, subqueries, correlated subqueries, CTE, recursive CTE, views, indexes, stored procedures, functions, triggers, temp tables, window functions and aggregations.")
    add_data_table(doc,
        ["Topic", "Explanation", "Syntax", "Example Query", "Expected Output"],
        db.SQL_QUERIES, max_rows=45, widths=[1.1, 1.8, 1.7, 1.9, 1.3])
    h2(doc, "3.1 Query Execution Order")
    add_code(doc, "1. FROM (incl. JOINs) -> 2. WHERE -> 3. GROUP BY -> 4. HAVING -> 5. SELECT -> 6. ORDER BY -> 7. LIMIT/OFFSET")
    para(doc, "Tester trap: column aliases from SELECT cannot be used in WHERE because WHERE executes before SELECT.")
    h2(doc, "3.2 Window Functions Cheat Sheet")
    add_data_table(doc,
        ["Function", "Behavior", "Use Case"],
        [
            ["ROW_NUMBER()", "Unique sequential number per partition", "Deduplication, ranking"],
            ["RANK()", "Rank with gaps on ties", "Competitive ranking"],
            ["DENSE_RANK()", "Rank without gaps", "Compressed ranking"],
            ["LEAD(col)", "Next row's value", "Compare to following row"],
            ["LAG(col)", "Previous row's value", "Period-over-period change"],
            ["FIRST_VALUE(col)", "First value in frame", "Group maximum"],
            ["LAST_VALUE(col)", "Last value in frame", "Group minimum"],
        ], max_rows=10, widths=[1.6, 2.6, 2.6])

    # ==================================================================
    # SECTION 4
    # ==================================================================
    h1(doc, "SECTION 4 - SQL TESTING SCENARIOS (300+ BANK)")
    para(doc, "Every scenario carries: Business Requirement | Tables involved | Test objective | SQL query | Expected result | Validation steps | Defect examples. Below is a representative sample; the full 300+ bank is in the Excel workbook (Sheet4).")
    sc = db.build_scenarios()
    add_data_table(doc,
        ["ID", "Domain", "Business Requirement", "SQL Query", "Expected Result"],
        [[r[0], r[1], r[2], r[5], r[6]] for r in sc],
        max_rows=15, widths=[0.9, 1.4, 2.4, 2.4, 1.5])
    h2(doc, "4.1 How to Expand to 300+ Scenarios")
    para(doc, "For each core scenario, apply test type variations: positive, negative, boundary, performance, security, data quality (NULL/duplicate/orphan/format), integration, regression, migration, and reconciliation. 8 domains x 15 core scenarios x ~25 variations = 300+ unique scenarios.")

    # ==================================================================
    # SECTION 5
    # ==================================================================
    h1(doc, "SECTION 5 - SQL TEST CASES (500+ BANK)")
    para(doc, "Columns: TC_ID | Module | Requirement | Scenario | Test Case | SQL Query | Test Data | Expected Result | Actual Result | Status | Severity | Priority. Full bank in Excel (Sheet3).")
    tc = db.build_test_cases()
    add_data_table(doc,
        ["TC_ID", "Module", "Requirement", "Test Data", "Expected", "Severity", "Priority"],
        [[r[0], r[1], r[2], r[6], r[7], r[10], r[11]] for r in tc],
        max_rows=15, widths=[1.0, 1.3, 3.0, 1.5, 1.5, 0.9, 0.9])
    h2(doc, "5.1 Severity vs Priority")
    add_data_table(doc,
        ["Level", "Severity (impact)", "Priority (urgency)"],
        [
            ["Critical", "Data loss, security breach, money loss", "P1 - fix immediately"],
            ["High", "Major feature broken, wrong data", "P2 - fix in current sprint"],
            ["Medium", "Minor feature wrong, cosmetic data", "P3 - next sprint"],
            ["Low", "Cosmetic, non-functional", "P4 - when time permits"],
        ], max_rows=10, widths=[1.2, 3.4, 2.4])

    # ==================================================================
    # SECTION 6
    # ==================================================================
    h1(doc, "SECTION 6 - SAMPLE DATABASE")
    para(doc, "The complete TrainingDB sample database is provided as an executable SQL script: data/sample_database.sql. It contains 13 tables and 100+ records:")
    add_data_table(doc,
        ["Table", "Domain", "Rows", "Sample Columns"],
        [
            ["Departments", "HRMS/Employee", "8", "DeptID, DeptName, Budget, ManagerID"],
            ["Employees", "HRMS/Employee", "25", "EmployeeID, Salary, DeptID, HireDate"],
            ["Customers", "Retail/E-commerce", "20", "CustomerID, Tier, City, Country"],
            ["Products", "Retail", "20", "ProductID, UnitPrice, CostPrice, StockQty"],
            ["Orders", "E-commerce", "25", "OrderID, CustomerID, TotalAmount, Status"],
            ["OrderItems", "E-commerce", "34", "OrderID, ProductID, Quantity, DiscountPct"],
            ["Payments", "E-commerce/Banking", "25", "PaymentID, OrderID, Amount, Status"],
            ["Accounts", "Banking", "20", "AccountID, AccountType, Balance, Status"],
            ["Transactions", "Banking", "20", "TransactionID, Amount, BalanceAfter, Status"],
            ["Policies", "Insurance", "15", "PolicyID, Premium, CoverageAmount, EndDate"],
            ["Claims", "Insurance", "10", "ClaimID, ClaimAmount, ApprovedAmount, Status"],
            ["Students", "Education", "12", "StudentID, GPA, EnrollmentDate"],
            ["Courses", "Education", "8", "CourseID, Credits, Fees"],
            ["Admissions", "Education", "16", "StudentID, CourseID, Grade, AttendancePct"],
            ["CDR", "Telecom", "14", "CDR_ID, DurationSeconds, Cost, DataUsageMB"],
        ], max_rows=20, widths=[1.2, 1.6, 0.7, 3.4])
    para(doc, "Also included: views (vw_EmployeeDetails, vw_OrderSummary), stored procedure usp_GetEmployeeByDept, function fn_CalculateTax, trigger trg_AuditSalaryChanges, indexes, ETL target tables (DW_SALES_SUMMARY, STG_EMPLOYEES).")
    h2(doc, "6.1 Loading the Database")
    add_code(doc, "-- SQL Server / SSMS:\nEXECUTE data/sample_database.sql\n-- or open the script in SSMS and run against TrainingDB\n-- MySQL/PostgreSQL: run the script in the query tool (adjust IDENTITY/GETDATE syntax if needed)")

    # ==================================================================
    # SECTION 7
    # ==================================================================
    h1(doc, "SECTION 7 - DATA VALIDATION TESTING")
    add_data_table(doc,
        ["Validation", "Query Pattern", "Pass Criteria"],
        [
            ["Source-Target", "SELECT * FROM Src EXCEPT SELECT * FROM Tgt", "0 rows"],
            ["Record count", "COUNT(*) on both sides", "Equal"],
            ["Duplicate", "GROUP BY key HAVING COUNT(*)>1", "0 rows"],
            ["Null", "WHERE col IS NULL", "0 rows (mandatory)"],
            ["Integrity", "HAVING total <> SUM(items)", "0 rows"],
            ["Referential", "LEFT JOIN ... WHERE parent IS NULL", "0 rows"],
            ["Primary key", "GROUP BY pk HAVING COUNT(*)>1; pk IS NULL", "0 rows"],
            ["Foreign key", "constraint present + invalid insert rejected", "error raised"],
            ["Data type", "INFORMATION_SCHEMA + pattern checks", "no violations"],
            ["Truncation", "insert long value, measure LEN", "no silent loss"],
        ], max_rows=12, widths=[1.5, 3.4, 1.9])
    h2(doc, "7.1 Record Count & Reconciliation Example")
    add_code(doc, "SELECT COUNT(*) FROM Source_Orders;   -- expected 25\nSELECT COUNT(*) FROM Target_Orders;    -- expected 25\n\nSELECT * FROM Source_Orders EXCEPT SELECT * FROM Target_Orders;  -- 0 rows\nSELECT * FROM Target_Orders EXCEPT SELECT * FROM Source_Orders;  -- 0 rows")
    h2(doc, "7.2 Data Integrity Example (Order Total)")
    add_code(doc, "SELECT o.OrderID, o.TotalAmount,\n       SUM(oi.Quantity*oi.UnitPrice*(1-oi.DiscountPct/100)) AS CalcTotal\nFROM Orders o JOIN OrderItems oi ON o.OrderID = oi.OrderID\nGROUP BY o.OrderID, o.TotalAmount\nHAVING o.TotalAmount <> SUM(oi.Quantity*oi.UnitPrice*(1-oi.DiscountPct/100));\n-- Expected: 0 rows")

    # ==================================================================
    # SECTION 8
    # ==================================================================
    h1(doc, "SECTION 8 - ETL TESTING FOR SQL TESTERS")
    para(doc, "ETL = Extract, Transform, Load. The tester validates each stage: source (extract correctness), transformation (business rules), target (shape/counts/totals) plus completeness and accuracy.")
    add_data_table(doc,
        ["Stage", "What to Validate", "Example Query"],
        [
            ["Extract (source)", "Correct data read", "SELECT COUNT(*) FROM Source_Sales"],
            ["Transform (staging)", "Rules applied", "Recompute aggregation, compare with EXCEPT"],
            ["Load (target)", "Shape, counts, totals", "SELECT SUM(TotalSales) FROM Target_Sales_Summary"],
            ["Completeness", "No records lost", "Key-set comparison (EXCEPT)"],
            ["Accuracy", "Values correct", "Spot checks vs manual calculation"],
        ], max_rows=10, widths=[1.6, 2.2, 3.0])
    h2(doc, "8.1 Sample ETL Test Cases")
    add_data_table(doc,
        ["ID", "Stage", "Validation", "SQL Query", "Expected Result", "Notes"],
        db.ETL_CASES, max_rows=12, widths=[0.9, 0.9, 2.3, 1.9, 1.2, 1.0])

    # ==================================================================
    # SECTION 9
    # ==================================================================
    h1(doc, "SECTION 9 - DEFECTS IN SQL TESTING (100+ BANK)")
    para(doc, "Every defect includes title, description, root cause, SQL used, expected vs actual result, severity and priority. Full 100+ bank in Excel (Sheet6). Sample:")
    df = db.build_defects()
    add_data_table(doc,
        ["ID", "Title", "Root Cause", "Expected", "Actual", "Severity", "Priority"],
        [[r[0], r[1], r[3], r[5], r[6], r[7], r[8]] for r in df],
        max_rows=15, widths=[0.9, 2.3, 1.8, 1.2, 1.2, 0.8, 0.8])
    h2(doc, "9.1 Defect Life Cycle")
    para(doc, "New -> Open -> In Progress -> Fixed -> Retest -> Verified -> Closed (with possible Rejected / Duplicate / Not a Bug / Deferred).")

    # ==================================================================
    # SECTION 10
    # ==================================================================
    h1(doc, "SECTION 10 - REAL-TIME PROJECT EXAMPLES")
    h2(doc, "10.1 Banking - Fund Transfer")
    para(doc, "Requirement: transfer updates both accounts atomically; failed transfers must not alter balances; audit record required.")
    add_code(doc, "-- Verify transfer atomicity\nSELECT AccountID, Balance FROM Accounts WHERE AccountID IN (1, 3);\n-- Verify audit trail\nSELECT * FROM Transfer_Audit WHERE FromAccount = 1 ORDER BY AuditID DESC;")
    h2(doc, "10.2 Insurance - Claims Processing")
    add_code(doc, "-- Claims exceeding coverage\nSELECT c.ClaimNumber, c.ApprovedAmount, p.CoverageAmount\nFROM Claims c JOIN Policies p ON c.PolicyID = p.PolicyID\nWHERE c.ApprovedAmount > p.CoverageAmount;   -- expected 0 rows")
    h2(doc, "10.3 Retail - Inventory & Sales Reconciliation")
    add_code(doc, "-- Negative stock detection\nSELECT ProductID, StockQty FROM Products WHERE StockQty < 0;  -- expected 0 rows\n-- Daily totals vs report\nSELECT CAST(OrderDate AS DATE), SUM(TotalAmount)\nFROM Orders GROUP BY CAST(OrderDate AS DATE);")
    h2(doc, "10.4 Healthcare - Patient Billing")
    add_code(doc, "-- Bill total vs items\nSELECT b.BillID, b.TotalAmount, SUM(bi.Amount)\nFROM Bills b JOIN BillItems bi ON b.BillID = bi.BillID\nGROUP BY b.BillID, b.TotalAmount\nHAVING b.TotalAmount <> SUM(bi.Amount);  -- expected 0 rows")
    h2(doc, "10.5 Telecom - Billing Cycle")
    add_code(doc, "-- Voice cost validation\nSELECT CDR_ID, Cost, ROUND(DurationSeconds/60.0*0.30, 2) AS Calc\nFROM CDR WHERE CallType='Voice' AND CallDirection='Outgoing'\nAND Cost <> ROUND(DurationSeconds/60.0*0.30, 2);  -- expected 0 rows")

    # ==================================================================
    # SECTION 11
    # ==================================================================
    h1(doc, "SECTION 11 - SQL INTERVIEW PREPARATION")
    para(doc, "Full 400-question bank (100 Beginner + 100 Intermediate + 100 Advanced + 100 SQL Testing) with answers is in the Excel workbook (Sheet7). Sample below.")
    iq = db.build_interview()
    add_data_table(doc,
        ["Level", "Question", "Answer"],
        iq, max_rows=15, widths=[1.0, 3.2, 3.4])
    h2(doc, "11.1 STAR Method")
    para(doc, "Situation: describe context. Task: your responsibility. Action: what you did (queries, approach). Result: measurable outcome.")

    # ==================================================================
    # SECTION 12
    # ==================================================================
    h1(doc, "SECTION 12 - PRACTICE ASSIGNMENTS")
    para(doc, "200 exercises (50 per level) with answers. Full set in the Excel workbook (Sheet8) and docs/12-practice-assignments.md. Sample:")
    asg = db.build_assignments()
    add_data_table(doc,
        ["ID", "Level", "Question", "Answer"],
        asg, max_rows=12, widths=[0.9, 1.1, 3.2, 3.0])

    # ==================================================================
    # SECTIONS 13-15
    # ==================================================================
    h1(doc, "SECTIONS 13-15 - EXCEL, WORD, PDF DELIVERABLES")
    add_bullets(doc, [
        "Section 13: Excel workbook (SQL_Testing_Training_Workbook.xlsx) with 8 data sheets + README.",
        "Section 14: This Word document - professional formatting, TOC, headings, page numbers.",
        "Section 15: PDF training guide with TOC, chapters, diagrams, query examples, test cases and interview questions.",
    ])

    # ==================================================================
    # SECTION 16
    # ==================================================================
    h1(doc, "SECTION 16 - REAL PROJECT SQL TESTING")
    add_data_table(doc,
        ["Validation Category", "SQL Pattern", "Expected"],
        [
            ["Front-end vs DB", "SELECT col FROM t WHERE key = <UI value>", "UI == DB"],
            ["API vs DB", "SELECT fields FROM t WHERE key IN (<API list>)", "1:1 mapping"],
            ["Report", "Recompute report logic from base tables", "Matches report"],
            ["Batch job", "Before/after state comparison", "Job effect correct"],
            ["Migration", "EXCEPT + COUNT + SUM + FK checks", "Complete & accurate"],
            ["Data warehouse", "Grain counts, measure sums, dimension keys, SCD", "Reconciled"],
        ], max_rows=10, widths=[1.6, 3.0, 2.2])
    h2(doc, "16.1 Front-end vs Database Example")
    add_code(doc, "SELECT OrderID, TotalAmount FROM Orders WHERE OrderID = 9001;\n-- UI shows 1349.97 and DB must show 1349.97")

    # ==================================================================
    # SECTION 17
    # ==================================================================
    h1(doc, "SECTION 17 - ADVANCED SQL TESTING")
    h2(doc, "17.1 Performance & Execution Plans")
    add_code(doc, "SET STATISTICS TIME ON;\nSET STATISTICS IO ON;\nSELECT * FROM Orders WHERE OrderDate >= '2024-01-01' AND OrderDate < '2024-02-01';\nSET STATISTICS IO OFF;\nSET STATISTICS TIME OFF;")
    para(doc, "Inspect the execution plan for index scans (suggest missing index), key lookups, sort operators and spools. Compare estimated vs actual rows.")
    h2(doc, "17.2 Index Testing")
    add_code(doc, "-- Before: record time/logical reads\nSELECT * FROM Orders WHERE CustomerID = 5001;\n-- Create index\nCREATE NONCLUSTERED INDEX IX_Orders_CustomerID ON Orders(CustomerID);\n-- After: verify index seek + faster time\nSELECT * FROM Orders WHERE CustomerID = 5001;")
    h2(doc, "17.3 Transaction, Concurrency & Deadlock Testing")
    add_bullets(doc, [
        "Atomicity: force a failure mid-transaction and verify no partial update after ROLLBACK.",
        "Isolation: verify uncommitted data is invisible to other sessions (except READ UNCOMMITTED).",
        "Durability: COMMIT, restart the database, verify data persisted.",
        "Concurrency: two sessions updating the same row - watch for lost updates; final value must be correct.",
        "Deadlocks: two sessions updating rows in opposite order; one is chosen as victim (error 1205) - the app must retry.",
    ])
    h2(doc, "17.4 Security Testing")
    add_bullets(doc, [
        "Permissions: restricted users must get 'permission denied' on sensitive queries.",
        "SQL injection: test payloads such as ' OR '1'='1; ensure parameterized queries.",
        "Data masking: PII must be masked in non-production environments.",
        "Encryption/audit: TDE enabled, audit logs capture who/when/what.",
    ])

    # ==================================================================
    # SECTION 18
    # ==================================================================
    h1(doc, "SECTION 18 - COMPLETE TESTER ROADMAP (Manual Tester to SQL Tester)")
    h2(doc, "18.1 30 Day Plan")
    add_data_table(doc,
        ["Days", "Focus", "Exit Criteria"],
        [
            ["1-7", "SQL basics: SELECT, WHERE, ORDER BY, CASE, DISTINCT, LIMIT/TOP", "Answer beginner questions confidently"],
            ["8-14", "Joins & aggregation: all joins, GROUP BY, HAVING, aggregates", "Solve exercises 1-50"],
            ["15-21", "Subqueries, CTEs, window functions", "Solve exercises 51-100"],
            ["22-30", "DB objects & validation queries (counts, duplicates, nulls, orphans)", "Test a basic module end-to-end"],
        ], max_rows=10, widths=[1.0, 3.6, 2.4])
    h2(doc, "18.2 60 Day Plan")
    add_data_table(doc,
        ["Days", "Focus", "Exit Criteria"],
        [
            ["31-40", "Test case design (12-column template), positive/negative/boundary", "50 test cases written"],
            ["41-48", "Data validation suite (source-target, counts, integrity, types)", "Full validation runbook"],
            ["49-55", "ETL concepts: staging, transformation, reconciliation, SCD", "Test a simple ETL load"],
            ["56-60", "Defect management in Jira with SQL evidence + STAR stories", "5 STAR stories drafted"],
        ], max_rows=10, widths=[1.0, 3.6, 2.4])
    h2(doc, "18.3 90 Day Plan")
    add_data_table(doc,
        ["Days", "Focus", "Exit Criteria"],
        [
            ["61-70", "Advanced: performance queries, execution plans, index testing", "Diagnose a slow query"],
            ["71-78", "Migration & DW validation, security testing", "Validate a migration"],
            ["79-85", "Real project simulation with full documentation", "Complete test summary report"],
            ["86-90", "Interview prep: 400-question bank, STAR answers, mock interviews", "Interview confidence"],
        ], max_rows=10, widths=[1.0, 3.6, 2.4])
    h2(doc, "18.4 Daily Practice Schedule")
    add_data_table(doc,
        ["Time", "Activity"],
        [
            ["07:30-08:00", "Write 5 queries by hand"],
            ["12:30-13:00", "Execute queries on the sample database"],
            ["18:30-19:00", "Test case writing / defect logging practice"],
            ["21:00-21:30", "Review 5 interview questions"],
            ["Weekend", "One full project simulation (banking/retail/insurance)"],
        ], max_rows=10, widths=[1.6, 4.6])

    # closing
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("End of SQL Testing Training Package\nHappy Testing!")
    run.font.size = Pt(11)
    run.font.italic = True

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    doc.save(OUT)
    print("Word document saved:", OUT)


if __name__ == "__main__":
    build()
