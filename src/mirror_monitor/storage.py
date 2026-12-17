"""File-backed JSON / JSONL storage with disjoint ownership between Step 1 and Step 2."""

from __future__ import annotations

import json
import re
from datetime import timedelta, timezone
from pathlib import Path
from typing import Any

from .models import OfficialSnapshot, SyncTrackItem, parse_iso_utc, utc_now_iso

CST = timezone(timedelta(hours=8))


class MonitorStorage:
    """Manages state/, inbox/, data/, and reports/ under data_dir.

    File ownership design (zero git merge conflicts across concurrent workflows):
      - Step 1 (watch-official) ONLY writes:
          state/official_snapshot.json, state/sjtu_lug_state.json,
          inbox/*.json, data/watch_runs.jsonl, data/sjtu_sync_cycles.jsonl,
          data/sjtu_health.jsonl, reports/sjtu_sync_cycles.md
      - Step 2 (track-sjtu-sync) ONLY writes:
          state/pending_sync.json, data/events.jsonl, data/full_diffs.jsonl,
          data/daily/*.json, data/history/*.json, data/availability.jsonl,
          reports/summary.md, reports/latest_diff.md, reports/daily/*.md,
          reports/history/*.md (and removes consumed inbox/*.json files)
    """

    def __init__(self, data_dir: Path) -> None:
        self.data_dir = Path(data_dir)
        self.state_dir = self.data_dir / "state"
        self.inbox_dir = self.data_dir / "inbox"
        self.logs_dir = self.data_dir / "data"
        self.daily_data_dir = self.logs_dir / "daily"
        self.history_data_dir = self.logs_dir / "history"
        self.reports_dir = self.data_dir / "reports"
        self.daily_reports_dir = self.reports_dir / "daily"
        self.history_reports_dir = self.reports_dir / "history"

        self.official_snapshot_path = self.state_dir / "official_snapshot.json"
        self.sjtu_lug_state_path = self.state_dir / "sjtu_lug_state.json"
        self.pending_sync_path = self.state_dir / "pending_sync.json"
        self.watch_runs_path = self.logs_dir / "watch_runs.jsonl"
        self.sjtu_sync_cycles_path = self.logs_dir / "sjtu_sync_cycles.jsonl"
        self.sjtu_health_path = self.logs_dir / "sjtu_health.jsonl"
        self.events_path = self.logs_dir / "events.jsonl"
        self.full_diffs_path = self.logs_dir / "full_diffs.jsonl"
        self.availability_path = self.logs_dir / "availability.jsonl"
        self.summary_report_path = self.reports_dir / "summary.md"
        self.latest_diff_report_path = self.reports_dir / "latest_diff.md"
        self.changes_report_path = self.reports_dir / "changes.md"
        self.sjtu_cycles_report_path = self.reports_dir / "sjtu_sync_cycles.md"

    def ensure_dirs(self) -> None:
        for d in (
            self.state_dir,
            self.inbox_dir,
            self.logs_dir,
            self.daily_data_dir,
            self.history_data_dir,
            self.reports_dir,
            self.daily_reports_dir,
            self.history_reports_dir,
        ):
            d.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def _atomic_write_text(path: Path, text: str) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(path.suffix + ".tmp")
        tmp.write_text(text, encoding="utf-8")
        tmp.replace(path)

    @staticmethod
    def _append_jsonl(path: Path, record: dict[str, Any]) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")

    @staticmethod
    def _read_jsonl(path: Path) -> list[dict[str, Any]]:
        if not path.exists():
            return []
        out: list[dict[str, Any]] = []
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                continue
        return out

    # --- Official Snapshot (Step 1) ---

    def load_official_snapshot(self) -> OfficialSnapshot | None:
        if not self.official_snapshot_path.exists():
            return None
        raw = json.loads(self.official_snapshot_path.read_text(encoding="utf-8"))
        return OfficialSnapshot.from_dict(raw)

    def save_official_snapshot(self, snapshot: OfficialSnapshot) -> None:
        self.ensure_dirs()
        self._atomic_write_text(
            self.official_snapshot_path,
            json.dumps(snapshot.to_dict(), ensure_ascii=False, indent=2) + "\n",
        )

    # --- Inbox Handoff (Step 1 writes, Step 2 consumes) ---

    def write_inbox_events(self, items: list[SyncTrackItem], batch_ts: str | None = None) -> Path | None:
        if not items:
            return None
        self.ensure_dirs()
        ts = (batch_ts or utc_now_iso()).replace("-", "").replace(":", "")
        path = self.inbox_dir / f"{ts}_{len(items)}.json"
        counter = 1
        while path.exists():
            path = self.inbox_dir / f"{ts}_{len(items)}_{counter}.json"
            counter += 1
        payload = {"created_at": batch_ts or utc_now_iso(), "items": [it.to_dict() for it in items]}
        self._atomic_write_text(path, json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
        return path

    def list_inbox_files(self) -> list[Path]:
        if not self.inbox_dir.exists():
            return []
        return sorted(self.inbox_dir.glob("*.json"))

    def consume_inbox_events(self) -> list[SyncTrackItem]:
        """Read all inbox files and remove them once loaded into memory."""
        items: list[SyncTrackItem] = []
        for path in self.list_inbox_files():
            raw = json.loads(path.read_text(encoding="utf-8"))
            for item_dict in raw.get("items", []):
                items.append(SyncTrackItem.from_dict(item_dict))
            path.unlink(missing_ok=True)
        return items

    # --- Pending Sync Queue (Step 2 owns, Step 1 read-only) ---

    def load_pending_items(self) -> list[SyncTrackItem]:
        if not self.pending_sync_path.exists():
            return []
        raw = json.loads(self.pending_sync_path.read_text(encoding="utf-8"))
        return [SyncTrackItem.from_dict(d) for d in raw.get("items", [])]

    def save_pending_items(self, items: list[SyncTrackItem]) -> None:
        self.ensure_dirs()
        payload = {"updated_at": utc_now_iso(), "count": len(items), "items": [it.to_dict() for it in items]}
        self._atomic_write_text(self.pending_sync_path, json.dumps(payload, ensure_ascii=False, indent=2) + "\n")

    def has_pending_work(self) -> bool:
        return bool(self.list_inbox_files()) or bool(self.load_pending_items())

    # --- Append-only Logs ---

    def append_watch_run(self, record: dict[str, Any]) -> None:
        self._append_jsonl(self.watch_runs_path, record)

    def read_watch_runs(self) -> list[dict[str, Any]]:
        return self._read_jsonl(self.watch_runs_path)

    def append_completed_events(self, items: list[SyncTrackItem]) -> None:
        for item in items:
            self._append_jsonl(self.events_path, item.to_dict())

    def read_completed_events(self) -> list[SyncTrackItem]:
        return [SyncTrackItem.from_dict(d) for d in self._read_jsonl(self.events_path)]

    def append_full_diff(self, record: dict[str, Any]) -> None:
        """Append lean summary record (without bulky per-package detail array) to full_diffs.jsonl."""
        lean = {k: v for k, v in record.items() if k != "packages_detail"}
        self._append_jsonl(self.full_diffs_path, lean)

    def save_full_diff_archive(
        self,
        full_record: dict[str, Any],
        diff_markdown: str,
    ) -> dict[str, str]:
        """Persist complete per-package JSON & Markdown archive for every full diff.

        - Always saves timestamped archive under data/history/ and reports/history/
        - For daily audits (trigger_reason starting with 'daily'), ALSO saves canonical
          date-keyed files under data/daily/YYYY-MM-DD.json and reports/daily/YYYY-MM-DD.md
          (UTC+8 date) so daily snapshots are permanently preserved and never overwritten.
        """
        self.ensure_dirs()
        dt = parse_iso_utc(full_record.get("run_at"))
        dt_cst = dt.astimezone(CST) if dt else None
        date_str = dt_cst.strftime("%Y-%m-%d") if dt_cst else utc_now_iso()[:10]
        ts_str = dt_cst.strftime("%Y-%m-%d_%H%M%S") if dt_cst else utc_now_iso().replace(":", "").replace("-", "")

        raw_reason = str(full_record.get("trigger_reason", "manual"))
        safe_reason = re.sub(r"[^a-zA-Z0-9_-]+", "_", raw_reason).strip("_")[:40] or "manual"
        stem = f"{ts_str}_{safe_reason}"

        json_text = json.dumps(full_record, ensure_ascii=False, indent=2) + "\n"

        if raw_reason.lower().startswith("daily"):
            daily_json = self.daily_data_dir / f"{date_str}.json"
            daily_md = self.daily_reports_dir / f"{date_str}.md"
            self._atomic_write_text(daily_json, json_text)
            self._atomic_write_text(daily_md, diff_markdown)
            return {
                "archive_json": f"data/daily/{daily_json.name}",
                "archive_report": f"daily/{daily_md.name}",
            }

        hist_json = self.history_data_dir / f"{stem}.json"
        hist_md = self.history_reports_dir / f"{stem}.md"
        self._atomic_write_text(hist_json, json_text)
        self._atomic_write_text(hist_md, diff_markdown)
        return {
            "archive_json": f"data/history/{hist_json.name}",
            "archive_report": f"history/{hist_md.name}",
        }

    def read_full_diffs(self) -> list[dict[str, Any]]:
        return self._read_jsonl(self.full_diffs_path)

    def append_availability(self, record: dict[str, Any]) -> None:
        self._append_jsonl(self.availability_path, record)

    def read_availability(self) -> list[dict[str, Any]]:
        return self._read_jsonl(self.availability_path)

    def load_sjtu_lug_state(self) -> dict[str, Any]:
        if not self.sjtu_lug_state_path.exists():
            return {}
        return json.loads(self.sjtu_lug_state_path.read_text(encoding="utf-8"))

    def save_sjtu_lug_state(self, state: dict[str, Any]) -> None:
        self.ensure_dirs()
        self._atomic_write_text(
            self.sjtu_lug_state_path,
            json.dumps(state, ensure_ascii=False, indent=2) + "\n",
        )

    def append_sjtu_sync_cycles(self, events: list[dict[str, Any]]) -> None:
        for ev in events:
            self._append_jsonl(self.sjtu_sync_cycles_path, ev)

    def read_sjtu_sync_cycles(self) -> list[dict[str, Any]]:
        return self._read_jsonl(self.sjtu_sync_cycles_path)

    def append_sjtu_health(self, record: dict[str, Any]) -> None:
        self._append_jsonl(self.sjtu_health_path, record)

    def read_sjtu_health(self) -> list[dict[str, Any]]:
        return self._read_jsonl(self.sjtu_health_path)

    def write_sjtu_cycles_report(self, md: str) -> None:
        self.ensure_dirs()
        self._atomic_write_text(self.sjtu_cycles_report_path, md)

    # --- Reports ---

    def write_reports(
        self,
        summary_md: str,
        latest_diff_md: str | None = None,
        changes_md: str | None = None,
    ) -> None:
        self.ensure_dirs()
        self._atomic_write_text(self.summary_report_path, summary_md)
        if latest_diff_md is not None:
            self._atomic_write_text(self.latest_diff_report_path, latest_diff_md)
        if changes_md is not None:
            self._atomic_write_text(self.changes_report_path, changes_md)
