# Role 1 Explanation: Project Lead & EDA Lead
**Member:** Bunleang Ea (`@Bunleang-Ea`)  
**Script:** `scripts/01_data_exploration.py` | **Notebook:** `notebooks/project/01_data_exploration.ipynb`

## What I Do in My Role
I set up the project data, check that every month is clean and in chronological order, and explore the **training data only** (`2018-01` to `2024-10`) to spot trends and seasonal patterns.

---

## Code Walkthrough (Block by Block)

### Block 1 — Load the raw CSV file
```python
csv_path = Path("data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv")
df = pd.read_csv(csv_path)
```
- **What it does:** Opens the raw Cambodia tourist arrivals CSV file as a table (`df`) using `pandas`.
- **Why we use this:** Always starting from the original raw file ensures anyone can reproduce our results from scratch.

### Block 2 — Build a Date column and sort chronologically
```python
df["Date"] = pd.to_datetime(df["Year"].astype(str) + "-" + df["Months"], format="%Y-%b")
df = df.sort_values("Date").reset_index(drop=True)
```
- **What it does:** Combines `Year` (e.g. `2018`) and `Months` (e.g. `Jan`) into a real date (`2018-01-01`), then sorts from oldest to newest.
- **Why we use this:** Time series models require strict chronological order so lags and trends are calculated correctly.

### Block 3 — Check data quality
```python
expected_dates = pd.date_range(df["Date"].min(), df["Date"].max(), freq="MS")
print("Rows:", len(df), "| Missing months:", len(expected_dates.difference(df["Date"])))
print("Missing values:", df["Number_of_tourists"].isna().sum(), "| Duplicates:", df["Date"].duplicated().sum())
```
- **What it does:** Checks that all `94` months from `2018-01` to `2025-10` are present with `0` gaps, `0` missing values, and `0` duplicate dates.
- **Why we use this:** Missing months or duplicate dates would break the 12-month seasonal lag (`m=12`) later in modelling.

### Block 4 — Keep only training data for EDA
```python
train_df = df[df["Date"] <= "2024-10-01"]
print("Training summary:\n", train_df["Number_of_tourists"].describe().round(1))
```
- **What it does:** Filters to `2018-01`–`2024-10` (`82` months) and prints summary stats (mean, min, max).
- **Why we use this:** We must not inspect validation or test target values during EDA so we prevent data leakage.

### Block 5 — Plot the training series
```python
plt.figure(figsize=(10, 4))
plt.plot(train_df["Date"], train_df["Number_of_tourists"])
```
- **What it does:** Draws a line chart of monthly arrivals from `2018-01` to `2024-10`.
- **Why we use this:** Visualizing the series makes it easy to spot the 12-month seasonal waves (`Nov–Mar` high, `May–Sep` low) and the `2020–2021` COVID-19 drop.

---

## Simple Defence Answers
- **Target & Horizon:** `Number_of_tourists` (in persons), forecasting **6 months ahead** ($h = 6$) for hotels, airlines, and tourism planners.
- **How we avoided leakage:** We reserved `2025-05`–`2025-10` before exploring any target patterns.
