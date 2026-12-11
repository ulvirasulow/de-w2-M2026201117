import pandas as pd
from common import CITY

def clean_customers(c, log):
    n=len(c); c=c.drop_duplicates('customer_id').copy()
    log('customers: duplicates',n,len(c),n-len(c),'Duplicate customer_id')
    n=len(c); city=c.city.str.strip().str.lower().map(CITY)
    assert city.notna().all()
    log('customers: city',n,n,int(city.ne(c.city).sum()),'Canonical city names'); c['city']=city
    phone=c.phone.str.replace(r'\D','',regex=True).str.replace(r'^0','994',regex=True)
    log('customers: phone',n,n,int(phone.ne(c.phone).sum()),'International digits'); c['phone']=phone
    log('customers: email',n,n,int(c.email.isna().sum()),'Missing email retained; no fabricated contact')
    return c
