# Go / no-go — 2026-10-17 (updated after S1 extract)

## Crop lock

Coffee is the **only labelled weekly incidence table actually in the working tree**. It is **not** locked as a Q1 primary crop.

- **Coffee S1:** obtained. `data/raw/coffee/table_s1.csv`, **n = 44**, CC BY 4.0, CCRI Balehonnur, 2018–2019 SMW 22–43. Observed incidence and severity. **Sv is not in S1.** One nursery; authors reject operational use. **Exploratory secondary series only.**
- **CropPest DSS:** rice/cotton station archive, claimed 34,472 weekly records, **© CRIDA/NAIP All Rights Reserved**, **no bulk CSV**. Audit conclusion: **NO-GO as an open primary dataset**. Teacher letter still required; even then it is rice/cotton, not coffee.
- **TNAU rice blast PDI (Crops 2024, DOI 10.3390/crops6040246):** three Tamil Nadu sites, 2015–2023 weekly IRRI PDI — **strongest Track B candidate**, CSV only from the corresponding author, not in this repo.
- KCC / PlantVillage: **rejected** as primary labels.

Do **not** lock a Q1 publication crop until a licensed multi-site or extra-season extract exists.

## Gate outcomes

| Track | Decision | Why |
| --- | --- | --- |
| Paper A Q1 disease-forecast claims | **NO-GO** | n = 44, one site, no independent location; 2019 is a second *season* but the same nursery |
| Paper A exploratory S1 reproduction | **GO (lab, labelled exploratory)** | Leak-free 2018→2019 one-week-ahead on real S1; must carry the S1 disclaimer |
| Paper A methods pipeline (fixture) | **GO (lab only)** | Synthetic fixture for leakage tests |
| Paper B transport on CAPTEX | **GO (methods)** | Puff **fails** positive correlation; HYSPLIT stub |
| Fusion weather+transport as a **result** | **NO-GO** | No source–pathogen–receptor–time table; *M. roridum* is primarily splash |
| Fusion as a **framework** | **GO** | `src/fusion/policy.py` |
| Operational farmer app | **NO-GO** | Evidence levels not met |

## What would flip Paper A to GO

1. Extra seasons **or** independent nurseries/sites with the same protocol, licence for research.
2. Chronological / rolling-origin protocol (already coded).
3. Calibration and prevalence on a held-out site, not only 2019 at CCRI.

## Immediate work

- Exploratory: `python -m src.disease.train_baselines --coffee-s1`
- Public stand-in (not India): `python -m src.disease.train_baselines --blast-wheat` and weekly `python -m src.disease.refresh_public`
- `--publication` remains refused while this memo marks Paper A Q1 as **NO-GO**.
- Teacher requests: CDS, IMD, CRIDA extract, HYSPLIT, TNAU CSV — S1 itself no longer needs a Frontiers request.
