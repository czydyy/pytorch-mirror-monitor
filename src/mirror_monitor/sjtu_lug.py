"""Collector for SJTU mirror lug sync worker status and real sync-cycle intervals."""

from __future__ import annotations

import json
import logging
from typing import Any

from .config import MonitorConfig
from .http_client import MirrorHttpClient
from .models import seconds_between, utc_now_iso

logger = logging.getLogger(__name__)


def process_lug_summary(
    summary_payload: dict[str, Any],
    prev_state: dict[str, Any],
    workers: tuple[str, ...],
    observed_at: str | None = None,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Compare new SJTU lug summary JSON against previous state and emit cycle/failure events.

    Emits a cycle event whenever:
      - A tracked worker's LastFinished timestamp advances (recording exact interval_sec since previous sync)
      - First baseline observation of a worker (interval_sec=None, event_kind='baseline')
      - ConsecutiveFailures increases (event_kind='failure')
    """
    now_iso = observed_at or utc_now_iso()
    worker_status = summary_payload.get("WorkerStatus", {})
    prev_workers: dict[str, dict[str, Any]] = dict(prev_state.get("workers", {}))
    next_workers: dict[str, dict[str, Any]] = dict(prev_workers)
    new_events: list[dict[str, Any]] = []

    for worker in workers:
        raw = worker_status.get(worker)
        if not isinstance(raw, dict):
            continue

        last_finished = str(raw.get("LastFinished") or "")
        last_attempt = str(raw.get("LastAttemptFinished") or "")
        state_str = str(raw.get("State") or "")
        idle = bool(raw.get("Idle", state_str != "running"))
        outcome = str(raw.get("LastOutcome") or "")
        result_ok = bool(raw.get("Result", False))
        failures = int(raw.get("ConsecutiveFailures") or 0)

        prev = prev_workers.get(worker)
        running_started_at = prev.get("running_started_at", "") if prev else ""

        if not idle or state_str.lower() == "running":
            if not running_started_at:
                running_started_at = now_iso

        if prev is None:
            # First time observing this worker: record baseline
            new_events.append(
                {
                    "observed_at": now_iso,
                    "worker": worker,
                    "event_kind": "baseline",
                    "last_finished": last_finished,
                    "prev_last_finished": "",
                    "interval_sec": None,
                    "observed_run_duration_sec": None,
                    "outcome": outcome,
                    "result_ok": result_ok,
                    "consecutive_failures": failures,
                }
            )
            if idle:
                running_started_at = ""
        else:
            prev_finished = str(prev.get("last_finished") or "")
            prev_failures = int(prev.get("consecutive_failures") or 0)

            if last_finished and last_finished != prev_finished:
                interval_sec = seconds_between(prev_finished, last_finished) if prev_finished else None
                run_dur = seconds_between(running_started_at, last_finished) if running_started_at else None
                if run_dur is not None and run_dur < 0:
                    run_dur = None
                new_events.append(
                    {
                        "observed_at": now_iso,
                        "worker": worker,
                        "event_kind": "sync_finished",
                        "last_finished": last_finished,
                        "prev_last_finished": prev_finished,
                        "interval_sec": interval_sec,
                        "observed_run_duration_sec": run_dur,
                        "outcome": outcome,
                        "result_ok": result_ok,
                        "consecutive_failures": failures,
                    }
                )
                if idle:
                    running_started_at = ""
            elif failures > prev_failures:
                new_events.append(
                    {
                        "observed_at": now_iso,
                        "worker": worker,
                        "event_kind": "failure",
                        "last_finished": last_finished,
                        "prev_last_finished": prev_finished,
                        "interval_sec": None,
                        "observed_run_duration_sec": None,
                        "outcome": outcome,
                        "result_ok": result_ok,
                        "consecutive_failures": failures,
                    }
                )
                if idle:
                    running_started_at = ""
            elif idle:
                running_started_at = ""

        next_workers[worker] = {
            "last_finished": last_finished,
            "last_attempt_finished": last_attempt,
            "state": state_str,
            "idle": idle,
            "outcome": outcome,
            "result_ok": result_ok,
            "consecutive_failures": failures,
            "running_started_at": running_started_at,
            "last_observed_at": now_iso,
        }

    next_state = {
        "updated_at": now_iso,
        "source_url": prev_state.get("source_url", ""),
        "workers": next_workers,
    }
    return next_state, new_events


async def poll_sjtu_lug_once(
    client: MirrorHttpClient,
    config: MonitorConfig,
    prev_state: dict[str, Any],
) -> tuple[dict[str, Any], list[dict[str, Any]], str]:
    """Fetch SJTU lug summary JSON once and return (next_state, new_events, error_msg)."""
    res = await client.fetch_html(config.sjtu_lug_summary_url, host_group="sjtu")
    if res.status != 200:
        err = res.error or f"HTTP {res.status}"
        logger.warning("Failed to fetch SJTU lug summary: %s", err)
        return prev_state, [], err
    try:
        payload = json.loads(res.text)
    except json.JSONDecodeError as exc:
        err = f"Invalid JSON from lug summary: {exc}"
        logger.warning(err)
        return prev_state, [], err

    next_state, new_events = process_lug_summary(
        payload,
        prev_state={**prev_state, "source_url": config.sjtu_lug_summary_url},
        workers=config.sjtu_lug_workers,
    )
    return next_state, new_events, ""
