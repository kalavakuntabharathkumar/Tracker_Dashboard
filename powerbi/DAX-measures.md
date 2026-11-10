# Suggested Power BI DAX
Create a Date table and relate `Date[Date]` to `milestones[DueDate]` (inactive relationship to CompletedDate if needed).

```DAX
Total Milestones = COUNTROWS(milestones)
Completed Milestones = CALCULATE([Total Milestones], milestones[Status] = "Completed")
Completion % = DIVIDE([Completed Milestones], [Total Milestones], 0)
Open Milestones = CALCULATE([Total Milestones], milestones[Status] <> "Completed")
Overdue Milestones = CALCULATE([Open Milestones], milestones[DueDate] < TODAY())
Due in 7 Days = CALCULATE([Open Milestones], milestones[DueDate] >= TODAY(), milestones[DueDate] <= TODAY()+7)
Owners with Open Actions = CALCULATE(DISTINCTCOUNT(milestones[Owner]), milestones[Status] <> "Completed")
```
## Page layout
- KPI cards: Total, Completed, Completion %, Overdue
- Matrix: Programme > Milestone, columns Owner/Status/DueDate/RAG
- Bar chart: Open milestones by Owner
- Slicers: Programme, Status, Priority, Owner
- RAG conditional formatting: Red overdue; Amber due in next 7 days; Green completed or not due soon
