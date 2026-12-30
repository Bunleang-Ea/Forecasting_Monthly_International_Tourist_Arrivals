"""
Role 2: Data & Preprocessing Lead — Mon Makara (@MonMakara)
Splits the series chronologically (Train/Val/Test), inspects differences, and saves train.csv and val.csv.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load and sort raw data
df = pd.read_csv("data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv")
df["Date"] = pd.to_datetime(df["Year"].astype(str) + "-" + df["Months"], format="%Y-%b")
df = df.sort_values("Date").reset_index(drop=True)

# 2. Chronological split (no random shuffling!)
train_df = df[df["Date"] <= "2024-10-01"].copy()
val_df = df[(df["Date"] >= "2024-11-01") & (df["Date"] <= "2025-04-01")].copy()
test_df = df[df["Date"] >= "2025-05-01"].copy()  # Reserved, not inspected

# 3. Document COVID-19 disruption window (2020-03 to 2021-12)
covid_df = train_df[(train_df["Date"] >= "2020-03-01") & (train_df["Date"] <= "2021-12-01")]
print(f"Train: {len(train_df)}m | Val: {len(val_df)}m | Test: {len(test_df)}m (reserved)")
print(f"COVID-19 period: {len(covid_df)}m, lowest month = {covid_df['Number_of_tourists'].min():,} persons")

# 4. Inspect lag-1 (regular) and lag-12 (seasonal) differences on training data
train_y = train_df["Number_of_tourists"].to_numpy(dtype=float)
fig, ax = plt.subplots(2, 1, figsize=(10, 5))
ax[0].plot(train_df["Date"].iloc[1:], np.diff(train_y))
ax[0].set_title("Regular Differencing (lag 1)")
ax[1].plot(train_df["Date"].iloc[12:], train_y[12:] - train_y[:-12])
ax[1].set_title("Seasonal Differencing (lag 12)")
for a in ax:
    a.axhline(0, color="gray", linewidth=0.8)
    a.set_ylabel("Change (persons)")
plt.tight_layout()
plt.show()

# 5. Save prepared train and validation splits
out_dir = Path("data/processed")
out_dir.mkdir(parents=True, exist_ok=True)
cols = ["Date", "Year", "Months", "Number_of_tourists"]
train_df[cols].to_csv(out_dir / "train.csv", index=False)
val_df[cols].to_csv(out_dir / "val.csv", index=False)
print("Saved data/processed/train.csv and data/processed/val.csv")
