# Financial Revenue & Profit Analysis

Analyse simulated business-line revenue, COGS, allocated operating expense and operating margins across 12 months. Not a company's actual financials.

## Reproduce
Run `python -m pip install -r requirements.txt`, then `python analysis.py` from the folder. A fixed random seed produces the same synthetic data, CSV summaries and charts. Open index.html to view the saved dashboard.

## Results
- Revenue: ₹163.00L
- Gross profit: ₹67.38L
- Operating profit: ₹49.49L
- Operating margin: 30.4%

## Interpretation
- Software has the highest operating margin (47.0%) versus Hardware (12.4%).
- Gross profit = revenue less COGS; operating profit deducts allocated operating expenses. No interest or taxes are modelled.
- Review direct costs and expense allocation in low-margin lines before changing pricing or resource allocation.

## Validation
Unique keys, missing/join checks where relevant, and summary-to-source reconciliation are asserted in the analysis script.

## Limitations
Synthetic case study; not evidence of client or workplace results. Power BI model setup and DAX are supplied; native .pbix was not built. AI-assisted portfolio build; review and reproduce before presenting in interviews.
