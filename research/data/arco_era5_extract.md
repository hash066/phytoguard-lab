# ARCO-ERA5 / WeatherBench 2 extract (no CDS login)

**Date:** 2026-10-17 (updated same day, Phase 3 BUILD)  
**Accounts:** none. Do not use the Copernicus CDS API.  
**This machine:** xarray/zarr/gcsfs installed. `gs://` via gcsfs still hits Windows **aiodns** (`ClientConnectorDNSError: Could not contact DNS servers` → zarr `KeyError: '.zmetadata'`). **urllib and aiohttp ThreadedResolver work.** Use HTTPS `storage.googleapis.com` after `patch_threaded_resolver()`.

ERA5 remains a **Copernicus C3S** product even when mirrored on GCS. Attribute: *Contains modified Copernicus Climate Change Service information [year]*. Check the LICENSE object in each bucket before a paper.

Weather is **not** a disease label. Karnataka bbox does not lock coffee as Q1 crop.

## Stores (anonymous GCS)

ARCO analysis-ready (hourly, 0.25°, token `anon`):

```text
gs://gcp-public-data-arco-era5/ar/full_37-1h-0p25deg-chunk-1.zarr-v3
```

Docs: https://cloud.google.com/storage/docs/public-datasets/era5 and https://github.com/google-research/arco-era5

WeatherBench 2 6-hourly 0.25° (smaller chunks for a prototype):

```text
gs://weatherbench2/datasets/era5/1959-2023_01_10-wb13-6h-1440x721_with_derived_variables.zarr
```

Hourly 37-level WB2 (do **not** pull the full cube):

```text
gs://weatherbench2/datasets/era5/1959-2023_01_10-full_37-1h-0p25deg-chunk-1.zarr
```

Docs: https://weatherbench2.readthedocs.io/en/latest/data-guide.html

## Exact Python (tiny Karnataka prototype — one hour)

Install only if you accept the extra stack: `pip install xarray zarr gcsfs dask`

```python
import xarray as xr

store = "gs://gcp-public-data-arco-era5/ar/full_37-1h-0p25deg-chunk-1.zarr-v3"
ds = xr.open_zarr(store, chunks={"time": 1}, storage_options={"token": "anon"})
vars_ = [
    "10m_u_component_of_wind",
    "10m_v_component_of_wind",
    "2m_temperature",
    "2m_dewpoint_temperature",
    "total_precipitation",
]
# latitude in ARCO/WB2 is typically north→south
ka = ds[vars_].sel(
    latitude=slice(18.5, 11.5),
    longitude=slice(74.0, 78.5),
    time=slice("2018-06-01T00:00:00", "2018-06-01T00:00:00"),
)
ka.to_netcdf("data/raw/weather/ka_era5_20180601T00_prototype.nc")
```

Lab wrapper (same bbox, one hour; writes `research/data/arco_era5_probe.json`):

```text
python -m src.weather.arco_era5_probe --store arco --start 2018-06-01T00:00:00 --stop 2018-06-01T00:00:00
```

Use `--store weatherbench2` for the 6-hourly WB2 cube (variable names should match).

## Store that is actually small enough (Phase 3)

0.25° WB2/ARCO arrays are chunked **`(1, 721, 1440)`** (full globe per time). A “point” still downloads ~4 MB/variable/step. **Refused** for 2018–2019 windows (`src.weather.era5_extract.refuse_if_too_heavy`).

Usable anonymous cube (6-hourly, ~1.5°, chunks `(8, 240, 121)`):

```text
https://storage.googleapis.com/weatherbench2/datasets/era5/1959-2023_01_10-6h-240x121_equiangular_with_poles_conservative.zarr
```

Commands (no CDS):

```text
python -m src.weather.era5_extract --site balehonnur --store wb2_1p5
python -m src.weather.era5_extract --site captex --store wb2_1p5
python -m src.weather.era5_vs_s1
python -m src.transport.captex_meteo
```

Interim NetCDF/CSV under `data/interim/` is gitignored. Small weekly join: `research/data/era5_vs_s1_weekly.csv` (Copernicus attribution in the header; incidence omitted).

cfgrib/eccodes is **not** installed (CDS GRIB later). Precipitation name on this cube is `total_precipitation_6hr` (meters → mm ×1000).

## What not to do

- Do not `gsutil -m cp` the whole bucket (terabytes).
- Do not treat 0.25° cells as nursery microclimate (Western Ghats caveat unchanged).
- Do not join this extract to coffee incidence and rice blast in one table.
- Do not skip Copernicus attribution because Google hosted the bytes.
