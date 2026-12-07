"""Weekly public BlastWheat refresh. Not India. Never a publication run."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from .blastwheat import load_panel
from .train_baselines import run, run_expanding

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "interim" / "blastwheat_last_run.json"
TASK_NAME = "PhytoGuard-public-blastwheat"
NOTE = (
    "Scheduled public r4pde BlastWheat (Brazil) + NASA POWER. "
    "Not India. Not coffee. publication_run stays false."
)


def refresh(force_download: bool = False, min_test: int = 8) -> dict:
    frame = load_panel(force_download=force_download)
    payload = run(frame, publication=False, note=NOTE, min_test=min_test)
    try:
        payload["expanding_origin"] = run_expanding(
            frame, publication=False, note=NOTE, min_test=min_test
        )
    except ValueError:
        payload["expanding_origin"] = []
    payload["ran_at"] = datetime.now(timezone.utc).isoformat()
    payload["n_rows"] = int(len(frame))
    payload["schedule_reason"] = (
        "Weekly, not hourly: BlastWheat is a closed 2012–2020 table; "
        "NASA POWER for those years does not change every hour."
    )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return payload


def install_weekly_task() -> None:
    python = str(sys.executable).replace("'", "''")
    root = str(ROOT).replace("'", "''")
    ps = f"""
$action = New-ScheduledTaskAction -Execute '{python}' -Argument '-u -m src.disease.refresh_public' -WorkingDirectory '{root}'
$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Sunday -At 3:30am
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Hours 1)
Register-ScheduledTask -TaskName '{TASK_NAME}' -Action $action -Trigger $trigger -Settings $settings -Force | Out-Null
"""
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--force-download",
        action="store_true",
        help="Re-fetch BlastWheat JSON before scoring.",
    )
    parser.add_argument(
        "--install-task",
        action="store_true",
        help="Register a weekly Windows scheduled task (Sunday 03:30).",
    )
    args = parser.parse_args(argv)
    if args.install_task:
        install_weekly_task()
        print(json.dumps({"task": TASK_NAME, "schedule": "weekly Sunday 03:30"}))
        return 0
    print(json.dumps(refresh(force_download=args.force_download), indent=2), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
