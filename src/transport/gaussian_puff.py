"""Gaussian footprint matching third_party/phytoguard/benchmarks/captex.mjs."""

from __future__ import annotations

import numpy as np


def footprint(east_km, north_km, hours, bearing_deg, speed_kmh, crosswind_growth):
    rad = np.deg2rad(bearing_deg)
    down = east_km * np.sin(rad) + north_km * np.cos(rad)
    cross = east_km * np.cos(rad) - north_km * np.sin(rad)
    hours = np.maximum(hours, 1.0)
    center = speed_kmh * hours
    along_sigma = 35.0 + hours * 5.0
    cross_sigma = 15.0 + hours * crosswind_growth
    gauss = np.exp(-0.5 * (cross / cross_sigma) ** 2) * np.exp(-0.5 * ((down - center) / along_sigma) ** 2)
    gauss = np.where(down <= 0, 0.0, gauss)
    return gauss / (1.0 + down * 0.006)
