"""ISO weeks matching ``src.disease.coffee_s1`` (standard_week as ISO week)."""

from __future__ import annotations

from datetime import date

import pandas as pd

S1_WEEKS = list(range(22, 44))


def iso_week_monday(year: int, week: int) -> date:
    return date.fromisocalendar(int(year), int(week), 1)


def assign_iso_year_week(timestamps: pd.Series) -> pd.DataFrame:
    stamp = pd.to_datetime(timestamps, utc=True)
    iso = stamp.dt.isocalendar()
    return pd.DataFrame({"iso_year": iso.year.astype(int), "iso_week": iso.week.astype(int)})


def s1_week_index(path) -> pd.DataFrame:
    raw = pd.read_csv(path, comment="#")
    return raw[["year", "standard_week"]].astype(int)
