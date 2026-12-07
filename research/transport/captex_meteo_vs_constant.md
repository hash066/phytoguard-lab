# CAPTEX ordered holdout: constant 60° vs ERA5-steered winds

**Date:** 2026-10-17  
**JSON:** `research/transport/captex_meteo_baseline.json`  
**HYSPLIT:** not run (`HYSPLIT_NOT_AVAILABLE`). Inert PMCH tracer only. Not Indian disease skill. Not Q1.

Winds: WeatherBench 2 6-hourly ~1.5° u10/v10, 25–28 Sep 1983, small bbox around Dayton (39.9°N, 275.78°E). Mean **holdout** ERA5 transport bearing **329°** (NNW) at **8.5 km/h**, versus the fitted constant **60° / 20–30 km/h**.

## Ordered 70/30 log-correlation (n_test=119)

| model | log-corr | RMSE log | FAC2 detects |
| --- | --- | --- | --- |
| constant 60° puff | **−0.338** | **3.437** | 0.051 |
| ERA5 time-varying puff | **−0.132** | 4.165 | 0.00 |
| Euler source-uv trajectory puff | **−0.130** | 4.165 | 0.00 |
| constant 60° wind-vector | −0.299 | 3.580 | 0.12 |
| ERA5 time-varying wind-vector | n/a (all-zero preds) | 4.167 | n/a |

Time-varying puff **correlation is less negative** than constant 60°. **RMSE and FAC2 do not improve.** Wind-vector corridor logic with ~8 km/h NNW flow scores zeros on this late-time holdout.

This is **not** a skill gate pass and **not** HYSPLIT.
