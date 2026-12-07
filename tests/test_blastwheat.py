import pandas as pd
import pytest

from src.disease.blastwheat import load_panel
from src.disease.schema import CANONICAL
from src.disease.train_baselines import main, run


def test_blastwheat_uses_canonical_columns_and_not_india(tmp_path, monkeypatch):
    raw = tmp_path / "blastwheat.json"
    raw.write_text(
        """[
          {"heading": "15/09/2017", "inc_mean": 12.0, "latitude": -22.0, "longitude": -51.0,
           "year": 2017, "location": "SiteA"},
          {"heading": "20/09/2018", "inc_mean": 30.0, "latitude": -22.0, "longitude": -51.0,
           "year": 2018, "location": "SiteA"}
        ]""",
        encoding="utf-8",
    )
    days = pd.date_range("2012-01-01", "2020-12-31", freq="D")
    wx = pd.DataFrame(
        {
            "date": days,
            "tmin": 18.0,
            "tmax": 28.0,
            "rh": 70.0,
            "rainfall": 2.0,
        }
    )

    monkeypatch.setattr(
        "src.disease.blastwheat.download_raw", lambda path=raw, force=False: path
    )
    monkeypatch.setattr("src.disease.blastwheat.fetch_point", lambda *a, **k: wx)

    frame = load_panel(raw)
    assert list(frame.columns) == CANONICAL
    assert set(frame["crop"]) == {"wheat"}
    assert set(frame["disease"]) == {"wheat_blast"}
    assert set(frame["region"]) == {"Brazil"}
    assert len(frame) == 2
    payload = run(frame, publication=False, note="test")
    assert payload["publication_run"] is False
    assert payload["held_out_season"] == "2018"
    assert "no_skill_mean" in payload["models"]
    assert "no_skill_prevalence" in payload["models"]


def test_blast_wheat_publication_still_refused():
    with pytest.raises(SystemExit, match="Publication scoring refused"):
        main(["--blast-wheat", "--publication"])
