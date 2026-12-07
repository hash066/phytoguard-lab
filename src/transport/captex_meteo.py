"""CAPTEX ordered-holdout: constant 60° vs ERA5-steered winds. Not HYSPLIT."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from src.weather.era5_extract import CAPTEX_DAYTON, INTERIM, ROOT, extract_or_stub, extract_site

from .captex_diagnosis import _json_safe, _metrics, ordered_split
from .captex_eval import DEFAULT_FILE, RELEASE, SOURCE_LAT, SOURCE_LON, _fit_scale, load_captex
from . import meteo_wind

CONSTANT_BEARING = 60.0


def _apply_features(y, feat, scale):
    log_pred = np.clip(np.asarray(feat, dtype=float) * float(scale), 0, None)
    conc = np.expm1(log_pred)
    return _metrics(y, conc, log_pred)


def _fit_speed_growth(train, kind: str, bearing: float = CONSTANT_BEARING) -> dict:
    east = train["east_km"].to_numpy()
    north = train["north_km"].to_numpy()
    hours = train["hours"].to_numpy()
    log_y = np.log1p(train["measured"].to_numpy())
    best = {"rmse": np.inf}
    speeds = range(10, 101, 10)
    growths = (4,) if kind == "wind_vector" else (2, 4, 6, 8)
    for speed in speeds:
        for growth in growths:
            feat = meteo_wind.constant_features(east, north, hours, bearing, speed, growth, kind)
            scale = _fit_scale(feat, log_y)
            err = float(np.sqrt(np.mean((log_y - feat * scale) ** 2)))
            if err < best["rmse"]:
                best = {"rmse": err, "bearing": bearing, "speed": speed, "growth": growth, "scale": scale}
    return best


def attach_meteo(frame: pd.DataFrame, wind: pd.DataFrame) -> pd.DataFrame:
    sample_times = pd.to_datetime(frame["time"], utc=True)
    uv = meteo_wind.interpolate_uv_at_source(wind, sample_times, SOURCE_LAT, SOURCE_LON)
    out = frame.copy()
    out["era5_u10"] = uv["u10"].to_numpy()
    out["era5_v10"] = uv["v10"].to_numpy()
    out["era5_bearing_deg"] = uv["bearing_deg"].to_numpy()
    out["era5_speed_kmh"] = uv["speed_kmh"].to_numpy()
    hours_grid = np.arange(0.0, float(frame["hours"].max()) + 1.0, 1.0)
    traj = meteo_wind.integrate_source_trajectory(
        wind, RELEASE, hours_grid, SOURCE_LAT, SOURCE_LON
    )
    ce, cn = meteo_wind.lookup_centers(traj, out["hours"].to_numpy())
    out["traj_east_km"] = ce
    out["traj_north_km"] = cn
    return out


def evaluate(captex_path: Path, wind: pd.DataFrame, wind_meta: dict) -> dict:
    frame = attach_meteo(load_captex(captex_path), wind)
    train, test = ordered_split(frame)
    y_test = test["measured"].to_numpy()

    const_puff = _fit_speed_growth(train, "puff")
    const_wind = _fit_speed_growth(train, "wind_vector")

    def const_holdout(fit, kind):
        feat = meteo_wind.constant_features(
            test["east_km"], test["north_km"], test["hours"],
            fit["bearing"], fit["speed"], fit["growth"], kind,
        )
        metrics = _apply_features(y_test, feat, fit["scale"])
        metrics["parameters"] = {k: fit[k] for k in ("bearing", "speed", "growth", "scale")}
        return metrics

    def varying_holdout(kind: str):
        east, north, hours = train["east_km"].to_numpy(), train["north_km"].to_numpy(), train["hours"].to_numpy()
        log_y = np.log1p(train["measured"].to_numpy())
        if kind == "wind_vector":
            feat_tr = meteo_wind.score_time_varying(
                east, north, hours, train["era5_bearing_deg"], train["era5_speed_kmh"]
            )
        else:
            feat_tr = meteo_wind.puff_time_varying(
                east, north, hours, train["era5_bearing_deg"], train["era5_speed_kmh"], 4.0
            )
        scale = _fit_scale(feat_tr, log_y)
        if kind == "wind_vector":
            feat_te = meteo_wind.score_time_varying(
                test["east_km"], test["north_km"], test["hours"],
                test["era5_bearing_deg"], test["era5_speed_kmh"],
            )
        else:
            feat_te = meteo_wind.puff_time_varying(
                test["east_km"], test["north_km"], test["hours"],
                test["era5_bearing_deg"], test["era5_speed_kmh"], 4.0,
            )
        metrics = _apply_features(y_test, feat_te, scale)
        metrics["parameters"] = {"scale": scale, "bearing": "era5_time_varying", "speed": "era5_time_varying"}
        return metrics

    feat_traj_tr = meteo_wind.trajectory_puff(
        train["east_km"], train["north_km"], train["traj_east_km"], train["traj_north_km"], train["hours"]
    )
    scale_traj = _fit_scale(feat_traj_tr, np.log1p(train["measured"].to_numpy()))
    feat_traj_te = meteo_wind.trajectory_puff(
        test["east_km"], test["north_km"], test["traj_east_km"], test["traj_north_km"], test["hours"]
    )
    traj_metrics = _apply_features(y_test, feat_traj_te, scale_traj)
    traj_metrics["parameters"] = {"scale": scale_traj, "advection": "euler_source_uv"}

    const_puff_m = const_holdout(const_puff, "puff")
    vary_puff_m = varying_holdout("puff")
    const_wind_m = const_holdout(const_wind, "wind_vector")
    vary_wind_m = varying_holdout("wind_vector")

    def improved(a, b):
        ca, cb = a.get("correlation_log"), b.get("correlation_log")
        if ca is None or cb is None or (isinstance(ca, float) and np.isnan(ca)):
            return None
        return bool(cb > ca)

    return {
        "dataset": "CAPTEX Release 2",
        "biological_validity": "inert_tracer_not_pathogen",
        "hysplit": "HYSPLIT_NOT_AVAILABLE",
        "q1_claim": False,
        "constant_bearing_deg": CONSTANT_BEARING,
        "split": "ordered_rows_70_30",
        "n_train": int(len(train)),
        "n_holdout": int(len(test)),
        "wind_source": wind_meta,
        "mean_era5_bearing_holdout_deg": float(test["era5_bearing_deg"].mean()),
        "mean_era5_speed_holdout_kmh": float(test["era5_speed_kmh"].mean()),
        "constant_60_puff": const_puff_m,
        "meteo_time_varying_puff": vary_puff_m,
        "constant_60_wind_vector": const_wind_m,
        "meteo_time_varying_wind_vector": vary_wind_m,
        "meteo_euler_trajectory_puff": traj_metrics,
        "ordered_holdout_corr_improves": {
            "puff_time_varying_vs_constant_60": improved(const_puff_m, vary_puff_m),
            "wind_vector_time_varying_vs_constant_60": improved(const_wind_m, vary_wind_m),
            "trajectory_puff_vs_constant_60": improved(const_puff_m, traj_metrics),
        },
        "limitations": [
            "Not HYSPLIT. Source-cell u/v only (no vertical motion, no mixing height).",
            "WeatherBench2 6-hourly ~1.5° winds if extract succeeded; stub if not.",
            "Ordered holdout remains a late-time split; meteorology cannot invent HYSPLIT.",
            "CAPTEX skill is not Indian crop-disease skill.",
        ],
    }


def load_wind(allow_stub: bool) -> tuple[pd.DataFrame, dict]:
    cached = INTERIM / "era5_captex_6h.csv"
    meta_path = INTERIM / "era5_captex_6h.csv.meta.json"
    if not meta_path.exists():
        meta_path = INTERIM / "era5_captex_6h.meta.json"
    if cached.exists() and meta_path.exists():
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        return pd.read_csv(cached), meta
    if allow_stub:
        return extract_or_stub(CAPTEX_DAYTON, needed=("u10", "v10"))
    frame, meta = extract_site(CAPTEX_DAYTON, needed=("u10", "v10"))
    return frame, meta


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", type=Path, default=DEFAULT_FILE)
    parser.add_argument("--allow-stub", action="store_true")
    parser.add_argument(
        "--out",
        type=Path,
        default=ROOT / "research" / "transport" / "captex_meteo_baseline.json",
    )
    args = parser.parse_args(argv)
    try:
        wind, wind_meta = load_wind(allow_stub=args.allow_stub)
    except Exception as exc:
        wind, wind_meta = extract_or_stub(CAPTEX_DAYTON, needed=("u10", "v10"))
        wind_meta["reason"] = f"{type(exc).__name__}: {str(exc)[:500]}"
        wind_meta["ok"] = False
        wind_meta["stub"] = True
    payload = _json_safe(evaluate(args.file, wind, wind_meta))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
