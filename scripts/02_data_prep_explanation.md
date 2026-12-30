# Role 2 Explanation: Data & Preprocessing Lead
**Member:** Mon Makara (`@MonMakara`)  
**Script:** `scripts/02_data_preparation.py` | **Notebook:** `notebooks/project/02_data_preparation.ipynb`

## What I Do in My Role
I split the dataset by time into **Train / Validation / Test**, document the `2020–2021` COVID-19 disruption without deleting data, check differencing, and save clean CSV files for the modelling team.

---

## Code Walkthrough (Block by Block)

### Block 1 — Load and sort raw data
```python
df = pd.read_csv("data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv")
df["Date"] = pd.to_datetime(df["Year"].astype(str) + "-" + df["Months"], format="%Y-%b")
df = df.sort_values("Date").reset_index(drop=True)
```
- **What it does:** Reads the raw CSV, creates a monthly `Date` column, and sorts it from `2018-01` to `2025-10`.
- **Why we use this:** Every step in the pipeline must start from the same clean, time-ordered table.

### Block 2 — Split chronologically (Train / Validation / Test)
```python
train_df = df[df["Date"] <= "2024-10-01"].copy()
val_df = df[(df["Date"] >= "2024-11-01") & (df["Date"] <= "2025-04-01")].copy()
test_df = df[df["Date"] >= "2025-05-01"].copy()
```
- **What it does:** Divides the `94` months in time order: Train (`82` months), Validation (`6` months), and reserved Test (`6` months).
- **Why we use this:** Randomly shuffling time series data leaks future information into training; chronological splits match real 6-month forecasting ($h = 6$).

### Block 3 — Document the COVID-19 disruption
```python
covid_df = train_df[(train_df["Date"] >= "2020-03-01") & (train_df["Date"] <= "2021-12-01")]
```
- **What it does:** Counts the `22` pandemic months (`2020-03` to `2021-12`) and prints the lowest month (`4,841` arrivals in `2020-04`).
- **Why we use this:** We keep all rows so the 12-month calendar stays continuous, because border closures were real events rather than data errors.

### Block 4 — Inspect lag-1 and lag-12 differences
```python
np.diff(train_y)              # Regular difference: this month - last month
train_y[12:] - train_y[:-12]  # Seasonal difference: this month - same month last year
```
- **What it does:** Plots month-to-month changes (`lag 1`) and year-over-year changes (`lag 12`) on training data only.
- **Why we use this:** `lag 1` removes trend/level shifts, while `lag 12` removes the repeating 12-month seasonal wave—helping us understand what ARIMA and SARIMA need to model.

### Block 5 — Save prepared files
```python
train_df[cols].to_csv(out_dir / "train.csv", index=False)
val_df[cols].to_csv(out_dir / "val.csv", index=False)
```
- **What it does:** Saves `train.csv` and `val.csv` in `data/processed/` while keeping test data reserved.
- **Why we use this:** Saving fixed split files guarantees that all baseline and model scripts use the exact same training and validation rows.

---

## Simple Defence Answers
- **Why keep COVID-19 rows?** They are real border closures, not errors; removing them breaks the 12-month lag structure.
- **Any data leakage?** No—no future values are used for imputation, scaling, or splitting.
