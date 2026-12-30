"""
Role 1: Project Lead & EDA Lead — Bunleang Ea (@Bunleang-Ea)
What I do: Load the raw dataset, verify the monthly timeline, and explore training data only.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Block 1: Load the raw CSV file
# What: Read the tourist arrivals CSV into a pandas DataFrame.
# Why: We always start from the original raw file so our work is reproducible.
csv_path = Path("data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv")
df = pd.read_csv(csv_path)

# Block 2: Build a Date column and sort chronologically
# What: Combine Year and Months into a datetime column and sort from oldest to newest.
# Why: Time series analysis requires strict chronological order so lags and trends are accurate.
df["Date"] = pd.to_datetime(df["Year"].astype(str) + "-" + df["Months"], format="%Y-%b")
df = df.sort_values("Date").reset_index(drop=True)

# Block 3: Check data quality (coverage, missing values, duplicates)
# What: Compare observed dates against a full monthly calendar and count nulls/duplicates.
# Why: Missing months or duplicate dates would break seasonal lags (m=12) later on.
expected_dates = pd.date_range(df["Date"].min(), df["Date"].max(), freq="MS")
print("Rows:", len(df), "| Missing months:", len(expected_dates.difference(df["Date"])))
print("Missing values:", df["Number_of_tourists"].isna().sum(), "| Duplicates:", df["Date"].duplicated().sum())

# Block 4: Keep only training data for exploration
# What: Filter rows up to 2024-10 and print summary statistics (mean, min, max).
# Why: We must not inspect validation or test target values during EDA to prevent data leakage.
train_df = df[df["Date"] <= "2024-10-01"]
print("Training summary:\n", train_df["Number_of_tourists"].describe().round(1))

# Block 5: Plot the training series
# What: Draw a line chart of monthly arrivals from 2018-01 to 2024-10.
# Why: Visualizing the series reveals the 12-month seasonal pattern and the 2020-2021 COVID-19 drop.
plt.figure(figsize=(10, 4))
plt.plot(train_df["Date"], train_df["Number_of_tourists"])
plt.title("Monthly International Tourist Arrivals to Cambodia (Training: 2018-01 to 2024-10)")
plt.xlabel("Date")
plt.ylabel("Arrivals (persons)")
plt.tight_layout()
plt.show()
