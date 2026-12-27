import subprocess
import sys
import pandas as pd
from pathlib import Path

from forecast import make_forecast
from backtest import run_backtest

Path("outputs/reproduced").mkdir(
    parents=True, exist_ok=True
)

# 1. Generate synthetic data
subprocess.run(
    [sys.executable, "generate_data.py"], check=True
)

# 2. Clean daily sales
subprocess.run(
    [sys.executable, "clean_data.py"], check=True
)

# 3. Create weekly demand
subprocess.run([
    sys.executable,
    "run_sql.py",
    "sql/01_weekly_demand.sql",
    "outputs/reproduced/weekly_demand.csv"
], check=True)

# 4. Load data
weekly = pd.read_csv(
    "outputs/reproduced/weekly_demand.csv"
)
sku_master = pd.read_csv("data/sku_master.csv")
calendar = pd.read_csv("data/calendar.csv")

# 5. Generate main forecast
forecast_df = make_forecast(
    weekly, sku_master, calendar, 144
)
forecast_df.to_csv(
    "outputs/reproduced/forecast_next4w.csv",
    index=False
)

# 6. Run historical backtest
backtest_df = run_backtest(
    weekly, sku_master, calendar, [94, 113, 134]
)
backtest_df.to_csv(
    "outputs/reproduced/backtest.csv",
    index=False
)

print("Reproduction run completed.")
print("Forecast rows:", len(forecast_df))
print("Backtest rows:", len(backtest_df))
