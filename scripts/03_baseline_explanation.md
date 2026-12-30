# Role 3 Explanation: Baseline & Protocol Lead
**Member:** Heng Pengly (`@PenglyHeng`)  
**Script:** `scripts/03_baseline_forecasting.py` | **Notebook:** `notebooks/project/03_baseline_forecasting.ipynb`

## What This Part Does
1. **Sets the fair evaluation protocol:** Fixed 6-month multi-step forecast from a single origin (`2024-10`) predicting `2024-11` to `2025-04`.
2. **Builds two simple baselines:**
   - **Naive:** Repeats the last training month (`2024-10`) for all 6 months.
   - **Seasonal Naive (`m=12`):** Repeats the same 6 calendar months from the previous year (`2023-11` to `2024-04`).
3. **Measures baseline accuracy** using `MAE` and `RMSE` in persons.

## Key Takeaways for Defence
- **Why Fixed-Origin?** Tourism planners must book staff and flights months ahead; they cannot wait for each new month's actuals inside the 6-month window.
- **Why Seasonal Naive?** Any useful seasonal model must beat simply repeating last year's numbers.
