# Project Results

This folder stores generated plots, validation/test comparison metrics, and final future forecasts for Group G04.

## Output files
- `figures/01_train_time_plot.png`: Monthly international tourist arrivals on the training set (`2018-01` to `2024-10`).
- `figures/01_train_seasonal_plot.png`: Monthly seasonal profile by year and average monthly pattern on the training set.
- `figures/01_train_acf_plot.png`: 24-lag sample autocorrelation (ACF) plot of training tourist arrivals.
- `model_comparison.csv` *(added in A3.3)*: Validation and held-out test MAE/RMSE across candidate models under the same 6-month forecast protocol.
- `forecasts.csv` *(added in A4.1)*: Future 6-month tourist arrival forecasts (`2025-11` to `2026-04`) with units in persons.

## Team ownership (Group G04)
| Member | Role | Assigned outputs |
|---|---|---|
| Bunleang Ea (`@Bunleang-Ea`) | Project Lead & EDA Lead | Checkpoint 1 training EDA figures (`results/figures/01_train_*.png`) |
| Mon Makara (`@MonMakara`) | Data & Preprocessing Lead | Data audit and chronological split verification (`A3.1`-`A3.2`) |
| Heng Pengly (`@PenglyHeng`) | Baseline & Protocol Lead | Seasonal Naive ($m=12$) validation metrics and forecast plot (`A3.2`) |
| Heng Sengthay (`@Thay32-Heng`) | Statistical Modelling Lead | Exponential Smoothing validation metrics and forecast plot (`A3.2`) |
| Heng Hour (`@hengXiaoHour`) | Evaluation & Decision-Support Lead | `results/model_comparison.csv`, final test plots, and `results/forecasts.csv` (`A3.3`-`A4.1`) |
