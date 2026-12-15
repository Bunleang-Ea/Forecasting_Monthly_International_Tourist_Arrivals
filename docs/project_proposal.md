# A3.1 - Project Proposal

- **Group and team members:**
  - **Group:** DSE Year 3 - M2 | Group G04
  - **Members:**
    1. **Bunleang Ea** (`@Bunleang-Ea`) - Project Lead & EDA Lead: Repository setup, checkpoint tagging, timestamp audit, and training EDA (`01_data_exploration.ipynb`).
    2. **Mon Makara** (`@MonMakara`) - Data & Preprocessing Lead: MEF DataEF dataset documentation (`data/README.md`), timestamp parsing, and reproducible data preparation (`02_data_preparation.ipynb`).
    3. **Heng Pengly** (`@PenglyHeng`) - Baseline & Protocol Lead: 6-month forecast protocol design, Seasonal Naive ($m = 12$) baseline, and preliminary baseline validation (`03_baseline_forecasting.ipynb`).
    4. **Heng Sengthay** (`@Thay32-Heng`) - Statistical Modelling Lead: Implementation and validation tuning of Exponential Smoothing models (`04_model_implementation.ipynb`).
    5. **Heng Hour** (`@hengXiaoHour`) - Evaluation & Decision-Support Lead: Model comparison, error diagnostics, frozen test evaluation (`05_model_evaluation.ipynb`), final 6-month forecast (`06_final_forecast.ipynb`), and presentation slides (`docs/presentation.pdf`).

- **Project title:** Forecasting Monthly International Tourist Arrivals to Cambodia

- **Problem and intended decision-maker:**
  - **Intended users:** Tourism planners, hotel and hospitality managers, airlines, and tour operators in Cambodia.
  - **Decision supported:** Planning seasonal workforce levels, hotel room availability, flight capacity, and marketing campaigns 6 months in advance.

- **Why a forecast is useful:**
  - International visitor demand in Cambodia changes noticeably between the cool/dry peak season (`Nov-Mar`) and the monsoon off-peak season (`May-Sep`). Because hiring staff, adjusting flight capacity, and running regional promotions require several months of preparation, a 6-month monthly forecast helps reduce overstaffing in low months and avoid capacity shortages in peak travel months.
  - **What makes the forecast actionable:** Predictions are issued 6 months ahead in monthly visitor counts (persons) with clear MAE and RMSE error metrics so planners can combine the forecast with advance hotel bookings and flight schedules as a practical planning input rather than an exact guarantee.

- **Target variable and units:**
  - `Number_of_tourists`: Total monthly international tourist arrivals to Cambodia, measured in **persons**.

- **Time index and frequency:**
  - Monthly observations (`Date`, indexed at Month Start `MS`: `YYYY-MM-01`) from `2018-01` to `2025-10`, with an annual seasonal period of $m = 12$ months.

- **Forecast horizon:**
  - $h = 6$ months (fixed multi-step 6-month forecast representing a half-year operational planning window).

- **Dataset source, licence, time span, observation count:**
  - **Source:** DataEF Open Data Portal, Ministry of Economy and Finance (MEF) of Cambodia, *International Tourist Arrivals to Cambodia 2018 - 2025* ([https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5](https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5)), accessed 14 December 2026 (`data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv`).
  - **Licence:** Public open government data permitted for academic and research use; no personal or restricted data.
  - **Coverage:** `2018-01` to `2025-10` (`94` monthly observations, ~7.8 years).

- **Data quality checks and initial plots:**
  - **Timestamp and value checks:** Confirmed chronological ordering from `2018-01` to `2025-10`, `0` duplicate dates, `0` missing months against a complete `MS` calendar, `0` missing values, and `0` negative counts.
  - **Training-only plots (`2018-01` to `2024-10`, 82 months):**
    1. `results/figures/01_train_time_plot.png`: Training time plot showing pre-pandemic arrivals, the `2020-2021` COVID-19 drop, and `2022-2024` recovery.
    2. `results/figures/01_train_seasonal_plot.png`: Monthly seasonal profile across training years showing higher arrivals in `Nov-Mar` and lower arrivals in `May-Sep`.
    3. `results/figures/01_train_acf_plot.png`: 24-lag ACF plot and ADF test (`ADF = -2.5762`, `p = 0.0980`) showing strong short-lag persistence and non-stationarity.

- **Initial observations and risks:**
  - **Seasonality ($m = 12$):** Normal operating years (`2018-2019` and `2023-2024`) show a recurring annual pattern peaking in `Nov-Mar` (up to `755,125` in Dec 2018) and dipping during `May-Sep`.
  - **COVID-19 structural break:** Border restrictions reduced monthly arrivals to `4,841` in April 2020 and kept counts below `35,000` throughout 2021 before recovering across `2022-2024`. Fitting models that treat `2020-2021` the same as recent years could bias level and seasonal estimates.
  - **External factors:** A univariate series cannot anticipate sudden visa policy changes, new airline routes, or regional economic events.

- **Tentative baseline and model candidates:**
  - **Baseline (`A3.2`):** Seasonal Naive ($m = 12$), repeating the arrival count from the same month 12 months earlier across the 6-month horizon.
  - **Additional models (`A3.2`):** Simple Exponential Smoothing (SES) and Holt-Winters Exponential Smoothing, which give greater weight to recent post-pandemic observations.
  - **Later extension (`A3.3`):** SARIMA ($m = 12$) after upcoming lectures, plus a validation-only check comparing full training history (`2018-2024`) against post-reopening history (`2022-2024`).

- **Team plan and milestones:**
  - Each member leads their assigned notebook while a teammate reviews code and timestamp alignment before merging so everyone understands the full workflow for `A4.2`.
  - **A3.1 (16 Dec 2026):** Complete problem statement, data audit, chronological split, training EDA (`01_data_exploration.ipynb`), `data/README.md`, and proposal.
  - **A3.2 (23 Dec 2026):** Complete data preparation (`02`), Seasonal Naive baseline (`03`), and Exponential Smoothing (`04`) with preliminary validation MAE/RMSE.
  - **A3.3 (30 Dec 2026):** Verify fair validation comparison, freeze final model selection in a tagged commit, and run one-time test evaluation (`05`).
  - **A4.1 / A4.2 (6 Jan 2027):** Produce future forecasts for `2025-11` to `2026-04` (`06`), finalize `results/` files and `docs/presentation.pdf`, and prepare for individual defence.

- **Repository URL:**
  - [https://github.com/Bunleang-Ea/Forecasting_Monthly_International_Tourist_Arrivals](https://github.com/Bunleang-Ea/Forecasting_Monthly_International_Tourist_Arrivals)

## Topic registration (11 Dec)
- **Preferred topic and category:** Forecasting Monthly International Tourist Arrivals to Cambodia (*Tourism and hospitality*)
- **Preferred dataset link:** [https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5](https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5) (`data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv`)
- **Alternative topic, category and dataset link:** Monthly Global Rice Price Forecasting (*Agricultural markets*) - World Bank Commodity Price Data (The Pink Sheet, [https://www.worldbank.org/en/research/commodity-markets](https://www.worldbank.org/en/research/commodity-markets))
- **Target / frequency / horizon / intended decision:**
  - *Preferred:* Monthly international tourist arrivals (`persons`) / Monthly (`MS`) / $h = 6$ months / Half-year hospitality staffing, room capacity, flight scheduling, and promotion planning.
  - *Alternative:* Monthly Thai 5% broken rice price (`USD/metric ton`) / Monthly (`MS`) / $h = 6$ months / Export pricing and procurement budgeting.
- **Duplicate check:** Verified against the class registration sheet (within the two-group category limit and no duplicate dataset/target/objective combination).
- **Approval status:** Approved
- **Reserved chronological split (locked before EDA):**
  - **Training:** `2018-01` to `2024-10` (`82` months)
  - **Validation:** `2024-11` to `2025-04` (`6` months)
  - **Test (held out):** `2025-05` to `2025-10` (`6` months)
