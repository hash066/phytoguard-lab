"""CAPTEX Release 2 holdout: wind-vector vs Gaussian puff. Independent of crop disease."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

from . import gaussian_puff, wind_vector
from .metrics import fac2, fractional_bias, log1p_rmse, mae, nmse, pearson

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_FILE = ROOT / "third_party" / "phytoguard" / "data" / "noaa" / "captex2_meas.txt"
RELEASE = np.datetime64("1983-09-25T17:00:00")
SOURCE_LAT, SOURCE_LON = 39.90, -84.22


def load_captex(path: Path) -> pd.DataFrame:
    rows = []
    text = path.read_text(encoding="utf-8", errors="replace")
    for line in text.splitlines()[2:]:
        fields = line.split()
        if len(fields) < 9:
            continue
        year, month, day, hhmm = fields[0], fields[1], fields[2], fields[3]
        hour, minute = int(hhmm[:2]), int(hhmm[2:])
        stamp = np.datetime64(f"{year}-{int(month):02d}-{int(day):02d}T{hour:02d}:{minute:02d}:00")
        rows.append(
            {
                "time": stamp,
                "lat": float(fields[5]),
                "lon": float(fields[6]),
                "measured": float(fields[7]),
                "station": fields[8],
            }
        )
    frame = pd.DataFrame(rows)
    hours = (frame["time"] - RELEASE) / np.timedelta64(1, "h")
    frame["hours"] = np.maximum(hours.astype(float), 1.0)
    frame["east_km"] = (frame["lon"] - SOURCE_LON) * 85.0
    frame["north_km"] = (frame["lat"] - SOURCE_LAT) * 111.0
    return frame


def _fit_scale(features, log_y):
    denom = float(np.dot(features, features)) or 1.0
    return float(np.dot(features, log_y) / denom)


def _search(frame, kind: str):
    east = frame["east_km"].to_numpy()
    north = frame["north_km"].to_numpy()
    hours = frame["hours"].to_numpy()
    log_y = np.log1p(frame["measured"].to_numpy())
    best = {"rmse": np.inf}
    bearings = range(0, 360, 15) if kind == "wind_vector" else range(0, 360, 10)
    speeds = range(10, 101, 10)
    growths = (4,) if kind == "wind_vector" else (2, 4, 6, 8)
    for bearing in bearings:
        for speed in speeds:
            for growth in growths:
                if kind == "wind_vector":
                    feat = wind_vector.score(east, north, hours, bearing, speed)
                else:
                    feat = gaussian_puff.footprint(east, north, hours, bearing, speed, growth)
                scale = _fit_scale(feat, log_y)
                pred = feat * scale
                err = float(np.sqrt(np.mean((log_y - pred) ** 2)))
                if err < best["rmse"]:
                    best = {
                        "rmse": err,
                        "bearing": bearing,
                        "speed": speed,
                        "growth": growth,
                        "scale": scale,
                    }
    return best


def evaluate(path: Path) -> dict:
    raw = path.read_bytes()
    frame = load_captex(path)
    cut = int(len(frame) * 0.7)
    train, test = frame.iloc[:cut], frame.iloc[cut:]
    puff_fit = _search(train, "puff")
    wind_fit = _search(train, "wind_vector")

    def apply(split, fit, kind):
        east, north, hours = split["east_km"].to_numpy(), split["north_km"].to_numpy(), split["hours"].to_numpy()
        if kind == "puff":
            feat = gaussian_puff.footprint(east, north, hours, fit["bearing"], fit["speed"], fit["growth"])
        else:
            feat = wind_vector.score(east, north, hours, fit["bearing"], fit["speed"])
        # Predictions were fit in log1p space against features; invert for concentration metrics.
        log_pred = np.clip(feat * fit["scale"], 0, None)
        conc = np.expm1(log_pred)
        y = split["measured"].to_numpy()
        return {
            "correlation_log": pearson(np.log1p(y), log_pred),
            "rmse_log": log1p_rmse(y, conc),
            "mae": mae(y, conc),
            "fac2_detects": fac2(y, conc),
            "fb": fractional_bias(y, conc),
            "nmse": nmse(y, conc),
            "parameters": {k: fit[k] for k in ("bearing", "speed", "growth", "scale")},
        }

    zero_rmse = log1p_rmse(test["measured"], np.zeros(len(test)))
    puff = apply(test, puff_fit, "puff")
    wind = apply(test, wind_fit, "wind_vector")
    return {
        "dataset": "CAPTEX Release 2",
        "source_file": str(path),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "n_total": int(len(frame)),
        "n_train": int(len(train)),
        "n_holdout": int(len(test)),
        "split": "ordered_rows_70_30_same_as_phytoguard",
        "hysplit": "HYSPLIT_NOT_AVAILABLE",
        "biological_validity": "inert_tracer_not_pathogen",
        "zero_baseline_rmse_log": zero_rmse,
        "wind_vector_holdout": wind,
        "gaussian_puff_holdout": puff,
        "puff_correlation_positive": bool(puff["correlation_log"] > 0),
        "puff_beats_wind_rmse_log": bool(puff["rmse_log"] < wind["rmse_log"]),
        "limitations": [
            "Coarser grid than phytoguard JS search; numbers may differ slightly from benchmarks/report.json.",
            "CAPTEX cannot validate Indian crop disease.",
            "HYSPLIT comparison is pending registration.",
        ],
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", type=Path, default=DEFAULT_FILE)
    parser.add_argument("--out", type=Path, default=ROOT / "research" / "transport" / "captex_baseline_results.json")
    args = parser.parse_args(argv)
    payload = evaluate(args.file)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
