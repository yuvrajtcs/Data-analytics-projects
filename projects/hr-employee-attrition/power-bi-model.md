# Power BI model
Import employees.csv as Employees. Keep employee_id text, attrited whole number, monthly_income_inr whole number. Build department and overtime slicers. Create a clustered bar for attrition rate by department and cards for counts and rate. This is a model specification, not a PBIX file.
```dax
Employees = COUNTROWS(Employees)
Exits = SUM(Employees[attrited])
Attrition Rate = DIVIDE([Exits], [Employees])
Average Income = AVERAGE(Employees[monthly_income_inr])
```
