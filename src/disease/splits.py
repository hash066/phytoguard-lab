"""Chronological splits. Adjacent weeks must never be shuffled into train/test."""

from __future__ import annotations

import pandas as pd


def chronological_holdout(frame: pd.DataFrame, time_col: str = "date", train_frac: float = 0.7):
    ordered = frame.sort_values(time_col).reset_index(drop=True)
    cut = max(1, min(len(ordered) - 1, int(len(ordered) * train_frac)))
    train = ordered.iloc[:cut].copy()
    test = ordered.iloc[cut:].copy()
    assert_no_future_leak(train, test, time_col)
    return train, test


def leave_last_season_out(
    frame: pd.DataFrame, season_col: str = "season", min_test: int = 1
):
    seasons = list(frame[season_col].drop_duplicates().sort_values())
    if len(seasons) < 2:
        raise ValueError("Need at least two seasons for leave-last-season-out.")
    while len(seasons) >= 2:
        hold = seasons[-1]
        test = frame[frame[season_col] == hold].copy()
        train = frame[frame[season_col].isin(seasons[:-1])].copy()
        if len(test) >= min_test:
            return train, test, hold
        seasons = seasons[:-1]
    raise ValueError(f"No holdout season with at least {min_test} rows.")


def expanding_origin(
    frame: pd.DataFrame,
    season_col: str = "season",
    min_test: int = 1,
    min_train: int = 20,
):
    seasons = list(frame[season_col].drop_duplicates().sort_values())
    folds = []
    for i in range(1, len(seasons)):
        hold = seasons[i]
        train = frame[frame[season_col].isin(seasons[:i])].copy()
        test = frame[frame[season_col] == hold].copy()
        if len(test) < min_test or len(train) < min_train:
            continue
        folds.append((train, test, hold))
    if not folds:
        raise ValueError("No expanding-origin fold met size floors.")
    return folds


def assert_no_future_leak(train: pd.DataFrame, test: pd.DataFrame, time_col: str = "date") -> None:
    if train[time_col].max() > test[time_col].min():
        raise ValueError("Leakage: some training times are after the first test time.")
