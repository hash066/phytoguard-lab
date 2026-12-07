"""Supervisor-facing demo. Not an operational forecast."""

from __future__ import annotations

import json
from pathlib import Path

from src.disease.recommendations import farmer_card
from src.fusion.policy import fusion_allowed

ROOT = Path(__file__).resolve().parents[1]
STATUS = ROOT / "research" / "STATUS.md"


def snapshot() -> dict:
    fusion = fusion_allowed(
        pathogen_observation=False,
        source_coords=False,
        receptor_coords=True,
        time_compatible=False,
        dispersal_mode_airborne=False,
        exposure_from_forecast_origin_only=True,
    )
    card = farmer_card("coffee seedling (illustrative)", 7, "environmental_suitability")
    return {
        "operational": False,
        "publication_scoring": False,
        "overall_q1_disease_paper_pct": 25,
        "overall_methods_transport_paper_pct": 45,
        "overall_lab_demo_pct": 60,
        "fusion": {"allowed": fusion.allowed, "mode": fusion.mode, "reason": fusion.reason},
        "farmer_card": card,
        "train_where": "laptop CPU — see docs/TRAINING.md",
        "status_file": str(STATUS),
    }


def main() -> int:
    payload = snapshot()
    print(json.dumps(payload, indent=2))
    print("\n--- farmer card (mock) ---")
    print(payload["farmer_card"]["message"])
    for line in payload["farmer_card"]["actions"]:
        print(f"- {line}")
    print("Chemical advice:", payload["farmer_card"]["chemical_advice"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
