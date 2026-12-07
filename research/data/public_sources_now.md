# Public sources we use while requests are pending

| Source | Link | What we do now |
| --- | --- | --- |
| CCRI coffee S1 | https://doi.org/10.3389/fclim.2026.1733203 and `data/raw/coffee/table_s1.csv` | Reproduce 1-week-ahead protocol; 2018→2019 holdout already run (negative R²) |
| CAPTEX Release 2 | vendored `third_party/phytoguard/data/noaa/captex2_meas.txt`; NOAA https://www.arl.noaa.gov/hysplit/datem/ | Wind-vector vs puff; no HYSPLIT yet |
| DATEM | https://www.arl.noaa.gov/hysplit/datem/ | Inventory; extra releases when files fetch |
| ARCO-ERA5 / WeatherBench 2 (no CDS login) | https://cloud.google.com/storage/docs/public-datasets/era5 | Commands in `research/data/arco_era5_extract.md`; this machine lacks xarray; still ~0.25° |
| Bhuvan pest | https://bhuvan-app1.nrsc.gov.in/pest/pest.php | Manual coverage scouting only |
| NBAIR form | https://databases.nbair.res.in/AICRP/pest_report.php | Schema only |
| Public discovery pass | `research/data/public_discovery.md` | No extra downloadable Indian incidence CSV; TNAU blast PDI is author-request |
| PlantVillage / PlantDoc | GitHub datasets | Not downloaded; not forecast labels |
| r4pde BlastWheat | https://emdelponte.r-universe.dev/r4pde/data/BlastWheat/json | Public Brazil wheat-blast incidence; NASA POWER weather; **not India**; same columns as later India CSV |
| NASA POWER | https://power.larc.nasa.gov/ | Daily point Tmin/Tmax/RH/rain; no CDS login |

Not public without an account or letter: IMD NDC, CRIDA CropPest dump, extra CCRI nurseries, HYSPLIT meteorology runs (software is free after NOAA registration).
