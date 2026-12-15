# Results
Store final plots, forecasts and model comparison tables here. Label units, timestamps, forecast horizon and evaluation period. Do not store sensitive data. Update the README with interpretation, not just screenshots.

## Files to create using your own data
- `model_comparison.csv`: one row per model, with evaluation period/protocol, horizon, validation MAE/RMSE and final test metrics when available under the frozen evaluation procedure. Use the same evaluation conditions for model comparisons.
- `forecasts.csv`: future timestamp, forecast value, target units, and prediction interval bounds if appropriate. These are future forecasts, not validation predictions.
- `figures/`: labelled time plots, actual-versus-forecast plots, model comparison and final forecast visualizations.

Do not fill final results with the fictional practice example. Do not tune the model using the held-out test results.

## Results & figure ownership (Group G04 — 5 Members)
| Member | Role | Results & visualization responsibility |
|---|---|---|
| Bunleang Ea (`@Bunleang-Ea`) | Project Lead & EDA Lead | Training time plot, seasonal plot, and ACF figure (`results/figures/01_train_*.png`) |
| Mon Makara (`@MonMakara`) | Data & Preprocessing Lead | Data audit & split summary verification across `A3.1`–`A3.2` |
| Heng Pengly (`@PenglyHeng`) | Baseline & Protocol Lead | Seasonal Naive ($m=12$) validation metrics & actual-vs-forecast plot (`A3.2`) |
| Heng Sengthay (`@Thay32-Heng`) | Statistical Modelling Lead | Exponential Smoothing validation metrics & comparative forecast plot (`A3.2`) |
| Heng Hour (`@hengXiaoHour`) | Evaluation & Decision-Support Lead | `results/model_comparison.csv`, frozen test plots, and `results/forecasts.csv` (`A3.3`–`A4.1`) |
