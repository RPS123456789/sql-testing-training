"""Generate the SQL Testing Training Excel workbook (8 sheets)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

import data_bank as db

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output", "SQL_Testing_Training_Workbook.xlsx")

HEADER_FILL = PatternFill("solid", fgColor="1F4E79")
HEADER_FONT = Font(bold=True, color="FFFFFF", size=11)
TITLE_FONT = Font(bold=True, size=14, color="1F4E79")
THIN = Side(style="thin", color="B0B0B0")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
ALT_FILL = PatternFill("solid", fgColor="EAF1F8")


def style_sheet(ws, sheet_title, headers, rows, widths):
    ws.title = sheet_title
    ws.append(headers)
    for c in range(1, len(headers) + 1):
        cell = ws.cell(row=1, column=c)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = BORDER
    for r_i, row in enumerate(rows, start=2):
        for c_i, val in enumerate(row, start=1):
            cell = ws.cell(row=r_i, column=c_i, value=val)
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            cell.border = BORDER
            if r_i % 2 == 0:
                cell.fill = ALT_FILL
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{len(rows)+1}"
    ws.sheet_view.showGridLines = False


def build():
    wb = Workbook()
    wb.remove(wb.active)

    style_sheet(wb.create_sheet(), "SQL Commands",
        ["Command", "Category", "Definition", "Syntax", "Use Case", "Example"],
        db.SQL_COMMANDS, [14, 10, 50, 50, 40, 45])

    style_sheet(wb.create_sheet(), "SQL Queries",
        ["Topic", "Explanation", "Syntax", "Example Query", "Expected Output"],
        db.SQL_QUERIES, [20, 45, 55, 60, 35])

    tc = db.build_test_cases()
    style_sheet(wb.create_sheet(), "SQL Test Cases",
        ["TC_ID", "Module", "Requirement", "Scenario", "Test Case", "SQL Query",
         "Test Data", "Expected Result", "Actual Result", "Status", "Severity", "Priority"],
        tc, [11, 22, 40, 35, 45, 60, 30, 30, 20, 12, 12, 10])

    sc = db.build_scenarios()
    style_sheet(wb.create_sheet(), "SQL Testing Scenarios",
        ["Scenario ID", "Domain", "Business Requirement", "Tables Involved",
         "Test Objective", "SQL Query", "Expected Result", "Validation Steps", "Defect Examples"],
        sc, [13, 28, 45, 28, 35, 60, 32, 45, 40])

    style_sheet(wb.create_sheet(), "ETL Test Cases",
        ["ETL Case ID", "Stage", "Validation", "SQL Query", "Expected Result", "Notes"],
        db.ETL_CASES, [13, 15, 45, 70, 30, 35])

    df = db.build_defects()
    style_sheet(wb.create_sheet(), "Defects",
        ["Defect ID", "Title", "Description", "Root Cause", "SQL Used",
         "Expected Result", "Actual Result", "Severity", "Priority"],
        df, [11, 45, 50, 40, 55, 25, 25, 12, 10])

    iq = db.build_interview()
    style_sheet(wb.create_sheet(), "Interview Questions",
        ["Level", "Question", "Answer"],
        iq, [14, 70, 90])

    asg = db.build_assignments()
    style_sheet(wb.create_sheet(), "Assignments",
        ["Assignment ID", "Level", "Question", "Answer"],
        asg, [13, 14, 65, 80])

    # README / index sheet
    ws = wb.create_sheet("README")
    ws["A1"] = "SQL TESTING TRAINING WORKBOOK - README"
    ws["A1"].font = Font(bold=True, size=14, color="1F4E79")
    ws.merge_cells("A1:C1")
    headers = ["Sheet", "Content", "Rows"]
    for c, h in enumerate(headers, start=1):
        cell = ws.cell(row=2, column=c, value=h)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
    readme = [
        ["SQL Commands", "All 15 SQL commands (DDL/DML/DQL/TCL/DCL) with syntax, use case and example", str(len(db.SQL_COMMANDS))],
        ["SQL Queries", "All query topics from SELECT to window functions with examples and expected output", str(len(db.SQL_QUERIES))],
        ["SQL Test Cases", "Complete 500+ test case bank for 9 domains with all 12 columns", str(len(tc))],
        ["SQL Testing Scenarios", "300+ scenarios: requirement, tables, objective, query, expected result, validation, defects", str(len(sc))],
        ["ETL Test Cases", "ETL validations: source, transformation, target, reconciliation, completeness, accuracy", str(len(db.ETL_CASES))],
        ["Defects", "100+ SQL defect bank with title, root cause, SQL, expected vs actual, severity, priority", str(len(df))],
        ["Interview Questions", "400+ questions with answers across 4 levels", str(len(iq))],
        ["Assignments", "200 practice exercises with answers", str(len(asg))],
        ["", "", ""],
        ["How to use", "1. Start with SQL Commands -> SQL Queries. 2. Practice with Assignments using the sample DB (data/sample_database.sql). 3. Use the test case and scenario sheets as reference banks for real projects. 4. Prepare interview answers from the Interview Questions sheet.", ""],
        ["Sample Database", "data/sample_database.sql in this package - 13 tables, 100+ records covering all 9 domains.", ""],
    ]
    for row in readme:
        ws.append(row)
    ws.column_dimensions["A"].width = 25
    ws.column_dimensions["B"].width = 110
    ws.column_dimensions["C"].width = 10
    ws.sheet_view.showGridLines = False

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    wb.save(OUT)
    print("Workbook saved:", OUT)
    print("Sheets:", wb.sheetnames)


if __name__ == "__main__":
    build()
