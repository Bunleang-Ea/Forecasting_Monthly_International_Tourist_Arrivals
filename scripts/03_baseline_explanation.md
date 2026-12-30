# Role 3 Explanation: Baseline & Protocol Lead
**Member:** Heng Pengly (`@PenglyHeng`)  
**Script:** `scripts/03_baseline_forecasting.py` | **Notebook:** `notebooks/project/03_baseline_forecasting.ipynb`

## What I Do in My Role
I define the **6-month fixed-origin forecast protocol** and build the simple **Naive** and **Seasonal Naive (`m=12`)** baselines so we have a fair benchmark for all advanced models.

---

## Code Walkthrough (Block by Block)

### Block 1 — Load prepared training and validation data
```python
train_df = pd.read_csv("data/processed/train.csv", parse_dates=["Date"])
val_df = pd.read_csv("data/processed/val.csv", parse_dates=["Date"])
train_y = train_df["Number_of_tourists"].to_numpy(dtype=float)
val_y = val_df["Number_of_tourists"].to_numpy(dtype=float)
h = len(val_y)  # 6 months
```
- **What it does:** Loads `train.csv` and `val.csv` created in Step 2 and extracts tourist counts as simple NumPy arrays (`h = 6` months).
- **Why we use this:** Loading the exact same prepared files ensures every model is tested on the identical dates and horizon.

### Block 2 — Generate Naive and Seasonal Naive forecasts
```python
naive_pred = np.repeat(train_y[-1], h)
snaive_pred = train_y[-12:][:h].copy()
```
- **What it does:** `Naive` repeats the last training month (`2024-10`) 6 times; `Seasonal Naive (m=12)` copies the same 6 calendar months from one year earlier (`2023-11` to `2024-04`).
- **Why we use this:** Tourism has strong 12-month seasonality (`Nov 2024` is much closer to `Nov 2023` than to `Oct 2024`), so any useful model must beat repeating last year's values.

### Block 3 — Measure accuracy with MAE and RMSE
```python
mae = np.mean(np.abs(val_y - pred))
rmse = np.sqrt(np.mean((val_y - pred) ** 2))
```
- **What it does:** Calculates **MAE** (average error in persons) and **RMSE** (error that penalizes large misses more) on `2024-11` to `2025-04`.
- **Why we use this:** Reporting both metrics in persons helps tourism planners see both the typical monthly error (`MAE`) and peak-season miss risk (`RMSE`).

---

## Simple Defence Answers
- **Why fixed-origin (`2024-10`) instead of rolling one-step?** Hotels and airlines must plan staffing and flights 6 months ahead before seeing future months' actuals.
- **Why is Seasonal Naive a fair benchmark?** Any useful seasonal model must beat simply repeating last year's arrivals (`MAE = 100,995`, `RMSE = 121,179`).
