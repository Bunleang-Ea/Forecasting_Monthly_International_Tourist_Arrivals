# TSA301 - Forecasting Monthly International Tourist Arrivals to Cambodia

Royal University of Phnom Penh | Data Science and Engineering  
DSE Year 3 - M2 | Group G04

## Project overview
Tourism businesses, airlines, hotels, and public planners in Cambodia need several months of lead time to plan staffing, accommodation capacity, flight schedules, and promotional budgets before seasonal travel shifts. This project builds a chronological time series forecasting workflow to predict **monthly international tourist arrivals to Cambodia** **6 months ahead ($h = 6$)**, supporting operational planning ahead of the high dry season (`Nov-Mar`) and lower monsoon season (`May-Sep`).

## Team (Group G04)
| Name | GitHub username | Role | Primary responsibility |
|---|---|---|---|
| Bunleang Ea | `@Bunleang-Ea` | Project Lead & EDA Lead | Repository setup, checkpoint tagging, timestamp audit, and training EDA (`01_data_exploration.ipynb`) |
| Mon Makara | `@MonMakara` | Data & Preprocessing Lead | Dataset documentation (`data/README.md`), data cleaning checks, and split preparation (`02_data_preparation.ipynb`) |
| Heng Pengly | `@PenglyHeng` | Baseline & Protocol Lead | 6-month forecast protocol, Seasonal Naive ($m=12$) baseline, and baseline validation (`03_baseline_forecasting.ipynb`) |
| Heng Sengthay | `@Thay32-Heng` | Statistical Modelling Lead | Exponential Smoothing (SES / Holt-Winters) implementation and validation tuning (`04_model_implementation.ipynb`) |
| Heng Hour | `@hengXiaoHour` | Evaluation & Decision-Support Lead | Model comparison, held-out test evaluation, final 6-month forecast, and slides (`05`-`06`, `docs/presentation.pdf`) |

## Data and forecasting task
- **Source, licence and access date:** DataEF Open Data Portal, Ministry of Economy and Finance (MEF) of Cambodia, *International Tourist Arrivals to Cambodia 2018 - 2025* ([https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5](https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5)). Public open government data accessed on 14 December 2026 and stored in `data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv`. Full details are in [data/README.md](data/README.md).
- **Time index, units and frequency:** Monthly timestamps (`Date`, Month Start `MS` from `2018-01-01` to `2025-10-01`, `94` observations), measured in **persons** (tourist arrivals per month), with an annual seasonal period of $m = 12$.
- **Target variable:** `Number_of_tourists` (total monthly international tourist arrivals to Cambodia).
- **Forecast horizon:** $h = 6$ months (fixed 6-month ahead multi-step forecast).
- **Expected use of forecast:** Supporting half-year decisions on hotel staffing, room inventory, airline capacity, and seasonal marketing alongside advance booking data.
- **Data quality and limitations:**
  - All `94` months from January 2018 to October 2025 are present in order with `0` missing values, `0` duplicate timestamps, and `0` missing months.
  - The series includes a major structural break in `2020-2021` from COVID-19 border closures (falling to `4,841` arrivals in April 2020), followed by recovery from `2022` onward. Historical arrival counts alone also cannot anticipate sudden visa policy changes, flight route disruptions, or regional economic shocks.

## Methodology
- **Chronological split and leakage prevention:**
  - **Training set (`2018-01` to `2024-10`, 82 months):** Used for exploratory data analysis, preprocessing, and model fitting.
  - **Validation set (`2024-11` to `2025-04`, 6 months):** Used for comparing candidate models over a 6-month horizon in `A3.2` and `A3.3`.
  - **Test set (`2025-05` to `2025-10`, 6 months):** Reserved before EDA and kept untouched until final evaluation in `A3.3`.
- **Exploratory findings (`A3.1`):** Training plots ([01_train_time_plot.png](results/figures/01_train_time_plot.png), [01_train_seasonal_plot.png](results/figures/01_train_seasonal_plot.png), [01_train_acf_plot.png](results/figures/01_train_acf_plot.png)) show a 12-month seasonal pattern (`Nov-Mar` peak, `May-Sep` low season), strong short-lag autocorrelation, non-stationarity (`ADF = -2.5762`, `p = 0.0980`), and the `2020-2021` pandemic drop and recovery.
- **Candidate models (`A3.2`-`A3.3`):**
  - **Baselines:** Seasonal Naive ($m = 12$) and Naive matched to the 6-month forecast horizon (`03_baseline_forecasting.ipynb`).
  - **Additional models (`04_model_implementation.ipynb`):** `ARIMA(1,1,0)`, `SARIMA(1,0,0)(0,1,0,12)`, and `Holt-Winters Additive (m=12)`, evaluated on both the full training window (`2018-01`–`2024-10`) and a post-COVID recovery window (`2022-01`–`2024-10`) to account for the `2020-2021` disruption.

## Results
Validation (`2024-11` to `2025-04`, $h = 6$) and one-time held-out test (`2025-05` to `2025-10`, $h = 6$) metrics are recorded in [results/model_comparison.csv](results/model_comparison.csv) and summarized below (`Error %` is the Weighted Absolute Percentage Error, $\text{WAPE} = \frac{\text{MAE}}{\text{Mean Actual}} \times 100\%$):

| Model | Validation MAE | Validation RMSE | Validation Error (%) | Test MAE | Test RMSE | Test Error (%) |
|---|---:|---:|---:|---:|---:|---:|
| Seasonal Naive baseline ($m=12$) | 100,995.00 | 121,179.17 | 16.25% | 159,578.50 | 174,787.40 | 40.80% |
| Naive | 50,254.67 | 65,667.19 | 8.09% | 174,139.00 | 189,726.25 | 44.52% |
| `ARIMA(1,1,0)` (`Full 2018+`) | 43,897.63 | 52,755.11 | 7.06% | 171,605.86 | 187,318.17 | 43.88% |
| `SARIMA(1,0,0)(0,1,0,12)` (`Full 2018+`) | 63,429.59 | 74,384.31 | 10.21% | 179,066.13 | 198,210.38 | 45.78% |
| `SARIMA(1,0,0)(0,1,0,12)` (`Post-COVID 2022+`) | 59,589.95 | 75,187.52 | 9.59% | 172,804.78 | 191,725.54 | 44.18% |
| `Holt-Winters Additive (m=12)` (`Full 2018+`) | 34,052.03 | 42,193.48 | 5.48% | 188,777.80 | 210,006.59 | 48.27% |
| `Holt-Winters Additive (m=12)` (`Post-COVID 2022+`) | 60,861.14 | 67,748.53 | 9.79% | 180,857.96 | 199,836.76 | 46.24% |

## Final forecast and decision support
Future 6-month forecasts for `2025-11` to `2026-04` (with 80% and 95% prediction intervals) are saved in [results/forecasts.csv](results/forecasts.csv) and plotted in [06_final_forecast.png](results/figures/06_final_forecast.png). Simple role-based Python scripts and explanations for each team member are available in [scripts/](scripts/README.md).

## Repository setup and reproduction
1. Clone the repository:
   ```sh
   git clone https://github.com/Bunleang-Ea/Forecasting_Monthly_International_Tourist_Arrivals.git
   cd Forecasting_Monthly_International_Tourist_Arrivals
   ```
2. Create a virtual environment and install `requirements.txt`:
   ```sh
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```
3. Start Jupyter and run notebooks under `notebooks/project/` in order:
   ```sh
   jupyter notebook
   ```
   Running `notebooks/project/01_data_exploration.ipynb` loads `data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv` and saves the training plots in `results/figures/`.
4. Environment versions used for testing: Python `3.14.10`, `pandas 3.1.2`, `numpy 2.5.5`, `matplotlib 3.11.2`, `scikit-learn 1.10.0`, `statsmodels 0.15.0`, `jupyter 1.1.1`.

## Project notebooks
| Notebook | Checkpoint | Owner | Status |
|---|---|---|---|
| `notebooks/project/01_data_exploration.ipynb` | A3.1 | Bunleang Ea (`@Bunleang-Ea`) | Completed |
| `notebooks/project/02_data_preparation.ipynb` | A3.2 | Mon Makara (`@MonMakara`) | Completed |
| `notebooks/project/03_baseline_forecasting.ipynb` | A3.2 | Heng Pengly (`@PenglyHeng`) | Completed |
| `notebooks/project/04_model_implementation.ipynb` | A3.2 | Heng Sengthay (`@Thay32-Heng`) | Completed |
| `notebooks/project/05_model_evaluation.ipynb` | A3.3 | Heng Hour (`@hengXiaoHour`) | Completed |
| `notebooks/project/06_final_forecast.ipynb` | A4.1 / A4.2 | Heng Hour (`@hengXiaoHour`) & Team | Completed |

## Contributions
See [docs/team_contributions.md](docs/team_contributions.md) and [docs/project_proposal.md](docs/project_proposal.md).

## References
- Ministry of Economy and Finance of Cambodia (MEF), DataEF Open Data Portal: *International Tourist Arrivals to Cambodia 2018 - 2025*, [https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5](https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5).
- Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3rd ed.), [https://otexts.com/fpp3/](https://otexts.com/fpp3/) and Python edition [https://otexts.com/fpppy/](https://otexts.com/fpppy/).
- Pandas Time Series User Guide: [https://pandas.pydata.org/docs/getting_started/intro_tutorials/09_timeseries.html](https://pandas.pydata.org/docs/getting_started/intro_tutorials/09_timeseries.html).
- Statsmodels Time Series Analysis (`tsa`) Documentation: [https://www.statsmodels.org/stable/tsa.html](https://www.statsmodels.org/stable/tsa.html).
- **AI assistance:** Coding assistance was used for notebook structuring, boilerplate simplification, and documentation formatting; all data checks, model outputs, and interpretations were verified by Group G04.
