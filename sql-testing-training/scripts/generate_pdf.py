import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    Preformatted, PageBreak, NextPageTemplate, KeepTogether,
)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

import data_bank as db

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "output", "SQL_Testing_Training_Guide.pdf")

NAVY = colors.HexColor("#1F3864")
GRAY = colors.HexColor("#595959")
ACCENT = colors.HexColor("#2E75B6")
CODEBG = colors.HexColor("#F2F2F2")
NAVY_LIGHT = colors.HexColor("#DEEAF6")

styles = getSampleStyleSheet()
H1 = ParagraphStyle('H1', parent=styles['Heading1'], textColor=NAVY,
                    fontSize=16, spaceBefore=14, spaceAfter=8, leading=20)
H2 = ParagraphStyle('H2', parent=styles['Heading2'], textColor=ACCENT,
                    fontSize=13, spaceBefore=10, spaceAfter=6, leading=16)
BODY = ParagraphStyle('BODY', parent=styles['BodyText'], fontSize=9.5,
                      leading=13, spaceAfter=6, alignment=TA_LEFT)
BULLET = ParagraphStyle('BULLET', parent=styles['BodyText'], fontSize=9.5,
                        leading=13, leftIndent=18, bulletIndent=4, spaceAfter=2)
CODE = ParagraphStyle('CODE', parent=styles['Code'], fontSize=8, leading=10,
                      backColor=CODEBG, borderPadding=5, spaceAfter=6)
SMALL = ParagraphStyle('SMALL', parent=styles['BodyText'], fontSize=8,
                       leading=10, textColor=GRAY)
COVER_TITLE = ParagraphStyle('COVER_TITLE', parent=styles['Title'], fontSize=28,
                             textColor=NAVY, alignment=TA_CENTER, leading=34)
COVER_SUB = ParagraphStyle('COVER_SUB', parent=styles['BodyText'], fontSize=14,
                           textColor=GRAY, alignment=TA_CENTER, leading=18, spaceBefore=8)
COVER_LINE = ParagraphStyle('COVER_LINE', parent=styles['BodyText'], fontSize=10,
                            alignment=TA_CENTER, leading=14, spaceBefore=4)

TOC_HEAD = ParagraphStyle('TOC_HEAD', parent=styles['Heading1'], textColor=NAVY,
                          fontSize=18, spaceAfter=12)


def esc(text):
    return (str(text).replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;'))


class TrainingDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        super().__init__(filename, **kw)
        self.toc_levels = {}
        self.chapter_titles = []

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            style = flowable.style.name
            if style == 'H1':
                key = 'h1-%s' % flowable.getPlainText()
                self.toc_levels[key] = (self.page, flowable.getPlainText())
                self.canv.bookmarkPage(key)
                self.canv.addOutlineEntry(flowable.getPlainText(), key, level=0)
                self.chapter_titles.append(flowable.getPlainText())
                self.notify('TOCEntry', (0, flowable.getPlainText(), self.page))
            elif style == 'H2':
                key = 'h2-%s-%d' % (flowable.getPlainText(), id(flowable))
                self.canv.bookmarkPage(key)
                self.notify('TOCEntry', (1, flowable.getPlainText(), self.page))


def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFont('Helvetica', 8)
    canvas.setFillColor(GRAY)
    page = canvas.getPageNumber()
    if page > 2:
        canvas.drawRightString(A4[0] - 0.75 * inch, 0.5 * inch,
                               "Page %d" % page)
        canvas.setFillColor(NAVY)
        canvas.drawString(0.75 * inch, A4[1] - 0.5 * inch,
                          "SQL Testing Training Package")
        canvas.setStrokeColor(ACCENT)
        canvas.line(0.75 * inch, A4[1] - 0.55 * inch,
                    A4[0] - 0.75 * inch, A4[1] - 0.55 * inch)
    canvas.restoreState()


def cover(story):
    story.append(Spacer(1, 1.2 * inch))
    story.append(Paragraph("SQL TESTING TRAINING PACKAGE", COVER_TITLE))
    story.append(Spacer(1, 0.2 * inch))
    story.append(Paragraph(
        "Complete End-to-End SQL &amp; Database Testing Guide", COVER_SUB))
    story.append(Paragraph("Beginner to Expert | Manual Tester to SQL Tester", COVER_SUB))
    story.append(Spacer(1, 0.5 * inch))
    story.append(Paragraph(
        "18 Sections  |  Sample Database  |  500+ Test Cases  |  300+ Scenarios", COVER_LINE))
    story.append(Paragraph(
        "100+ Defects  |  400 Interview Questions  |  200 Exercises  |  ETL &amp; Data Warehouse", COVER_LINE))
    story.append(Spacer(1, 0.7 * inch))
    story.append(Paragraph(
        "A complete package for manual testers, SQL testers, database testers "
        "and ETL QA engineers - with ready-to-use query banks, test case templates, "
        "defect reports and real project examples.", ParagraphStyle(
            'COVER_BODY', parent=BODY, alignment=TA_CENTER, fontSize=10)))
    story.append(NextPageTemplate('body'))
    story.append(PageBreak())


def toc(story):
    story.append(Paragraph("Table of Contents", TOC_HEAD))
    t = TableOfContents()
    t.levelStyles = [
        ParagraphStyle('toc1', fontSize=10, leading=16, leftIndent=6,
                       textColor=NAVY, fontName='Helvetica-Bold'),
        ParagraphStyle('toc2', fontSize=9, leading=13, leftIndent=24,
                       textColor=colors.black),
    ]
    story.append(t)
    story.append(PageBreak())


def h1(story, text):
    story.append(Paragraph(esc(text), H1))


def h2(story, text):
    story.append(Paragraph(esc(text), H2))


def para(story, text):
    story.append(Paragraph(esc(text), BODY))


def bullets(story, items):
    for it in items:
        story.append(Paragraph(esc(it), BULLET, bulletText='\u2022'))


def code(story, text):
    story.append(Preformatted(text, CODE))


def table(story, headers, rows, col_widths, font_size=7.5, max_rows=12):
    data = [headers] + [[str(c) for c in r] for r in rows[:max_rows]]
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), NAVY),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), font_size),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1),
         [colors.white, NAVY_LIGHT]),
        ('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor("#B0B0B0")),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ]))
    story.append(t)
    if len(rows) > max_rows:
        story.append(Spacer(1, 2))
        story.append(Paragraph(
            "Showing %d of %d rows - full data in the Excel workbook."
            % (max_rows, len(rows)), SMALL))
    story.append(Spacer(1, 6))


def build():
    doc = TrainingDoc(OUT, pagesize=A4,
                      leftMargin=0.75 * inch, rightMargin=0.75 * inch,
                      topMargin=0.75 * inch, bottomMargin=0.75 * inch,
                      title="SQL Testing Training Package",
                      author="SQL Testing Training")
    frame_cover = Frame(0.75 * inch, 0.75 * inch, A4[0] - 1.5 * inch,
                        A4[1] - 1.5 * inch, id='cover')
    frame_body = Frame(0.75 * inch, 0.75 * inch, A4[0] - 1.5 * inch,
                       A4[1] - 1.5 * inch, id='body')
    doc.addPageTemplates([
        PageTemplate(id='cover', frames=[frame_cover], onPage=on_page),
        PageTemplate(id='body', frames=[frame_body], onPage=on_page),
    ])

    story = []
    cover(story)
    toc(story)

    W = 6.98  # usable width in inches

    # ---------------------------------------------------------------- S1
    h1(story, "SECTION 1 - SQL TESTING FUNDAMENTALS")
    para(story, "SQL Testing validates that SQL queries, stored procedures, functions, "
         "triggers, views and database objects return correct results per business "
         "requirements. Database Testing is the broader discipline covering structure, "
         "function, performance and security of the entire data layer.")
    h2(story, "1.1 SQL Testing vs Database Testing")
    table(story,
          ["Aspect", "Functional Testing", "SQL Testing", "ETL Testing"],
          [["Focus", "Application behavior/UI", "Data correctness & DB objects", "Data movement to warehouse"],
           ["Interface", "Screens, forms", "SQL queries", "ETL jobs + SQL on source/target"],
           ["Scope", "Features & flows", "Queries, procedures, triggers", "Extract, transform, load"],
           ["Data volume", "Small sample", "Small to medium", "Millions of rows"]],
          [0.9 * inch, 1.55 * inch, 2.35 * inch, 2.18 * inch])
    h2(story, "1.2 Why SQL Testing is Important")
    bullets(story, [
        "Data is the core business asset - wrong data means wrong decisions and financial loss.",
        "UI can hide data corruption - reports and integrations read raw database data.",
        "Regulatory compliance (SOX, HIPAA, IRDA) requires auditable, accurate data.",
        "Catching data defects early is far cheaper than fixing them in production.",
    ])
    h2(story, "1.3 SQL Tester Life Cycle")
    table(story,
          ["Life Cycle Phase", "Key Activities"],
          [["Requirement Analysis", "Study BRD/FRD, identify tables and data rules"],
           ["Test Planning", "Scope, environment, test data strategy, exit criteria"],
           ["Test Design", "Write test cases with the exact validation SQL"],
           ["Test Execution", "Run queries, capture and compare actual results"],
           ["Defect Tracking", "Log data defects in Jira/ALM with SQL evidence"]],
          [1.6 * inch, 5.38 * inch])
    h2(story, "1.4 ACID Properties")
    table(story,
          ["ACID", "Meaning", "Tester Implication"],
          [["Atomicity", "All-or-nothing transactions", "Partial updates are defects"],
           ["Consistency", "DB stays valid", "Constraints always enforced"],
           ["Isolation", "Concurrent transactions do not interfere", "Test with parallel sessions"],
           ["Durability", "Committed data survives", "Data persists after restart"]],
          [0.9 * inch, 2.6 * inch, 3.48 * inch])

    # ---------------------------------------------------------------- S2
    h1(story, "SECTION 2 - COMPLETE SQL COMMANDS TRAINING")
    para(story, "All 15 SQL commands grouped into DDL, DML, DQL, TCL and DCL. Each includes "
         "definition, syntax, use case and example.")
    table(story,
          ["Command", "Category", "Definition", "Syntax", "Use Case"],
          [[r[0], r[1], r[2], r[3], r[4]] for r in db.SQL_COMMANDS],
          [0.8 * inch, 0.65 * inch, 1.85 * inch, 1.95 * inch, 1.73 * inch])
    h2(story, "2.1 Command Category Overview")
    table(story,
          ["Category", "Purpose", "Commands", "Rollback possible?"],
          [["DDL", "Define/modify schema", "CREATE, ALTER, DROP, TRUNCATE, RENAME", "No"],
           ["DML", "Manipulate data", "INSERT, UPDATE, DELETE, MERGE", "Yes (in transaction)"],
           ["DQL", "Retrieve data", "SELECT", "n/a"],
           ["TCL", "Manage transactions", "COMMIT, ROLLBACK, SAVEPOINT", "n/a"],
           ["DCL", "Manage permissions", "GRANT, REVOKE", "No"]],
          [0.9 * inch, 2.1 * inch, 2.5 * inch, 1.48 * inch])

    # ---------------------------------------------------------------- S3
    h1(story, "SECTION 3 - COMPLETE SQL QUERIES")
    para(story, "Beginner to expert query reference: SELECT, WHERE, ORDER BY, GROUP BY, "
         "HAVING, DISTINCT, CASE, COALESCE, NULLIF, IS NULL, LIKE, IN, BETWEEN, EXISTS, "
         "all joins, subqueries, correlated subqueries, CTE, recursive CTE, views, indexes, "
         "stored procedures, functions, triggers, temp tables, window functions and aggregations.")
    table(story,
          ["Topic", "Explanation", "Example Query", "Expected Output"],
          [[r[0], r[1], r[3], r[4]] for r in db.SQL_QUERIES],
          [1.05 * inch, 2.05 * inch, 2.35 * inch, 1.53 * inch])
    h2(story, "3.1 Query Execution Order")
    code(story, "1. FROM (incl. JOINs) -> 2. WHERE -> 3. GROUP BY -> 4. HAVING -> 5. SELECT -> 6. ORDER BY -> 7. LIMIT/OFFSET")
    para(story, "Tester trap: column aliases from SELECT cannot be used in WHERE because "
         "WHERE executes before SELECT.")

    # ---------------------------------------------------------------- S4
    h1(story, "SECTION 4 - SQL TESTING SCENARIOS (300+ BANK)")
    sc = db.build_scenarios()
    para(story, "Every scenario carries: Business Requirement | Tables involved | Test objective "
         "| SQL query | Expected result | Validation steps | Defect examples. Sample below; full "
         "bank in Excel.")
    table(story,
          ["ID", "Domain", "Business Requirement", "SQL Query", "Expected Result"],
          [[r[0], r[1], r[2], r[5], r[6]] for r in sc],
          [0.7 * inch, 1.15 * inch, 2.15 * inch, 1.75 * inch, 1.23 * inch])
    h2(story, "4.1 How to Expand to 300+ Scenarios")
    para(story, "For each core scenario apply test type variations: positive, negative, boundary, "
         "performance, security, data quality (NULL/duplicate/orphan/format), integration, "
         "regression, migration and reconciliation. 8 domains x 15 core scenarios x ~25 "
         "variations = 300+ unique scenarios.")

    # ---------------------------------------------------------------- S5
    h1(story, "SECTION 5 - SQL TEST CASES (500+ BANK)")
    tc = db.build_test_cases()
    para(story, "Columns: TC_ID | Module | Requirement | Scenario | Test Case | SQL Query | "
         "Test Data | Expected Result | Actual Result | Status | Severity | Priority. Sample below.")
    table(story,
          ["TC_ID", "Module", "Requirement", "Test Data", "Expected", "Severity", "Priority"],
          [[r[0], r[1], r[2], r[6], r[7], r[10], r[11]] for r in tc],
          [0.75 * inch, 1.05 * inch, 2.05 * inch, 1.15 * inch, 1.05 * inch, 0.5 * inch, 0.48 * inch])
    h2(story, "5.1 Severity vs Priority")
    table(story,
          ["Level", "Severity (impact)", "Priority (urgency)"],
          [["Critical", "Data loss, security breach, money loss", "P1 - fix immediately"],
           ["High", "Major feature broken, wrong data", "P2 - fix in current sprint"],
           ["Medium", "Minor feature wrong, cosmetic data", "P3 - next sprint"],
           ["Low", "Cosmetic, non-functional", "P4 - when time permits"]],
          [0.85 * inch, 3.35 * inch, 2.78 * inch])

    # ---------------------------------------------------------------- S6
    h1(story, "SECTION 6 - SAMPLE DATABASE")
    para(story, "The complete TrainingDB sample database is provided as an executable SQL "
         "script (data/sample_database.sql) with 15 tables and 100+ records.")
    table(story,
          ["Table", "Domain", "Rows", "Sample Columns"],
          [["Departments", "HRMS/Employee", "8", "DeptID, DeptName, Budget, ManagerID"],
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
           ["CDR", "Telecom", "14", "CDR_ID, DurationSeconds, Cost, DataUsageMB"]],
          [1.05 * inch, 1.45 * inch, 0.55 * inch, 3.93 * inch])
    para(story, "Also included: views (vw_EmployeeDetails, vw_OrderSummary), stored procedure "
         "usp_GetEmployeeByDept, function fn_CalculateTax, trigger trg_AuditSalaryChanges, "
         "indexes, ETL target tables (DW_SALES_SUMMARY, STG_EMPLOYEES).")
    h2(story, "6.1 Loading the Database")
    code(story, "-- SQL Server / SSMS: execute data/sample_database.sql against TrainingDB\n"
                "-- MySQL/PostgreSQL: run in query tool (adjust IDENTITY/GETDATE syntax if needed)")

    # ---------------------------------------------------------------- S7
    h1(story, "SECTION 7 - DATA VALIDATION TESTING")
    para(story, "Systematic data validation catches defects that UI testing cannot see. The "
         "core validations below are the daily toolkit of a SQL tester.")
    table(story,
          ["Validation", "Query Pattern", "Pass Criteria"],
          [["Source-Target", "SELECT * FROM Src EXCEPT SELECT * FROM Tgt", "0 rows"],
           ["Record count", "COUNT(*) on both sides", "Equal"],
           ["Duplicate", "GROUP BY key HAVING COUNT(*)>1", "0 rows"],
           ["Null", "WHERE col IS NULL", "0 rows (mandatory)"],
           ["Integrity", "HAVING total <> SUM(items)", "0 rows"],
           ["Referential", "LEFT JOIN ... WHERE parent IS NULL", "0 rows"],
           ["Primary key", "GROUP BY pk HAVING COUNT(*)>1; pk IS NULL", "0 rows"],
           ["Foreign key", "constraint present + invalid insert rejected", "error raised"],
           ["Data type", "INFORMATION_SCHEMA + pattern checks", "no violations"],
           ["Truncation", "insert long value, measure LEN", "no silent loss"]],
          [1.15 * inch, 3.6 * inch, 2.23 * inch])
    h2(story, "7.1 Record Count & Reconciliation Example")
    code(story, "SELECT COUNT(*) FROM Source_Orders;   -- expected 25\n"
                "SELECT COUNT(*) FROM Target_Orders;    -- expected 25\n"
                "\n"
                "SELECT * FROM Source_Orders EXCEPT SELECT * FROM Target_Orders;  -- 0 rows\n"
                "SELECT * FROM Target_Orders EXCEPT SELECT * FROM Source_Orders;  -- 0 rows")
    h2(story, "7.2 Data Integrity Example (Order Total)")
    code(story, "SELECT o.OrderID, o.TotalAmount,\n"
                "       SUM(oi.Quantity*oi.UnitPrice*(1-oi.DiscountPct/100)) AS CalcTotal\n"
                "FROM Orders o JOIN OrderItems oi ON o.OrderID = oi.OrderID\n"
                "GROUP BY o.OrderID, o.TotalAmount\n"
                "HAVING o.TotalAmount <> SUM(oi.Quantity*oi.UnitPrice*(1-oi.DiscountPct/100));\n"
                "-- Expected: 0 rows")

    # ---------------------------------------------------------------- S8
    h1(story, "SECTION 8 - ETL TESTING FOR SQL TESTERS")
    para(story, "ETL = Extract, Transform, Load. The tester validates each stage: source "
         "(extract correctness), transformation (business rules), target (shape/counts/totals) "
         "plus completeness and accuracy.")
    table(story,
          ["Stage", "What to Validate", "Example Query"],
          [["Extract (source)", "Correct data read", "SELECT COUNT(*) FROM Source_Sales"],
           ["Transform (staging)", "Rules applied", "Recompute aggregation, compare with EXCEPT"],
           ["Load (target)", "Shape, counts, totals", "SELECT SUM(TotalSales) FROM Target_Sales_Summary"],
           ["Completeness", "No records lost", "Key-set comparison (EXCEPT)"],
           ["Accuracy", "Values correct", "Spot checks vs manual calculation"]],
          [1.35 * inch, 2.3 * inch, 3.33 * inch])
    h2(story, "8.1 Sample ETL Test Cases")
    table(story,
          ["ID", "Stage", "Validation", "Expected Result"],
          [[r[0], r[1], r[2], r[4]] for r in db.ETL_CASES],
          [0.85 * inch, 0.85 * inch, 3.7 * inch, 1.58 * inch])

    # ---------------------------------------------------------------- S9
    h1(story, "SECTION 9 - DEFECTS IN SQL TESTING (100+ BANK)")
    df = db.build_defects()
    para(story, "Every defect includes title, description, root cause, SQL used, expected vs "
         "actual result, severity and priority. Sample below; full bank in Excel.")
    table(story,
          ["ID", "Title", "Root Cause", "Expected", "Actual", "Severity", "Priority"],
          [[r[0], r[1], r[3], r[5], r[6], r[7], r[8]] for r in df],
          [0.75 * inch, 1.75 * inch, 1.55 * inch, 1.0 * inch, 1.0 * inch, 0.5 * inch, 0.43 * inch])
    h2(story, "9.1 Defect Life Cycle")
    para(story, "New -> Open -> In Progress -> Fixed -> Retest -> Verified -> Closed "
         "(with possible Rejected / Duplicate / Not a Bug / Deferred).")

    # ---------------------------------------------------------------- S10
    h1(story, "SECTION 10 - REAL-TIME PROJECT EXAMPLES")
    h2(story, "10.1 Banking - Fund Transfer")
    code(story, "-- Verify transfer atomicity\n"
                "SELECT AccountID, Balance FROM Accounts WHERE AccountID IN (1, 3);\n"
                "-- Verify audit trail\n"
                "SELECT * FROM Transfer_Audit WHERE FromAccount = 1 ORDER BY AuditID DESC;")
    h2(story, "10.2 Insurance - Claims Processing")
    code(story, "-- Claims exceeding coverage\n"
                "SELECT c.ClaimNumber, c.ApprovedAmount, p.CoverageAmount\n"
                "FROM Claims c JOIN Policies p ON c.PolicyID = p.PolicyID\n"
                "WHERE c.ApprovedAmount > p.CoverageAmount;   -- expected 0 rows")
    h2(story, "10.3 Retail - Inventory & Sales Reconciliation")
    code(story, "-- Negative stock detection\n"
                "SELECT ProductID, StockQty FROM Products WHERE StockQty < 0;  -- expected 0 rows\n"
                "-- Daily totals vs report\n"
                "SELECT CAST(OrderDate AS DATE), SUM(TotalAmount)\n"
                "FROM Orders GROUP BY CAST(OrderDate AS DATE);")

    # ---------------------------------------------------------------- S11
    h1(story, "SECTION 11 - SQL INTERVIEW PREPARATION")
    iq = db.build_interview()
    para(story, "Full 400-question bank (100 Beginner + 100 Intermediate + 100 Advanced + "
         "100 SQL Testing) with answers is in the Excel workbook. Sample below.")
    table(story,
          ["Level", "Question", "Answer"],
          iq, [0.9 * inch, 2.9 * inch, 3.18 * inch], max_rows=10)
    h2(story, "11.1 STAR Method")
    para(story, "Situation: describe context. Task: your responsibility. Action: what you did "
         "(queries, approach). Result: measurable outcome.")

    # ---------------------------------------------------------------- S12
    h1(story, "SECTION 12 - PRACTICE ASSIGNMENTS")
    asg = db.build_assignments()
    para(story, "200 exercises (50 per level: Beginner, Intermediate, Advanced, Expert) with "
         "answers. Full set in Excel and docs/12-practice-assignments.md. Sample:")
    table(story,
          ["ID", "Level", "Question", "Answer"],
          asg, [0.7 * inch, 0.95 * inch, 2.6 * inch, 2.73 * inch], max_rows=10)

    # ---------------------------------------------------------------- S13-15
    h1(story, "SECTIONS 13-15 - EXCEL, WORD, PDF DELIVERABLES")
    bullets(story, [
        "Section 13: Excel workbook (SQL_Testing_Training_Workbook.xlsx) - 8 data sheets + README.",
        "Section 14: Word training guide (SQL_Testing_Training_Guide.docx) - TOC, headings, page numbers.",
        "Section 15: This PDF training guide with TOC, chapters, tables, query examples, test cases and interview questions.",
    ])

    # ---------------------------------------------------------------- S16
    h1(story, "SECTION 16 - REAL PROJECT SQL TESTING")
    table(story,
          ["Validation Category", "SQL Pattern", "Expected"],
          [["Front-end vs DB", "SELECT col FROM t WHERE key = <UI value>", "UI == DB"],
           ["API vs DB", "SELECT fields FROM t WHERE key IN (<API list>)", "1:1 mapping"],
           ["Report", "Recompute report logic from base tables", "Matches report"],
           ["Batch job", "Before/after state comparison", "Job effect correct"],
           ["Migration", "EXCEPT + COUNT + SUM + FK checks", "Complete & accurate"],
           ["Data warehouse", "Grain counts, measure sums, dimension keys, SCD", "Reconciled"]],
          [1.45 * inch, 3.1 * inch, 2.43 * inch])
    h2(story, "16.1 Front-end vs Database Example")
    code(story, "SELECT OrderID, TotalAmount FROM Orders WHERE OrderID = 9001;\n"
                "-- UI shows 1349.97 and DB must show 1349.97")

    # ---------------------------------------------------------------- S17
    h1(story, "SECTION 17 - ADVANCED SQL TESTING")
    h2(story, "17.1 Performance & Execution Plans")
    code(story, "SET STATISTICS TIME ON;\n"
                "SET STATISTICS IO ON;\n"
                "SELECT * FROM Orders WHERE OrderDate >= '2024-01-01' AND OrderDate < '2024-02-01';\n"
                "SET STATISTICS IO OFF;\n"
                "SET STATISTICS TIME OFF;")
    para(story, "Inspect the execution plan for index scans, key lookups, sort operators and "
         "spools. Compare estimated vs actual rows.")
    h2(story, "17.2 Transaction, Concurrency & Deadlock Testing")
    bullets(story, [
        "Atomicity: force a failure mid-transaction and verify no partial update after ROLLBACK.",
        "Isolation: verify uncommitted data is invisible to other sessions (except READ UNCOMMITTED).",
        "Durability: COMMIT, restart the database, verify data persisted.",
        "Concurrency: two sessions updating the same row - watch for lost updates.",
        "Deadlocks: two sessions updating rows in opposite order; the app must retry error 1205.",
    ])
    h2(story, "17.3 Security Testing")
    bullets(story, [
        "Permissions: restricted users must get 'permission denied' on sensitive queries.",
        "SQL injection: test payloads such as ' OR '1'='1; ensure parameterized queries.",
        "Data masking: PII must be masked in non-production environments.",
        "Encryption/audit: TDE enabled, audit logs capture who/when/what.",
    ])

    # ---------------------------------------------------------------- S18
    h1(story, "SECTION 18 - COMPLETE TESTER ROADMAP")
    h2(story, "18.1 30 Day Plan")
    table(story,
          ["Days", "Focus", "Exit Criteria"],
          [["1-7", "SQL basics: SELECT, WHERE, ORDER BY, CASE, DISTINCT, LIMIT/TOP", "Answer beginner questions confidently"],
           ["8-14", "Joins & aggregation: all joins, GROUP BY, HAVING", "Solve exercises 1-50"],
           ["15-21", "Subqueries, CTEs, window functions", "Solve exercises 51-100"],
           ["22-30", "DB objects & validation queries", "Test a basic module end-to-end"]],
          [0.8 * inch, 3.5 * inch, 2.68 * inch])
    h2(story, "18.2 60 Day Plan")
    table(story,
          ["Days", "Focus", "Exit Criteria"],
          [["31-40", "Test case design (12-column template)", "50 test cases written"],
           ["41-48", "Data validation suite (source-target, counts, integrity)", "Full validation runbook"],
           ["49-55", "ETL concepts: staging, transformation, reconciliation", "Test a simple ETL load"],
           ["56-60", "Defect management in Jira with SQL evidence + STAR", "5 STAR stories drafted"]],
          [0.8 * inch, 3.5 * inch, 2.68 * inch])
    h2(story, "18.3 90 Day Plan")
    table(story,
          ["Days", "Focus", "Exit Criteria"],
          [["61-70", "Advanced: performance, execution plans, index testing", "Diagnose a slow query"],
           ["71-78", "Migration & DW validation, security testing", "Validate a migration"],
           ["79-85", "Real project simulation with full documentation", "Complete test summary report"],
           ["86-90", "Interview prep: 400-question bank, STAR answers", "Interview confidence"]],
          [0.8 * inch, 3.5 * inch, 2.68 * inch])

    story.append(Spacer(1, 12))
    story.append(Paragraph("End of SQL Testing Training Package - Happy Testing!",
                           ParagraphStyle('END', parent=BODY, alignment=TA_CENTER,
                                          textColor=NAVY, fontName='Helvetica-Bold')))

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    doc.multiBuild(story)
    print("PDF saved:", OUT)


if __name__ == "__main__":
    build()
