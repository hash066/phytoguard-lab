"""Brazil wheat blast panel from r4pde (public). Not India. Same schema for later swap."""

from __future__ import annotations

import json
import urllib.request
from datetime import timedelta
from pathlib import Path

import pandas as pd

from ..weather.nasa_power import fetch_point
from .schema import CANONICAL

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "public" / "blastwheat.json"
URL = "https://emdelponte.r-universe.dev/r4pde/data/BlastWheat/json"
UA = "PhytoGuard-research/0.1"


def download_raw(path: Path = RAW, force: bool = False) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    if force and path.exists():
        path.unlink()
    if not path.exists():
        req = urllib.request.Request(URL, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=60) as resp:
            path.write_bytes(resp.read())
    return path


def _window_weather(wx_all: pd.DataFrame, heading: pd.Timestamp) -> pd.Series:
    start = heading - timedelta(days=7)
    wx = wx_all[(wx_all["date"] >= start) & (wx_all["date"] <= heading)]
    wx = wx[(wx["tmin"] > -90) & (wx["tmax"] > -90) & (wx["rainfall"] > -90) & (wx["rh"] > -90)]
    if wx.empty:
        return pd.Series(
            {"rainfall": float("nan"), "tmin": float("nan"), "tmax": float("nan"), "rh_min": float("nan"), "rh_max": float("nan")}
        )
    return pd.Series(
        {
            "rainfall": float(wx["rainfall"].clip(lower=0).sum()),
            "tmin": float(wx["tmin"].mean()),
            "tmax": float(wx["tmax"].mean()),
            "rh_min": float(wx["rh"].min()),
            "rh_max": float(wx["rh"].max()),
        }
    )


def load_panel(path: Path = RAW, force_download: bool = False) -> pd.DataFrame:
    download_raw(path, force=force_download)
    raw = pd.DataFrame(json.loads(path.read_text(encoding="utf-8")))
    raw["date"] = pd.to_datetime(raw["heading"], dayfirst=True, errors="coerce")
    raw = raw.dropna(subset=["date", "inc_mean", "latitude", "longitude"])
    cache: dict[tuple[float, float], pd.DataFrame] = {}
    weather_rows = []
    for r in raw.itertuples():
        key = (round(float(r.latitude), 4), round(float(r.longitude), 4))
        if key not in cache:
            cache[key] = fetch_point(key[0], key[1], "20120101", "20201231")
        weather_rows.append(_window_weather(cache[key], r.date))
    wx = pd.DataFrame(weather_rows, index=raw.index)
    framed = pd.concat([raw, wx], axis=1)
    framed = framed.dropna(subset=["rainfall", "tmin", "tmax", "rh_min", "rh_max"])
    framed["season"] = framed["date"].dt.year.astype(int)
    framed["site"] = framed["location"].astype(str)
    framed["incidence"] = framed["inc_mean"].astype(float)
    framed["crop"] = "wheat"
    framed["disease"] = "wheat_blast"
    framed["region"] = "Brazil"
    framed["lat"] = framed["latitude"]
    framed["lon"] = framed["longitude"]
    framed["not_for_publication"] = 0
    return framed[CANONICAL].reset_index(drop=True)
