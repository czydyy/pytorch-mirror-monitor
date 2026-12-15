"""Unit tests for SJTU lug sync-cycle detection and Markdown rendering."""

from mirror_monitor.report import render_sjtu_sync_cycles_markdown, render_summary_markdown
from mirror_monitor.sjtu_lug import process_lug_summary


def test_process_lug_summary_baseline_sync_and_failure():
    workers = ("pytorch-wheels", "pypi-packages")

    # 1. Initial baseline observation
    p1 = {
        "WorkerStatus": {
            "pytorch-wheels": {
                "Result": True,
                "LastFinished": "2026-12-15T08:00:00Z",
                "Idle": True,
                "State": "idle",
                "LastOutcome": "success",
                "ConsecutiveFailures": 0,
            },
            "pypi-packages": {
                "Result": True,
                "LastFinished": "2026-12-15T06:00:00Z",
                "Idle": True,
                "State": "idle",
                "LastOutcome": "success",
                "ConsecutiveFailures": 0,
            },
        }
    }
    st1, ev1 = process_lug_summary(p1, {}, workers, observed_at="2026-12-15T08:05:00Z")
    assert len(ev1) == 2
    assert all(e["event_kind"] == "baseline" for e in ev1)

    # 2. Same LastFinished, pytorch-wheels starts running -> no new event yet, records running_started_at
    p2 = {
        "WorkerStatus": {
            "pytorch-wheels": {
                "Result": True,
                "LastFinished": "2026-12-15T08:00:00Z",
                "Idle": False,
                "State": "running",
                "LastOutcome": "success",
                "ConsecutiveFailures": 0,
            },
            "pypi-packages": p1["WorkerStatus"]["pypi-packages"],
        }
    }
    st2, ev2 = process_lug_summary(p2, st1, workers, observed_at="2026-12-15T11:55:00Z")
    assert ev2 == []
    assert st2["workers"]["pytorch-wheels"]["running_started_at"] == "2026-12-15T11:55:00Z"

    # 3. pytorch-wheels finishes 4h later -> emits sync_finished with interval_sec=14400 & run_dur=300
    p3 = {
        "WorkerStatus": {
            "pytorch-wheels": {
                "Result": True,
                "LastFinished": "2026-12-15T12:00:00Z",
                "Idle": True,
                "State": "idle",
                "LastOutcome": "success",
                "ConsecutiveFailures": 0,
            },
            "pypi-packages": {
                "Result": False,
                "LastFinished": "2026-12-15T06:00:00Z",
                "Idle": True,
                "State": "idle",
                "LastOutcome": "failed",
                "ConsecutiveFailures": 1,
            },
        }
    }
    st3, ev3 = process_lug_summary(p3, st2, workers, observed_at="2026-12-15T12:01:00Z")
    assert len(ev3) == 2
    by_w = {e["worker"]: e for e in ev3}
    assert by_w["pytorch-wheels"]["event_kind"] == "sync_finished"
    assert by_w["pytorch-wheels"]["interval_sec"] == 14400.0
    assert by_w["pytorch-wheels"]["observed_run_duration_sec"] == 300.0
    assert by_w["pypi-packages"]["event_kind"] == "failure"
    assert by_w["pypi-packages"]["consecutive_failures"] == 1

    all_events = ev1 + ev3
    cycles_md = render_sjtu_sync_cycles_markdown(lug_state=st3, lug_cycles=all_events)
    assert "pytorch-wheels" in cycles_md
    assert "4h 0m" in cycles_md

    summary_md = render_summary_markdown(
        watch_runs=[],
        completed_events=[],
        pending_items=[],
        full_diffs=[],
        availability_logs=[],
        sjtu_lug_state=st3,
        sjtu_sync_cycles=all_events,
    )
    assert "交大后台同步频次实测" in summary_md
    assert "4h 0m" in summary_md
