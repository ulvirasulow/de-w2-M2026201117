import pandas as pd
from common import *
from customers import clean_customers
from orders import clean_orders
from analytics import join_orders,revenue,gap_days

def run():
    logs=[]
    def log(step,before,after,affected,reason):
        logs.append([step,before,after,affected,reason])
    c=pd.read_json(CUSTOMERS,lines=True); o=pd.read_csv(ORDERS)
    c=clean_customers(c,log); o=clean_orders(o,log)
    j=join_orders(o,c,log)
    return revenue(j),j,c,logs

if __name__=='__main__':
    from report import write_report
    write_report()
