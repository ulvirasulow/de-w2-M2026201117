import pandas as pd
from common import YEAR

def clean_orders(o, log):
    n=len(o); o=o.drop_duplicates('order_id').copy()
    log('orders: duplicates',n,len(o),n-len(o),'Duplicate order_id')
    amount=pd.to_numeric(o.amount,errors='coerce'); o['amount']=amount
    def remove(mask,step,reason):
        nonlocal o
        n=len(o); o=o.loc[~mask].copy(); log(step,n,len(o),n-len(o),reason)
    remove(o.amount.isna(),'orders: missing amount','Unknown sale value')
    remove(o.amount.lt(0),'orders: negative amount','Negative sales invalid under assumed policy')
    o['order_date']=pd.to_datetime(o.order_date,format='%d.%m.%Y',errors='coerce')
    remove(o.order_date.isna() | o.order_date.dt.year.ne(YEAR),'orders: date','Outside 2026 or invalid date')
    n=len(o); status=o.status.str.strip().str.lower()
    log('orders: status',n,n,int(status.ne(o.status).sum()),'Canonical status'); o['status']=status
    assert o.status.isin(['completed','cancelled','new']).all()
    # IQR flags unusual amounts; retain because no verified upper business limit exists.
    q1,q3=o.amount.quantile([.25,.75]); upper=q3+1.5*(q3-q1)
    log('orders: outliers',n,n,int(o.amount.gt(upper).sum()),f'IQR upper={upper:.2f}; retained')
    o['cents']=(o.amount*100).round().astype('int64')
    return o
