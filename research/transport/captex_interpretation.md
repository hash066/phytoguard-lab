# CAPTEX baseline interpretation (2026-10-17)

Local re-run: `python -m src.transport.captex_eval`  
Artefact: `captex_baseline_results.json`

Holdout n = 119 (same 70/30 ordered split as phytoguard).

| model | log-space correlation | log1p RMSE | FAC2 (detects) |
| --- | --- | --- | --- |
| Zero concentration | n/a | 4.167 | n/a |
| Wind-vector corridor | −0.30 | 3.580 | 0.12 |
| Gaussian puff (phytoguard-style) | −0.34 | 3.437 | 0.05 |

Puff has slightly lower log RMSE than the wind-vector baseline on this split, but **both correlations are negative**. That fails the phytoguard skill gate (need RMSE win **and** positive correlation). FAC2 on detects is poor. HYSPLIT was not run.

SHA-256 of the vendored `captex2_meas.txt` on this Windows checkout is `3e912f72…`. The phytoguard `report.json` records a different hash (`93193915…`), consistent with LF vs CRLF. Cite the hash from the JSON produced on the machine that ran the eval.

**Paper language allowed:** the current puff proxy has no predictive skill on this CAPTEX holdout; CAPTEX is not a disease validation.

**Paper language forbidden:** the model predicts Indian outbreaks; puff is operational; 15% endpoint improvement was achieved (endpoint error vs HYSPLIT was not computed).
