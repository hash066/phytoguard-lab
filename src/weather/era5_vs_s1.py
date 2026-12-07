"""Compare CCRI S1 on-site weather to ERA5 weekly features. Not a disease model."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from src.transport.metrics import mae, pearson
from .era5_extract import INTERIM, LICENCE, ROOT, S1_PATH, weekly_s1_features

PAIRS = (
    ("rainfall_weekly_mm", "era5_tp_mm", "rainfall_mm"),
    ("temp_min_c", "era5_tmin_c", "tmin_c"),
    ("temp_max_c", "era5_tmax_c", "tmax_c"),
    ("rh_morning_pct", "era5_rh_max", "rh_morning_vs_era5_daily_max"),
    ("rh_morning_pct", "era5_rh_00_06utc", "rh_morning_vs_era5_00_06utc"),
    ("rh_evening_pct", "era5_rh_min", "rh_evening_vs_era5_daily_min"),
    ("rh_evening_pct", "era5_rh_12_18utc", "rh_evening_vs_era5_12_18utc"),
)


def _bias(y, yhat) -> float:
    return float(np.mean(np.asarray(yhat, dtype=float) - np.asarray(y, dtype=float)))


def _rmse(y, yhat) -> float:
    y, yhat = np.asarray(y, dtype=float), np.asarray(yhat, dtype=float)
    return float(np.sqrt(np.mean((yhat - y) ** 2)))


def pair_metrics(s1: np.ndarray, era5: np.ndarray) -> dict:
    mask = np.isfinite(s1) & np.isfinite(era5)
    n = int(mask.sum())
    if n < 3:
        return {"n": n, "pearson": None, "bias_era5_minus_s1": None, "rmse": None, "mae": None}
    y, yhat = s1[mask], era5[mask]
    return {
        "n": n,
        "pearson": pearson(y, yhat),
        "bias_era5_minus_s1": _bias(y, yhat),
        "rmse": _rmse(y, yhat),
        "mae": mae(y, yhat),
        "s1_mean": float(y.mean()),
        "era5_mean": float(yhat.mean()),
    }


def compare(s1_path: Path = S1_PATH, weekly: pd.DataFrame | None = None) -> tuple[pd.DataFrame, dict]:
    s1 = pd.read_csv(s1_path, comment="#")
    if weekly is None:
        weekly_path = INTERIM / "era5_s1_weekly.csv"
        if not weekly_path.exists():
            raise FileNotFoundError(str(weekly_path))
        weekly = pd.read_csv(weekly_path)
    joined = s1.merge(
        weekly,
        left_on=["year", "standard_week"],
        right_on=["iso_year", "iso_week"],
        how="inner",
    )
    stats = {}
    for s_col, e_col, name in PAIRS:
        if e_col not in joined.columns:
            continue
        stats[name] = pair_metrics(joined[s_col].to_numpy(), joined[e_col].to_numpy())
    payload = {
        "n_weeks_joined": int(len(joined)),
        "crop_lock": False,
        "q1_claim": False,
        "weather_is_not_a_disease_label": True,
        "incidence_unused": True,
        "site": "CCRI Balehonnur on-site S1 vs ERA5 (WeatherBench2 1.5° 6h unless stub)",
        "licence": LICENCE,
        "pairs": stats,
        "iso_week_note": (
            "standard_week is mapped as ISO week, same as src.disease.coffee_s1. "
            "2018 ISO and Indian SMW align; 2019 SMW may differ by ~1 day."
        ),
    }
    return joined, payload


def render_markdown(payload: dict, extract_meta: dict | None = None) -> str:
    lines = [
        "# ERA5 (WeatherBench 2) vs CCRI Table S1 on-site weather",
        "",
        "**Date:** 2026-10-17  ",
        "**Not a disease label. Not Q1 skill. Coffee only — no rice rows.**",
        "",
        payload["iso_week_note"],
        "",
        LICENCE,
        "",
    ]
    if extract_meta:
        lines.append("## Extract status")
        lines.append("")
        lines.append(f"- ok: `{extract_meta.get('ok')}`")
        lines.append(f"- stub: `{extract_meta.get('stub', False)}`")
        if extract_meta.get("reason"):
            lines.append(f"- error: `{extract_meta.get('reason')}`")
        lines.append(f"- store: `{extract_meta.get('store') or extract_meta.get('store_attempted')}`")
        lines.append("")
        if extract_meta.get("stub") or not extract_meta.get("ok"):
            lines.append(
                "Numbers below are **not** Copernicus ERA5 if `stub` is true. "
                "CDS 0.25° point extract is still required for a paper-grade bias table."
            )
            lines.append("")
    lines.extend(
        [
            "## Pairwise comparison (ERA5 − S1 bias)",
            "",
            "| pair | n | Pearson | bias (ERA5−S1) | RMSE | MAE | S1 mean | ERA5 mean |",
            "| --- | --- | --- | --- | --- | --- | --- | --- |",
        ]
    )
    for name, row in payload.get("pairs", {}).items():
        def fmt(key):
            val = row.get(key)
            if val is None:
                return "—"
            if key == "n":
                return str(val)
            return f"{val:.3f}" if abs(val) < 100 else f"{val:.2f}"

        lines.append(
            f"| {name} | {fmt('n')} | {fmt('pearson')} | {fmt('bias_era5_minus_s1')} | "
            f"{fmt('rmse')} | {fmt('mae')} | {fmt('s1_mean')} | {fmt('era5_mean')} |"
        )
    lines.extend(
        [
            "",
            "## How to read this",
            "",
            "- S1 weather is **net-house / station** at CCRI Balehonnur (848 m). ERA5 here is **~1.5° 6-hourly** "
            "(nearest cell ~13.5°N, 75.0°E on the 240×121 grid), not 0.25° CDS and not IMD.",
            "- Western Ghats monsoon rainfall is poorly represented at 1.5°. Mean bias can look modest while RMSE stays large on extreme weeks.",
            "- Morning RH on S1 is compared both to ERA5 daily-max RH and to 00–06 UTC mean; evening to daily-min and 12–18 UTC.",
            "- **Incidence/severity are not used.** This table does not train a disease model.",
            "- If RH rows show n=0, `2m_dewpoint_temperature` was all-NaN on the 1.5° cube at this cell; RH still needs CDS 0.25° or IMD.",
            "- Still needed: Copernicus CDS 0.25° (t2m, d2m, tp, u10, v10, BLH) and IMD Balehonnur overlap.",
            "",
        ]
    )
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--weekly", type=Path, default=INTERIM / "era5_s1_weekly.csv")
    parser.add_argument(
        "--out-md", type=Path, default=ROOT / "research" / "data" / "era5_vs_s1.md"
    )
    parser.add_argument(
        "--out-csv", type=Path, default=ROOT / "research" / "data" / "era5_vs_s1_weekly.csv"
    )
    parser.add_argument(
        "--out-json", type=Path, default=ROOT / "research" / "data" / "era5_vs_s1.json"
    )
    args = parser.parse_args(argv)
    meta_path = INTERIM / "era5_balehonnur_6h.csv.meta.json"
    if not meta_path.exists():
        meta_path = INTERIM / "era5_balehonnur_6h.meta.json"
    extract_meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else None
    weekly = pd.read_csv(args.weekly) if args.weekly.exists() else None
    if weekly is None:
        payload = {
            "n_weeks_joined": 0,
            "error": f"missing_weekly:{args.weekly}",
            "weather_is_not_a_disease_label": True,
            "q1_claim": False,
        }
        args.out_md.write_text(render_markdown(payload, extract_meta), encoding="utf-8")
        args.out_json.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        print(json.dumps(payload, indent=2))
        return 2
    joined, payload = compare(weekly=weekly)
    if extract_meta:
        payload["extract"] = extract_meta
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    header = (
        "# " + LICENCE + "\n"
        "# Joined S1 on-site weather with ERA5 weekly features. Incidence omitted on purpose.\n"
    )
    cols = [
        c
        for c in joined.columns
        if c not in ("incidence_pct", "severity_pct")
    ]
    slim = joined[cols]
    with args.out_csv.open("w", encoding="utf-8", newline="") as handle:
        handle.write(header)
        slim.to_csv(handle, index=False)
    args.out_md.write_text(render_markdown(payload, extract_meta), encoding="utf-8")
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
