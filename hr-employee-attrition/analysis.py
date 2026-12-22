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
n=900
departments=rng.choice(['Sales','Engineering','HR','Operations','Finance'],n,p=[.26,.32,.1,.22,.10])
tenure=rng.integers(1,15,n); satisfaction=rng.integers(1,6,n); overtime=rng.choice(['Yes','No'],n,p=[.28,.72])
income=np.round(rng.uniform(22000,115000,n)+tenure*1600,-2).astype(int)
p=np.clip(.08+.09*(satisfaction<=2)+.12*(overtime=='Yes')+.11*(tenure<=2)+.06*(departments=='Sales'),0,.85)
attrition=(rng.random(n)<p).astype(int)
df=pd.DataFrame({'employee_id':[f'E{i:04}' for i in range(1,n+1)],'department':departments,'tenure_years':tenure,'satisfaction':satisfaction,'overtime':overtime,'monthly_income_inr':income,'attrited':attrition})
assert df.employee_id.is_unique and df.notna().all().all()
save(df,'employees.csv')
d=df.groupby('department').attrited.agg(employees='size',exits='sum',rate='mean').reset_index()
o=df.groupby('overtime').attrited.agg(employees='size',exits='sum',rate='mean').reset_index()
df['tenure_band']=pd.cut(df.tenure_years,[0,2,5,10,15],labels=['1–2','3–5','6–10','11–14'])
t=df.groupby('tenure_band',observed=True).attrited.agg(employees='size',exits='sum',rate='mean').reset_index()
save(d,'department_summary.csv');save(o,'overtime_summary.csv');save(t,'tenure_summary.csv')
assert d.employees.sum()==n and d.exits.sum()==df.attrited.sum()
plot(d.set_index('department').rate,'Attrition rate by department','Share of employees',percent=True)
plot(t.set_index('tenure_band').rate,'Attrition rate by tenure','Share of employees','chart2.png',percent=True)
top=d.loc[d.rate.idxmax()]; yes=o.loc[o.overtime=='Yes','rate'].iloc[0]; no=o.loc[o.overtime=='No','rate'].iloc[0]
write_metrics([['Employees',f'{n:,}'],['Exits',f'{df.attrited.sum():,}'],['Attrition rate',f'{df.attrited.mean():.1%}'],['Highest-rate department',top.department]],[f'{top.department} has the highest simulated attrition rate ({top.rate:.1%}; {int(top.employees)} employees).',f'Overtime group: {yes:.1%} vs {no:.1%} without overtime; this is association, not causation.','Investigate workload, early-tenure support and satisfaction before selecting a retention intervention.'],{'headers':['Department','Employees','Exits','Attrition rate'],'rows':[[x.department,int(x.employees),int(x.exits),f'{x.rate:.1%}'] for x in d.itertuples()]})
