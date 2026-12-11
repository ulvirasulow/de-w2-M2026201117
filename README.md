# Week 2 — Data Cleaning
Individual dataset cleaning, validated joins, revenue analytics and Pandas vs Polars lazy benchmarking.

## Run (Windows Git Bash, Python 3.12 recommended)
```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
mkdir -p data results screenshots
(cd data && python ../gen_w2.py 2026201117)
echo 'Student ID: M2026201117'; whoami; date
python src/profile_data.py
python src/pandas_pipeline.py
python src/benchmark.py
