import json

from src.disease.refresh_public import TASK_NAME, install_weekly_task, refresh


def test_refresh_writes_interim_json_and_stays_unpublished(tmp_path, monkeypatch):
    out = tmp_path / "blastwheat_last_run.json"
    monkeypatch.setattr("src.disease.refresh_public.OUT", out)
    monkeypatch.setattr(
        "src.disease.refresh_public.load_panel",
        lambda force_download=False: __import__("pandas").DataFrame(
            {
                "date": __import__("pandas").to_datetime(["2018-05-01", "2019-05-01"]),
                "season": [2018, 2019],
                "rainfall": [10.0, 12.0],
                "tmin": [18.0, 19.0],
                "tmax": [28.0, 29.0],
                "rh_min": [60.0, 61.0],
                "rh_max": [80.0, 81.0],
                "incidence": [10.0, 40.0],
            }
        ),
    )
    payload = refresh(min_test=1)
    saved = json.loads(out.read_text(encoding="utf-8"))
    assert payload["publication_run"] is False
    assert saved["publication_run"] is False
    assert saved["n_rows"] == 2
    assert TASK_NAME.startswith("PhytoGuard")


def test_install_task_uses_execute_not_unquoted_cmd(monkeypatch):
    captured = {}

    def fake_run(cmd, check):
        captured["cmd"] = cmd
        captured["check"] = check

    monkeypatch.setattr("src.disease.refresh_public.subprocess.run", fake_run)
    install_weekly_task()
    ps = captured["cmd"][3]
    assert captured["cmd"][:3] == ["powershell", "-NoProfile", "-Command"]
    assert "New-ScheduledTaskAction" in ps
    assert "-Execute" in ps
    assert "-WorkingDirectory" in ps
    assert "cmd /c" not in ps
    assert "/TR" not in ps
