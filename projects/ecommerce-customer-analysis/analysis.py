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
n=1600; nc=450
customers=pd.DataFrame({'customer_id':[f'C{i:04}' for i in range(1,nc+1)],'region':rng.choice(['North','South','East','West'],nc)})
date=pd.Timestamp('2025-01-01')+pd.to_timedelta(rng.integers(0,365,n),unit='D')
orders=pd.DataFrame({'order_id':[f'ORD{i:05}' for i in range(1,n+1)],'customer_id':rng.choice(customers.customer_id,n),'order_date':date.strftime('%Y-%m-%d'),'category':rng.choice(['Electronics','Home','Fashion','Beauty'],n),'units':rng.integers(1,5,n),'unit_price_inr':rng.integers(400,3501,n)})
save(customers,'customers.csv');save(orders,'orders.csv')
assert orders.order_id.is_unique and orders.customer_id.isin(customers.customer_id).all()
db=sqlite3.connect(BASE/'ecommerce.sqlite'); customers.to_sql('customers',db,index=False,if_exists='replace');orders.to_sql('orders',db,index=False,if_exists='replace')
sql=(BASE/'analysis.sql').read_text();db.executescript(sql)
rfm=pd.read_sql_query('SELECT * FROM rfm ORDER BY monetary DESC',db)
seg=pd.read_sql_query('SELECT * FROM segment_summary ORDER BY revenue DESC',db);monthly=pd.read_sql_query('SELECT * FROM monthly_sales ORDER BY month',db)
save(rfm,'customer_rfm.csv');save(seg,'segments.csv');save(monthly,'monthly_sales.csv')
assert int(monthly.orders.sum())==n and int(seg.revenue.sum())==int((orders.units*orders.unit_price_inr).sum())
plot(seg.set_index('segment').revenue/100000,'Revenue by customer segment','Revenue (₹ lakh)')
plot(monthly.set_index('month').revenue/100000,'Monthly e-commerce sales','Revenue (₹ lakh)','chart2.png',kind='line')
active=len(rfm);repeat=int((rfm.frequency>1).sum());rev=int(seg.revenue.sum());top=seg.iloc[0]
write_metrics([['Orders',f'{n:,}'],['Active customers',f'{active:,}'],['Net sales',f'₹{rev/100000:.2f}L'],['Repeat customer rate',f'{repeat/active:.1%}']],[f'{top.segment} generates {top.revenue/rev:.1%} of revenue in the simulated dataset.',f'{repeat} of {active} purchasing customers placed more than one order in 2025.','Use segment-specific retention or reactivation tests; segment thresholds are illustrative.'],{'headers':['Segment','Customers','Orders','Revenue (₹)'],'rows':[[x.segment,int(x.customers),int(x.orders),f'{x.revenue:,.0f}'] for x in seg.itertuples()]})
db.close()
