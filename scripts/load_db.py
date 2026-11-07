from pathlib import Path
import sqlite3, csv
ROOT=Path(__file__).resolve().parents[1]
conn=sqlite3.connect(ROOT/'data/programmes.db')
conn.executescript((ROOT/'sql/schema.sql').read_text())
with open(ROOT/'data/programmes.csv',newline='',encoding='utf-8') as f:
    for r in csv.DictReader(f): conn.execute('INSERT OR REPLACE INTO programmes VALUES (?,?)',(r['ProgrammeID'],r['ProgrammeName']))
with open(ROOT/'data/milestones.csv',newline='',encoding='utf-8') as f:
    for r in csv.DictReader(f): conn.execute('INSERT OR REPLACE INTO milestones VALUES (?,?,?,?,?,?,?,?,?,?)',(r['MilestoneID'],r['ProgrammeID'],r['ProgrammeName'],r['Milestone'],r['Owner'],r['Status'],r['DueDate'],r['CompletedDate'] or None,r['Priority'],r['ActionNotes']))
conn.commit(); conn.close(); print('SQLite refreshed from CSV source.')
