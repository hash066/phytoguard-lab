# PhytoGuard — IMRAD outline (not a submitted manuscript)

**Working title:** Integrating atmospheric transport modelling and weather-driven machine learning for crop-disease early warning in India: a staged, independently validated framework

**Status:** Outline only. Paper A forecasting results are **NO-GO** until labelled multi-site series exist. Paper B transport numbers must be taken from `research/transport/captex_baseline_results.json` after a local run, not from memory.

## Abstract (draft constraints)

State the question. State that modules are validated separately. Do not claim Q1-ready skill. Do not mention pesticide prescriptions.

## 1 Introduction

- Indian nursery and field disease losses; coffee *Myrothecium* as a **motivating** case, not the locked crop.
- Gap: image classifiers ≠ forecasts; weather-only models ≠ pathogen arrival.
- Contribution: (i) data audit and claim matrix; (ii) leak-free forecast protocol; (iii) CAPTEX transport comparison with an honest skill gate; (iv) fusion only under provenance rules.

## 2 Related work

Cite CCRI 2026 (n = 44, no external validation). Cite DATEM/CAPTEX. Cite Indian rice/cotton pest–weather databases as the preferred primary series if released.

## 3 Data

Reproduce `data/catalog.csv`. Explicit table: n, dates, geography, label definition, licence, what claim each source can support.

## 4 Methods

- Module A: wind-vector vs Gaussian puff vs HYSPLIT (pending); metrics FAC2, FB, NMSE, log1p RMSE, by release.
- Module B: LR / RF / HGB or XGBoost; chronological and leave-last-season-out; train-only scaling.
- Fusion policy (`src/fusion/policy.py`).
- Farmer card: evidence levels, no automated chemistry.

## 5 Results (allowed now)

- CAPTEX holdout: puff **failed** positive correlation in the phytoguard vendored report; our coarser re-run lives in JSON.
- Disease: **no publication metrics**. Pipeline tests pass on a synthetic fixture.

## 6 Discussion / limitations

ERA5 ~25 km; CAPTEX ≠ spores; coffee n = 44; splash vs airborne; environmental suitability ≠ infection.

## 7 Reproducibility

Hashes of CAPTEX file, configs, `pytest`, frozen `requirements.txt`.

## Journal

Verify Computers and Electronics in Agriculture (or AFM / EMS) on SCImago **in the year of submission**. Quartile lists from unofficial blogs are not evidence.
