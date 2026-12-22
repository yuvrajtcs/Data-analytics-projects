# E-commerce Customer Analysis

Customer purchase patterns and recency, frequency and monetary value (RFM) segmentation using SQL joins, aggregation and a fixed 2026-01-01 reference date. Synthetic transactions.

## Reproduce
Run `python -m pip install -r requirements.txt`, then `python analysis.py` from the folder. A fixed random seed produces the same synthetic data, CSV summaries and charts. Open index.html to view the saved dashboard.

## Results
- Orders: 1,600
- Active customers: 443
- Net sales: ₹81.16L
- Repeat customer rate: 90.1%

## Interpretation
- Champions generates 45.5% of revenue in the simulated dataset.
- 399 of 443 purchasing customers placed more than one order in 2025.
- Use segment-specific retention or reactivation tests; segment thresholds are illustrative.

## Validation
Unique keys, missing/join checks where relevant, and summary-to-source reconciliation are asserted in the analysis script.

## Limitations
Synthetic case study; not evidence of client or workplace results. Power BI model setup and DAX are supplied; native .pbix was not built. AI-assisted portfolio build; review and reproduce before presenting in interviews.
