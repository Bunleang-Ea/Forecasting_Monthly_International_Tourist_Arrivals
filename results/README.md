# Project Results

This folder stores generated plots, validation/test comparison metrics, and final future forecasts for Group G04.

## Output files
- `figures/01_train_time_plot.png`: Monthly international tourist arrivals on the training set (`2018-01` to `2024-10`).
- `figures/01_train_seasonal_plot.png`: Monthly seasonal profile by year and average monthly pattern on the training set.
- `figures/01_train_acf_plot.png`: 24-lag sample autocorrelation (ACF) plot of training tourist arrivals.
- `figures/02_train_differencing.png`: Regular (lag 1) vs. seasonal (lag 12) differencing on the training set (`A3.2`).
- `figures/03_baseline_validation.png`: Baseline forecasts (`Naive` and `Seasonal Naive, m=12`) vs. validation actuals (`2024-11` to `2025-04`, `A3.2`).
- `figures/04_model_validation.png`: Validation comparison across baselines, `ARIMA(1,1,0)`, `SARIMA(1,0,0)(0,1,0,12)`, and `Holt-Winters Additive (m=12)` (`Full 2018+` and `Post-COVID 2022+`, `A3.2`).
- `figures/05_validation_errors.png`: Monthly validation errors (`Actual - Forecast`) for `Seasonal Naive` vs. `Holt-Winters Additive` (`A3.3`).
- `figures/05_test_evaluation.png`: Held-out test evaluation (`2025-05` to `2025-10`) for `Seasonal Naive (m=12)` vs. frozen `Holt-Winters Additive (m=12)` (`A3.3`).
- `figures/05_all_models_test_comparison.png`: Supplementary test-window comparison across all 7 models (`2025-05` to `2025-10`, `A3.3`).
- `figures/05_residual_diagnostics.png`: In-sample residuals of the `Holt-Winters Additive (m=12)` model (`2018-01` to `2025-04`, `A3.3`).
- `figures/06_final_forecast.png`: Final 6-month future forecast (`2025-11` to `2026-04`) with 80% and 95% prediction intervals (`A4.1`).
- `model_comparison.csv`: Validation and held-out test MAE, RMSE, and Error % (WAPE) across candidate models under the same 6-month forecast protocol (`A3.3`).
- `forecasts.csv`: Future 6-month tourist arrival forecasts (`2025-11` to `2026-04`) with 80%/95% intervals and units in persons (`A4.1`).

## Team ownership (Group G04)
| Member | Role | Assigned outputs |
|---|---|---|
| Bunleang Ea (`@Bunleang-Ea`) | Project Lead & EDA Lead | Checkpoint 1 training EDA figures (`results/figures/01_train_*.png`) |
| Mon Makara (`@MonMakara`) | Data & Preprocessing Lead | Data audit and chronological split verification (`A3.1`-`A3.2`) |
| Heng Pengly (`@PenglyHeng`) | Baseline & Protocol Lead | Seasonal Naive ($m=12$) validation metrics and forecast plot (`A3.2`) |
| Heng Sengthay (`@Thay32-Heng`) | Statistical Modelling Lead | Exponential Smoothing & ARIMA/SARIMA validation metrics and forecast plot (`A3.2`) |
| Heng Hour (`@hengXiaoHour`) | Evaluation & Decision-Support Lead | `results/model_comparison.csv`, final test plots, and `results/forecasts.csv` (`A3.3`-`A4.1`) |
