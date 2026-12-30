"""
Role 4: Statistical Modelling Lead — Heng Sengthay (@Thay32-Heng)
Compares ARIMA(1,1,0), SARIMA(1,0,0)(0,1,0,12), and Holt-Winters Additive (m=12)
on both Full (2018+) and Post-COVID (2022+) training windows.
"""

import numpy as np
import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing

# 1. Load prepared training and validation data
train_df = pd.read_csv("data/processed/train.csv", parse_dates=["Date"])
val_df = pd.read_csv("data/processed/val.csv", parse_dates=["Date"])

train_y = train_df["Number_of_tourists"].to_numpy(dtype=float)
post_covid_y = train_df[train_df["Date"] >= "2022-01-01"]["Number_of_tourists"].to_numpy(dtype=float)
val_y = val_df["Number_of_tourists"].to_numpy(dtype=float)
h = len(val_y)

# 2. Simple AR(1) on differences (from class demo)
def fit_forecast(x, lag, h):
    z = x[lag:] - x[:-lag]
    phi = np.dot(z[1:], z[:-1]) / np.dot(z[:-1], z[:-1])
    hist = list(x)
    last = z[-1]
    for _ in range(h):
        last = phi * last
        hist.append(hist[-lag] + last)
    return np.array(hist[-h:], dtype=float)

# 3. Generate validation forecasts
models = {
    "Seasonal Naive (m=12)": train_y[-12:][:h],
    "ARIMA(1,1,0) [Full 2018+]": fit_forecast(train_y, lag=1, h=h),
    "SARIMA(1,0,0)(0,1,0,12) [Full 2018+]": fit_forecast(train_y, lag=12, h=h),
    "SARIMA(1,0,0)(0,1,0,12) [Post-COVID 2022+]": fit_forecast(post_covid_y, lag=12, h=h),
    "Holt-Winters Additive [Full 2018+]": ExponentialSmoothing(train_y, trend="add", seasonal="add", seasonal_periods=12).fit(optimized=True).forecast(h),
    "Holt-Winters Additive [Post-COVID 2022+]": ExponentialSmoothing(post_covid_y, trend="add", seasonal="add", seasonal_periods=12).fit(optimized=True).forecast(h),
}

# 4. Compare MAE and RMSE
for name, pred in models.items():
    mae = np.mean(np.abs(val_y - pred))
    rmse = np.sqrt(np.mean((val_y - pred) ** 2))
    print(f"{name:44s} | MAE = {mae:10,.2f} | RMSE = {rmse:10,.2f}")
