# Role 5 Explanation: Evaluation & Decision-Support Lead
**Member:** Heng Hour (`@hengXiaoHour`)  
**Script:** `scripts/05_evaluation_and_forecast.py` | **Notebooks:** `05_model_evaluation.ipynb` & `06_final_forecast.ipynb`

## What I Do in My Role
I freeze our best model from validation (`Holt-Winters Additive, m=12`), evaluate it **once** on the unseen held-out test set (`2025-05` to `2025-10`), and then produce the **final 6-month future forecast** (`2025-11` to `2026-04`) for decision-makers.

---

## Code Walkthrough (Block by Block)

### Block 1 — Load the full raw dataset
```python
df = pd.read_csv("data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv")
df["Date"] = pd.to_datetime(df["Year"].astype(str) + "-" + df["Months"], format="%Y-%b")
df = df.sort_values("Date").reset_index(drop=True)
```
- **What it does:** Loads all `94` months (`2018-01` to `2025-10`) in chronological order.
- **Why we use this:** We need `Train + Val` (`88` months) for the test check, and all `94` months for the final future forecast.

### Block 2 — One-time held-out test evaluation
```python
train_val_y = df[df["Date"] <= "2025-04-01"]["Number_of_tourists"].to_numpy(dtype=float)
test_y = df[df["Date"] >= "2025-05-01"]["Number_of_tourists"].to_numpy(dtype=float)
hw_test = ExponentialSmoothing(train_val_y, trend="add", seasonal="add", seasonal_periods=12).fit(optimized=True).forecast(h)
```
- **What it does:** Fits our frozen `Holt-Winters Additive (m=12)` model on `Train + Validation` (`2018-01` to `2025-04`) and tests it once on `2025-05`–`2025-10` against `Seasonal Naive (m=12)`.
- **Why we use this:** Evaluating once on unseen test data checks real-world generalization without cheating or re-tuning parameters on test outcomes.

### Block 3 — Generate the final 6-month future forecast
```python
all_y = df["Number_of_tourists"].to_numpy(dtype=float)
final_fit = ExponentialSmoothing(all_y, trend="add", seasonal="add", seasonal_periods=12).fit(optimized=True)
future_pred = final_fit.forecast(6)
```
- **What it does:** Refits the exact same frozen `Holt-Winters Additive (m=12)` procedure on all `94` available months and forecasts `2025-11` through `2026-04`.
- **Why we use this:** Refitting on all available data up to `2025-10` gives hotels, airlines, and planners the most up-to-date 6-month forecast (and `06_final_forecast.ipynb` adds 80%/95% prediction intervals for uncertainty).

---

## Simple Defence Answers
- **Why did Seasonal Naive beat Holt-Winters on the test set (`159,579` vs `188,778` MAE)?** In real-world tourism, mid-2025 arrivals shifted unexpectedly; because we froze our model beforehand, we report this honestly instead of tuning on test data.
- **How does this support decisions?** Hotels and airlines get 6-month arrival estimates plus uncertainty bands so they can plan staffing, rooms, and flights with flexibility.
