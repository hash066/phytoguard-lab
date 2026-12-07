# ERA5 (WeatherBench 2) vs CCRI Table S1 on-site weather

**Date:** 2026-10-17  
**Not a disease label. Not Q1 skill. Coffee only — no rice rows.**

standard_week is mapped as ISO week, same as src.disease.coffee_s1. 2018 ISO and Indian SMW align; 2019 SMW may differ by ~1 day.

Contains modified Copernicus Climate Change Service information [2026]. ERA5 remains a C3S product; WeatherBench 2 / ARCO is a redistribution. Weather is not a disease label.

## Extract status

- ok: `True`
- stub: `False`
- store: `https://storage.googleapis.com/weatherbench2/datasets/era5/1959-2023_01_10-6h-240x121_equiangular_with_poles_conservative.zarr`

## Pairwise comparison (ERA5 − S1 bias)

| pair | n | Pearson | bias (ERA5−S1) | RMSE | MAE | S1 mean | ERA5 mean |
| --- | --- | --- | --- | --- | --- | --- | --- |
| rainfall_mm | 44 | 0.363 | -23.479 | 148.95 | 97.636 | 137.83 | 114.35 |
| tmin_c | 44 | 0.067 | 3.620 | 4.718 | 4.195 | 20.160 | 23.780 |
| tmax_c | 44 | -0.365 | -2.671 | 4.061 | 3.402 | 29.070 | 26.399 |
| rh_morning_vs_era5_daily_max | 0 | — | — | — | — | — | — |
| rh_morning_vs_era5_00_06utc | 0 | — | — | — | — | — | — |
| rh_evening_vs_era5_daily_min | 0 | — | — | — | — | — | — |
| rh_evening_vs_era5_12_18utc | 0 | — | — | — | — | — | — |

## How to read this

- S1 weather is **net-house / station** at CCRI Balehonnur (848 m). ERA5 here is **~1.5° 6-hourly** (nearest cell ~13.5°N, 75.0°E on the 240×121 grid), not 0.25° CDS and not IMD.
- Western Ghats monsoon rainfall is poorly represented at 1.5°. Mean bias can look modest while RMSE stays large on extreme weeks.
- Morning RH on S1 is compared both to ERA5 daily-max RH and to 00–06 UTC mean; evening to daily-min and 12–18 UTC.
- **Incidence/severity are not used.** This table does not train a disease model.
- If RH rows show n=0, `2m_dewpoint_temperature` was all-NaN on the 1.5° cube at this cell; RH still needs CDS 0.25° or IMD.
- Still needed: Copernicus CDS 0.25° (t2m, d2m, tp, u10, v10, BLH) and IMD Balehonnur overlap.

