# DATEM / CAPTEX inventory (Module A only)

**Audit date:** 2026-10-17  
**Official:** [NOAA ARL DATEM](https://www.arl.noaa.gov/hysplit/datem/)  
**CAPTEX measurements (example):** https://www.arl.noaa.gov/wp_arl/wp-content/uploads/documents/datem/exp_data/captex/  
**Vendored in clone:** `third_party/phytoguard/data/noaa/captex2_meas.txt`, `captex2_3hr.txt`

## What CAPTEX is

Cross-Appalachian Tracer Experiment (1983), **inert perfluorocarbon tracer**, North America. It tests atmospheric transport mathematics under those releases. It is **not** a plant-pathogen dataset.

## Files present locally

| file | role |
| --- | --- |
| `captex2_meas.txt` | Station samples: year month day hour duration lat lon concentration station |
| `captex2_3hr.txt` | Related 3-hour product (not used by current `captex.mjs`) |

Licence: NOAA/ARL public experiment archive; cite DATEM/CAPTEX documentation in any paper. Do not claim biological validation.

## Evaluation protocol (to implement, by release)

| Metric | Definition |
| --- | --- |
| Endpoint distance error (km) | Distance between predicted trajectory endpoint and a reference (HYSPLIT or observed plume centroid) |
| MAE / RMSE | On concentration; **log1p** for spanning orders of magnitude |
| FAC2 | Fraction of pairs with 0.5 ≤ pred/obs ≤ 2, with a stated non-detect rule |
| Fractional bias (FB) | `2 * (mean_pred - mean_obs) / (mean_pred + mean_obs)` |
| NMSE | `mean((pred-obs)^2) / (mean_pred * mean_obs)` |
| Spatial coverage | Whether predicted plume overlaps stations with detects |

Zeros and non-detects: report both (a) all pairs with log1p and (b) detects-only FAC2. Never pool all releases into one number without the by-release table.

## HYSPLIT

Not runnable until NOAA ARL/HYSPLIT access exists. Code path: `src/transport/hysplit.py` is a **stub** that records the missing binary and refuses to fake trajectories.

## Configurations to compare (Paper B)

1. Wind-vector / constant-bearing trajectory (interpretable baseline).
2. Current Gaussian footprint / puff proxy (phytoguard).
3. HYSPLIT when available, same receptors and times.
