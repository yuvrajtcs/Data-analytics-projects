# Power BI model
Import customers.csv and orders.csv; create one-to-many relationship customers[customer_id] to orders[customer_id]. Import customer_rfm.csv for segments. Source files and SQL views are already computed.
```dax
Revenue = SUMX(orders, orders[units] * orders[unit_price_inr])
Order Count = DISTINCTCOUNT(orders[order_id])
Active Customers = DISTINCTCOUNT(orders[customer_id])
Average Order Value = DIVIDE([Revenue], [Order Count])
```
