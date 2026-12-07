# PhytoGuard reference clone audit

**Clone:** `third_party/phytoguard` from https://github.com/hash066/phytoguard  
**Audit date:** 2026-10-17  
**Intent:** read and reproduce the published CAPTEX failure. Do not rewrite the product to hide `NO_SKILL_ON_HOLDOUT`.

## What the code actually computes

[`src/model.ts`](../../third_party/phytoguard/src/model.ts) is a **relative Gaussian-puff index**, not HYSPLIT and not a spore model.

- Wind-from bearing is rotated +180° to a transport bearing.
- Receptor east/north (km) are projected to downwind / crosswind.
- Sigma grows with `centerKm = windSpeed * hour`.
- Exposure is a clamped relative density. Units in `scenarioSummary` are a **relative index**.
- `validationStatus` is hard-coded `CAPTEX_HOLDOUT_NO_SKILL`.
- Demo receptors are fictional wheat/barley blocks, not Karnataka coffee nurseries.

## CAPTEX benchmark ([`benchmarks/captex.mjs`](../../third_party/phytoguard/benchmarks/captex.mjs))

- Vendored file: `data/noaa/captex2_meas.txt` (Release 2).
- Release assumed `1983-09-25T17:00:00Z` at lat 39.90, lon −84.22.
- Ordered-row 70/30 holdout (time and station order), **not** a spatial blocked CV.
- Grid search on train only: bearing 0–355 step 5, speed 10–100 km/h step 5, crosswind growth 2–8.
- Metrics on `log1p` concentration vs a **zero-concentration** baseline.
- Skill gate: RMSE better than zero **and** positive correlation.

## Vendored `benchmarks/report.json` (do not treat as our new result until re-run)

| field | value |
| --- | --- |
| n | 395 (train 276 / holdout 119) |
| holdout correlation | −0.126 |
| holdout RMSE log1p | 3.265 |
| zero baseline RMSE log1p | 4.167 |
| RMSE vs zero | +21.6% (still **fails** because correlation < 0) |
| applicability | `NO_SKILL_ON_HOLDOUT` |

Parameters in the report (`bearing 60`, `speed 25`, `growth 6`) do not include the fitted `scale`; re-running the script is required before citing a new number.

## What this can and cannot support

**Can support:** a methods paper on a transparent puff proxy vs a wind-vector baseline, with an honest failed (or later improved) tracer holdout.

**Cannot support:** fungal spore transport in India, arrival of *Myrothecium roridum*, farm infection, pesticide advice, or Module B labels.
