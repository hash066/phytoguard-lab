from src.fusion.policy import fusion_allowed


def test_framework_without_pathogen():
    decision = fusion_allowed(
        pathogen_observation=False,
        source_coords=True,
        receptor_coords=True,
        time_compatible=True,
        dispersal_mode_airborne=True,
        exposure_from_forecast_origin_only=True,
    )
    assert decision.allowed is False
    assert decision.mode == "framework_only"


def test_result_when_all_flags_true():
    decision = fusion_allowed(
        pathogen_observation=True,
        source_coords=True,
        receptor_coords=True,
        time_compatible=True,
        dispersal_mode_airborne=True,
        exposure_from_forecast_origin_only=True,
    )
    assert decision.allowed is True
    assert decision.mode == "result"


def test_current_india_case_is_framework_only():
    """Phase 0: no CAPTEX–coffee link, no spore traps."""
    decision = fusion_allowed(
        pathogen_observation=False,
        source_coords=False,
        receptor_coords=True,
        time_compatible=False,
        dispersal_mode_airborne=False,
        exposure_from_forecast_origin_only=True,
    )
    assert decision.mode == "framework_only"
