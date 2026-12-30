"""
Role 5: Evaluation & Decision-Support Lead — Heng Hour (@hengXiaoHour)
What I do: Evaluate the frozen model once on the held-out test set, then forecast the next 6 future months.
"""

import numpy as np
import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing

# Block 1: Load and sort the full raw dataset
# What: Read all 94 months (2018-01 to 2025-10) in chronological order.
# Why: We need Train+Val (88m) for test evaluation, and all 94m for the final future forecast.
df = pd.read_csv("data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv")
df["Date"] = pd.to_datetime(df["Year"].astype(str) + "-" + df["Months"], format="%Y-%b")
df = df.sort_values("Date").reset_index(drop=True)

# Block 2: One-time held-out test evaluation
# What: Fit the frozen Holt-Winters model on Train+Val (up to 2025-04) and test on 2025-05 to 2025-10.
# Why: Testing once on unseen data checks real-world generalization without cheating or re-tuning.
train_val_y = df[df["Date"] <= "2025-04-01"]["Number_of_tourists"].to_numpy(dtype=float)
test_y = df[df["Date"] >= "2025-05-01"]["Number_of_tourists"].to_numpy(dtype=float)
h = len(test_y)

snaive_test = train_val_y[-12:][:h]
hw_test = ExponentialSmoothing(train_val_y, trend="add", seasonal="add", seasonal_periods=12).fit(optimized=True).forecast(h)

for name, pred in [("Test Seasonal Naive (m=12)", snaive_test), ("Test Holt-Winters Additive", hw_test)]:
    mae = np.mean(np.abs(test_y - pred))
    rmse = np.sqrt(np.mean((test_y - pred) ** 2))
    err_pct = 100.0 * mae / np.mean(test_y)
    print(f"{name:28s} | MAE = {mae:10,.2f} | RMSE = {rmse:10,.2f} | Error = {err_pct:5.2f}%")

# Block 3: Generate the final 6-month future forecast (2025-11 to 2026-04)
# What: Refit the same frozen Holt-Winters procedure on all 94 months and forecast 6 months ahead.
# Why: Using all available history up to 2025-10 gives tourism planners the most up-to-date 6-month forecast.
all_y = df["Number_of_tourists"].to_numpy(dtype=float)
final_fit = ExponentialSmoothing(all_y, trend="add", seasonal="add", seasonal_periods=12).fit(optimized=True)
future_pred = final_fit.forecast(6)
future_dates = pd.date_range(df["Date"].max() + pd.DateOffset(months=1), periods=6, freq="MS")

print("\nFinal 6-Month Forecast (persons):")
for d, val in zip(future_dates, future_pred):
    print(f"  {d.strftime('%Y-%m')}: {round(val):,}")
