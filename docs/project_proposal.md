# A3.1 — Project proposal

- **Group and team members:**
  - **Group:** DSE Year 3 — M2 | Group G04 (5 members)
  - **Members and roles:**
    1. **Bunleang Ea** (`@Bunleang-Ea`) — **Project Lead & EDA Lead:** Repository management, release tagging, problem formulation, timestamp audit, and training-only exploratory visualizations (`01_data_exploration.ipynb`).
    2. **Mon Makara** (`@MonMakara`) — **Data & Preprocessing Lead:** MEF DataEF dataset verification and documentation (`data/README.md`), deterministic date parsing, leakage-safe data preparation, and reusable chronological split workflow (`02_data_preparation.ipynb`).
    3. **Heng Pengly** (`@PenglyHeng`) — **Baseline & Protocol Lead:** Forecast origin/horizon protocol specification ($h = 6$), Seasonal Naive ($m = 12$) baseline implementation, and baseline validation MAE/RMSE & plots (`03_baseline_forecasting.ipynb`).
    4. **Heng Sengthay** (`@Thay32-Heng`) — **Statistical Modelling Lead:** Selection, justification, and implementation of taught forecasting models (Simple Exponential Smoothing / Holt-Winters Seasonal Exponential Smoothing) and validation forecast alignment (`04_model_implementation.ipynb`).
    5. **Heng Hour** (`@hengXiaoHour`) — **Evaluation & Decision-Support Lead:** Fair validation comparison, residual/error diagnostics, frozen one-time held-out test evaluation (`05_model_evaluation.ipynb`), future 6-month forecast generation (`06_final_forecast.ipynb`), and final slide deck coordination (`docs/presentation.pdf`).

- **Project title:** Forecasting Monthly International Tourist Arrivals to Cambodia

- **Problem and intended decision-maker:**
  - **Intended decision-makers:** Tourism policy planners in Cambodia, airport and airline schedule planners, hotel/hospitality managers, and tour operators.
  - **Real-world decision:** Allocating seasonal staffing, hotel room capacity, inbound transport/flight schedules, and tourism promotion budgets one half-year ahead of peak and off-peak travel periods.

- **Why a forecast is useful:**
  - International tourism demand in Cambodia varies substantially across the year and requires months of operational lead time (hiring and training hospitality staff, scheduling seasonal flights, and launching regional marketing campaigns). Accurate 6-month ahead monthly arrival forecasts reduce costly overstaffing during monsoon off-peak months (`May–Sep`) and prevent capacity bottlenecks during the cool/dry peak tourist season (`Nov–Mar`).
  - **What makes the forecast actionable:** Forecasts are actionable when delivered 6 months ahead in interpretable monthly person counts, reliably capturing seasonal turning points with transparent MAE/RMSE error bounds so decision-makers can use them as a quantitative planning input alongside advance flight schedules and hotel bookings (rather than as an exact guarantee).

- **Target variable and units:**
  - `Number_of_tourists` — total monthly inbound international tourist arrivals to Cambodia, measured in **persons** (visitor arrivals per month).

- **Time index and frequency:**
  - Monthly time index (`Date`, normalized to Month Start `MS`: `YYYY-MM-01`), spanning January 2018 (`2018-01`) to October 2025 (`2025-10`), with an annual seasonal cycle of $m = 12$ months.

- **Forecast horizon (periods and meaning):**
  - **$h = 6$ months** (fixed multi-step forecast generating 1- to 6-month ahead monthly predictions from a single forecast origin). Six months corresponds to one operational half-year planning window in the tourism and hospitality sector.

- **Dataset source, licence, time span, observation count:**
  - **Source:** **DataEF** — Open Data Portal of the Ministry of Economy and Finance (MEF), Cambodia, dataset *International Tourist Arrivals to Cambodia 2018 - 2025* ([https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5](https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5)), stored locally in `data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv` (accessed 14 December 2026).
  - **Licence / permission:** Open public dataset on the MEF DataEF portal suitable for academic and research use; contains no personal or restricted data.
  - **Time span & count:** `2018-01` to `2025-10` — `94` consecutive monthly observations (~7.8 years).

- **Data quality checks and initial plot(s):**
  - **Audit checks performed (before target exploration):** Verified strict chronological ordering (`2018-01` to `2025-10`), `0` duplicate timestamps, `0` missing calendar months against a full `MS` grid, `0` missing/null values, and `0` negative counts.
  - **Initial plots generated on training data only (`2018-01` to `2024-10`, `82` months):**
    1. `results/figures/01_train_time_plot.png` — Labelled monthly training time series plot showing pre-pandemic arrivals, the 2020–2021 COVID-19 collapse, and 2022–2024 recovery.
    2. `results/figures/01_train_seasonal_plot.png` — Seasonal profile across months (`Jan`–`Dec`) demonstrating recurring peak arrivals in `Nov–Mar` and troughs in `May–Sep`.
    3. `results/figures/01_train_acf_plot.png` — Sample autocorrelation (ACF, 24 lags) and ADF stationarity check illustrating strong persistence across consecutive lags.

- **Initial observations and risks:**
  - **Seasonality ($m = 12$):** Clear annual seasonal pattern in normal operating years (`2018–2019` and `2023–2024`), with highest arrivals in `Dec–Mar` (e.g., `755,125` in Dec 2018; `712,462` in Dec 2019) and lowest arrivals during `May–Sep`.
  - **Structural break (key modelling risk):** COVID-19 border restrictions caused a sharp drop from `547,963` in Jan 2020 to `4,841` in Apr 2020, keeping arrivals near zero throughout `2020–2021` before recovering steadily across `2022–2024`. Models that weight all historical years equally could underestimate post-pandemic levels or distort seasonal amplitudes.
  - **External uncertainty:** Univariate historical arrivals cannot directly anticipate sudden visa policy changes, regional economic shifts, airline route changes, or geopolitical disruptions.

- **Tentative baseline and model candidates (revise as you learn):**
  - **Baseline (`A3.2`):** **Seasonal Naive ($m = 12$)** — predicts each future month using the observed arrivals from the same calendar month 12 months earlier, directly benchmarking annual tourism seasonality over a 6-month horizon. *(Standard Naive will also be noted for reference, with Seasonal Naive as primary seasonal benchmark.)*
  - **Additional taught models (`A3.2`):** **Exponential Smoothing** — starting with **Simple Exponential Smoothing (SES)** and **Holt-Winters Seasonal Exponential Smoothing** (`statsmodels`), which naturally emphasize more recent post-COVID observations while capturing level, trend, and 12-month seasonality.
  - **Potential later extension (`A3.3`):** **SARIMA ($m = 12$)** and a validation-only comparison of full training history (`2018–2024`) versus post-reopening training history (`2022–2024`) before freezing model selection.

- **Team roles and next steps:**
  - **Collaboration & peer-review rule:** Each member leads their assigned notebook(s) while a second teammate reviews every pull request/commit for timestamp alignment and data-leakage compliance so all 5 members can explain and modify the entire pipeline during `A4.2`.
  - **Shared milestones:**
    - **A3.1 (Due 16 Dec 2026):** Bunleang Ea leads `01_data_exploration.ipynb`; Mon Makara documents `data/README.md`; Heng Pengly, Heng Sengthay, and Heng Hour co-author `docs/project_proposal.md`, forecast protocol/horizon rationale, risk analysis, and `README.md`.
    - **A3.2 (Due 23 Dec 2026):** Mon Makara completes `02_data_preparation.ipynb`; Heng Pengly implements Seasonal Naive baseline (`03_baseline_forecasting.ipynb`); Heng Sengthay implements Exponential Smoothing (`04_model_implementation.ipynb`); Bunleang Ea & Heng Hour review validation MAE/RMSE consistency.
    - **A3.3 (Due 30 Dec 2026):** Heng Hour leads `05_model_evaluation.ipynb` with Heng Pengly & Heng Sengthay verifying fair alignment; team freezes final model choice in a tagged commit before running one-time held-out test evaluation.
    - **A4.1 / A4.2 (Due 6 Jan 2027):** Heng Hour & Bunleang Ea finalize `06_final_forecast.ipynb` (`2025-11` to `2026-04` future forecast) and `results/` outputs; all 5 members co-prepare `docs/presentation.pdf` and rehearse for individual defence.

- **Repository URL:**
  - [https://github.com/Bunleang-Ea/Forecasting_Monthly_International_Tourist_Arrivals](https://github.com/Bunleang-Ea/Forecasting_Monthly_International_Tourist_Arrivals)

---

## Topic registration (11 Dec)
- **Preferred topic and category:** Forecasting Monthly International Tourist Arrivals to Cambodia (*Tourism and hospitality*)
- **Preferred dataset link:** MEF DataEF Open Data Portal — *International Tourist Arrivals to Cambodia 2018 - 2025* ([https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5](https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5)) / `data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv`
- **Alternative topic, category and dataset link:** `[Update if registered, e.g., Monthly Global Rice Price Forecasting — Agricultural markets — World Bank Pink Sheet]`
- **Target / frequency / horizon / intended decision for each:**
  - *Preferred:* Monthly international tourist arrivals (`persons`) / Monthly (`MS`) / $h = 6$ months / Half-year staffing, flight capacity, accommodation, and promotion planning.
  - *Alternative:* `[Update if registered, e.g., Monthly commodity price (USD/mt) / Monthly (MS) / h = 6 months / Procurement and inventory budgeting]`
- **Duplicate check (registration list):** Checked against class registration sheet (`<= 2` groups in *Tourism and hospitality* category; no substantially identical dataset/target/objective combination).
- **Approval status:** `Approved / Pending [confirm current class sheet status before final commit]`
- **Final test dates reserved before model-selection EDA:**
  - **Training:** `2018-01` to `2024-10` (`82` months)
  - **Validation:** `2024-11` to `2025-04` (`6` months)
  - **Held-Out Test (untouched):** `2025-05` to `2025-10` (`6` months)
