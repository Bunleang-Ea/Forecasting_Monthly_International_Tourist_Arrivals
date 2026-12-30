# Role 2 Explanation: Data & Preprocessing Lead
**Member:** Mon Makara (`@MonMakara`)  
**Script:** `scripts/02_data_preparation.py` | **Notebook:** `notebooks/project/02_data_preparation.ipynb`

## What This Part Does
1. **Splits the series chronologically** (never randomly!) into:
   - **Train:** `2018-01` to `2024-10` (82 months)
   - **Validation:** `2024-11` to `2025-04` (6 months)
   - **Test:** `2025-05` to `2025-10` (6 months — reserved)
2. **Accounts for COVID-19 (`2020-03` to `2021-12`):** Keeps all rows intact so the monthly `MS` index stays continuous without fabricating data.
3. **Inspects differencing on training data:** Compares regular differencing (`lag 1`, month-to-month change) with seasonal differencing (`lag 12`, year-over-year change).
4. **Saves clean splits** (`data/processed/train.csv` and `val.csv`) so later scripts use identical inputs.

## Key Takeaways for Defence
- **No Data Leakage:** No future values are used for scaling, imputation, or splitting.
- **Why Keep COVID-19 Rows?** They are real border-closure events, not data errors; removing them would break the 12-month lag structure.
