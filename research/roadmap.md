# PhytoGuard — phase-wise task list from here to a paper

**You are here:** Waves 0–2 done. Paper A Q1 is **NO-GO** until extra labels. Dual tracks (coffee + rice blast) share methods. Fusion is a framework, not a result. `--publication` is refused.

Two honest end-states:

- **Path Q1-A:** extra labelled series arrive → disease-forecast paper (maybe with transport *ablation* only for airborne blast).
- **Path methods-B:** letters fail → CAPTEX/HYSPLIT methods paper + protocol + failed S1 transfer as a cautionary case. Still publishable; different journal and claims.

---

## Next 7 days (do these regardless of the teacher)

1. Send [`teacher_message.md`](data/teacher_message.md) (CCRI, CRIDA, TNAU Crops 2024 authors, CDS, IMD, HYSPLIT).
2. Register CDS yourself with college email if allowed: https://cds.climate.copernicus.eu/
3. Register NOAA READY/HYSPLIT: https://www.ready.noaa.gov/HYSPLIT.php
4. Freeze a week-1 lab notebook: what is in git, what is gitignored under `data/interim/`.
5. Do **not** train more architectures on n=44. Public stand-in: `python -m src.disease.train_baselines --blast-wheat` (Brazil, not India). India later = new CSV, same columns.

---

## Phase 0 — Ground research — DONE

- [x] Claim matrix, licences, catalog
- [x] Coffee S1 extract (n=44, CC BY 4.0)
- [x] CropPest / Bhuvan / NBAIR / KCC / images audit
- [x] Dual-track join rule (do not mix tables)
- [x] Teacher letter with exact URLs

---

## Phase 1 — Lab baselines — DONE (exploratory)

- [x] Leak-free LR / RF / HGB / XGBoost + logistic
- [x] Coffee 2018→2019 one-week-ahead (negative R²)
- [x] Wind-vector vs Gaussian puff on CAPTEX (negative correlation)
- [x] Fusion policy (`framework_only`)
- [x] Publication guard

---

## Phase 2 — Diagnostics — DONE

- [x] Public discovery (no extra downloadable incidence CSV)
- [x] CAPTEX failure: late-time split, constant 60°, ~50% zeros
- [x] WeatherBench 2 1.5° extract vs S1 weather
- [x] ERA5-steered CAPTEX (corr −0.34 → −0.13; RMSE/FAC2 not better)

---

## Phase 3 — Access and 0.25° weather (NOW — parallel with letters)

**You / teacher**

- [ ] CDS licence + ERA5 **hourly 0.25°** for Balehonnur 2018–2019: u10, v10, t2m, **d2m**, tp, BLH
- [ ] Same extract for CAPTEX domain 25–28 Sep 1983
- [ ] Later: TNAU three sites 2015–2023 if Track B CSV arrives
- [ ] IMD DSP: Balehonnur/Chikkamagaluru 2018–2019 (then TNAU/CRIDA stations)
- [ ] HYSPLIT installed and runnable

**Lab once CDS works**

- [ ] Repeat ERA5 vs S1 at 0.25° including RH from dewpoint
- [ ] Repeat CAPTEX with 0.25° winds (still not HYSPLIT)
- [ ] Document Western Ghats limitation in one figure (station vs 0.25° vs 1.5°)

**Blocked until letters**

- [ ] CCRI extra nurseries/years
- [ ] TNAU blast PDI CSV (DOI 10.3390/crops6040246; Gopalakrishnan Chellappan)
- [ ] CRIDA CropPest licensed extract (diseases only; codebook)

---

## Phase 4 — Module A complete (transport paper-capable)

Depends: HYSPLIT + CAPTEX file (have) + optional 0.25° met.

- [ ] Wind-vector baseline (have)
- [ ] Gaussian puff (have; failed ordered skill)
- [ ] HYSPLIT trajectories **and** (if justified) dispersion on the **same** receptors/times
- [ ] Metrics **by release / by time bin**: endpoint error, log1p MAE/RMSE, FAC2, FB, NMSE, spatial overlap
- [ ] Detects-only vs all-pairs; persistence baseline (already showed FAC2 0.38)
- [ ] Sensitivity: met resolution, split type (ordered vs spatial vs by-release)
- [ ] Written limitation: inert tracer, North America, not spores
- [ ] Repro: hashes, configs, `python -m src.transport.captex_eval` / diagnosis / meteo / hysplit wrapper
- [ ] Independent read of overclaim language

**Exit:** a complete Module A results table. Coffee disease is not in this table.

---

## Phase 5 — Module B complete (only if labels pass the gate)

**Flip Paper A to GO only if:** dated observed incidence, ≥2 seasons **and** a held-out **site** (or a clearly powered extra season at new sites), licence, weather aligned without leakage.

**Coffee track (if CCRI extra data)**

- [ ] Data audit (same checklist as S1)
- [ ] One-week-ahead DI and/or severity; optional outbreak class with prevalence reported
- [ ] Chronological + leave-site-out; no random week shuffle
- [ ] LR, RF, XGBoost; nested/rolling-origin if n allows
- [ ] PR-AUC, recall/false alarms, Brier, calibration, MAE/RMSE
- [ ] Reproduce published RMSE ~5.85 as a *same-setup* check, then beat it on **untouched** site/season
- [ ] Splash vs airborne: **no** transport fusion unless spore data appear

**Rice blast track (if TNAU/CRIDA CSV)**

- [ ] Same protocol, separate table (never concatenated with coffee)
- [ ] Leave-one-location-out across Thanjavur / Tirunelveli / Coimbatore if those three sites arrive
- [ ] Optional transport *feature* only if airborne assumption + time-aligned exposure is defensible
- [ ] Ablation: weather-only vs weather+transport; report negative result if it fails

**Still never**

- [ ] PlantVillage as forecast labels
- [ ] KCC as incidence
- [ ] `--publication` while gate is NO-GO

---

## Phase 6 — Evidence fusion (only after 4 and 5)

- [ ] Provenance flags in `src/fusion/policy.py` must all pass
- [ ] Farmer card: environmental suitability vs predicted risk vs confirmed disease
- [ ] No pesticide auto-prescription
- [ ] If fusion fails: keep it as a **framework figure**, not a results win

---

## Phase 7 — Robustness and “would a reviewer kill this?”

- [ ] Calibration plots and prevalence
- [ ] Confidence intervals / bootstrap on small n
- [ ] Failure cases (2019 coffee wet year is already one)
- [ ] Leakage audit (future weather, same plants in both splits)
- [ ] Power: can n actually detect a 10% PR-AUC lift?
- [ ] Independent season **or** site (required for strong claims)
- [ ] Code + data freeze with hashes
- [ ] `ecc-mle-reviewer` / python / security pass before “Q1-ready” language

---

## Phase 8 — Paper writing

Pick **one** manuscript (do not glue A+B unless fusion ablation is real):

**MS-A — Indian weather-driven disease forecast**  
Title around short-horizon risk for the locked crop. Methods, baselines, calibration, limitations of ERA5, small n.

**MS-B — Transparent source-to-receptor vs HYSPLIT on DATEM/CAPTEX**  
Honest failed-or-improved puff. No crop claims.

**Shared writing tasks**

- [ ] IMRAD from `paper/IMRAD_outline.md`
- [ ] Dataset table from `data/catalog.csv`
- [ ] Claim matrix: every sentence has a dataset
- [ ] Figures: weather vs S1; CAPTEX by-hour; (if A) forecast vs persistence
- [ ] Data/code availability (CC BY S1 citation; ERA5 Copernicus notice; no CRIDA scrape)
- [ ] Cover letter: what we do **not** claim
- [ ] Verify journal quartile on [SCImago](https://www.scimagojr.com/) **in the submission year**  
  Candidates: *Computers and Electronics in Agriculture*; *Agricultural and Forest Meteorology*; *Environmental Modelling & Software*; *Precision Agriculture*

---

## Phase 9 — Submission, review, documentation

- [ ] Preprint optional (arXiv / agriRxiv) after supervisor OK
- [ ] Submit + data/code archive (Zenodo DOI)
- [ ] README for a stranger: how to rerun tests and which claims are off-limits
- [ ] Reviewer replies: no new architectures to “save” n=44
- [ ] Camera-ready + software DOI
- [ ] Internal report: teacher letters, licences, what was refused

---

## Mental model of time (aggressive, not a promise)

| Phase | If letters succeed | If letters fail |
| --- | --- | --- |
| 3 weather/HYSPLIT | 2–4 weeks | 2–4 weeks (CDS/HYSPLIT only) |
| 4 Module A complete | 3–6 weeks | **this becomes the paper** |
| 5 Module B | 6–12 weeks after CSV in hand | skip publication scoring |
| 6–7 fusion + robustness | 3–6 weeks | framework-only SI |
| 8–9 write + submit | 6–10 weeks | methods paper still 6–10 weeks |

Total to a first submission is often **4–8 months**, not 12 weeks, once you count access delay.

---

## What “done” looks like this month

- Teacher emails sent.
- CDS 0.25° + d2m in the lab **or** a written CDS blockage.
- HYSPLIT on CAPTEX started **or** a written install blockage.
- No new model zoo on coffee S1.
- Roadmap in this file still matching `go_nogo.md`.
