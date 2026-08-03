# SQL Testing Training Package

Complete end-to-end SQL & database testing training for manual testers, SQL testers,
database testers and ETL QA engineers. 18 sections covering fundamentals, all SQL
commands and queries, 300+ test scenarios, 500+ test cases, a ready-to-run sample
database, data validation, ETL testing, 100+ defects, real project examples,
400 interview questions, 200 assignments and a full career roadmap.

## Quick Start

1. Load the sample database: open `data/sample_database.sql` in SQL Server / SSMS
   (or MySQL/PostgreSQL query tool) and run against a `TrainingDB` database.
2. Open the training guide in your preferred format:
   - Word: `output/SQL_Testing_Training_Guide.docx`
   - PDF: `output/SQL_Testing_Training_Guide.pdf`
   - Excel workbook (all data banks): `output/SQL_Testing_Training_Workbook.xlsx`
3. Start with the Section 1 fundamentals, then work through the docs below.

## Folder Structure

| Path | Contents |
| --- | --- |
| `docs/` | Full training content for all 18 sections (markdown) |
| `data/sample_database.sql` | Executable TrainingDB sample database (15 tables, 100+ records, views, stored proc, function, trigger, ETL targets) |
| `scripts/` | Generators for the data banks and the Word/PDF/Excel deliverables |
| `output/` | Generated deliverables: Word, PDF, Excel |

## Documentation by Section

| Section | Topic | Doc |
| --- | --- | --- |
| 1 | SQL Testing Fundamentals | `docs/01-sql-testing-fundamentals.md` |
| 2 | Complete SQL Commands | `docs/02-sql-commands.md` |
| 3 | Complete SQL Queries | `docs/03-sql-queries.md` |
| 4 | SQL Testing Scenarios (300+) | `docs/04-sql-testing-scenarios.md` |
| 5 | SQL Test Cases (500+) | `docs/05-sql-test-cases.md` |
| 6 | Sample Database | `data/sample_database.sql` |
| 7 | Data Validation Testing | `docs/07-data-validation.md` |
| 8 | ETL Testing for SQL Testers | `docs/08-etl-testing.md` |
| 9 | Defects in SQL Testing (100+) | `docs/09-defects.md` |
| 10 | Real-Time Project Examples | `docs/10-real-time-projects.md` |
| 11 | SQL Interview Preparation | `docs/11-interview-questions.md` |
| 12 | Practice Assignments (200) | `docs/12-practice-assignments.md` |
| 13-15 | Excel / Word / PDF deliverables | `output/` |
| 16-18 | Real Project SQL Testing, Advanced, Roadmap | `docs/16-18-advanced-and-roadmap.md` |

## Deliverables (output/)

| File | Description |
| --- | --- |
| `SQL_Testing_Training_Guide.docx` | Word training guide with TOC, headings, tables, code blocks, page numbers |
| `SQL_Testing_Training_Guide.pdf` | PDF training guide with TOC, chapters, tables, query examples |
| `SQL_Testing_Training_Workbook.xlsx` | 9 sheets: SQL Commands, SQL Queries, SQL Test Cases, SQL Testing Scenarios, ETL Test Cases, Defects, Interview Questions, Assignments, README |

## Data Bank Counts

| Bank | Count |
| --- | --- |
| SQL Commands | 15 |
| SQL Queries | 45 |
| SQL Test Cases | 500 |
| SQL Testing Scenarios | 356 |
| ETL Test Cases | 30 |
| Defects | 114 |
| Interview Questions | 418 |
| Practice Assignments | 200 |

## Regenerating Deliverables

All deliverables are generated from `scripts/data_bank.py` (source of truth):

```bash
# Excel workbook
python3 scripts/generate_excel.py

# Word guide
python3 scripts/generate_word.py

# PDF guide
python3 scripts/generate_pdf.py
```

Requires: `openpyxl`, `python-docx`, `reportlab`.
