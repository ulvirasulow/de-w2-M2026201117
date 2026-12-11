from time import perf_counter
from statistics import mean
from common import *
from pandas_pipeline import run as pandas_run
from polars_pipeline import run as polars_run,plan
import json

def pandas_revenue():
    return pandas_run()[0]

def measure(fn):
    times=[]
    for _ in range(3):
        t=perf_counter(); result=fn(); times.append(perf_counter()-t)
    return result,mean(times)

if __name__=='__main__':
    p,pt=measure(pandas_revenue); q,qt=measure(polars_run)
    assert p.to_dict()=={(c,m):v for c,m,v in q.iter_rows()}
    explanation=plan().explain(optimized=True)
    (RESULTS/'polars_plan.txt').write_text(explanation,encoding='utf-8')
    data={'pandas_seconds':pt,'polars_seconds':qt,'speedup':pt/qt,'equal':True}
    (RESULTS/'benchmark.json').write_text(json.dumps(data,indent=2),encoding='utf-8')
    print(data); print(explanation)
    from report import write_report
    write_report()
