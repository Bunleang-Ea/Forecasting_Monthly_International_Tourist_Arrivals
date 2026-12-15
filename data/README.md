# Dataset Documentation

## Dataset summary
- **Dataset title:** International Tourist Arrivals to Cambodia 2018 - 2025
- **Local file:** `data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv`
- **Provider:** DataEF Open Data Portal, Ministry of Economy and Finance (MEF), Cambodia
- **Source URL:** [https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5](https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5)
- **Access date:** 14 December 2026
- **Licence and permission:** Public open government dataset published on `data.mef.gov.kh` for public and academic use. Contains aggregate monthly visitor counts only, with no personal or confidential records.

## Retrieval instructions
1. The raw CSV downloaded from DataEF is included in this repository at `data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv`.
2. To re-download from the source, open [https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5](https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5) and export the CSV file into `data/raw/`.

## Coverage and schema
- **Time span:** January 2018 (`2018-01`) to October 2025 (`2025-10`)
- **Frequency:** Monthly (`MS` - Month Start), seasonal cycle $m = 12$
- **Observations:** `94` consecutive months (7 years and 10 months)
- **Target and horizon:** `Number_of_tourists` (in **persons**), forecast horizon $h = 6$ months

| Column | Type | Description | Units / Format |
|---|---|---|---|
| `Year` | `int64` | Calendar year of report | 4-digit year (`2018`-`2025`) |
| `Months` | `string` | Three-letter month name | `Jan`, `Feb`, ..., `Dec` |
| `Number_of_tourists` | `int64` | Total international tourist arrivals to Cambodia | Persons per month |

During data loading, `Year` and `Months` are parsed into a monthly datetime column `Date` (`YYYY-MM-01`) using format `%Y-%b`.

## Data quality checks and planned handling
- **Chronological ordering:** Already sorted from `2018-01` to `2025-10`.
- **Duplicate timestamps:** `0` duplicates.
- **Missing months / gaps:** `0` missing months when checked against a full monthly `MS` date range.
- **Missing or invalid values:** `0` null entries and `0` negative values.
- **Structural break (`2020-2021`):** Tourist arrivals dropped sharply starting March 2020 (`223,400`) and April 2020 (`4,841`) due to COVID-19 travel restrictions, remained low through 2021, and recovered steadily across `2022-2024`. Because these values reflect real border closures rather than data errors, all rows are kept so the monthly index stays continuous. Candidate models that adapt to recent level changes (such as Exponential Smoothing) will be evaluated on the validation split.
- **History suitability:** `94` monthly observations (~7.8 years total, `82` months in training) provide nearly seven annual cycles, which is sufficient to capture 12-month tourism seasonality and validate a 6-month forecast horizon.

## Chronological data split
| Partition | Start | End | Months | Usage |
|---|---|---|---:|---|
| Training | `2018-01` | `2024-10` | `82` | Exploratory analysis, preprocessing, and model fitting |
| Validation | `2024-11` | `2025-04` | `6` | Model comparison and selection ($h = 6$ months) |
| Test | `2025-05` | `2025-10` | `6` | Held out before EDA for final one-time evaluation in `A3.3` |

## Team data responsibilities (Group G04)
| Member | Role | Data workflow responsibility |
|---|---|---|
| Bunleang Ea (`@Bunleang-Ea`) | Project Lead & EDA Lead | Timestamp audit, split definition, and training EDA (`01_data_exploration.ipynb`) |
| Mon Makara (`@MonMakara`) | Data & Preprocessing Lead | DataEF source documentation (`data/README.md`) and preprocessing pipeline (`02_data_preparation.ipynb`) |
| Heng Pengly (`@PenglyHeng`) | Baseline & Protocol Lead | 6-month origin/horizon alignment and Seasonal Naive baseline (`03_baseline_forecasting.ipynb`) |
| Heng Sengthay (`@Thay32-Heng`) | Statistical Modelling Lead | Training-only parameter fitting for Exponential Smoothing models (`04_model_implementation.ipynb`) |
| Heng Hour (`@hengXiaoHour`) | Evaluation & Decision-Support Lead | Validation comparison, held-out test check, and future forecast dataset (`05`-`06`) |
