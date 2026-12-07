"""Tiny ARCO-ERA5 / WeatherBench probe. No CDS login. Do not download terabytes."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ARCO_ZARR = "gs://gcp-public-data-arco-era5/ar/full_37-1h-0p25deg-chunk-1.zarr-v3"
WB2_ZARR = (
    "gs://weatherbench2/datasets/era5/"
    "1959-2023_01_10-wb13-6h-1440x721_with_derived_variables.zarr"
)
# Karnataka bbox, 0.25° cells only; coffee S1 is inside this box but not a label.
KARNATAKA = {"lat_max": 18.5, "lat_min": 11.5, "lon_min": 74.0, "lon_max": 78.5}
VARS = (
    "10m_u_component_of_wind",
    "10m_v_component_of_wind",
    "2m_temperature",
    "2m_dewpoint_temperature",
    "total_precipitation",
)


def probe(store: str, time_start: str, time_stop: str) -> dict:
    try:
        import xarray as xr
    except ImportError:
        return {
            "ok": False,
            "reason": "xarray_not_installed",
            "store": store,
            "cds_login": False,
        }
    from .aiohttp_dns import patch_threaded_resolver
    from .era5_extract import horizontal_chunk_cells

    patch_threaded_resolver()
    try:
        import fsspec

        http = store.replace("gs://", "https://storage.googleapis.com/")
        ds = xr.open_zarr(fsspec.get_mapper(http), consolidated=True)
    except Exception as exc:  # network / gcsfs / path
        return {
            "ok": False,
            "reason": type(exc).__name__ + ": " + str(exc)[:240],
            "store": store,
            "cds_login": False,
        }
    present = [name for name in VARS if name in ds.data_vars]
    lat_name = "latitude" if "latitude" in ds.coords else "lat"
    lon_name = "longitude" if "longitude" in ds.coords else "lon"
    chunk_cells = horizontal_chunk_cells(ds, present[0]) if present else 0
    subset = ds[present].sel(
        {
            lat_name: slice(KARNATAKA["lat_max"], KARNATAKA["lat_min"]),
            lon_name: slice(KARNATAKA["lon_min"], KARNATAKA["lon_max"]),
            "time": slice(time_start, time_stop),
        }
    )
    n_lat = int(subset.sizes.get(lat_name, 0))
    n_lon = int(subset.sizes.get(lon_name, 0))
    n_time = int(subset.sizes.get("time", 0))
    sample = None
    if n_time and n_lat and n_lon and present:
        point = subset.isel({lat_name: 0, lon_name: 0, "time": 0})
        try:
            loaded = {name: float(point[name].compute().values) for name in present[:2]}
            sample = loaded
        except Exception as exc:
            return {
                "ok": False,
                "reason": "compute_failed: " + str(exc)[:240],
                "store": store,
                "n_lat": n_lat,
                "n_lon": n_lon,
                "n_time": n_time,
                "variables_present": present,
                "cds_login": False,
            }
    return {
        "ok": True,
        "store": store,
        "cds_login": False,
        "variables_requested": list(VARS),
        "variables_present": present,
        "n_lat": n_lat,
        "n_lon": n_lon,
        "n_time": n_time,
        "approx_cells": n_lat * n_lon * n_time,
        "horizontal_chunk_cells": chunk_cells,
        "sample_first_cell": sample,
        "licence_note": (
            "ERA5 remains Copernicus C3S product; attribute "
            "'Contains modified Copernicus Climate Change Service information'."
        ),
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--store", choices=("arco", "weatherbench2"), default="arco")
    parser.add_argument("--start", default="2018-06-01T00:00:00")
    parser.add_argument("--stop", default="2018-06-01T00:00:00")
    parser.add_argument(
        "--out",
        type=Path,
        default=ROOT / "research" / "data" / "arco_era5_probe.json",
    )
    args = parser.parse_args(argv)
    store = ARCO_ZARR if args.store == "arco" else WB2_ZARR
    payload = probe(store, args.start, args.stop)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(json.dumps(payload, indent=2))
    return 0 if payload.get("ok") else 2


if __name__ == "__main__":
    raise SystemExit(main())
