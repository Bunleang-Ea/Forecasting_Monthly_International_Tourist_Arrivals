# Role 5 Explanation: Evaluation & Decision-Support Lead
**Member:** Heng Hour (`@hengXiaoHour`)  
**Script:** `scripts/05_evaluation_and_forecast.py` | **Notebooks:** `05_model_evaluation.ipynb` & `06_final_forecast.ipynb`

## What This Part Does
1. **Freezes model selection** (`Holt-Winters Additive, m=12`) based on validation results before touching the test set.
2. **Evaluates once on the held-out test set** (`2025-05` to `2025-10`) by refitting on `Train + Validation` (`2018-01` to `2025-04`) and comparing against `Seasonal Naive (m=12)`.
3. **Generates the final 6-month future forecast** (`2025-11` to `2026-04`) using all `94` months, including 80% and 95% prediction intervals.

## Key Takeaways for Defence
- **No Test Leakage:** We never tuned parameters on the test set; we reported test `MAE` and `RMSE` honestly once.
- **Decision Support & Uncertainty:** Point forecasts + prediction intervals give hotels and airlines both a target estimate and a realistic uncertainty range for capacity planning.
