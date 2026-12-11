import polars as pl
from common import *

def plan():
    c=(pl.scan_ndjson(CUSTOMERS).unique(subset=['customer_id'],keep='first')
       .with_columns(pl.col('city').str.strip_chars().str.to_lowercase().replace_strict(CITY),
                     pl.col('phone').str.replace_all(r'\D','').str.replace(r'^0','994')))
    o=(pl.scan_csv(ORDERS,schema_overrides={'amount':pl.String})
       .unique(subset=['order_id'],keep='first')
       .with_columns(pl.col('amount').cast(pl.Float64,strict=False),
                     pl.col('order_date').str.strptime(pl.Date,'%d.%m.%Y',strict=False),
                     pl.col('status').str.strip_chars().str.to_lowercase())
       .filter(pl.col('amount').is_not_null() & (pl.col('amount')>=0) & (pl.col('order_date').dt.year()==YEAR))
       .with_columns((pl.col('amount')*100).round(0).cast(pl.Int64).alias('cents')))
    return (o.join(c,on='customer_id',how='inner',validate='m:1')
            .filter(pl.col('status')=='completed')
            .with_columns(pl.col('order_date').dt.strftime('%Y-%m').alias('month'))
            .group_by(['city','month']).agg(pl.col('cents').sum()).sort(['city','month']))

def run():
    return plan().collect()
