"""
Role 3: Baseline & Protocol Lead — Heng Pengly (@PenglyHeng)
Implements Naive and Seasonal Naive (m=12) baselines for the 6-month validation window.
"""

import numpy as np
import pandas as pd

# 1. Load prepared training and validation data
train_df = pd.read_csv("data/processed/train.csv", parse_dates=["Date"])
val_df = pd.read_csv("data/processed/val.csv", parse_dates=["Date"])

train_y = train_df["Number_of_tourists"].to_numpy(dtype=float)
val_y = val_df["Number_of_tourists"].to_numpy(dtype=float)
h = len(val_y)  # Horizon = 6 months (2024-11 to 2025-04)

# 2. Generate baseline forecasts from origin 2024-10
naive_pred = np.repeat(train_y[-1], h)         # Repeat last month (2024-10)
snaive_pred = train_y[-12:][:h].copy()         # Repeat same 6 months from 1 year ago

# 3. Evaluate MAE and RMSE in persons
for name, pred in [("Naive", naive_pred), ("Seasonal Naive (m=12)", snaive_pred)]:
    mae = np.mean(np.abs(val_y - pred))
    rmse = np.sqrt(np.mean((val_y - pred) ** 2))
    print(f"{name:22s} | MAE = {mae:,.2f} | RMSE = {rmse:,.2f}")
