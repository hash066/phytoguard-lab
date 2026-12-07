"""Constant-bearing wind-vector baseline (interpretable)."""

from __future__ import annotations

import numpy as np


def score(east_km, north_km, hours, bearing_deg, speed_kmh, corridor_km=25.0):
    rad = np.deg2rad(bearing_deg)
    down = east_km * np.sin(rad) + north_km * np.cos(rad)
    cross = east_km * np.cos(rad) - north_km * np.sin(rad)
    center = speed_kmh * hours
    along_ok = (down > 0) & (np.abs(down - center) < 0.75 * np.maximum(center, 1.0))
    cross_ok = np.abs(cross) < corridor_km + 0.15 * hours * speed_kmh
    return np.where(along_ok & cross_ok, 1.0 / (1.0 + down * 0.006), 0.0)
