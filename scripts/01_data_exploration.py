"""
Role 1: Project Lead & EDA Lead — Bunleang Ea (@Bunleang-Ea)
Loads the raw monthly tourist arrivals CSV, checks data quality, and plots the training series.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load raw data
csv_path = Path("data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv")
df = pd.read_csv(csv_path)

# 2. Parse Year + Months into a proper monthly Date column and sort chronologically
df["Date"] = pd.to_datetime(df["Year"].astype(str) + "-" + df["Months"], format="%Y-%b")
df = df.sort_values("Date").reset_index(drop=True)

# 3. Check data quality (coverage, missing values, duplicates)
expected_dates = pd.date_range(df["Date"].min(), df["Date"].max(), freq="MS")
print("Rows:", len(df), "| Missing months:", len(expected_dates.difference(df["Date"])))
print("Missing values:", df["Number_of_tourists"].isna().sum(), "| Duplicates:", df["Date"].duplicated().sum())

# 4. Explore training period only (2018-01 to 2024-10) so test data stays untouched
train_df = df[df["Date"] <= "2024-10-01"]
print("Training summary:\n", train_df["Number_of_tourists"].describe().round(1))

# 5. Plot training time series
plt.figure(figsize=(10, 4))
plt.plot(train_df["Date"], train_df["Number_of_tourists"])
plt.title("Monthly International Tourist Arrivals to Cambodia (Training: 2018-01 to 2024-10)")
plt.xlabel("Date")
plt.ylabel("Arrivals (persons)")
plt.tight_layout()
plt.show()
