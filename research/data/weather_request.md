# Weather and HYSPLIT — teacher request pack

**Date:** 2026-10-17  
**Status:** no Copernicus CDS, IMD, or HYSPLIT accounts in this lab yet. Public-only until granted.

## ERA5 (Copernicus CDS)

Dataset: https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels  

Request hourly (or hourly aggregated to survey weeks) for the study bbox and years:

- `10m_u_component_of_wind`
- `10m_v_component_of_wind`
- `2m_temperature`
- `2m_dewpoint_temperature`
- `total_precipitation`
- `boundary_layer_height`

Limitation to state in the paper: ~0.25° grid (~25 km). Western Ghats / nursery microclimate will be smoothed. Compare to IMD when overlapping.

## IMD

https://mausam.imd.gov.in/ — station observations and/or gridded rainfall for the locked crop sites. Access is often request-based; do not assume free bulk historical dumps.

## HYSPLIT

https://www.arl.noaa.gov/hysplit/ — register, install, and run the **same CAPTEX Release 2 receptors/times** as the puff proxy. Until then `src/transport/hysplit.py` must exit with `HYSPLIT_NOT_AVAILABLE`.

## Letter (send as-is)

Subject: Request for ERA5 CDS, IMD station overlap, and HYSPLIT access for a student AIML study (PhytoGuard)

We are compiling a reproducible early-warning study that separates atmospheric transport validation (NOAA CAPTEX tracer, not pathogens) from Indian crop-disease forecasting. We do not yet have labelled multi-site disease series. We request: (1) a Copernicus CDS account for ERA5 single levels listed above; (2) IMD station or gridded rainfall for candidate sites after crop lock; (3) permission to run HYSPLIT for CAPTEX comparison. We will not present reanalysis as farm-scale weather or tracer skill as infection skill.
