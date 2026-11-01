# Programme Milestone Tracker & Power BI Dashboard

Portfolio-style demo for tracking six concurrent programmes. The sample dataset is synthetic; it is not real programme data.

## Stack
Excel (validation + conditional formatting), Power Query, Power BI, DAX, SQLite, Python.
## Quick start
1. Open `data/milestones.csv` in Excel; use the `Status`, `Priority` and `DueDate` validation definitions below.
2. Run `python scripts/validate_data.py` and `python scripts/load_db.py`.
3. Use Power BI Desktop → Get Data → Text/CSV to import the CSV or Get Data → SQLite database for `data/programmes.db` (if SQLite connector is installed).
4. Apply measures/layout from `powerbi/DAX-measures.md`.
## Excel configuration
- Status list: Not Started, In Progress, Completed, Blocked
- Priority list: Low, Medium, High
- DueDate: date validation; blanks disallowed
- Conditional formatting: overdue and not Completed → red; due within 7 days → amber; Completed → green
- Use Power Query: trim text, standardize status values, flag null Owner/DueDate, and load clean table.
## Included
- CSV seed data for 6 programmes / 18 milestones
- SQLite schema and loader
- Validation script
- DAX measure guide and dashboard layout
