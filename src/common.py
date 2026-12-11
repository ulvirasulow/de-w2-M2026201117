from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
RESULTS = ROOT / 'results'
RESULTS.mkdir(exist_ok=True)
ORDERS = DATA / 'orders_2026201117.csv'
CUSTOMERS = DATA / 'customers_2026201117.jsonl'
CITY = {'bakı':'Bakı','baku':'Bakı','baki':'Bakı','gəncə':'Gəncə','gence':'Gəncə','ganja':'Gəncə','sumqayıt':'Sumqayıt','sumgait':'Sumqayıt','lənkəran':'Lənkəran','lankaran':'Lənkəran'}
YEAR = 2026
