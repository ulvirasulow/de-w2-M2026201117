import pandas as pd

def join_orders(o,c,log):
    joined=o.merge(c,on='customer_id',how='left',validate='many_to_one',indicator=True)
    missing=int(joined['_merge'].eq('left_only').sum()); n=len(joined)
    joined=joined.loc[joined['_merge'].eq('both')].copy()
    log('join: orphan orders',n,len(joined),missing,'Customer not found; excluded from city analytics')
    return joined

def revenue(j):
    done=j.loc[j.status.eq('completed')].copy()
    done['month']=done.order_date.dt.strftime('%Y-%m')
    return done.groupby(['city','month']).cents.sum().sort_index()

def gap_days(j):
    # All valid orders, regardless of status; same-day orders give zero days.
    s=j.sort_values(['customer_id','order_date','order_id']).copy()
    s['gap']=s.groupby('customer_id').order_date.diff().dt.days
    return float(s.loc[s.groupby('customer_id').cumcount().eq(1),'gap'].median())
