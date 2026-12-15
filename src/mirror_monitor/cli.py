"""Command-line interface for pytorch-mirror-monitor."""

from __future__ import annotations

import argparse
import asyncio
import json
import logging
import os
import sys
from pathlib import Path
from typing import Any

from .config import MonitorConfig
from .storage import MonitorStorage
from .tracker import _regenerate_reports, run_full_diff_only, run_track_sjtu, run_watch_official


def _write_github_outputs(outputs: dict[str, Any]) -> None:
    """Write key=value pairs to $GITHUB_OUTPUT when executing inside GitHub Actions."""
    gh_out = os.getenv("GITHUB_OUTPUT")
    if not gh_out:
        return
    with Path(gh_out).open("a", encoding="utf-8") as fh:
        for k, v in outputs.items():
            if isinstance(v, bool):
                val = "true" if v else "false"
            else:
                val = str(v)
            fh.write(f"{k}={val}\n")


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mirror-monitor",
        description="Track dynamic changes on PyTorch official CPU wheel index and measure SJTU mirror sync lag.",
    )
    parser.add_argument("--data-dir", type=Path, default=None, help="Directory for state/, inbox/, data/, reports/")
    parser.add_argument("--official-url", type=str, default=None, help="Override official wheel index URL")
    parser.add_argument("--sjtu-url", type=str, default=None, help="Override SJTU wheel index URL")
    parser.add_argument("--verbose", action="store_true", help="Enable debug logging")

    sub = parser.add_subparsers(dest="command", required=True)

    p_watch = sub.add_parser("watch", help="Step 1: Fast official-only probe to detect dynamic changes")
    p_watch.add_argument("--loop-interval", type=int, default=0, help="Continuous probe interval in seconds (0=single-shot)")
    p_watch.add_argument("--loop-duration", type=int, default=0, help="Max loop duration in seconds before handoff (0=single-shot)")

    p_track = sub.add_parser(
        "track",
        help="Step 2: Run dynamic full comparison and high-frequency 60s tracking until SJTU sync completes",
    )
    p_track.add_argument("--trigger-reason", default="change_detected", help="Reason recorded in full diff logs")
    p_track.add_argument("--poll-interval", type=int, default=None, help="Polling interval in seconds (default: 60)")
    p_track.add_argument("--max-duration", type=int, default=None, help="Max tracking loop duration in seconds")
    p_track.add_argument("--skip-full-diff", action="store_true", help="Skip the initial full comparison before polling")

    p_diff = sub.add_parser("full-diff", help="Run a single dynamic full comparison (official root ∪ SJTU root)")
    p_diff.add_argument("--trigger-reason", default="manual", help="Reason recorded in full diff logs")

    sub.add_parser("report", help="Regenerate Markdown reports from stored data")
    return parser


def _make_config(args: argparse.Namespace) -> MonitorConfig:
    cfg = MonitorConfig.from_env(data_dir=args.data_dir)
    if args.official_url or args.sjtu_url:
        cfg = MonitorConfig(
            official_url=(args.official_url or cfg.official_url).rstrip("/") + "/",
            sjtu_url=(args.sjtu_url or cfg.sjtu_url).rstrip("/") + "/",
            data_dir=cfg.data_dir,
            official_concurrency=cfg.official_concurrency,
            sjtu_concurrency=cfg.sjtu_concurrency,
            sjtu_min_interval_sec=cfg.sjtu_min_interval_sec,
            request_timeout_sec=cfg.request_timeout_sec,
            max_retries=cfg.max_retries,
            retry_backoff_base_sec=cfg.retry_backoff_base_sec,
            user_agent=cfg.user_agent,
            poll_interval_sec=cfg.poll_interval_sec,
            max_track_duration_sec=cfg.max_track_duration_sec,
            fallback_settle_sec=cfg.fallback_settle_sec,
            item_timeout_sec=cfg.item_timeout_sec,
            max_artifact_probes_per_package=cfg.max_artifact_probes_per_package,
        )
    return cfg


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%H:%M:%S",
    )
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)

    config = _make_config(args)

    if args.command == "watch":
        result = asyncio.run(
            run_watch_official(
                config,
                loop_interval_sec=args.loop_interval,
                loop_duration_sec=args.loop_duration,
            )
        )
        _write_github_outputs(
            {
                "needs_track": result["needs_track"],
                "changes_count": result["changes_count"],
                "trigger_reason": result["trigger_reason"],
                "official_pkg_count": result["official_pkg_count"],
                "is_bootstrap": result["is_bootstrap"],
                "ticks": result["ticks"],
            }
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    if args.command == "track":
        result = asyncio.run(
            run_track_sjtu(
                config,
                trigger_reason=args.trigger_reason,
                skip_initial_full_diff=args.skip_full_diff,
                poll_interval_sec=args.poll_interval,
                max_duration_sec=args.max_duration,
            )
        )
        _write_github_outputs(
            {
                "pending_remaining": result["pending_remaining"],
                "completed_count": result["completed_count"],
                "full_diff_identical": result["full_diff_identical"] if result["full_diff_identical"] is not None else "",
            }
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    if args.command == "full-diff":
        result = asyncio.run(run_full_diff_only(config, trigger_reason=args.trigger_reason))
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    if args.command == "report":
        storage = MonitorStorage(config.data_dir)
        _regenerate_reports(storage)
        print(f"Reports regenerated in {storage.reports_dir}")
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
