# Data documentation

Put your permitted project data in `raw/` or document authorized retrieval. The fictional practice dataset is in the separate Learning Materials ZIP; do not include it in this repository unless the lecturer has approved a synthetic-data project.

## Dataset record (complete for your project)

- **Dataset title / provider / source URL / access date:**
  - **Title:** International Tourist Arrivals to Cambodia 2018 - 2025
  - **File path:** `data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv`
  - **Primary provider / publisher:** **DataEF** — Open Data Portal of the Ministry of Economy and Finance (MEF), Cambodia
  - **Source URL:** [https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5](https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5)
  - **Access date:** 14 December 2026

- **Licence or permission and retrieval steps:**
  - **Licence / permission:** Open public dataset hosted on Cambodia's MEF Open Data Portal (`data.mef.gov.kh`), permitted for public, academic, and research use; contains aggregate visitor counts only and no personal, confidential, or restricted data.
  - **Verification of annual totals:** Monthly values in the CSV sum consistently across calendar years (2018: `6,201,077`; 2019: `6,610,592`; 2020: `1,306,143`; 2021: `196,495`; 2022: `2,276,626`; 2023: `5,453,231`; 2024: `6,700,125`; Jan–Oct 2025: `4,750,075`).
  - **Retrieval steps to reproduce:**
    1. Clone this repository; the raw dataset is stored directly at `data/raw/InternationalTouristArrivalstoCambodia2018-2025.csv`.
    2. Alternatively, open [https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5](https://data.mef.gov.kh/datasets/pd_6715e15d40cc5500017936e5) on the MEF DataEF portal and download the CSV file (`InternationalTouristArrivalstoCambodia2018-2025.csv`) into `data/raw/` (or query the public JSON endpoint `https://data.mef.gov.kh/api/v1/public-datasets/pd_6715e15d40cc5500017936e5/json`).

- **Time range / expected frequency / observation count:**
  - **Time range:** January 2018 (`2018-01`) to October 2025 (`2025-10`)
  - **Expected frequency:** Monthly (`MS` — Month Start), annual seasonal period $m = 12$
  - **Observation count:** `94` consecutive monthly observations (7 years and 10 months)

- **Column definitions and units:**
  | Column | Type | Description | Units / Format |
  |---|---|---|---|
  | `Year` | Integer (`int64`) | Calendar year of observation | 4-digit year (`2018`–`2025`) |
  | `Months` | String (`object`) | Three-letter English month abbreviation | `Jan`, `Feb`, ..., `Dec` |
  | `Number_of_tourists` | Integer (`int64`) | Total inbound international tourist arrivals recorded across international air, land, and waterway checkpoints | **Persons** (count of tourist arrivals per month) |

  *(During preprocessing in `notebooks/project/`, `Year` and `Months` are combined into a deterministic monthly timestamp `Date` formatted as `YYYY-MM-01` using `%Y-%b`.)*

- **Primary forecasting target and horizon:**
  - **Target variable:** `Number_of_tourists` (monthly international tourist arrivals in **persons**)
  - **Forecast horizon:** **$h = 6$ months** (fixed multi-step 6-month ahead forecast supporting half-year staffing, accommodation, flight capacity, and promotional planning)

- **Duplicate timestamps, missing periods/values, unusual values and planned handling:**
  - **Duplicate timestamps:** `0` duplicate months found.
  - **Missing calendar periods / gaps:** `0` missing months between `2018-01` and `2025-10` (verified against a complete `MS` calendar grid).
  - **Missing / null values:** `0` missing values across all columns; `0` negative or non-numeric arrival counts.
  - **Unusual values / structural break:** A severe drop occurs from March 2020 (`223,400`) and April 2020 (`4,841`) through late 2021 due to **COVID-19 global travel restrictions and border closures**, followed by a steady recovery across 2022–2024.
  - **Planned handling:** Keep all historical observations intact (do **not** drop 2020–2021 rows, which would break the continuous monthly time index). In modelling (`A3.2`–`A3.3`), account for this structural break by prioritizing adaptive methods (such as Seasonal Naive and Exponential Smoothing / Holt-Winters that weight recent post-pandemic cycles more heavily) and evaluating training-window sensitivity strictly on the validation set without touching test data.

- **Suitability for training, validation and test; seasonal cycles if relevant:**
  - The `94`-month history (~7.8 years) exceeds the project guide's suggested `5+` years for monthly series.
  - The training partition alone (`82` months, ~6.8 years) spans pre-pandemic seasonality (`2018–2019`), the pandemic shock (`2020–2021`), and nearly three years of reopening and recovery (`2022–2024`), providing clear evidence of Cambodia's 12-month tourism cycle (high dry/cool season in `Nov–Mar`, lower rainy season in `May–Sep`).

- **Reserved test dates (before modelling EDA):**
  | Partition | Start Month | End Month | Length | Role |
  |---|---|---|---:|---|
  | **Training** | `2018-01` | `2024-10` | `82` months | Exploratory data analysis (EDA), preprocessing rules, and initial model fitting |
  | **Validation** | `2024-11` | `2025-04` | `6` months | One full 6-month horizon ($h = 6$) for model comparison and selection (`A3.2`–`A3.3`) |
  | **Held-Out Test** | `2025-05` | `2025-10` | `6` months | Reserved before EDA; kept strictly untouched until frozen final evaluation in `A3.3` |

## Data workflow & team roles (Group G04 — 5 Members)
| Member | Role | Data & pipeline responsibility |
|---|---|---|
| Bunleang Ea (`@Bunleang-Ea`) | Project Lead & EDA Lead | Raw CSV ingestion, timestamp audit, split reservation & training-only EDA (`01_data_exploration.ipynb`) |
| Mon Makara (`@MonMakara`) | Data & Preprocessing Lead | MEF DataEF provenance record (`data/README.md`) & reusable leakage-safe preparation (`02_data_preparation.ipynb`, `data/processed/`) |
| Heng Pengly (`@PenglyHeng`) | Baseline & Protocol Lead | Consumes prepared train/validation splits under the $h=6$ protocol (`03_baseline_forecasting.ipynb`) |
| Heng Sengthay (`@Thay32-Heng`) | Statistical Modelling Lead | Fits Exponential Smoothing models strictly on training history (`04_model_implementation.ipynb`) |
| Heng Hour (`@hengXiaoHour`) | Evaluation & Decision-Support Lead | Verifies leakage-free held-out test evaluation & future forecast inputs (`05`–`06`) |
