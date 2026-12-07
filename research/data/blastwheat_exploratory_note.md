# BlastWheat + NASA POWER — exploratory, not India

Public r4pde `BlastWheat` (Brazil, n=143 heading-date rows, 2012–2020) plus NASA POWER 7-day weather before heading.

**Not an India result. Not coffee. Not Q1.** Swap later only with a new CSV that has the same columns (`src/disease/schema.py`).

`--publication` remains refused.

## Split

Season is the **heading calendar year**, not the study `year` field (one row is labelled 2016 with a 2019 heading). 2020 has only 3 rows, so leave-last-season-out skips it (`min_test=8`) and holds **2019** (n_train=119, n_test=21). 2020 is not put in train.

Weather covariates are NASA POWER daily point (`T2M_MIN`, `T2M_MAX`, `RH2M`, `PRECTOTCORR`), summed/averaged over the 7 days up to heading. That is meteorology, not a disease label.

## Exploratory numbers (not for a paper)

Laptop CPU, `publication_run: false`. Held-out 2019 prevalence of the median-split “outbreak” label is **0.86**, so a no-skill classifier already has PR-AUC ≈ 0.86. Observed logistic PR-AUC **0.95** / Brier **0.22** is not a Q1 result. Regression R² is **negative** for LR / RF / HGB / XGBoost (XGBoost R² ≈ −0.02). Same story as coffee S1: weather-only tabular models do not transfer to the next year here either.

## How to rerun

```text
python -m src.disease.train_baselines --blast-wheat
```

Laptop CPU. Cached POWER JSON lives under `data/interim/nasa_power/`.

Weekly Windows task: `python -m src.disease.refresh_public --install-task` (Sunday 03:30). Output: `data/interim/blastwheat_last_run.json`. Not hourly: the table is closed 2012–2020 history. Each refresh also writes expanding-origin folds and no-skill (train-mean / prevalence) baselines.
