"""Dewpoint relative humidity. Weather is not a disease label."""

from __future__ import annotations

import numpy as np


def rh_percent_from_kelvin(t_k, td_k):
    """Magnus relative humidity (%) from 2 m temperature and dewpoint (K)."""
    t = np.asarray(t_k, dtype=float) - 273.15
    td = np.asarray(td_k, dtype=float) - 273.15
    e = 6.112 * np.exp((17.67 * td) / (td + 243.5))
    es = 6.112 * np.exp((17.67 * t) / (t + 243.5))
    with np.errstate(divide="ignore", invalid="ignore"):
        rh = 100.0 * e / es
    return np.clip(rh, 0.0, 100.0)
