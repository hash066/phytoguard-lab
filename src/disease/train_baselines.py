"""Leak-free tabular baselines. Default data is the synthetic fixture — not for papers."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

try:
    from xgboost import XGBRegressor
except ImportError:  # pragma: no cover - optional extra
    XGBRegressor = None

from .blastwheat import load_panel as load_blastwheat
from .coffee_s1 import S1_PATH, load_s1
from .metrics import brier, pr_auc, regression_report
from .splits import assert_no_future_leak, expanding_origin, leave_last_season_out

FEATURE_COLS = ["rainfall", "tmin", "tmax", "rh_min", "rh_max"]
ROOT = Path(__file__).resolve().parents[2]
FIXTURE = ROOT / "data" / "fixtures" / "pipeline_smoke.csv"
S1_DISCLAIMER = (
    "Exploratory CCRI S1 only (n=44, one nursery, 2018 train / 2019 test). "
    "Not independent validation. Not Q1-ready. Not operational."
)


def _models():
    models = {
        "linear_regression": Pipeline(
            [("scaler", StandardScaler()), ("model", LinearRegression())]
        ),
        "random_forest": RandomForestRegressor(
            n_estimators=80, min_samples_leaf=2, random_state=0
        ),
        "hgb_standin": HistGradientBoostingRegressor(
            max_depth=3, learning_rate=0.08, random_state=0
        ),
    }
    if XGBRegressor is not None:
        models["xgboost"] = XGBRegressor(
            n_estimators=80,
            max_depth=3,
            learning_rate=0.08,
            subsample=0.9,
            colsample_bytree=0.9,
            random_state=0,
            n_jobs=1,
        )
    return models


def _maybe_fixture(frame: pd.DataFrame, publication: bool) -> pd.DataFrame:
    if (
        not publication
        and "not_for_publication" in frame.columns
        and int(frame["not_for_publication"].max()) == 1
        and int(frame["not_for_publication"].min()) == 1
    ):
        return frame.loc[frame["not_for_publication"] == 1].copy()
    return frame


def _score(train, test, season, publication: bool, note: str | None) -> dict:
    assert_no_future_leak(train, test, "date")
    X_train, y_train = train[FEATURE_COLS], train["incidence"]
    X_test, y_test = test[FEATURE_COLS], test["incidence"]
    outbreak_train = (y_train >= y_train.median()).astype(int)
    outbreak_test = (y_test >= y_train.median()).astype(int)
    if note is None:
        note = "Fixture metrics are not paper results." if not publication else ""
    mean_pred = [float(y_train.mean())] * len(y_test)
    prev = float(outbreak_train.mean())
    results = {
        "publication_run": publication,
        "n_train": int(len(train)),
        "n_test": int(len(test)),
        "held_out_season": str(season),
        "prevalence_test": float(outbreak_test.mean()),
        "note": note,
        "models": {
            "no_skill_mean": {"regression": regression_report(y_test, mean_pred)},
            "no_skill_prevalence": {
                "pr_auc": pr_auc(outbreak_test, [prev] * len(outbreak_test)),
                "brier": brier(outbreak_test, [prev] * len(outbreak_test)),
            },
        },
    }
    for name, model in _models().items():
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        results["models"][name] = {"regression": regression_report(y_test, pred)}
    if outbreak_train.nunique() < 2:
        results["models"]["logistic_outbreak"] = {
            "skipped": "need both outbreak classes in train",
        }
    else:
        logit = Pipeline(
            [
                ("scaler", StandardScaler()),
                ("model", LogisticRegression(max_iter=400)),
            ]
        )
        logit.fit(X_train, outbreak_train)
        prob = logit.predict_proba(X_test)[:, 1]
        results["models"]["logistic_outbreak"] = {
            "pr_auc": pr_auc(outbreak_test, prob),
            "brier": brier(outbreak_test, prob),
        }
    return results


def run(
    frame: pd.DataFrame,
    publication: bool,
    note: str | None = None,
    min_test: int = 1,
) -> dict:
    frame = _maybe_fixture(frame, publication)
    train, test, season = leave_last_season_out(frame, min_test=min_test)
    return _score(train, test, season, publication, note)


def run_expanding(
    frame: pd.DataFrame,
    publication: bool,
    note: str | None = None,
    min_test: int = 8,
    min_train: int = 20,
) -> list[dict]:
    frame = _maybe_fixture(frame, publication)
    return [
        _score(train, test, season, publication, note)
        for train, test, season in expanding_origin(
            frame, min_test=min_test, min_train=min_train
        )
    ]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", type=Path, default=None)
    parser.add_argument(
        "--coffee-s1",
        action="store_true",
        help="Exploratory 2018/2019 S1 split. Does not set publication_run.",
    )
    parser.add_argument(
        "--blast-wheat",
        action="store_true",
        help="Public Brazil wheat-blast + NASA POWER. Not an India result.",
    )
    parser.add_argument(
        "--publication",
        action="store_true",
        help="Required to score a real table as a paper result. Refused while Paper A is NO-GO.",
    )
    args = parser.parse_args(argv)
    if args.publication:
        gate = (ROOT / "research" / "decisions" / "go_nogo.md").read_text(encoding="utf-8")
        if "Paper A Q1 disease-forecast claims" in gate and "**NO-GO**" in gate:
            raise SystemExit("Publication scoring refused: Paper A gate is NO-GO.")
    note = None
    if args.coffee_s1:
        frame = load_s1(args.csv or S1_PATH)
        note = S1_DISCLAIMER
    elif args.blast_wheat:
        frame = load_blastwheat()
        note = (
            "Public r4pde BlastWheat (Brazil) + NASA POWER 7-day weather. "
            "Not India. Not coffee. Swap later only with the same columns."
        )
    else:
        frame = pd.read_csv(args.csv or FIXTURE, parse_dates=["date"])
    if args.publication:
        if "not_for_publication" in frame.columns and int(frame["not_for_publication"].max()) == 1:
            raise SystemExit("Refusing --publication on a synthetic fixture.")
    min_test = 8 if args.blast_wheat else 1
    payload = run(frame, publication=args.publication, note=note, min_test=min_test)
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
