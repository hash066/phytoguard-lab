import pandas as pd
import pytest

from src.disease.splits import (
    assert_no_future_leak,
    chronological_holdout,
    expanding_origin,
    leave_last_season_out,
)


def test_chronological_order():
    frame = pd.DataFrame(
        {
            "date": pd.to_datetime(["2018-01-01", "2018-01-08", "2018-01-15", "2018-01-22"]),
            "y": [1, 2, 3, 4],
        }
    )
    train, test = chronological_holdout(frame, train_frac=0.5)
    assert train["date"].max() <= test["date"].min()


def test_detects_leak():
    train = pd.DataFrame({"date": pd.to_datetime(["2018-02-01"])})
    test = pd.DataFrame({"date": pd.to_datetime(["2018-01-01"])})
    with pytest.raises(ValueError):
        assert_no_future_leak(train, test)


def test_leave_last_season():
    frame = pd.read_csv("data/fixtures/pipeline_smoke.csv", parse_dates=["date"])
    train, test, hold = leave_last_season_out(frame)
    assert hold == 2019
    assert set(train["season"]) == {2018}


def test_leave_last_season_skips_thin_holdout():
    frame = pd.DataFrame(
        {
            "season": [2018, 2018, 2019, 2019, 2020],
            "date": pd.to_datetime(
                ["2018-01-01", "2018-06-01", "2019-01-01", "2019-06-01", "2020-01-01"]
            ),
        }
    )
    train, test, hold = leave_last_season_out(frame, min_test=2)
    assert hold == 2019
    assert set(train["season"]) == {2018}
    assert set(test["season"]) == {2019}


def test_expanding_origin_never_trains_on_the_future():
    frame = pd.DataFrame(
        {
            "season": [2017] * 20 + [2018] * 10 + [2019] * 10 + [2020] * 2,
            "date": pd.to_datetime(
                [f"{y}-06-01" for y in [2017] * 20 + [2018] * 10 + [2019] * 10 + [2020] * 2]
            ),
        }
    )
    folds = expanding_origin(frame, min_test=8, min_train=20)
    holds = [hold for _, _, hold in folds]
    assert holds == [2018, 2019]
    for train, test, _ in folds:
        assert train["date"].max() <= test["date"].min()
        assert set(train["season"]).isdisjoint(set(test["season"]))
