"""Meteorology-aware wind baselines. Not HYSPLIT. Inert tracer only."""

from __future__ import annotations

import numpy as np
import pandas as pd

from . import gaussian_puff, wind_vector


def transport_bearing_deg(u, v):
    """Direction the air moves toward, degrees clockwise from north."""
    return np.rad2deg(np.arctan2(np.asarray(u, dtype=float), np.asarray(v, dtype=float))) % 360.0


def speed_kmh_from_uv(u, v):
    return np.hypot(np.asarray(u, dtype=float), np.asarray(v, dtype=float)) * 3.6


def score_time_varying(east_km, north_km, hours, bearing_deg, speed_kmh, corridor_km=25.0):
    east_km, north_km, hours = np.asarray(east_km), np.asarray(north_km), np.asarray(hours)
    bearing_deg, speed_kmh = np.asarray(bearing_deg, dtype=float), np.asarray(speed_kmh, dtype=float)
    rad = np.deg2rad(bearing_deg)
    down = east_km * np.sin(rad) + north_km * np.cos(rad)
    cross = east_km * np.cos(rad) - north_km * np.sin(rad)
    center = speed_kmh * hours
    along_ok = (down > 0) & (np.abs(down - center) < 0.75 * np.maximum(center, 1.0))
    cross_ok = np.abs(cross) < corridor_km + 0.15 * hours * speed_kmh
    return np.where(along_ok & cross_ok, 1.0 / (1.0 + down * 0.006), 0.0)


def puff_time_varying(east_km, north_km, hours, bearing_deg, speed_kmh, crosswind_growth):
    east_km, north_km, hours = np.asarray(east_km), np.asarray(north_km), np.asarray(hours)
    bearing_deg, speed_kmh = np.asarray(bearing_deg, dtype=float), np.asarray(speed_kmh, dtype=float)
    rad = np.deg2rad(bearing_deg)
    down = east_km * np.sin(rad) + north_km * np.cos(rad)
    cross = east_km * np.cos(rad) - north_km * np.sin(rad)
    hours = np.maximum(hours, 1.0)
    center = speed_kmh * hours
    along_sigma = 35.0 + hours * 5.0
    cross_sigma = 15.0 + hours * crosswind_growth
    gauss = np.exp(-0.5 * (cross / cross_sigma) ** 2) * np.exp(
        -0.5 * ((down - center) / along_sigma) ** 2
    )
    gauss = np.where(down <= 0, 0.0, gauss)
    return gauss / (1.0 + down * 0.006)


def _nearest_source_cell(work: pd.DataFrame, source_lat, source_lon) -> pd.DataFrame:
    if not {"lat", "lon"}.issubset(work.columns):
        return work
    if work[["lat", "lon"]].drop_duplicates().shape[0] == 1:
        return work
    lon0 = float(source_lon) % 360.0
    dlon = (work["lon"].to_numpy(dtype=float) - lon0 + 180.0) % 360.0 - 180.0
    dist = (work["lat"].to_numpy(dtype=float) - float(source_lat)) ** 2 + dlon**2
    picked = work.assign(_dist=dist).sort_values("_dist").groupby("time", as_index=False).first()
    return picked.drop(columns="_dist")


def interpolate_uv_at_source(wind: pd.DataFrame, sample_times, source_lat, source_lon) -> pd.DataFrame:
    work = wind.copy()
    work["time"] = pd.to_datetime(work["time"], utc=True)
    sample_times = pd.to_datetime(sample_times, utc=True)
    nearest = _nearest_source_cell(work, source_lat, source_lon)
    nearest = nearest.sort_values("time").drop_duplicates("time")
    idx = nearest.set_index("time")
    x_new = np.asarray(sample_times.astype("int64"), dtype=float)
    x_old = np.asarray(idx.index.astype("int64"), dtype=float)
    out = pd.DataFrame({"time": sample_times})
    for col in ("u10", "v10"):
        out[col] = np.interp(x_new, x_old, idx[col].to_numpy(dtype=float))
    out["bearing_deg"] = transport_bearing_deg(out["u10"], out["v10"])
    out["speed_kmh"] = speed_kmh_from_uv(out["u10"], out["v10"])
    return out


def integrate_source_trajectory(wind: pd.DataFrame, release, hours_grid, source_lat, source_lon):
    """Euler trajectory using source-cell u/v (time-varying, spatially static winds)."""
    release = pd.Timestamp(release, tz="UTC")
    times = pd.to_datetime(pd.DatetimeIndex([release + pd.Timedelta(hours=float(h)) for h in hours_grid]), utc=True)
    uv = interpolate_uv_at_source(wind, times, source_lat, source_lon)
    lat = float(source_lat)
    lon = float(source_lon) % 360.0
    east = [0.0]
    north = [0.0]
    lats = [lat]
    lons = [lon]
    for i in range(1, len(uv)):
        dt_h = (times[i] - times[i - 1]) / np.timedelta64(1, "h")
        de_km = float(uv.iloc[i - 1]["u10"]) * dt_h * 3.6
        dn_km = float(uv.iloc[i - 1]["v10"]) * dt_h * 3.6
        east.append(east[-1] + de_km)
        north.append(north[-1] + dn_km)
        lat = lat + dn_km / 111.0
        lon = lon + de_km / (111.0 * max(np.cos(np.deg2rad(lat)), 0.2))
        lats.append(lat)
        lons.append(lon)
    return pd.DataFrame(
        {
            "hours": np.asarray(hours_grid, dtype=float),
            "center_east_km": east,
            "center_north_km": north,
            "lat": lats,
            "lon": lons,
            "bearing_deg": uv["bearing_deg"].to_numpy(),
            "speed_kmh": uv["speed_kmh"].to_numpy(),
        }
    )


def trajectory_puff(east_km, north_km, center_east, center_north, hours, growth=4.0):
    de = np.asarray(east_km) - np.asarray(center_east)
    dn = np.asarray(north_km) - np.asarray(center_north)
    hours = np.maximum(np.asarray(hours, dtype=float), 1.0)
    dist2 = de**2 + dn**2
    sigma = 15.0 + hours * growth
    gauss = np.exp(-0.5 * dist2 / (sigma**2))
    return gauss / (1.0 + np.sqrt(np.maximum(dist2, 0.0)) * 0.006)


def lookup_centers(traj: pd.DataFrame, hours):
    hours = np.asarray(hours, dtype=float)
    east = np.interp(hours, traj["hours"], traj["center_east_km"])
    north = np.interp(hours, traj["hours"], traj["center_north_km"])
    return east, north


def constant_features(east, north, hours, bearing, speed, growth, kind: str):
    if kind == "wind_vector":
        return wind_vector.score(east, north, hours, bearing, speed)
    return gaussian_puff.footprint(east, north, hours, bearing, speed, growth)
