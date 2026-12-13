# TSA301 — [Project title]

DSE Year 3 — M2 | Group [Gxx]

Project Scaffold v6 (assessed work only) — companion to the TSA301 Final Project Guide v5 (9 December 2026). Replace bracketed text with your own project information.

## Project overview
[Real-world decision, problem, intended user and objective]

## Team
| Name | GitHub username | Primary responsibility |
|---|---|---|
| ... | ... | ... |

## Data and forecasting task
- Source, licence and access date:
- Time index, units and frequency:
- Target variable:
- Forecast horizon (number of periods):
- Expected use of forecast:
- Data quality and limitations:

## Methodology
[EDA, preprocessing, baseline, selected model(s), chronological validation and leakage safeguards. Explain changes as you learn.]

## Results
| Model | Validation MAE | Validation RMSE | Test MAE | Test RMSE |
|---|---:|---:|---:|---:|
| Naive baseline | | | | |
| Selected model | | | | |

[Compare models using identical evaluation timestamps, horizon and information available at forecast time. Interpret the results and link to plots.]

## Final forecast and decision support
[Forecast dates, units, interpretation, assumptions, limitations and practical use.]

## Repository setup and reproduction
1. Extract the starter ZIP. Create one GitHub repository per group, named e.g. `TSA301-M2-G01-Crop-Price-Forecasting`. Upload the **contents** of the `tsa301-project` folder (not the ZIP). Include `.gitignore`. Private or public is acceptable; invite every team member and give the lecturer access. Keep restricted data and personal information out of Git.
2. Clone your repository or download and extract its ZIP. From the repository root, install the packages: `python -m pip install -r requirements.txt`.
3. Run `jupyter notebook`. Study the separately distributed TSA301 Learning Materials ZIP, then complete the assessed scaffolds in `notebooks/project/` in order. See [setup instructions](docs/getting_started.md) for local Jupyter and Colab.
4. Do not upload the separate learning package to your project repository. Complete the TODOs and reasoning prompts in the project notebooks with your own permitted dataset. The project notebooks intentionally do not contain a complete forecasting solution. You may combine or rename them if your final workflow remains clearly ordered and runnable.
5. Record exact Python/package versions, data retrieval instructions and any additional steps needed to reproduce the final results. Test the final workflow from a fresh copy of your repository.

## Contributions
See [team contributions](docs/team_contributions.md).

## References and AI use
[Acknowledge data, external code, tutorials, tools and AI assistance; explain how outputs were verified.]

## Topic registration — 11 December 2026
Check the class registration list. Submit one preferred and one alternative topic, with category, source link, target, frequency, horizon and intended decision. Maximum two groups per category; no substantially identical dataset, target and objective combinations. First suitable proposal receives priority. Status: Pending / Approved / Revise. Target approval by 15 December. While waiting, inspect candidate data, reserve test dates and set up GitHub; do not finalize models until approval. If still pending at A3.1, submit your best candidate and flag its status. Registration adds no marks. Use the lecturer-announced channel.

## Independent work schedule (M2)
- 9–16 Dec: A3.1 — problem, data suitability, EDA, proposal and team roles.
- 16–23 Dec: A3.2 — baseline and at least one previously learned model, preliminary comparison and team progress.
- 23–30 Dec: A3.3 — validation, evaluation and interpretation.
- 6 Jan: A4.1/A4.2 — final portfolio, team presentation and individual defence.

### Separate learning materials (not assessed)
The TSA301 Learning Materials ZIP contains worked data exploration and naive examples plus a guided exponential smoothing exercise. Keep that ZIP outside your project repository.

### Assessed project scaffolds
| Notebook under `notebooks/project/` | Checkpoint |
|---|---|
| `01_data_exploration.ipynb` | A3.1 |
| `02_data_preparation.ipynb` | A3.2 |
| `03_baseline_forecasting.ipynb` | A3.2 |
| `04_model_implementation.ipynb` | A3.2 |
| `05_model_evaluation.ipynb` | A3.3 |
| `06_final_forecast.ipynb` | A4.1 / A4.2 |

Complete your own implementation and explain every choice. The PDF v5 permits adapting the example notebook names and layout; this scaffold uses six project notebooks and a separate learning package instead of the four original notebook paths. No extra grading criteria apply. See [scaffold instructions](docs/scaffold_workflow.md).
The examples use fictional data; they are not your project submission. Store your actual comparison table as `results/model_comparison.csv`, final future predictions as `results/forecasts.csv`, figures under `results/figures/`, and presentation slides as `docs/presentation.pdf`. ARIMA/SARIMA are not required for A3.2. Add methods later if appropriate. Keep test data untouched until final model selection. The submission channel and deadlines follow lecturer announcements.

Full existing rubric descriptors: [docs/assessment_rubrics.md](docs/assessment_rubrics.md). Submit a repository link and dated commit/tag per checkpoint; grant lecturer access.

## Assessment summary
| Assessment | Mode | Course-grade weight | Deadline |
|---|---|---:|---|
| A3.1 — Problem and data suitability | Group | 5% | 16 Dec 2026 |
| A3.2 — Baseline and models | Group | 5% | 23 Dec 2026 |
| A3.3 — Validation and evaluation | Group | 5% | 30 Dec 2026 |
| A4.1 — Final forecasting portfolio | Group | 20% | 6 Jan 2027 |
| A4.2 — Individual defence | Individual | 10% | 6 Jan 2027 |
| **Project-related total** | | **45%** | |

The team presentation and GitHub repository are evidence within the existing assessment criteria, not separately weighted assessments. Deployment is optional and ungraded. The final written examination (15%) is separate; planned for 13 January 2027, subject to the official university timetable. No other course assessment is changed.
