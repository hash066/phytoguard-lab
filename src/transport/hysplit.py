"""HYSPLIT is not available until NOAA tools are installed. Do not invent trajectories."""

HYSPLIT_NOT_AVAILABLE = "HYSPLIT_NOT_AVAILABLE"


def run(*_args, **_kwargs):
    raise RuntimeError(
        HYSPLIT_NOT_AVAILABLE
        + ": register at https://www.arl.noaa.gov/hysplit/ and re-run the CAPTEX protocol. "
        "Do not substitute ERA5 wind direction for HYSPLIT output in a results table."
    )
