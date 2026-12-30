"""
Role 3: Baseline & Protocol Lead — Heng Pengly (@PenglyHeng)
What I do: Define the 6-month fixed-origin protocol and build Naive and Seasonal Naive baselines.
"""

import numpy as np
import pandas as pd

# Block 1: Load prepared training and validation data
# What: Read train.csv and val.csv and extract tourist counts as NumPy arrays.
# Why: Using the exact same prepared files guarantees fair comparison with all other models.
train_df = pd.read_csv("data/processed/train.csv", parse_dates=["Date"])
val_df = pd.read_csv("data/processed/val.csv", parse_dates=["Date"])

train_y = train_df["Number_of_tourists"].to_numpy(dtype=float)
val_y = val_df["Number_of_tourists"].to_numpy(dtype=float)
h = len(val_y)  # Horizon = 6 months (2024-11 to 2025-04)

# Block 2: Generate Naive and Seasonal Naive (m=12) baseline forecasts
# What: Naive repeats the last month (2024-10); Seasonal Naive repeats the same 6 months from 1 year ago.
# Why: Tourism has strong 12-month seasonality, so any good model must beat repeating last year's values.
naive_pred = np.repeat(train_y[-1], h)
snaive_pred = train_y[-12:][:h].copy()

# Block 3: Evaluate validation MAE and RMSE
# What: Calculate MAE (average miss) and RMSE (penalizes large misses) in persons.
# Why: Using both metrics gives planners a clear picture of typical and peak-month forecast errors.
for name, pred in [("Naive", naive_pred), ("Seasonal Naive (m=12)", snaive_pred)]:
    mae = np.mean(np.abs(val_y - pred))
    rmse = np.sqrt(np.mean((val_y - pred) ** 2))
    print(f"{name:22s} | MAE = {mae:,.2f} | RMSE = {rmse:,.2f}")
