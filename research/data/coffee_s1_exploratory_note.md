# Exploratory S1 year holdout (not a paper result)

Command: `python -m src.disease.train_baselines --coffee-s1`  
Artefact: `coffee_s1_exploratory_baselines.json`

- Train: 21 one-week-ahead rows from 2018; test: 21 from 2019 (same CCRI nursery).
- Linear / RF / HGB / XGBoost all have **negative R²** on 2019 (RMSE ~11 vs paper in-sample-ish RMSE ~5.85). 2019 was the wetter, higher-DI year; a 2018-trained model does not transfer.
- Logistic PR-AUC ≈ 1 is **not** skill: 2019 prevalence vs the 2018 median is **0.95**, so almost every test week is “high”.

This is evidence for keeping Paper A Q1 at **NO-GO**, not for claiming a beat of the published XGBoost number.
