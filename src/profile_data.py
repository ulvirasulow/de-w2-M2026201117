import pandas as pd
from common import *
for name, df in [('orders',pd.read_csv(ORDERS)),('customers',pd.read_json(CUSTOMERS,lines=True))]:
    print('\n',name,df.shape)
    df.info()
    print(df.isna().sum())
    for col in df:
        print(col,df[col].value_counts(dropna=False).head(12))
    print(df.sample(15,random_state=1))
    print(df.describe(include='all'))
