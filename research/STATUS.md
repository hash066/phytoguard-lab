# Completion (honest, 2026-10-20)

This is a **research lab**, not a finished operational product. Percentages are against the *intended PhytoGuard platform + a defensible paper*, not against “we wrote some Python.”

| Slice | Done | What “100%” would mean | Blocker |
| --- | ---: | --- | --- |
| Phase 0 data audit & letters | **95%** | Catalogue + teacher pack (have) | Sending the letter is on you |
| Module B **code** (splits, LR/RF/XGB, guards, public refresh) | **95%** | Leak-free pipeline + tests | — |
| Module B **science / Q1 forecast** | **28%** | Extra sites/seasons, calibrated *India* holdout | India labels (CCRI / TNAU / CRIDA); Brazil wheat blast is a public stand-in only |
| Module A **code** (puff, wind, CAPTEX, ERA5 1.5°) | **70%** | + HYSPLIT + 0.25° CDS | NOAA install, CDS |
| Module A **skill** | **15%** | Positive corr **and** FAC2 vs persistence | Physics + HYSPLIT, not more trees |
| Fusion as a **result** | **5%** | Ablation with pathogen–source–time | No such table |
| Farmer-facing **product** | **40%** | Honest mock + CLI; not live forecasts | Must not auto-spray |
| Paper (IMRAD + figures + submit) | **25%** | One MS with frozen hashes | Gate + HYSPLIT or extra labels |
| **Overall Q1 disease paper** | **~25%** | | India labels; Brazil stand-in does not count as India |
| **Overall methods/transport paper** | **~45%** | | HYSPLIT |
| **Overall “lab you can demo to a supervisor”** | **~65%** | | This repo now |

Public stand-in (not India): Brazil BlastWheat + NASA POWER, 2019 holdout, expanding-origin folds, no-skill baselines. Weekly Windows task `PhytoGuard-public-blastwheat` — **not hourly**, because that table does not grow by the hour.

**Still blocked in code:** extra Indian labels, CDS 0.25° + dewpoint, IMD, HYSPLIT binaries, fusion as a result.

Nothing here is “the model is trained and the product is live.”
