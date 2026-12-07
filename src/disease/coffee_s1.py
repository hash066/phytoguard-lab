"""Load Frontiers Table S1 (CC BY 4.0). One-week-ahead target; not a Q1 dataset."""

from __future__ import annotations

from datetime import date
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
S1_PATH = ROOT / "data" / "raw" / "coffee" / "table_s1.csv"


def load_s1(path: Path = S1_PATH) -> pd.DataFrame:
    raw = pd.read_csv(path, comment="#")
    if len(raw) != 44:
        raise ValueError(f"Expected 44 S1 rows, got {len(raw)}")
    raw["date"] = [
        date.fromisocalendar(int(year), int(week), 1)
        for year, week in zip(raw["year"], raw["standard_week"])
    ]
    raw["date"] = pd.to_datetime(raw["date"])
    raw["season"] = raw["year"].astype(int)
    raw["rainfall"] = raw["rainfall_weekly_mm"]
    raw["tmin"] = raw["temp_min_c"]
    raw["tmax"] = raw["temp_max_c"]
    raw["rh_min"] = raw["rh_evening_pct"]
    raw["rh_max"] = raw["rh_morning_pct"]
    # Same-week incidence is contemporaneous; forecast target is next week within year.
    raw["incidence"] = raw.groupby("year")["incidence_pct"].shift(-1)
    framed = raw.dropna(subset=["incidence"]).copy()
    framed["not_for_publication"] = 0
    return framed.reset_index(drop=True)
