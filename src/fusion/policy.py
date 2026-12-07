from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class FusionDecision:
    allowed: bool
    reason: str
    mode: str  # "result" | "framework_only" | "forbidden"


def fusion_allowed(
    *,
    pathogen_observation: bool,
    source_coords: bool,
    receptor_coords: bool,
    time_compatible: bool,
    dispersal_mode_airborne: bool,
    exposure_from_forecast_origin_only: bool,
) -> FusionDecision:
    if not (source_coords and receptor_coords and time_compatible):
        return FusionDecision(False, "Missing source/receptor/time alignment.", "framework_only")
    if not pathogen_observation:
        return FusionDecision(
            False,
            "Wind or puff exposure without pathogen evidence is not an arrival claim.",
            "framework_only",
        )
    if not dispersal_mode_airborne:
        return FusionDecision(
            False,
            "Pathogen dispersal is not primarily airborne; do not force long-range puff fusion.",
            "framework_only",
        )
    if not exposure_from_forecast_origin_only:
        return FusionDecision(False, "Exposure used future information (leakage).", "forbidden")
    return FusionDecision(True, "Ablation against weather-only is permitted.", "result")
