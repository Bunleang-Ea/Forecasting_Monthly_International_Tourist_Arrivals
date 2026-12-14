# A3.1 — Project proposal

- **Group and team members:**
  - **Group:** DSE Year 3 — M2 | Group `[Gxx — update group number]`
  - **Members:**
    - Bunleang Ea (`@Bunleang-Ea`) — Project Lead, Repository & Pipeline Setup, Data Exploration (`01_data_exploration.ipynb`)
    - `[Member 2 Name]` (`@[github-username-2]`) — Data Quality Documentation, Preprocessing & Baseline Modelling (`02`–`03`)
    - `[Member 3 Name]` (`@[github-username-3]`) — Additional Forecasting Models, Validation & Evaluation (`04`–`05`)
    - `[Member 4 Name (if applicable)]` (`@[github-username-4]`) — Final Forecast Integration, Presentation & Documentation Review (`06`)

- **Project title:** Forecasting Monthly International Tourist Arrivals to Cambodia

- **Problem and intended decision-maker:**
  - **Intended decision-makers:** Tourism policy planners at Cambodia's Ministry of Tourism, airport and airline schedule planners, hotel/hospitality managers, and tour operators.
  - **Real-world decision:** Allocating seasonal staffing, hotel room capacity, inbound transport/flight schedules, and tourism promotion budgets one half-year ahead of peak and off-peak travel periods.

- **Why a forecast is useful:**
  - International tourism demand in Cambodia varies substantially across the year and requires months of operational lead time (hiring and training hospitality staff, scheduling seasonal flights, and launching regional marketing campaigns). Accurate 6-month ahead monthly arrival forecasts reduce costly overstaffing during monsoon off-peak months (`May–Sep`) and prevent capacity bottlenecks during the cool/dry peak tourist season (`Nov–Mar`).

- **Target variable and units:**
  - `Number_of_tourists` — total monthly inbound international tourist arrivals to Cambodia, measured in **persons** (visitor arrivals per month).

- **Time index and frequency:**
  - Monthly time index (`Date`, normalized to Month Start `MS`: `YYYY-MM-01`), spanning January 2018 (`2018-01`) to October 2025 (`2025-10`), with an annual seasonal cycle of $m = 12$ months.

- **Forecast horizon (periods and meaning):**
  - **$h = 6$ months** (fixed multi-step forecast generating 1- to 6-month ahead monthly predictions from a single forecast origin). Six months corresponds to one operational half-year planning window in the tourism and hospitality sector.

- **Dataset source, licence, time span, observation count:**
  - **Source:** Ministry of Tourism of Cambodia — Tourism Statistics Department (*Monthly Tourism Statistics Reports*, [https://www.tourism.gov.kh](https://www.tourism.gov.kh)), stored locally in `data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv` (accessed 14 December 2026).
  - **Licence / permission:** Publicly released aggregate government statistics suitable for academic use; contains no personal or restricted data.
  - **Time span & count:** `2018-01` to `2025-10` — `94` consecutive monthly observations (~7.8 years).

- **Data quality checks and initial plot(s):**
  - **Audit checks performed (before target exploration):** Verified strict chronological ordering (`2018-01` to `2025-10`), `0` duplicate timestamps, `0` missing calendar months against a full `MS` grid, `0` missing/null values, and `0` negative counts. Annual sums match official Ministry of Tourism annual totals exactly.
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
  - **Shared milestones:**
    - **A3.1 (Due 16 Dec 2026):** Finalize problem definition, verify dataset suitability, lock chronological train/validation/test split, complete `01_data_exploration.ipynb`, proposal, and README.
    - **A3.2 (Due 23 Dec 2026):** Complete `02_data_preparation.ipynb`, implement Seasonal Naive baseline (`03_baseline_forecasting.ipynb`) and Exponential Smoothing model (`04_model_implementation.ipynb`), and compare validation MAE/RMSE.
    - **A3.3 (Due 30 Dec 2026):** Complete `05_model_evaluation.ipynb`, verify fair validation alignment, freeze final model choice in a tagged commit, and run one-time held-out test evaluation.
    - **A4.1 / A4.2 (Due 6 Jan 2027):** Complete `06_final_forecast.ipynb` (`2025-11` to `2026-04` future forecast), finalize `results/` CSVs and figures, prepare `docs/presentation.pdf`, and rehearse individual defence.

- **Repository URL:**
  - [https://github.com/Bunleang-Ea/Forecasting_Monthly_International_Tourist_Arrivals](https://github.com/Bunleang-Ea/Forecasting_Monthly_International_Tourist_Arrivals)

---

## Topic registration (11 Dec)
- **Preferred topic and category:** Forecasting Monthly International Tourist Arrivals to Cambodia (*Tourism and hospitality*)
- **Preferred dataset link:** Ministry of Tourism of Cambodia — Tourism Statistics Portal ([https://www.tourism.gov.kh](https://www.tourism.gov.kh)) / `data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv`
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
