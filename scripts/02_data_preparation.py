"""
Role 2: Data & Preprocessing Lead — Mon Makara (@MonMakara)
What I do: Split the data chronologically, account for COVID-19, inspect differences, and save clean splits.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Block 1: Load and sort raw data
# What: Read the raw CSV, create the monthly Date column, and sort chronologically.
# Why: Every step must start from the same clean, time-ordered table.
df = pd.read_csv("data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv")
df["Date"] = pd.to_datetime(df["Year"].astype(str) + "-" + df["Months"], format="%Y-%b")
df = df.sort_values("Date").reset_index(drop=True)

# Block 2: Split chronologically into Train, Validation, and Test
# What: Divide 94 months into Train (82m), Validation (6m), and reserved Test (6m).
# Why: Random shuffling leaks future data; chronological splits match real forecasting (h=6).
train_df = df[df["Date"] <= "2024-10-01"].copy()
val_df = df[(df["Date"] >= "2024-11-01") & (df["Date"] <= "2025-04-01")].copy()
test_df = df[df["Date"] >= "2025-05-01"].copy()  # Reserved, not inspected

# Block 3: Document the COVID-19 disruption window
# What: Inspect the 2020-03 to 2021-12 period inside training data without deleting rows.
# Why: Border closures were real events, not errors; keeping them preserves the 12-month calendar.
covid_df = train_df[(train_df["Date"] >= "2020-03-01") & (train_df["Date"] <= "2021-12-01")]
print(f"Train: {len(train_df)}m | Val: {len(val_df)}m | Test: {len(test_df)}m (reserved)")
print(f"COVID-19 period: {len(covid_df)}m, lowest month = {covid_df['Number_of_tourists'].min():,} persons")

# Block 4: Inspect lag-1 (regular) and lag-12 (seasonal) differences
# What: Plot month-to-month changes (lag 1) and year-over-year changes (lag 12) on training data.
# Why: Differencing helps us see whether trend (lag 1) or seasonality (lag 12) is stronger.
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

# Block 5: Save prepared Train and Validation CSVs
# What: Write train.csv and val.csv to data/processed/ (leaving test reserved).
# Why: Saving fixed splits ensures all baseline and model scripts use identical data.
out_dir = Path("data/processed")
out_dir.mkdir(parents=True, exist_ok=True)
cols = ["Date", "Year", "Months", "Number_of_tourists"]
train_df[cols].to_csv(out_dir / "train.csv", index=False)
val_df[cols].to_csv(out_dir / "val.csv", index=False)
print("Saved data/processed/train.csv and data/processed/val.csv")
