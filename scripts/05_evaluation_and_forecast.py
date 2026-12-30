"""
Role 5: Evaluation & Decision-Support Lead — Heng Hour (@hengXiaoHour)
Evaluates the frozen Holt-Winters Additive (m=12) model once on the held-out test set
(2025-05 to 2025-10), then produces the final 6-month future forecast (2025-11 to 2026-04).
"""

import numpy as np
import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing

# 1. Load full raw data
df = pd.read_csv("data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv")
df["Date"] = pd.to_datetime(df["Year"].astype(str) + "-" + df["Months"], format="%Y-%b")
df = df.sort_values("Date").reset_index(drop=True)

# 2. Held-out Test Evaluation (Train+Val = 2018-01 to 2025-04 -> Test = 2025-05 to 2025-10)
train_val_y = df[df["Date"] <= "2025-04-01"]["Number_of_tourists"].to_numpy(dtype=float)
test_y = df[df["Date"] >= "2025-05-01"]["Number_of_tourists"].to_numpy(dtype=float)
h = len(test_y)

snaive_test = train_val_y[-12:][:h]
hw_test = ExponentialSmoothing(train_val_y, trend="add", seasonal="add", seasonal_periods=12).fit(optimized=True).forecast(h)

for name, pred in [("Test Seasonal Naive (m=12)", snaive_test), ("Test Holt-Winters Additive", hw_test)]:
    mae = np.mean(np.abs(test_y - pred))
    rmse = np.sqrt(np.mean((test_y - pred) ** 2))
    print(f"{name:28s} | MAE = {mae:10,.2f} | RMSE = {rmse:10,.2f}")

# 3. Final 6-month future forecast using all 94 months (2025-11 to 2026-04)
all_y = df["Number_of_tourists"].to_numpy(dtype=float)
final_fit = ExponentialSmoothing(all_y, trend="add", seasonal="add", seasonal_periods=12).fit(optimized=True)
future_pred = final_fit.forecast(6)
future_dates = pd.date_range(df["Date"].max() + pd.DateOffset(months=1), periods=6, freq="MS")

print("\nFinal 6-Month Forecast (persons):")
for d, val in zip(future_dates, future_pred):
    print(f"  {d.strftime('%Y-%m')}: {round(val):,}")
