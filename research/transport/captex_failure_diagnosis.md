# CAPTEX puff / wind-vector failure diagnosis (Module A Phase 2)

**Date:** 2026-10-17  
**Command:** `python -m src.transport.captex_diagnosis`  
**JSON:** `research/transport/captex_failure_diagnosis.json`  
**HYSPLIT:** not run (`HYSPLIT_NOT_AVAILABLE`). No fake trajectories.

CAPTEX Release 2 is an **inert PMCH tracer**. Positive or negative puff skill here is **not** Indian crop-disease skill.

## What failed, in one paragraph

On the phytoguard **ordered 70/30 row split**, Gaussian puff log-correlation is **−0.34** and wind-vector **−0.30**. That is not “a slightly weak plume.” The holdout is almost entirely **hours 34–58 after release**, while the fit sees **hours 1–34**. Both models use **one bearing (60°) and one speed** with **no meteorology**. About **half** of the 395 samples are zeros (196/395). Detects-only puff correlation on the ordered holdout is still **negative (−0.05)**. FAC2 on detects is **0.05** (puff) vs **0.38** for a dumb **station persistence** baseline.

## Mechanism 1 — ordered split is a late-time split

The file is time-monotonic (19 unique stamps). Train n=276 covers 1–34 h; test n=119 covers 34–58 h. Test zero fraction is *lower* (0.34) than train (0.56): the holdout is the **far-field, more detections**, not a random spatial sample.

Hour bins on that holdout (fit frozen from train):

| hours | n | detects | puff log-corr | puff FAC2 | puff RMSE log | zero RMSE log |
| --- | --- | --- | --- | --- | --- | --- |
| 24–36 | 10 | 8 | +0.29 (detects −0.38) | 0.00 | 4.14 | 4.47 |
| 36–72 | 109 | 70 | **−0.36** | 0.06 | 3.36 | 4.14 |

Almost all holdout mass is the 36–72 h bin, where correlation is negative.

## Mechanism 2 — zeros and detects-only

Overall zero fraction = **0.496** (199 detects / 395). Ordered-holdout puff predicts a **positive** concentration at every test receptor (`zero_pred_frac = 0`), so the model is not “all zeros”; it is a **diffuse blob** that still ranks the plume badly.

| metric (ordered holdout, puff) | all pairs | detects-only |
| --- | --- | --- |
| log Pearson | −0.338 | −0.054 |
| log1p RMSE | 3.437 | 3.749 |
| FAC2 | 0.051 | (same definition: both > ε) |

Negative skill is not an artefact of Pearson-on-zeros alone.

## Mechanism 3 — constant bearing, no meteorology

Ordered-split search locks **bearing = 60°** for both puff (20 km/h) and wind-vector (30 km/h). The puff never turns. CAPTEX synoptic winds are **not ingested**. This cannot be repaired by fitting a second constant bearing on the same file and calling it HYSPLIT.

## Mechanism 4 — spatial holdouts change the sign of correlation (still not skill)

When stations are split by sorted id (same hours in train and test):

| model | log-corr | FAC2 detects | RMSE log | vs zero RMSE 3.80 |
| --- | --- | --- | --- | --- |
| puff | **+0.15** | 0.016 | 3.06 | beats zero RMSE |
| wind-vector | +0.19 | 0.023 | 3.00 | beats zero RMSE |

West-lon train / east-lon test: puff log-corr **+0.13**, FAC2 **0.017**. Correlation can flip with split design. **FAC2 stays near zero.** Phytoguard’s skill gate (RMSE win **and** positive correlation) is therefore **split-dependent** and still fails operationally because FAC2/bias are terrible (fractional bias ≈ −1.7 to −1.9: under-prediction of the mean).

## Baselines on the ordered holdout

| baseline | log-corr | RMSE log | FAC2 |
| --- | --- | --- | --- |
| always zero | n/a | 4.167 | n/a |
| train mean | ~0 | 4.017 | 0.35 |
| last train value at same station (persistence) | **+0.15** | 3.587 | **0.38** |
| wind-vector | −0.30 | 3.580 | 0.12 |
| Gaussian puff | −0.34 | **3.437** | 0.05 |

Puff **beats zero and persistence on log RMSE** but **loses FAC2 and correlation to persistence**. RMSE-only “wins” are not plume skill.

## What Phase 2 does *not* claim

- Not HYSPLIT comparison (software/meteo absent).
- Not Indian spore transport.
- Not a reason to auto-prescribe fungicide.

Next honest Module A step is NOAA HYSPLIT on the **same receptors/times**, or ingesting a real wind field for CAPTEX 1983-09-25 — still tracer-only.
