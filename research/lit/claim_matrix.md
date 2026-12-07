# Claim matrix (what a sentence needs)

**Date:** 2026-10-17. A claim is allowed in a paper only if the dataset column is **observed**, dated, and held out correctly.

| ID | Sentence we might want | Evidence required | Status now |
| --- | --- | --- | --- |
| C1 | Weather-only ML forecasts next-week disease at CCRI coffee nursery | S1 weekly table + chronological holdout + reproduced RMSE | S1 in repo; exploratory 2018→2019 split allowed; **not Q1 / not independent site** |
| C2 | Model generalises across Indian coffee regions | Multi-site incidence, external district/season | Not available |
| C3 | Gaussian puff predicts CAPTEX concentrations with skill | DATEM CAPTEX + positive holdout correlation and FAC2 | **Failed** in vendored report (corr −0.126) |
| C4 | Puff beats a wind-vector baseline by ≥15% endpoint error | Same met, by-release table | Not yet run (implement in `src/transport`) |
| C5 | HYSPLIT is more accurate than puff on CAPTEX | HYSPLIT runs, same receptors | Blocked (no HYSPLIT) |
| C6 | Transport features improve disease PR-AUC vs weather-only | Farm coordinates, time-aligned exposure, observed disease, ablation + CI | **No pathogen–source–receptor table** |
| C7 | Wind direction identifies the pathogen | Never scientifically valid from wind alone | Forbidden |
| C8 | Farmer should spray product X | Authoritative local advisory + confirmed disease, not a probability | Not in scope as automation |
| C9 | Operational India early-warning system | Multi-year multi-crop external validation + calibration | Not available |
| C10 | Images of leaves forecast future outbreaks | Dated pre-symptom labels | PlantVillage/PlantDoc do not provide this |

## Prior work failure modes (do not repeat)

- Random shuffle of adjacent weeks (leakage).
- Accuracy-only on rare events without prevalence and PR-AUC.
- Reporting R² ≈ 0.63 on n = 44 without external validation (coffee 2026 paper already flags this).
- Selling leaf CNN as a **forecast**.
- Using KCC call spikes as infection.

## Pathogen biology and Module A

- *Myrothecium roridum* in nurseries is associated with **wet monsoon, splash and humidity**. Sv in the paper is a sporulation score on leaves, **not** a spore-trap time series. Forcing long-range Gaussian transport into coffee DI is not justified on current data.
- *Magnaporthe oryzae* (rice blast) is a better **airborne spore** candidate **if** a weekly multi-site PDI table is obtained (e.g. TNAU/CRIDA). Fusion still needs source or spore evidence, not wind only.

## Journal fit (verify SCImago in the submission year)

Computers and Electronics in Agriculture; Agricultural and Forest Meteorology; Environmental Modelling & Software; Precision Agriculture. Quartile is not guaranteed by any RMSE target.
