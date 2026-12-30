"""
Role 4: Statistical Modelling Lead — Heng Sengthay (@Thay32-Heng)
What I do: Fit ARIMA, SARIMA, and Holt-Winters models on Full (2018+) and Post-COVID (2022+) windows.
"""

import numpy as np
import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing

# Block 1: Load data and create the Post-COVID training window
# What: Load train.csv and val.csv, plus a Post-COVID subset starting from 2022-01.
# Why: Testing 2022+ separately lets us check how much the 2020-2021 COVID-19 shock affects our models.
train_df = pd.read_csv("data/processed/train.csv", parse_dates=["Date"])
val_df = pd.read_csv("data/processed/val.csv", parse_dates=["Date"])

train_y = train_df["Number_of_tourists"].to_numpy(dtype=float)
post_covid_y = train_df[train_df["Date"] >= "2022-01-01"]["Number_of_tourists"].to_numpy(dtype=float)
val_y = val_df["Number_of_tourists"].to_numpy(dtype=float)
h = len(val_y)

# Block 2: Define simple AR(1) on differences (from the class demo)
# What: Compute differences at lag 1 or 12, estimate AR(1) slope phi, and forecast h steps ahead.
# Why: lag=1 builds ARIMA(1,1,0) for recent momentum; lag=12 builds SARIMA(1,0,0)(0,1,0,12) for seasonality.
def fit_forecast(x, lag, h):
    z = x[lag:] - x[:-lag]
    phi = np.dot(z[1:], z[:-1]) / np.dot(z[:-1], z[:-1])
    hist = list(x)
    last = z[-1]
    for _ in range(h):
        last = phi * last
        hist.append(hist[-lag] + last)
    return np.array(hist[-h:], dtype=float)

# Block 3: Generate forecasts for all candidate models
# What: Fit Seasonal Naive, ARIMA, SARIMA, and Holt-Winters Additive (m=12) on the validation horizon.
# Why: Comparing multiple seasonal models against Seasonal Naive shows which method handles trend + seasonality best.
models = {
    "Seasonal Naive (m=12)": train_y[-12:][:h],
    "ARIMA(1,1,0) [Full 2018+]": fit_forecast(train_y, lag=1, h=h),
    "SARIMA(1,0,0)(0,1,0,12) [Full 2018+]": fit_forecast(train_y, lag=12, h=h),
    "SARIMA(1,0,0)(0,1,0,12) [Post-COVID 2022+]": fit_forecast(post_covid_y, lag=12, h=h),
    "Holt-Winters Additive [Full 2018+]": ExponentialSmoothing(train_y, trend="add", seasonal="add", seasonal_periods=12).fit(optimized=True).forecast(h),
    "Holt-Winters Additive [Post-COVID 2022+]": ExponentialSmoothing(post_covid_y, trend="add", seasonal="add", seasonal_periods=12).fit(optimized=True).forecast(h),
}

# Block 4: Compare validation MAE, RMSE, and Error % (WAPE)
# What: Compute MAE, RMSE, and Error % (MAE / Mean Actual * 100) on 2024-11 to 2025-04 for every model.
# Why: Using the exact same validation dates and metrics lets us fairly select the best model.
for name, pred in models.items():
    mae = np.mean(np.abs(val_y - pred))
    rmse = np.sqrt(np.mean((val_y - pred) ** 2))
    err_pct = 100.0 * mae / np.mean(val_y)
    print(f"{name:44s} | MAE = {mae:10,.2f} | RMSE = {rmse:10,.2f} | Error = {err_pct:5.2f}%")
