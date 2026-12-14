# Team contributions

Record actual contributions throughout the project. Link to commits, issues, notebooks or review evidence. Commit count alone is not proof of competence.

| Date | Member | Task and outcome | Evidence link | Next step |
|---|---|---|---|---|
| 2026-12-14 | Bunleang Ea (`@Bunleang-Ea`) | Initialized GitHub repository from Scaffold v6, added raw monthly tourist arrivals dataset (`2018-01` to `2025-10`), and completed timestamp audit, leakage-safe split, and training EDA in `01_data_exploration.ipynb`. | `notebooks/project/01_data_exploration.ipynb`, `results/figures/01_train_*.png` | Implement reproducible preprocessing pipeline in `02_data_preparation.ipynb` for A3.2. |
| 2026-12-14 | `[Member 2 Name]` (`@[github-username-2]`) | Verified official Ministry of Tourism annual totals against monthly CSV records and documented dataset provenance, schema, quality checks, and split boundaries. | `data/README.md` | Implement Seasonal Naive ($m=12$) baseline in `03_baseline_forecasting.ipynb` for A3.2. |
| 2026-12-14 | `[Member 3 Name]` (`@[github-username-3]`) | Co-authored A3.1 project proposal, forecasting decision rationale, seasonal/COVID-19 risk analysis, and candidate model plan. | `docs/project_proposal.md`, `README.md` | Implement Exponential Smoothing model in `04_model_implementation.ipynb` for A3.2. |
| 2026-12-14 | `[All Team Members]` | Reviewed Checkpoint 1 (`A3.1`) rubric checklist, agreed on chronological split (`2018-01..2024-10` / `2024-11..2025-04` / `2025-05..2025-10`) and $h=6$ month horizon without inspecting held-out test targets. | `docs/checkpoint_checklist.md`, `docs/project_proposal.md` | Tag `A3.1` submission commit and begin A3.2 notebooks (`02`–`04`). |
