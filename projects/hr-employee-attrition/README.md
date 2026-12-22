# HR Employee Attrition Analysis

Explore workforce turnover by department, tenure and overtime. A single synthetic employee snapshot with an observed exit flag; not a causal model or real employee data.

## Reproduce
Run `python -m pip install -r requirements.txt`, then `python analysis.py` from the folder. A fixed random seed produces the same synthetic data, CSV summaries and charts. Open index.html to view the saved dashboard.

## Results
- Employees: 900
- Exits: 170
- Attrition rate: 18.9%
- Highest-rate department: Sales

## Interpretation
- Sales has the highest simulated attrition rate (23.3%; 236 employees).
- Overtime group: 27.2% vs 15.8% without overtime; this is association, not causation.
- Investigate workload, early-tenure support and satisfaction before selecting a retention intervention.

## Validation
Unique keys, missing/join checks where relevant, and summary-to-source reconciliation are asserted in the analysis script.

## Limitations
Synthetic case study; not evidence of client or workplace results. Power BI model setup and DAX are supplied; native .pbix was not built. AI-assisted portfolio build; review and reproduce before presenting in interviews.
