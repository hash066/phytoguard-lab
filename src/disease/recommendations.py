"""Map risk language to cited guidance. Never emit a pesticide prescription from a probability."""

from __future__ import annotations

LEVELS = {
    "environmental_suitability": "Weather is consistent with a favourable environment. This is not pathogen presence.",
    "predicted_risk": "Model risk under weather features only. Not a confirmed outbreak.",
    "confirmed_disease": "Requires field diagnosis. Then follow the local SAU / ICAR / Coffee Board advisory.",
}


def farmer_card(crop: str, horizon_days: int, evidence_level: str) -> dict:
    if evidence_level not in LEVELS:
        raise ValueError("Unknown evidence level")
    return {
        "crop": crop,
        "horizon_days": horizon_days,
        "evidence_level": evidence_level,
        "message": LEVELS[evidence_level],
        "actions": [
            "Inspect documented symptoms on the relevant plant parts.",
            "Record date, severity, and location; do not rely on this card alone.",
            "Check the current local agricultural advisory before any chemical control.",
        ],
        "chemical_advice": None,
    }
