DROP VIEW IF EXISTS rfm;
DROP VIEW IF EXISTS segment_summary;
DROP VIEW IF EXISTS monthly_sales;
CREATE VIEW rfm AS
WITH customer_orders AS (
 SELECT c.customer_id, c.region, CAST(julianday('2026-01-01')-julianday(MAX(o.order_date)) AS INTEGER) AS recency_days,
 COUNT(o.order_id) AS frequency, SUM(o.units*o.unit_price_inr) AS monetary
 FROM customers c JOIN orders o ON c.customer_id=o.customer_id GROUP BY c.customer_id,c.region
)
SELECT *, CASE WHEN recency_days<=90 AND frequency>=4 AND monetary>=18000 THEN 'Champions'
 WHEN recency_days>180 THEN 'At risk' WHEN frequency=1 THEN 'One-time' ELSE 'Developing' END AS segment
FROM customer_orders;
CREATE VIEW segment_summary AS SELECT segment,COUNT(*) AS customers,SUM(frequency) AS orders,SUM(monetary) AS revenue FROM rfm GROUP BY segment;
CREATE VIEW monthly_sales AS SELECT substr(order_date,1,7) AS month,COUNT(*) AS orders,SUM(units*unit_price_inr) AS revenue FROM orders GROUP BY substr(order_date,1,7);
