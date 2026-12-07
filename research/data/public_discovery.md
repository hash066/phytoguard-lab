# Public labelled / near-labelled Indian disease series — discovery pass

**Date:** 2026-10-17  
**Rule:** observed incidence or severity with dates. KCC call volume is not a label. PlantVillage is not a forecast set and was not downloaded. Coffee S1 is not mixed with rice. CropPest servlet was not scraped.

**Headline:** no new *downloadable* Indian crop-disease time series with a public CSV/licence that clears the Paper A data gate. Several *near-labelled* series exist behind author/AICRIP request or as qualitative PDFs.

Coffee S1 (`data/raw/coffee/table_s1.csv`, n=44, CC BY 4.0) remains the only *Indian* observed weekly incidence table in the working tree. Public stand-in labels (not India): r4pde BlastWheat (Brazil wheat blast at heading) + NASA POWER weather. Same columns as a future India CSV (`src/disease/schema.py`). Do not treat Brazil skill as an India result.

## Decision table

| id | URL / DOI | licence | n (claimed) | dates | observed incidence? | go/no-go |
| --- | --- | --- | --- | --- | --- | --- |
| coffee_s1_frontiers | https://doi.org/10.3389/fclim.2026.1733203 | CC BY 4.0 | 44 weeks, 1 nursery | 2018–2019 SMW 22–43 | Yes (DI + severity; Sv not in S1) | **GO lab exploratory / NO-GO Q1** |
| croppest_dss | http://www.icar-crida.res.in:8080/naip/AccessData.jsp | © CRIDA/NAIP All Rights Reserved | 34,472 claimed | UI ~1959–2011 incomplete | Weekly Pest Value (mixed units) | **NO-GO public primary** (letter only; do not scrape) |
| tnau_rice_blast_crops_2024 | https://doi.org/10.3390/crops6040246 | paper CC BY; **data on request** | 3 Tamil Nadu sites, weekly PDI 2015–2023 | 2015–2023 SMW | Yes (IRRI PDI) | **NO-GO until authors share CSV** — strongest Track B *candidate* |
| jam_madurai_blast_2024 | https://doi.org/10.54386/jam.v26i3.2617 | journal terms | pooled 2021–2023 seasons, Madurai | 2021–2023 | Severity % in paper tables, not a weekly panel CSV | **NO-GO extract** |
| aicrip_gall_midge_agronomy_2021 | https://doi.org/10.3390/agronomy12010022 | paper CC BY; **AICRIP on request** | 4 sites, weekly light-trap counts | 2013–2018 | **Insect trap**, not blast PDI | **NO-GO as disease label**; Track B pest-only side series if AICRIP grants |
| aicrip_iirr_pos_pdf | http://aicrip-intranet.in/Documents/AicripSite/POS2020-21.pdf and Production Oriented Survey 2022 PDF | IIRR/AICRIP report | district narrative, not a tidy panel | year snapshots | Qualitative high/low intensity, not weekly PDI | **NO-GO as time-series labels** |
| aicrip_experimental_portal | https://www.icar-iirr.org/index.php/en/services/databases?id=204 | institutional | unknown | unknown | Trial data entry portal, not a public dump | **NO-GO / contact IIRR** |
| data_gov_karnataka_crop_survey | e.g. https://www.data.gov.in/catalog/crop-survey-haveri-district-karnataka-kharif-season-2021-22 | NDSAP / GODL-India | village crop extent | single seasons | **Acreage, not disease** | **NO-GO labels** |
| data_gov_kcc | data.gov.in Kisan Call Centre | GODL-India | millions of calls | 2009– | Call theme counts | **NO-GO primary** (already catalogued) |
| epiclim_zenodo | https://zenodo.org/records/14580510 | open (check record) | 8,985 district-weeks | 2009–2023 | **Human** epidemics | **NO-GO crop disease** |
| zenodo_paddy_images | https://zenodo.org/records/15465369 | check record | image zip ~1.2 GB | undated | Image class (blast/sheath blight) | **NO-GO forecast**; do not treat as incidence |
| figshare_kvk_dhanauri_phenocam | https://figshare.com/articles/dataset/DATASET_Stage-resolved_PhenoCam_and_automated_weather_station_observations_of_rice_KVK_Dhanauri_Indo-Gangetic_Plains/33146684 | figshare terms | daily 13 Jul–4 Oct 2024 | 2024 monsoon | Greenness + AWS, **no disease** | **NO-GO labels**; optional weather overlay later |
| harvard_irri_pest_yield_loss | https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/26291 | Dataverse / IRRI | survey | cross-section | Yield-loss survey, not weekly incidence | **NO-GO time series** |
| rusttracker_cimmyt | https://rusttracker.cimmyt.org/?page_id=305 | CIMMYT tool terms | mapper, not a bulk Indian PDI CSV | multi-year | Wheat rust surveys (global); Ug99 not a Q1 coffee/rice set | **NO-GO this crop lock**; wheat would be a third track |
| plantvillage / plantdoc | GitHub | repo licences | images | undated | Existing symptoms | **NO-GO forecast** (not downloaded) |
| weatherbench2_era5 | https://weatherbench2.readthedocs.io/en/latest/data-guide.html | Copernicus C3S (data); WB2 code Apache-2.0 | global 0.25° | 1959–2023 | Weather **not** a label | **GO covariates** (no CDS login; see extract note) |
| arco_era5 | https://cloud.google.com/storage/docs/public-datasets/era5 | Copernicus C3S via GCS public bucket | global 0.25° hourly | ~1959–2023 | Weather **not** a label | **GO covariates** if `xarray`+GCS work; probe this machine: xarray missing |

## What this does *not* flip

Paper A Q1 disease-forecast remains **NO-GO** (`research/decisions/go_nogo.md`). Fusion as a result remains **NO-GO**. CAPTEX is still not pathogen validation.

## Best next public action (no teacher wait required)

1. Email corresponding authors of **Crops 2024** (Tamil Nadu blast PDI, three sites, 2015–2023) for a CC-BY or research CSV. Do not invent that table.
2. If they refuse, stay on coffee S1 exploratory + Module A methods.
3. Do not concatenate any future rice table with coffee S1.

## WeatherBench / ARCO (docs only on this machine)

Exact extract commands: `research/data/arco_era5_extract.md`. Local probe (`python -m src.weather.arco_era5_probe`) failed because **xarray is not installed**. No terabyte download was attempted. No CDS account used.
