from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
BASE=Path(__file__).resolve().parent
rng=np.random.default_rng(20251222)
plt.rcParams.update({'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#345361','axes.edgecolor':'#c9d8da','xtick.color':'#345361','ytick.color':'#345361','figure.facecolor':'white','axes.facecolor':'white','axes.titleweight':'bold','axes.titlecolor':'#173640'})
def save(df,name): df.to_csv(BASE/name,index=False)
def write_metrics(metrics,insights,table):
    (BASE/'results.json').write_text(json.dumps({'metrics':metrics,'insights':insights,'table':table},indent=2))
def plot(series,title,ylabel,name='chart.png',kind='bar',percent=False):
    fig,ax=plt.subplots(figsize=(9,4.25))
    if kind=='line': ax.plot(series.index,series.values,color='#087c75',linewidth=2.6,marker='o',markersize=4)
    else: 
        series=series.sort_values()
        ax.barh(series.index,series.values,color='#087c75')
    ax.set_title(title,loc='left',pad=14);ax.set_xlabel(ylabel if kind!='line' else '');ax.set_ylabel(ylabel if kind=='line' else '')
    ax.grid(axis='y' if kind=='line' else 'x',alpha=.2);ax.set_axisbelow(True)
    if percent:
        from matplotlib.ticker import PercentFormatter
        (ax.yaxis if kind=='line' else ax.xaxis).set_major_formatter(PercentFormatter(1))
    fig.tight_layout();fig.savefig(BASE/name,dpi=155,bbox_inches='tight');plt.close(fig)
import sqlite3
n=720;date=pd.Timestamp('2025-01-01')+pd.to_timedelta(rng.integers(0,365,n),unit='D')
category=rng.choice(['Software','Services','Hardware','Support'],n,p=[.3,.3,.25,.15])
rev=np.round(rng.uniform(3000,42000,n),2); ratios=np.array([{'Software':.42,'Services':.64,'Hardware':.77,'Support':.55}[x] for x in category]);cogs=np.round(rev*np.clip(ratios+rng.normal(0,.09,n),.15,.95),2);opex=np.round(rev*rng.uniform(.05,.17,n),2)
df=pd.DataFrame({'transaction_id':[f'F{i:05}' for i in range(1,n+1)],'date':date.strftime('%Y-%m-%d'),'business_line':category,'revenue_inr':rev,'cogs_inr':cogs,'allocated_opex_inr':opex})
assert df.transaction_id.is_unique and df.notna().all().all()
save(df,'financial_transactions.csv')
db=sqlite3.connect(BASE/'financial.sqlite');df.to_sql('transactions',db,index=False,if_exists='replace');db.executescript((BASE/'analysis.sql').read_text())
m=pd.read_sql_query('SELECT * FROM monthly_financials ORDER BY month',db);b=pd.read_sql_query('SELECT * FROM business_line_financials ORDER BY revenue DESC',db)
save(m,'monthly_financials.csv');save(b,'business_line_summary.csv')
total=m.revenue.sum(); gross=m.gross_profit.sum(); operating=m.operating_profit.sum()
assert np.isclose(total,df.revenue_inr.sum()) and np.isclose(operating,(df.revenue_inr-df.cogs_inr-df.allocated_opex_inr).sum())
fig,ax=plt.subplots(figsize=(9,4.25));ax.plot(m.month,m.revenue/100000,label='Revenue',color='#087c75',lw=2.5,marker='o');ax.plot(m.month,m.operating_profit/100000,label='Operating profit',color='#608ba6',lw=2.5,marker='o');ax.set_ylabel('₹ lakh');ax.set_title('Monthly revenue and operating profit',loc='left');ax.legend(frameon=False);ax.grid(alpha=.2);ax.tick_params(axis='x',rotation=40);fig.tight_layout();fig.savefig(BASE/'chart.png',dpi=155);plt.close(fig)
plot(b.set_index('business_line').operating_margin,'Operating margin by business line','Operating margin','chart2.png',percent=True)
top=b.loc[b.operating_margin.idxmax()];low=b.loc[b.operating_margin.idxmin()]
write_metrics([['Revenue',f'₹{total/100000:.2f}L'],['Gross profit',f'₹{gross/100000:.2f}L'],['Operating profit',f'₹{operating/100000:.2f}L'],['Operating margin',f'{operating/total:.1%}']],[f'{top.business_line} has the highest operating margin ({top.operating_margin:.1%}) versus {low.business_line} ({low.operating_margin:.1%}).','Gross profit = revenue less COGS; operating profit deducts allocated operating expenses. No interest or taxes are modelled.','Review direct costs and expense allocation in low-margin lines before changing pricing or resource allocation.'],{'headers':['Business line','Revenue (₹)','Operating profit (₹)','Operating margin'],'rows':[[x.business_line,f'{x.revenue:,.0f}',f'{x.operating_profit:,.0f}',f'{x.operating_margin:.1%}'] for x in b.itertuples()]})
db.close()
