from __future__ import annotations

import numpy as np


def _arr(a):
    return np.asarray(a, dtype=float)


def pearson(y, yhat) -> float:
    y, yhat = _arr(y), _arr(yhat)
    if y.size < 2:
        return float("nan")
    y = y - y.mean()
    yhat = yhat - yhat.mean()
    denom = np.sqrt((y**2).sum() * (yhat**2).sum())
    if denom == 0:
        return float("nan")
    return float((y * yhat).sum() / denom)


def log1p_rmse(y, yhat) -> float:
    y, yhat = np.log1p(_arr(y)), np.log1p(np.clip(_arr(yhat), 0, None))
    return float(np.sqrt(np.mean((y - yhat) ** 2)))


def mae(y, yhat) -> float:
    return float(np.mean(np.abs(_arr(y) - _arr(yhat))))


def fac2(y, yhat, detect_eps: float = 1e-12) -> float:
    y, yhat = _arr(y), _arr(yhat)
    mask = (y > detect_eps) & (yhat > detect_eps)
    if mask.sum() == 0:
        return float("nan")
    ratio = yhat[mask] / y[mask]
    return float(np.mean((ratio >= 0.5) & (ratio <= 2.0)))


def fractional_bias(y, yhat) -> float:
    ym, pm = float(_arr(y).mean()), float(_arr(yhat).mean())
    denom = ym + pm
    if denom == 0:
        return float("nan")
    return 2.0 * (pm - ym) / denom


def nmse(y, yhat) -> float:
    y, yhat = _arr(y), _arr(yhat)
    denom = float(y.mean() * yhat.mean())
    if denom == 0:
        return float("nan")
    return float(np.mean((yhat - y) ** 2) / denom)
