# Power BI model
Import financial_transactions.csv as Transactions. Use a Month column derived from date and a business_line slicer.
```dax
Revenue = SUM(Transactions[revenue_inr])
COGS = SUM(Transactions[cogs_inr])
Gross Profit = [Revenue] - [COGS]
Operating Expense = SUM(Transactions[allocated_opex_inr])
Operating Profit = [Gross Profit] - [Operating Expense]
Gross Margin = DIVIDE([Gross Profit], [Revenue])
Operating Margin = DIVIDE([Operating Profit], [Revenue])
```
