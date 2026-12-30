# Role 4 Explanation: Statistical Modelling Lead
**Member:** Heng Sengthay (`@Thay32-Heng`)  
**Script:** `scripts/04_model_implementation.py` | **Notebook:** `notebooks/project/04_model_implementation.ipynb`

## What This Part Does
1. **Implements taught forecasting models** on the exact same `2024-11` to `2025-04` validation window:
   - `ARIMA(1,1,0)` (lag-1 differencing + AR(1))
   - `SARIMA(1,0,0)(0,1,0,12)` (lag-12 seasonal differencing + AR(1))
   - `Holt-Winters Additive (m=12)` (Exponential Smoothing with additive trend and 12-month seasonality)
2. **Tests COVID-19 sensitivity:** Fits both `SARIMA` and `Holt-Winters` on the full `2018+` window and the `Post-COVID 2022+` recovery window.
3. **Compares all models** against `Seasonal Naive (m=12)` using validation `MAE` and `RMSE`.

## Key Takeaways for Defence
- **Why Holt-Winters Won Validation:** It models both the recovery trend and the 12-month seasonal wave, achieving the lowest validation `MAE` (`34,052`) and `RMSE` (`42,193`).
- **COVID-19 Finding:** `Holt-Winters` performs better with the full `2018+` history (which includes pre-COVID `2018–2019` seasonal cycles) than with only `2022+`.
