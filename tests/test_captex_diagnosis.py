from src.transport import captex_diagnosis, hysplit
from src.transport.captex_eval import DEFAULT_FILE


def test_zeros_and_ordered_split_are_diagnosed():
    payload = captex_diagnosis.diagnose(DEFAULT_FILE)
    assert payload["n_total"] == 395
    assert payload["zero_frac"] > 0.45
    assert payload["hysplit"] == "HYSPLIT_NOT_AVAILABLE"
    ordered = payload["ordered_70_30"]
    assert ordered["test_hour_range"][0] >= ordered["train_hour_range"][0]
    assert "hour_bins_ordered_holdout" in payload
    assert payload["hour_bins_ordered_holdout"]
    puff = ordered["gaussian_puff"]
    assert "correlation_log_detects_only" in puff
    assert "zero" in ordered and "persistence_station" in ordered


def test_hysplit_still_refused():
    try:
        hysplit.run()
    except RuntimeError as exc:
        assert "HYSPLIT_NOT_AVAILABLE" in str(exc)
    else:
        raise AssertionError("HYSPLIT stub must refuse fake trajectories")
