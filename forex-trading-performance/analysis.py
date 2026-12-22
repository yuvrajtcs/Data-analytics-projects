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
n=300
dates=pd.Timestamp('2025-01-01')+pd.to_timedelta(np.arange(n),unit='D')
pair=rng.choice(['EUR/USD','GBP/USD','USD/JPY','AUD/USD'],n)
risk=rng.integers(35,101,n)
gross_r=np.where(rng.random(n)<.47,rng.uniform(.6,2.1,n),-rng.uniform(.45,1.05,n))
gross=np.round(risk*gross_r,2);fees=np.round(rng.uniform(1,6,n),2);net=np.round(gross-fees,2)
df=pd.DataFrame({'trade_id':np.arange(1,n+1),'date':dates.strftime('%Y-%m-%d'),'pair':pair,'risk_usd':risk,'gross_pnl_usd':gross,'fees_usd':fees,'net_pnl_usd':net})
assert df.trade_id.is_unique and np.allclose(df.gross_pnl_usd-df.fees_usd,df.net_pnl_usd)
save(df,'trade_journal.csv')
initial=10000
df['equity_usd']=initial+df.net_pnl_usd.cumsum();df['peak_usd']=df.equity_usd.cummax().clip(lower=initial);df['drawdown_pct']=df.equity_usd/df.peak_usd-1
df['win']=df.net_pnl_usd>0
pairs=df.groupby('pair').agg(trades=('trade_id','size'),win_rate=('win','mean'),net_pnl_usd=('net_pnl_usd','sum')).reset_index()
save(df,'trade_metrics.csv');save(pairs,'pair_summary.csv')
assert np.isclose(pairs.net_pnl_usd.sum(),df.net_pnl_usd.sum())
fig,ax=plt.subplots(figsize=(9,4.25));ax.plot(dates,df.equity_usd,color='#087c75',lw=2);ax.axhline(initial,color='#869da2',ls='--',label='Starting equity');ax.legend(frameon=False);ax.set_title('Simulated equity curve (USD)',loc='left');ax.set_ylabel('Equity (USD)');ax.grid(alpha=.2);fig.autofmt_xdate();fig.tight_layout();fig.savefig(BASE/'chart.png',dpi=155);plt.close(fig)
fig,ax=plt.subplots(figsize=(9,4.25));ax.fill_between(dates,df.drawdown_pct,0,color='#c56b5f',alpha=.8);ax.set_title('Drawdown from previous equity peak',loc='left');from matplotlib.ticker import PercentFormatter;ax.yaxis.set_major_formatter(PercentFormatter(1));ax.grid(alpha=.2);fig.autofmt_xdate();fig.tight_layout();fig.savefig(BASE/'chart2.png',dpi=155);plt.close(fig)
pf=df.loc[df.net_pnl_usd>0,'net_pnl_usd'].sum()/abs(df.loc[df.net_pnl_usd<0,'net_pnl_usd'].sum())
write_metrics([['Simulated trades',str(n)],['Win rate',f'{df.win.mean():.1%}'],['Net P&L',f'${df.net_pnl_usd.sum():,.2f}'],['Max drawdown',f'{-df.drawdown_pct.min():.1%}']],[f'Profit factor (positive net P&L divided by absolute negative net P&L): {pf:.2f}.',f'Ending simulated equity: ${df.equity_usd.iloc[-1]:,.2f}, starting equity ${initial:,}. Fees are included in net P&L.','This is an illustrative journal analysis, not actual trades, a strategy backtest or investment advice.'],{'headers':['Currency pair','Trades','Win rate','Net P&L (USD)'],'rows':[[x.pair,int(x.trades),f'{x.win_rate:.1%}',f'{x.net_pnl_usd:,.2f}'] for x in pairs.itertuples()]})
