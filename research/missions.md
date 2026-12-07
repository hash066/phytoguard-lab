# PhytoGuard mission DAG (ECC-style, Cursor)

DevFleet is Claude Code-native. Cursor runs the same DAG with parallel Task agents and this board.

Default concurrency: 3–4. No training missions until `research/decisions/go_nogo.md` exists.

`--publication` remains **refused** while Paper A Q1 is NO-GO.

## Wave 0 — research only

| id | title | depends_on | status | artifact |
| --- | --- | --- | --- | --- |
| A0-ecc | ECC Cursor adapter + this board | | done | `.cursor/` |
| A0-lit | Claim matrix and journal fit | | done | `research/lit/claim_matrix.md` |
| A0-coffee | Frontiers S1 audit | | done | `research/data/coffee_s1_audit.md` |
| A0-icardss | CropPest DSS audit | | done | `research/data/croppest_dss_audit.md` |
| A0-portals | Bhuvan / NBAIR / KCC / images | | done | `research/data/portals_audit.md` |
| A0-phytoguard | Puff + CAPTEX code map | | done | `research/transport/phytoguard_audit.md` |
| A0-datem | DATEM inventory + metrics | | done | `research/transport/datem_inventory.md` |
| A0-weather | ERA5/IMD teacher request | | done | `research/data/weather_request.md` |

## Wave 1 — after gate

| id | title | depends_on | status |
| --- | --- | --- | --- |
| A1-gate | Crop lock go/no-go | Wave 0 | done — Paper A Q1 NO-GO; transport methods GO |
| A1-disease-baselines | LR / RF / HGB leak-free pipeline | A1-gate | done on synthetic fixture; coffee S1 exploratory (negative R²) |
| A1-transport-baselines | Wind vector vs puff vs HYSPLIT stub | A0-phytoguard, A0-datem | done — puff no skill on ordered split; HYSPLIT stub |
| A1-fusion-policy | Fusion allowed only with provenance | A1-gate | done — framework_only |

## Wave 2 — experiments

Methods-only transport and public-label hunt are **unblocked**. Disease *publication* training stays blocked.

| id | title | depends_on | status | artifact |
| --- | --- | --- | --- | --- |
| A2-public-discovery | Extra public Indian incidence tables | A1-gate | **done (none downloadable)** | `research/data/public_discovery.md`, `data/catalog.csv` |
| A2-captex-phase2 | Diagnose puff/wind-vector failure; no fake HYSPLIT | A1-transport-baselines | **done** | `research/transport/captex_failure_diagnosis.md` |
| A2-arco-era5 | Login-free ERA5 path + tiny bbox commands | A0-weather | **done (1.5° 6h WB2; 0.25° GCS refused)** | `research/data/arco_era5_extract.md`, `research/data/era5_vs_s1.md` |
| A2-captex-meteo | Time-varying bearing / Euler vs constant 60° | A2-captex-phase2, A2-arco-era5 | **done** — puff log-corr −0.34→−0.13 still negative; not HYSPLIT | `research/transport/captex_meteo_baseline.json` |
| A2-hysplit | Real HYSPLIT on CAPTEX receptors | A2-captex-phase2 | blocked — no NOAA run environment | `src/transport/hysplit.py` |
| A2-tnau-request | Ask Crops 2024 authors for blast PDI CSV | A2-public-discovery | not started (email, not scrape) | — |
| A2-publication | `--publication` scoring | A1-gate | **refused** | `tests/test_publication_guard.py` |

## Wave 3 — review

`ecc-mle-reviewer`, `ecc-python-reviewer`, `ecc-security-reviewer` before any Q1-ready language.
