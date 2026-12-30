# Role 4 Explanation: Statistical Modelling Lead
**Member:** Heng Sengthay (`@Thay32-Heng`)  
**Script:** `scripts/04_model_implementation.py` | **Notebook:** `notebooks/project/04_model_implementation.ipynb`

## What I Do in My Role
I implement our forecasting models (**`ARIMA(1,1,0)`**, **`SARIMA(1,0,0)(0,1,0,12)`**, and **`Holt-Winters Additive`**), test both the **Full (`2018+`)** and **Post-COVID (`2022+`)** training windows, and compare them against the `Seasonal Naive (m=12)` baseline.

---

## Code Walkthrough (Block by Block)

### Block 1 — Load data and create the Post-COVID window
```python
train_y = train_df["Number_of_tourists"].to_numpy(dtype=float)
post_covid_y = train_df[train_df["Date"] >= "2022-01-01"]["Number_of_tourists"].to_numpy(dtype=float)
```
- **What it does:** Loads `train.csv` and `val.csv`, and creates a second training array starting in `2022-01` (`34` months).
- **Why we use this:** Testing `2022+` separately lets us check whether excluding the `2020–2021` COVID-19 years improves or hurts forecast accuracy.

### Block 2 — Simple `fit_forecast(x, lag, h)` function (ARIMA & SARIMA)
```python
def fit_forecast(x, lag, h):
    z = x[lag:] - x[:-lag]                              # 1. Take differences (lag 1 or 12)
    phi = np.dot(z[1:], z[:-1]) / np.dot(z[:-1], z[:-1]) # 2. Estimate AR(1) slope phi
    hist = list(x)
    last = z[-1]
    for _ in range(h):                                  # 3. Forecast 1 month at a time
        last = phi * last
        hist.append(hist[-lag] + last)
    return np.array(hist[-h:], dtype=float)
```
- **What it does:** Fits a simple AR(1) model on differences and forecasts `6` months ahead (`lag = 1` for `ARIMA(1,1,0)` and `lag = 12` for `SARIMA(1,0,0)(0,1,0,12)`).
- **Why we use this:** It follows the class demo directly and lets us compare regular differencing (recent momentum) against seasonal differencing (12-month cycle).

### Block 3 — Fit Holt-Winters Additive (`m=12`) and collect all forecasts
```python
ExponentialSmoothing(train_y, trend="add", seasonal="add", seasonal_periods=12).fit(optimized=True).forecast(h)
```
- **What it does:** Fits Holt-Winters Exponential Smoothing with additive trend and 12-month seasonality on both `Full 2018+` and `Post-COVID 2022+`.
- **Why we use this:** Unlike simple `ARIMA(1,1,0)` (no seasonality) or simple `SARIMA` (no trend term), Holt-Winters models **both** the recovery trend and the 12-month seasonal profile together.

### Block 4 — Compare all models on validation (`MAE` and `RMSE`)
```python
for name, pred in models.items():
    mae = np.mean(np.abs(val_y - pred))
    rmse = np.sqrt(np.mean((val_y - pred) ** 2))
```
- **What it does:** Prints `MAE` and `RMSE` on `2024-11` to `2025-04` for every model.
- **Why we use this:** Evaluating all candidates on the exact same validation window lets us select the best model fairly without touching test data.

---

## Simple Defence Answers
- **Which model won validation?** `Holt-Winters Additive [Full 2018+]` (`MAE = 34,052`, `RMSE = 42,193`), beating `Seasonal Naive (m=12)` (`MAE = 100,995`) by ~66%.
- **What did the Post-COVID (`2022+`) check show?** `Holt-Winters` needs the longer `2018+` history (including `2018–2019`) to learn stable 12-month seasonal patterns.
