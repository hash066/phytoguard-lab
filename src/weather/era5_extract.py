"""Small-bbox ERA5 extract from public WeatherBench 2 HTTP (no CDS login).

Do not open the 0.25° WB2/ARCO cubes for long windows: those arrays are chunked
as (1, 721, 1440) so a 'point' still pulls the globe each step.

Default store is the 1.5° 6-hourly 240x121 cube (chunks 8 x globe). Weather is
not a disease label. Do not join coffee S1 to a rice table.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from .aiohttp_dns import patch_threaded_resolver
from .thermo import rh_percent_from_kelvin
from .weeks import S1_WEEKS, assign_iso_year_week, s1_week_index

ROOT = Path(__file__).resolve().parents[2]
INTERIM = ROOT / "data" / "interim"
S1_PATH = ROOT / "data" / "raw" / "coffee" / "table_s1.csv"

WB2_1P5_HTTP = (
    "https://storage.googleapis.com/weatherbench2/datasets/era5/"
    "1959-2023_01_10-6h-240x121_equiangular_with_poles_conservative.zarr"
)
WB2_0P25_HTTP = (
    "https://storage.googleapis.com/weatherbench2/datasets/era5/"
    "1959-2023_01_10-wb13-6h-1440x721_with_derived_variables.zarr"
)
ARCO_0P25_HTTP = (
    "https://storage.googleapis.com/gcp-public-data-arco-era5/ar/"
    "full_37-1h-0p25deg-chunk-1.zarr-v3"
)

MAX_HORIZONTAL_CHUNK = 240 * 121  # refuse 0.25° global chunks for long pulls

CANONICAL_VARS = {
    "t2m": ("2m_temperature", "t2m"),
    "d2m": ("2m_dewpoint_temperature", "d2m"),
    "u10": ("10m_u_component_of_wind", "u10"),
    "v10": ("10m_v_component_of_wind", "v10"),
    "tp": ("total_precipitation_6hr", "total_precipitation", "tp"),
}

BALEHONNUR = {
    "name": "ccri_balehonnur",
    "lat": 13.22,
    "lon": 75.28,
    "start": "2018-05-01",
    "stop": "2019-10-31",
    "kind": "point",
}
CAPTEX_DAYTON = {
    "name": "captex_dayton",
    "lat": 39.90,
    "lon": -84.22,
    "start": "1983-09-25",
    "stop": "1983-09-28",
    "kind": "bbox",
    "lat_min": 36.0,
    "lat_max": 46.0,
    "lon_min": -95.0,
    "lon_max": -65.0,
}

LICENCE = (
    "Contains modified Copernicus Climate Change Service information [2026]. "
    "ERA5 remains a C3S product; WeatherBench 2 / ARCO is a redistribution. "
    "Weather is not a disease label."
)


def lon_to_0360(lon: float) -> float:
    return float(lon) % 360.0


def _lat_lon_names(ds):
    lat = "latitude" if "latitude" in ds.coords else "lat"
    lon = "longitude" if "longitude" in ds.coords else "lon"
    return lat, lon


def _map_vars(ds, needed=("t2m", "d2m", "u10", "v10", "tp")) -> dict[str, str]:
    found = {}
    for canon, aliases in CANONICAL_VARS.items():
        if canon not in needed:
            continue
        for name in aliases:
            if name in ds.data_vars:
                found[canon] = name
                break
    return found


def horizontal_chunk_cells(ds, var_name: str) -> int:
    chunks = ds[var_name].encoding.get("chunks")
    if not chunks or len(chunks) < 3:
        data = getattr(ds[var_name], "data", None)
        chunks = getattr(data, "chunksize", None) or getattr(data, "chunks", None)
    if not chunks:
        return 0
    if isinstance(chunks[0], tuple):
        return int(chunks[-2][0] * chunks[-1][0])
    return int(chunks[-2] * chunks[-1])


def open_http_zarr(url: str):
    patch_threaded_resolver()
    import fsspec
    import xarray as xr

    return xr.open_zarr(fsspec.get_mapper(url), consolidated=True)


def refuse_if_too_heavy(ds, var_name: str, n_time: int) -> str | None:
    cells = horizontal_chunk_cells(ds, var_name)
    if cells > MAX_HORIZONTAL_CHUNK and n_time > 48:
        return (
            f"refused_global_0p25_chunks: horizontal_chunk_cells={cells} "
            f"n_time={n_time}. Use the 1.5° 240x121 store or CDS point extract."
        )
    return None


def _sel_lat_slice(ds, lat_name, lat_max, lat_min):
    first = float(ds[lat_name].values[0])
    last = float(ds[lat_name].values[-1])
    if first > last:
        return ds.sel({lat_name: slice(lat_max, lat_min)})
    return ds.sel({lat_name: slice(lat_min, lat_max)})


def extract_site(site: dict, url: str = WB2_1P5_HTTP, needed=None) -> tuple[pd.DataFrame, dict]:
    needed = tuple(needed or ("t2m", "d2m", "u10", "v10", "tp"))
    ds = open_http_zarr(url)
    mapped = _map_vars(ds, needed)
    missing = [k for k in needed if k not in mapped]
    if missing:
        raise KeyError(f"variables_missing:{missing}; present={list(ds.data_vars)[:20]}")
    any_var = mapped[needed[0]]
    time_index = ds.time.sel(time=slice(site["start"], site["stop"]))
    n_time = int(time_index.size)
    heavy = refuse_if_too_heavy(ds, any_var, n_time)
    if heavy:
        raise RuntimeError(heavy)

    lat_name, lon_name = _lat_lon_names(ds)
    subset = ds[list(mapped.values())].sel(time=slice(site["start"], site["stop"]))
    if site["kind"] == "point":
        subset = subset.sel(
            {lat_name: site["lat"], lon_name: lon_to_0360(site["lon"])},
            method="nearest",
        )
    else:
        lon0, lon1 = lon_to_0360(site["lon_min"]), lon_to_0360(site["lon_max"])
        subset = _sel_lat_slice(subset, lat_name, site["lat_max"], site["lat_min"])
        if lon0 <= lon1:
            subset = subset.sel({lon_name: slice(lon0, lon1)})
        else:
            subset = subset.sel({lon_name: slice(lon0, 360)})

    loaded = subset.load()
    rename = {v: k for k, v in mapped.items()}
    loaded = loaded.rename(rename)
    frame = loaded.to_dataframe().reset_index()
    frame = frame.rename(columns={lat_name: "lat", lon_name: "lon"})
    if "t2m" in frame:
        frame["t2m_c"] = frame["t2m"] - 273.15
    if "d2m" in frame:
        frame["d2m_c"] = frame["d2m"] - 273.15
        if "t2m" in frame:
            frame["rh_pct"] = rh_percent_from_kelvin(frame["t2m"], frame["d2m"])
    if "tp" in frame:
        # WB2 total_precipitation_* is meters for the accumulation window.
        frame["tp_mm"] = frame["tp"] * 1000.0
    meta = {
        "ok": True,
        "site": site["name"],
        "store": url,
        "cds_login": False,
        "n_rows": int(len(frame)),
        "n_time": n_time,
        "variables": mapped,
        "grid_note": "WeatherBench2 6-hourly ~1.5° (240x121); not nursery microclimate.",
        "licence": LICENCE,
        "dns_patch": "aiohttp_threaded_resolver",
        "d2m_finite_frac": (
            float(np.isfinite(frame["d2m"]).mean()) if "d2m" in frame else None
        ),
    }
    return frame, meta


def stub_point_hourly(site: dict, freq: str = "6h") -> tuple[pd.DataFrame, dict]:
    """Deterministic local stub when GCS/xarray cannot fetch. Not Copernicus."""
    times = pd.date_range(site["start"], site["stop"], freq=freq, tz="UTC")
    hours = (times.view("int64") // 10**9) / 3600.0
    lat, lon = site["lat"], lon_to_0360(site["lon"])
    doy = times.dayofyear.to_numpy()
    t2m = 273.15 + 24.0 + 4.0 * np.sin(2 * np.pi * (doy - 180) / 365.0)
    d2m = t2m - 4.0 - 2.0 * np.cos(2 * np.pi * hours / 24.0)
    u10 = 2.0 * np.sin(2 * np.pi * hours / (24.0 * 3.0))
    v10 = 3.0 * np.cos(2 * np.pi * hours / (24.0 * 4.0))
    tp = np.clip(0.002 * np.sin(2 * np.pi * (doy - 150) / 365.0) ** 2, 0, None)
    frame = pd.DataFrame(
        {
            "time": times.tz_convert(None),
            "lat": lat,
            "lon": lon,
            "t2m": t2m,
            "d2m": d2m,
            "u10": u10,
            "v10": v10,
            "tp": tp,
        }
    )
    frame["rh_pct"] = rh_percent_from_kelvin(frame["t2m"], frame["d2m"])
    frame["t2m_c"] = frame["t2m"] - 273.15
    frame["d2m_c"] = frame["d2m"] - 273.15
    frame["tp_mm"] = frame["tp"] * 1000.0
    meta = {
        "ok": False,
        "stub": True,
        "site": site["name"],
        "reason": "local_stub_not_copernicus",
        "n_rows": int(len(frame)),
        "licence": "stub_not_era5",
    }
    return frame, meta


def extract_or_stub(site: dict, url: str = WB2_1P5_HTTP, needed=None) -> tuple[pd.DataFrame, dict]:
    try:
        return extract_site(site, url=url, needed=needed)
    except Exception as exc:
        frame, meta = stub_point_hourly(site)
        meta["ok"] = False
        meta["stub"] = True
        meta["reason"] = f"{type(exc).__name__}: {str(exc)[:500]}"
        meta["store_attempted"] = url
        meta["cds_login"] = False
        return frame, meta


def weekly_s1_features(hourly: pd.DataFrame, s1_path: Path = S1_PATH) -> pd.DataFrame:
    """Aggregate 6-hourly/hourly ERA5 to S1 ISO weeks. Does not use incidence."""
    weeks = s1_week_index(s1_path)
    work = hourly.copy()
    work["time"] = pd.to_datetime(work["time"], utc=True)
    iso = assign_iso_year_week(work["time"])
    work = pd.concat([work.reset_index(drop=True), iso], axis=1)
    work["date"] = work["time"].dt.floor("D")
    if "rh_pct" not in work.columns:
        work["rh_pct"] = np.nan
    daily = (
        work.groupby(["iso_year", "iso_week", "date"], as_index=False)
        .agg(
            tmin_c=("t2m_c", "min"),
            tmax_c=("t2m_c", "max"),
            tmean_c=("t2m_c", "mean"),
            rh_mean=("rh_pct", "mean"),
            rh_max=("rh_pct", "max"),
            rh_min=("rh_pct", "min"),
            tp_mm=("tp_mm", "sum"),
            u10=("u10", "mean"),
            v10=("v10", "mean"),
        )
    )
    weekly = (
        daily.groupby(["iso_year", "iso_week"], as_index=False)
        .agg(
            era5_tmin_c=("tmin_c", "mean"),
            era5_tmax_c=("tmax_c", "mean"),
            era5_tmean_c=("tmean_c", "mean"),
            era5_rh_mean=("rh_mean", "mean"),
            era5_rh_max=("rh_max", "mean"),
            era5_rh_min=("rh_min", "mean"),
            era5_tp_mm=("tp_mm", "sum"),
            era5_u10=("u10", "mean"),
            era5_v10=("v10", "mean"),
            n_days=("date", "nunique"),
        )
    )
    morning = work[work["time"].dt.hour.isin((0, 6))].groupby(
        ["iso_year", "iso_week"], as_index=False
    )["rh_pct"].mean().rename(columns={"rh_pct": "era5_rh_00_06utc"})
    evening = work[work["time"].dt.hour.isin((12, 18))].groupby(
        ["iso_year", "iso_week"], as_index=False
    )["rh_pct"].mean().rename(columns={"rh_pct": "era5_rh_12_18utc"})
    weekly = weekly.merge(morning, on=["iso_year", "iso_week"], how="left")
    weekly = weekly.merge(evening, on=["iso_year", "iso_week"], how="left")
    s1 = weeks.rename(columns={"year": "iso_year", "standard_week": "iso_week"})
    out = s1.merge(weekly, on=["iso_year", "iso_week"], how="left")
    return out


def write_extract(frame: pd.DataFrame, meta: dict, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(dest, index=False)
    dest.with_name(dest.name + ".meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--site", choices=("balehonnur", "captex", "both"), default="both")
    parser.add_argument("--store", default="wb2_1p5")
    parser.add_argument("--allow-stub", action="store_true")
    args = parser.parse_args(argv)
    url = {
        "wb2_1p5": WB2_1P5_HTTP,
        "wb2_0p25": WB2_0P25_HTTP,
        "arco": ARCO_0P25_HTTP,
    }[args.store]
    INTERIM.mkdir(parents=True, exist_ok=True)
    jobs = []
    if args.site in ("balehonnur", "both"):
        jobs.append((BALEHONNUR, INTERIM / "era5_balehonnur_6h.csv", ("t2m", "d2m", "u10", "v10", "tp")))
    if args.site in ("captex", "both"):
        jobs.append((CAPTEX_DAYTON, INTERIM / "era5_captex_6h.csv", ("u10", "v10")))

    summary = []
    exit_ok = True
    for site, dest, needed in jobs:
        if args.allow_stub:
            frame, meta = extract_or_stub(site, url=url, needed=needed)
        else:
            try:
                frame, meta = extract_site(site, url=url, needed=needed)
            except Exception as exc:
                meta = {
                    "ok": False,
                    "site": site["name"],
                    "reason": f"{type(exc).__name__}: {str(exc)[:500]}",
                    "store": url,
                    "cds_login": False,
                }
                frame = pd.DataFrame()
        if frame.empty:
            exit_ok = False
        else:
            write_extract(frame, meta, dest)
            if site["name"] == "ccri_balehonnur" and meta.get("ok"):
                weekly = weekly_s1_features(frame)
                weekly_path = INTERIM / "era5_s1_weekly.csv"
                weekly.to_csv(weekly_path, index=False)
                meta["weekly_rows"] = int(len(weekly))
                write_extract(frame, meta, dest)
        summary.append(meta)
        if not meta.get("ok"):
            exit_ok = False

    status_path = ROOT / "research" / "data" / "era5_extract_status.json"
    status_path.parent.mkdir(parents=True, exist_ok=True)
    status_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0 if exit_ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
