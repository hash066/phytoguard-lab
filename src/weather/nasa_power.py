"""Public NASA POWER daily point weather (no CDS account)."""

from __future__ import annotations

import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

import pandas as pd

CACHE = Path(__file__).resolve().parents[2] / "data" / "interim" / "nasa_power"
UA = "PhytoGuard-research/0.1 (student lab; NASA POWER TOU)"


def fetch_point(lat: float, lon: float, start: str, end: str) -> pd.DataFrame:
    CACHE.mkdir(parents=True, exist_ok=True)
    key = f"{lat:.4f}_{lon:.4f}_{start}_{end}.json"
    path = CACHE / key
    if not path.exists():
        params = {
            "parameters": "T2M_MIN,T2M_MAX,RH2M,PRECTOTCORR",
            "community": "AG",
            "longitude": f"{lon:.4f}",
            "latitude": f"{lat:.4f}",
            "start": start,
            "end": end,
            "format": "JSON",
        }
        url = "https://power.larc.nasa.gov/api/temporal/daily/point?" + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=60) as resp:
            path.write_bytes(resp.read())
        time.sleep(0.4)
    payload = json.loads(path.read_text(encoding="utf-8"))
    param = payload["properties"]["parameter"]
    dates = sorted(param["T2M_MIN"].keys())
    rows = []
    for day in dates:
        rows.append(
            {
                "date": pd.to_datetime(day, format="%Y%m%d"),
                "tmin": param["T2M_MIN"][day],
                "tmax": param["T2M_MAX"][day],
                "rh": param["RH2M"][day],
                "rainfall": param["PRECTOTCORR"][day],
            }
        )
    return pd.DataFrame(rows)
