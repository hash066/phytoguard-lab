"""Phase 2 CAPTEX diagnostics: why constant-bearing puff/wind-vector fail.

No HYSPLIT. No invented meteorology. Inert tracer only.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from . import gaussian_puff, wind_vector
from .captex_eval import DEFAULT_FILE, ROOT, _search, load_captex
from .metrics import fac2, fractional_bias, log1p_rmse, mae, nmse, pearson

DETECT_EPS = 1e-12
HOUR_BINS = (0.0, 12.0, 24.0, 36.0, 72.0)


def _metrics(y: np.ndarray, conc: np.ndarray, log_pred: np.ndarray) -> dict:
    detect = y > DETECT_EPS
    pred_pos = conc > DETECT_EPS
    n_detect = int(detect.sum())
    n_pred_pos = int(pred_pos.sum())
    both = detect & pred_pos
    out = {
        "n": int(len(y)),
        "n_detect": n_detect,
        "n_pred_positive": n_pred_pos,
        "n_both_positive": int(both.sum()),
        "zero_obs_frac": float(np.mean(~detect)),
        "zero_pred_frac": float(np.mean(~pred_pos)),
        "correlation_log": pearson(np.log1p(y), log_pred),
        "rmse_log": log1p_rmse(y, conc),
        "mae": mae(y, conc),
        "fac2_detects": fac2(y, conc),
        "fb": fractional_bias(y, conc),
        "nmse": nmse(y, conc),
    }
    if n_detect >= 2:
        out["correlation_log_detects_only"] = pearson(
            np.log1p(y[detect]), log_pred[detect]
        )
        out["rmse_log_detects_only"] = log1p_rmse(y[detect], conc[detect])
        out["mae_detects_only"] = mae(y[detect], conc[detect])
    else:
        out["correlation_log_detects_only"] = float("nan")
        out["rmse_log_detects_only"] = float("nan")
        out["mae_detects_only"] = float("nan")
    return out


def _apply(split: pd.DataFrame, fit: dict, kind: str) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    east = split["east_km"].to_numpy()
    north = split["north_km"].to_numpy()
    hours = split["hours"].to_numpy()
    if kind == "puff":
        feat = gaussian_puff.footprint(east, north, hours, fit["bearing"], fit["speed"], fit["growth"])
    elif kind == "wind_vector":
        feat = wind_vector.score(east, north, hours, fit["bearing"], fit["speed"])
    else:
        raise ValueError(kind)
    log_pred = np.clip(feat * fit["scale"], 0, None)
    conc = np.expm1(log_pred)
    y = split["measured"].to_numpy()
    return y, conc, log_pred


def _eval_kind(train: pd.DataFrame, test: pd.DataFrame, kind: str) -> dict:
    fit = _search(train, kind)
    y, conc, log_pred = _apply(test, fit, kind)
    payload = _metrics(y, conc, log_pred)
    payload["parameters"] = {k: fit[k] for k in ("bearing", "speed", "growth", "scale")}
    return payload


def zero_baseline(test: pd.DataFrame) -> dict:
    y = test["measured"].to_numpy()
    conc = np.zeros(len(y))
    return _metrics(y, conc, np.zeros(len(y)))


def persistence_by_station(train: pd.DataFrame, test: pd.DataFrame) -> dict:
    """Last train observation at the same station; missing stations map to 0."""
    last = train.sort_values("time").groupby("station")["measured"].last()
    conc = test["station"].map(last).fillna(0.0).to_numpy(dtype=float)
    y = test["measured"].to_numpy()
    return _metrics(y, conc, np.log1p(conc))


def train_mean_baseline(train: pd.DataFrame, test: pd.DataFrame) -> dict:
    mean = float(train["measured"].mean())
    conc = np.full(len(test), mean)
    y = test["measured"].to_numpy()
    return _metrics(y, conc, np.log1p(conc))


def ordered_split(frame: pd.DataFrame, frac: float = 0.7) -> tuple[pd.DataFrame, pd.DataFrame]:
    cut = int(len(frame) * frac)
    return frame.iloc[:cut].copy(), frame.iloc[cut:].copy()


def spatial_station_split(frame: pd.DataFrame, frac: float = 0.7) -> tuple[pd.DataFrame, pd.DataFrame]:
    stations = sorted(frame["station"].unique())
    cut = max(1, int(len(stations) * frac))
    train_st = set(stations[:cut])
    train = frame[frame["station"].isin(train_st)].copy()
    test = frame[~frame["station"].isin(train_st)].copy()
    return train, test


def east_west_split(frame: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    mid = float(frame["lon"].median())
    west = frame[frame["lon"] <= mid].copy()
    east = frame[frame["lon"] > mid].copy()
    return west, east


def hour_bin_table(frame: pd.DataFrame, puff_fit: dict, wind_fit: dict) -> list[dict]:
    rows = []
    hours = frame["hours"].to_numpy()
    for lo, hi in zip(HOUR_BINS[:-1], HOUR_BINS[1:]):
        mask = (hours >= lo) & (hours < hi)
        if not mask.any():
            continue
        split = frame.loc[mask]
        y, conc_p, log_p = _apply(split, puff_fit, "puff")
        _, conc_w, log_w = _apply(split, wind_fit, "wind_vector")
        puff_m = _metrics(y, conc_p, log_p)
        wind_m = _metrics(y, conc_w, log_w)
        zero_m = zero_baseline(split)
        rows.append(
            {
                "hours_lo": lo,
                "hours_hi": hi,
                "n": puff_m["n"],
                "n_detect": puff_m["n_detect"],
                "zero_obs_frac": puff_m["zero_obs_frac"],
                "puff_rmse_log": puff_m["rmse_log"],
                "puff_corr_log": puff_m["correlation_log"],
                "puff_corr_detects": puff_m["correlation_log_detects_only"],
                "puff_fac2_detects": puff_m["fac2_detects"],
                "wind_rmse_log": wind_m["rmse_log"],
                "wind_corr_log": wind_m["correlation_log"],
                "zero_rmse_log": zero_m["rmse_log"],
                "puff_beats_zero_rmse": bool(puff_m["rmse_log"] < zero_m["rmse_log"]),
            }
        )
    return rows


def _split_block(name: str, train: pd.DataFrame, test: pd.DataFrame) -> dict:
    puff = _eval_kind(train, test, "puff")
    wind = _eval_kind(train, test, "wind_vector")
    return {
        "name": name,
        "n_train": int(len(train)),
        "n_test": int(len(test)),
        "train_zero_frac": float((train["measured"] <= DETECT_EPS).mean()),
        "test_zero_frac": float((test["measured"] <= DETECT_EPS).mean()),
        "train_hour_range": [float(train["hours"].min()), float(train["hours"].max())],
        "test_hour_range": [float(test["hours"].min()), float(test["hours"].max())],
        "gaussian_puff": puff,
        "wind_vector": wind,
        "zero": zero_baseline(test),
        "persistence_station": persistence_by_station(train, test),
        "train_mean": train_mean_baseline(train, test),
        "puff_corr_positive": bool(puff["correlation_log"] > 0),
        "puff_beats_zero_rmse": bool(puff["rmse_log"] < zero_baseline(test)["rmse_log"]),
        "puff_beats_persistence_rmse": bool(
            puff["rmse_log"] < persistence_by_station(train, test)["rmse_log"]
        ),
    }


def _json_safe(obj):
    if isinstance(obj, dict):
        return {k: _json_safe(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_json_safe(v) for v in obj]
    if isinstance(obj, float) and (np.isnan(obj) or np.isinf(obj)):
        return None
    return obj


def diagnose(path: Path) -> dict:
    frame = load_captex(path)
    y = frame["measured"].to_numpy()
    detect = y > DETECT_EPS
    ordered_train, ordered_test = ordered_split(frame)
    puff_fit = _search(ordered_train, "puff")
    wind_fit = _search(ordered_train, "wind_vector")
    spatial_train, spatial_test = spatial_station_split(frame)
    west, east = east_west_split(frame)

    time_sorted = bool(frame["time"].is_monotonic_increasing)
    n_stations = int(frame["station"].nunique())
    return {
        "dataset": "CAPTEX Release 2",
        "biological_validity": "inert_tracer_not_pathogen",
        "hysplit": "HYSPLIT_NOT_AVAILABLE",
        "n_total": int(len(frame)),
        "n_stations": n_stations,
        "n_detect": int(detect.sum()),
        "zero_frac": float(np.mean(~detect)),
        "measured_min": float(y.min()),
        "measured_max": float(y.max()),
        "file_rows_time_monotonic": time_sorted,
        "unique_times": int(frame["time"].nunique()),
        "hour_range": [float(frame["hours"].min()), float(frame["hours"].max())],
        "failure_mechanisms": [
            "ordered_70_30_is_mostly_early_vs_late_hours_not_a_spatial_holdout",
            "nearly_half_zeros_and_log_pearson_mixes_detects_with_non_detects",
            "single_constant_bearing_and_speed_no_meteorology",
            "puff_and_wind_vector_cannot_turn_with_synoptic_flow",
        ],
        "ordered_70_30": _split_block("ordered_rows_70_30", ordered_train, ordered_test),
        "spatial_station_70_30": _split_block(
            "stations_sorted_id_70_30", spatial_train, spatial_test
        ),
        "west_train_east_test": _split_block("west_lon_train_east_test", west, east),
        "hour_bins_ordered_holdout": hour_bin_table(ordered_test, puff_fit, wind_fit),
        "ordered_fit_bearings": {
            "puff_bearing_deg": puff_fit["bearing"],
            "puff_speed_kmh": puff_fit["speed"],
            "wind_bearing_deg": wind_fit["bearing"],
            "wind_speed_kmh": wind_fit["speed"],
            "note": "One bearing for the whole release; CAPTEX winds were not ingested.",
        },
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", type=Path, default=DEFAULT_FILE)
    parser.add_argument(
        "--out",
        type=Path,
        default=ROOT / "research" / "transport" / "captex_failure_diagnosis.json",
    )
    args = parser.parse_args(argv)
    payload = _json_safe(diagnose(args.file))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
