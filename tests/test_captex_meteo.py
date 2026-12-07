import numpy as np
import pandas as pd

from src.transport import gaussian_puff, hysplit, meteo_wind
from src.transport.captex_eval import SOURCE_LAT, SOURCE_LON, _fit_scale
from src.transport.metrics import pearson
from src.transport.captex_meteo import CONSTANT_BEARING, evaluate
from src.transport.captex_eval import DEFAULT_FILE


def test_eastward_uv_is_ninety_degrees():
    assert abs(float(meteo_wind.transport_bearing_deg(5.0, 0.0)) - 90.0) < 1e-6
    assert abs(float(meteo_wind.speed_kmh_from_uv(10.0, 0.0)) - 36.0) < 1e-6


def test_time_varying_east_wind_beats_constant_60_on_synthetic_receptors():
    hours = np.full(30, 5.0)
    east = np.linspace(20.0, 100.0, 30)
    north = np.zeros(30)
    center = 12.0 * 5.0
    y = np.exp(-0.5 * ((east - center) / 18.0) ** 2)
    bearing = np.full(30, 90.0)
    speed = np.full(30, 12.0)
    feat_m = meteo_wind.puff_time_varying(east, north, hours, bearing, speed, 4.0)
    feat_c = gaussian_puff.footprint(east, north, hours, CONSTANT_BEARING, 12.0, 4.0)
    scale_m = _fit_scale(feat_m, np.log1p(y))
    scale_c = _fit_scale(feat_c, np.log1p(y))
    corr_m = pearson(np.log1p(y), feat_m * scale_m)
    corr_c = pearson(np.log1p(y), feat_c * scale_c)
    assert corr_m > corr_c


def test_hysplit_still_not_faked_by_meteo_module():
    try:
        hysplit.run()
    except RuntimeError as exc:
        assert "HYSPLIT_NOT_AVAILABLE" in str(exc)
    else:
        raise AssertionError("meteo winds must not substitute HYSPLIT")


def test_evaluate_on_stub_winds_writes_comparison_flags():
    times = pd.date_range("1983-09-25", "1983-09-28", freq="6h", tz="UTC")
    wind = pd.DataFrame(
        {
            "time": times.tz_convert(None),
            "lat": SOURCE_LAT,
            "lon": SOURCE_LON % 360.0,
            "u10": np.full(len(times), 5.0),
            "v10": np.full(len(times), 8.66),  # ~60° toward
        }
    )
    meta = {"ok": False, "stub": True, "reason": "pytest_local_uv"}
    payload = evaluate(DEFAULT_FILE, wind, meta)
    assert payload["hysplit"] == "HYSPLIT_NOT_AVAILABLE"
    assert payload["q1_claim"] is False
    assert payload["constant_bearing_deg"] == 60.0
    assert "ordered_holdout_corr_improves" in payload
    assert "correlation_log" in payload["constant_60_puff"]
    assert "correlation_log" in payload["meteo_time_varying_puff"]
    assert payload["biological_validity"] == "inert_tracer_not_pathogen"
