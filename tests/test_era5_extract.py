import json
from datetime import date

import numpy as np
import pandas as pd

from src.weather.era5_extract import (
    MAX_HORIZONTAL_CHUNK,
    weekly_s1_features,
    stub_point_hourly,
    BALEHONNUR,
    refuse_if_too_heavy,
)
from src.weather.thermo import rh_percent_from_kelvin
from src.weather.weeks import iso_week_monday
from src.weather.era5_vs_s1 import compare, pair_metrics


class _DummyVar:
    def __init__(self, chunks):
        self.encoding = {"chunks": chunks}


class _DummyDS(dict):
    pass


def test_iso_weeks_match_coffee_s1_loader():
    assert iso_week_monday(2018, 22) == date(2018, 5, 28)
    assert iso_week_monday(2018, 32) == date(2018, 8, 6)


def test_rh_sat_when_dewpoint_equals_temperature():
    rh = rh_percent_from_kelvin(300.0, 300.0)
    assert abs(float(rh) - 100.0) < 1e-6


def test_weekly_aggregation_matches_s1_index_without_incidence():
    times = pd.date_range("2018-05-28", "2018-06-03 18:00", freq="6h", tz="UTC")
    n = len(times)
    hourly = pd.DataFrame(
        {
            "time": times.tz_convert(None),
            "t2m": np.full(n, 300.0),
            "d2m": np.full(n, 295.0),
            "t2m_c": np.full(n, 26.85),
            "d2m_c": np.full(n, 21.85),
            "rh_pct": np.full(n, 80.0),
            "tp_mm": np.full(n, 1.0),
            "u10": np.zeros(n),
            "v10": np.zeros(n),
        }
    )
    weekly = weekly_s1_features(hourly)
    row = weekly[(weekly.iso_year == 2018) & (weekly.iso_week == 22)].iloc[0]
    assert abs(row["era5_tp_mm"] - float(n)) < 1e-6
    assert "incidence" not in weekly.columns


def test_s1_compare_does_not_use_incidence():
    s1 = pd.read_csv("data/raw/coffee/table_s1.csv", comment="#")
    weekly = pd.DataFrame(
        {
            "iso_year": s1["year"],
            "iso_week": s1["standard_week"],
            "era5_tp_mm": s1["rainfall_weekly_mm"] + 10.0,
            "era5_tmin_c": s1["temp_min_c"],
            "era5_tmax_c": s1["temp_max_c"],
            "era5_rh_max": s1["rh_morning_pct"],
            "era5_rh_min": s1["rh_evening_pct"],
            "era5_rh_00_06utc": s1["rh_morning_pct"],
            "era5_rh_12_18utc": s1["rh_evening_pct"],
        }
    )
    joined, payload = compare(weekly=weekly)
    assert payload["weather_is_not_a_disease_label"] is True
    assert payload["q1_claim"] is False
    assert payload["incidence_unused"] is True
    rain = payload["pairs"]["rainfall_mm"]
    assert rain["n"] == 44
    assert abs(rain["bias_era5_minus_s1"] - 10.0) < 1e-6
    assert rain["pearson"] > 0.99


def test_pair_metrics_need_three_points():
    stats = pair_metrics(np.array([1.0, 2.0]), np.array([1.0, 2.0]))
    assert stats["n"] == 2
    assert stats["pearson"] is None


def test_refuse_global_quarter_degree_chunks():
    ds = _DummyDS()
    ds["2m_temperature"] = _DummyVar((1, 721, 1440))
    msg = refuse_if_too_heavy(ds, "2m_temperature", n_time=200)
    assert msg is not None
    assert "refused_global_0p25_chunks" in msg
    assert 721 * 1440 > MAX_HORIZONTAL_CHUNK
    assert refuse_if_too_heavy(ds, "2m_temperature", n_time=8) is None


def test_stub_is_labelled_not_copernicus():
    frame, meta = stub_point_hourly(BALEHONNUR)
    assert meta["stub"] is True
    assert "not_copernicus" in meta["reason"] or meta["licence"] == "stub_not_era5"
    assert len(frame) > 10
    assert set(["t2m", "d2m", "u10", "v10", "tp"]).issubset(frame.columns)
