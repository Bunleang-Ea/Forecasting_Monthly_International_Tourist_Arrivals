# Role 1 Explanation: Project Lead & EDA Lead
**Member:** Bunleang Ea (`@Bunleang-Ea`)  
**Script:** `scripts/01_data_exploration.py` | **Notebook:** `notebooks/project/01_data_exploration.ipynb`

## What This Part Does
1. **Loads the raw MEF dataset** (`InternationalTouristArrivalstoCambodia2018-2025.csv`).
2. **Builds a monthly `Date` index** (`%Y-%b`) and sorts rows chronologically.
3. **Audits data quality:** Confirms `94` consecutive monthly observations (`2018-01` to `2025-10`), `0` missing months, `0` missing values, and `0` duplicates.
4. **Explores training data only (`2018-01` to `2024-10`):** Plots the series, seasonal profile, and ACF without looking at the reserved test set (`2025-05` to `2025-10`).

## Key Takeaways for Defence
- **Target & Horizon:** Predict `Number_of_tourists` (persons) **6 months ahead** ($h = 6$) to help hotels, airlines, and tourism planners prepare for peak (`Nov–Mar`) and low (`May–Sep`) seasons.
- **Main Pattern Found:** Clear 12-month seasonality ($m = 12$) plus a sharp COVID-19 disruption in `2020–2021` (minimum `4,841` in `2020-04`) and recovery from `2022` onward.
