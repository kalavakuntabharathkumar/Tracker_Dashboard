import csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
required=['ProgrammeID','ProgrammeName','MilestoneID','Milestone','Owner','Status','DueDate']
valid={'Not Started','In Progress','Completed','Blocked'}
errors=[]
with open(ROOT/'data/milestones.csv',newline='',encoding='utf-8') as f:
    for i,r in enumerate(csv.DictReader(f),start=2):
        for k in required:
            if not r.get(k,'').strip(): errors.append(f'Row {i}: {k} missing')
        if r.get('Status') not in valid: errors.append(f'Row {i}: invalid status')
        if r.get('DueDate'):
            try: from datetime import date; date.fromisoformat(r['DueDate'])
            except ValueError: errors.append(f'Row {i}: invalid due date')
print(f'Validation: {len(errors)} issue(s)')
for e in errors: print('-',e)
raise SystemExit(bool(errors))
