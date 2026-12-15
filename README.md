# TSA301 — Forecasting Monthly International Tourist Arrivals to Cambodia

DSE Year 3 — M2 | Group G04

Project Scaffold v6 (assessed work only) — companion to the TSA301 Final Project Guide v5 (9 December 2026).

## Project overview
Tourism and hospitality businesses, airlines, and public planners in Cambodia must make capacity, staffing, scheduling, and marketing decisions several months ahead of seasonal demand swings. This project develops and evaluates a leakage-safe monthly time series forecasting pipeline to predict **monthly international tourist arrivals to Cambodia** **6 months ahead ($h = 6$)**, helping decision-makers prepare for peak cool/dry travel months (`Nov–Mar`) and manage costs during lower monsoon months (`May–Sep`).

## Team (Group G04 — 5 Members)
| Name | GitHub username | Role | Primary responsibility |
|---|---|---|---|
| Bunleang Ea | `@Bunleang-Ea` | Project Lead & EDA Lead | Repository setup, checkpoint tagging, timestamp audit & training EDA (`01_data_exploration.ipynb`) |
| Mon Makara | `@MonMakara` | Data & Preprocessing Lead | MEF DataEF provenance (`data/README.md`), leakage-safe preprocessing & reusable split pipeline (`02_data_preparation.ipynb`) |
| Heng Pengly | `@PenglyHeng` | Baseline & Protocol Lead | Multi-step ($h=6$) forecast protocol, Seasonal Naive ($m=12$) benchmark & baseline validation (`03_baseline_forecasting.ipynb`) |
| Heng Sengthay | `@Thay32-Heng` | Statistical Modelling Lead | Exponential Smoothing (SES / Holt-Winters) implementation, parameter tuning on validation & diagnostics (`04_model_implementation.ipynb`) |
| Heng Hour | `@hengXiaoHour` | Evaluation & Decision-Support Lead | Fair model comparison, frozen held-out test evaluation, future 6-month forecast & presentation coordination (`05`–`06`, `docs/presentation.pdf`) |

## Data and forecasting task
- **Source, licence and access date:** **DataEF** — Open Data Portal of Cambodia's Ministry of Economy and Finance (MEF), dataset *International Tourist Arrivals to Cambodia 2018 - 2025* ([https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5](https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5)); open public government dataset permitted for academic and research analysis; accessed 14 December 2026 (`data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv`). See [data/README.md](data/README.md).
- **Time index, units and frequency:** Monthly timestamps (`Date`, Month Start `MS`: `2018-01-01` to `2025-10-01`, `94` consecutive months); units in **persons** (inbound international tourist arrivals per month); annual seasonal cycle $m = 12$.
- **Target variable:** `Number_of_tourists` (monthly total international tourist arrivals to Cambodia).
- **Forecast horizon (number of periods):** **$h = 6$ months** (fixed multi-step 6-month ahead forecast).
- **Expected use of forecast:** Half-year operational planning for hotel room inventory, hospitality workforce scheduling, airline/border staffing, and seasonal tourism promotion campaigns (used alongside advance flight schedules and hotel bookings rather than as an exact guarantee).
- **Data quality and limitations:**
  - Complete monthly coverage across all `94` months (`0` missing values, `0` duplicate timestamps, `0` missing calendar months; verified directly against the MEF DataEF portal dataset).
  - Contains a major real-world **structural break in 2020–2021** caused by COVID-19 border closures (dropping to `4,841` arrivals in April 2020), followed by sustained recovery in `2022–2024`. Univariate historical series also cannot directly capture sudden external policy, airline capacity, or macroeconomic shocks.

## Methodology
- **Chronological split & leakage safeguards (locked at `A3.1` before EDA):**
  - **Training set:** `2018-01` to `2024-10` (`82` months) — used exclusively for exploratory visualizations, autocorrelation checks, preprocessing rules, and initial parameter fitting.
  - **Validation set:** `2024-11` to `2025-04` (`6` months, 1 full horizon $h = 6$) — reserved for comparing candidate models in `A3.2` and `A3.3`.
  - **Held-out test set:** `2025-05` to `2025-10` (`6` months, 1 full horizon $h = 6$) — kept completely untouched until model selection and evaluation rules are frozen in `A3.3`.
- **Exploratory findings (`A3.1`):** Training plots ([01_train_time_plot.png](results/figures/01_train_time_plot.png), [01_train_seasonal_plot.png](results/figures/01_train_seasonal_plot.png), [01_train_acf_plot.png](results/figures/01_train_acf_plot.png)) show strong 12-month seasonality (`Nov–Mar` peak, `May–Sep` trough), high positive autocorrelation across short lags, and a sharp 2020–2021 pandemic regime shift followed by recovery.
- **Planned models (`A3.2`–`A3.3`):**
  - *Baseline:* **Seasonal Naive ($m = 12$)** benchmark aligned to the 6-month forecast horizon.
  - *Taught candidate models:* **Simple Exponential Smoothing (SES)** and **Holt-Winters Seasonal Exponential Smoothing**, which adapt effectively to post-COVID level shifts and 12-month seasonality (with optional SARIMA/window comparison later if supported by validation evidence).

## Results
*(To be populated in `A3.2` and `A3.3` using identical validation and frozen test protocols.)*

| Model | Validation MAE | Validation RMSE | Test MAE | Test RMSE |
|---|---:|---:|---:|---:|
| Seasonal Naive baseline ($m=12$) | *Pending A3.2* | *Pending A3.2* | *Pending A3.3* | *Pending A3.3* |
| Selected model (Exponential Smoothing) | *Pending A3.2* | *Pending A3.2* | *Pending A3.3* | *Pending A3.3* |

## Final forecast and decision support
*(To be completed in `A4.1` / `06_final_forecast.ipynb` for future months `2025-11` to `2026-04`.)*

## Repository setup and reproduction
1. Clone the repository:
   ```sh
   git clone https://github.com/Bunleang-Ea/Forecasting_Monthly_International_Tourist_Arrivals.git
   cd Forecasting_Monthly_International_Tourist_Arrivals
   ```
2. Create and activate a virtual environment, then install dependencies from `requirements.txt`:
   ```sh
   python -m venv .venv
   # Windows PowerShell:
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```
3. Launch Jupyter and run the assessed notebooks in `notebooks/project/` in numerical order:
   ```sh
   jupyter notebook
   ```
   - For **Checkpoint 1 (`A3.1`)**, run `notebooks/project/01_data_exploration.ipynb`. It reads `data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv` and regenerates the training figures in `results/figures/`.
4. See [docs/getting_started.md](docs/getting_started.md) and [docs/scaffold_workflow.md](docs/scaffold_workflow.md) for Colab instructions and checkpoint guardrails.
5. **Verified environment versions (local `.venv`):** Python `3.14.10`, `pandas 3.1.2`, `numpy 2.5.5`, `matplotlib 3.11.2`, `scikit-learn 1.10.0`, `statsmodels 0.15.0`, `jupyter 1.1.1`.

## Contributions
See [team contributions](docs/team_contributions.md) and [project proposal](docs/project_proposal.md).

## References and AI use
- **Data source:** Ministry of Economy and Finance of Cambodia (MEF) — DataEF Open Data Portal, *International Tourist Arrivals to Cambodia 2018 - 2025*, [https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5](https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5).
- **Methodological references:**
  - Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3rd ed.), OTexts: [https://otexts.com/fpp3/](https://otexts.com/fpp3/) & Python edition [https://otexts.com/fpppy/](https://otexts.com/fpppy/).
  - Pandas Time Series Documentation: [https://pandas.pydata.org/docs/getting_started/intro_tutorials/09_timeseries.html](https://pandas.pydata.org/docs/getting_started/intro_tutorials/09_timeseries.html).
  - Statsmodels Time Series Analysis (`tsa`) Documentation: [https://www.statsmodels.org/stable/tsa.html](https://www.statsmodels.org/stable/tsa.html).
- **AI assistance acknowledgement:** AI coding/documentation assistance was used to help structure beginner-friendly EDA code and format Markdown documentation for Checkpoint 1 (`A3.1`). All timestamp parsing, missingness/duplicate checks, split boundaries, annual arrival totals, and plot interpretations were executed and verified directly against the raw CSV dataset by the team.

## Assessed project scaffolds
| Notebook under `notebooks/project/` | Checkpoint | Lead Owner | Status |
|---|---|---|---|
| `01_data_exploration.ipynb` | A3.1 (Due 16 Dec 2026) | Bunleang Ea (`@Bunleang-Ea`) | Completed |
| `02_data_preparation.ipynb` | A3.2 (Due 23 Dec 2026) | Mon Makara (`@MonMakara`) | Upcoming |
| `03_baseline_forecasting.ipynb` | A3.2 (Due 23 Dec 2026) | Heng Pengly (`@PenglyHeng`) | Upcoming |
| `04_model_implementation.ipynb` | A3.2 (Due 23 Dec 2026) | Heng Sengthay (`@Thay32-Heng`) | Upcoming |
| `05_model_evaluation.ipynb` | A3.3 (Due 30 Dec 2026) | Heng Hour (`@hengXiaoHour`) | Upcoming |
| `06_final_forecast.ipynb` | A4.1 / A4.2 (Due 6 Jan 2027) | Heng Hour (`@hengXiaoHour`) & Team | Upcoming |

Full rubric descriptors: [docs/assessment_rubrics.md](docs/assessment_rubrics.md) | Checkpoint checklist: [docs/checkpoint_checklist.md](docs/checkpoint_checklist.md).
