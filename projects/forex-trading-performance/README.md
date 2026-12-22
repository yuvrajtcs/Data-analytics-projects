# Forex Trading Performance Dashboard

Historical-style analysis of a simulated forex trade journal, measuring net P&L, win rate, profit factor and peak-to-trough drawdown. No live trades or strategy claims.

## Reproduce
Run `python -m pip install -r requirements.txt`, then `python analysis.py` from the folder. A fixed random seed produces the same synthetic data, CSV summaries and charts. Open index.html to view the saved dashboard.

## Results
- Simulated trades: 300
- Win rate: 48.7%
- Net P&L: $4,870.02
- Max drawdown: 5.9%

## Interpretation
- Profit factor (positive net P&L divided by absolute negative net P&L): 1.57.
- Ending simulated equity: $14,870.02, starting equity $10,000. Fees are included in net P&L.
- This is an illustrative journal analysis, not actual trades, a strategy backtest or investment advice.

## Validation
Unique keys, missing/join checks where relevant, and summary-to-source reconciliation are asserted in the analysis script.

## Limitations
Synthetic case study; not evidence of client or workplace results. AI-assisted portfolio build; review and reproduce before presenting in interviews.
