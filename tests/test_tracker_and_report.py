"""Unit tests for 60s sync state machine (404 window, fallback, S3 cache) and Markdown reports."""

from __future__ import annotations

import asyncio
from pathlib import Path

from mirror_monitor.config import MonitorConfig
from mirror_monitor.http_client import FetchResult
from mirror_monitor.models import ArtifactProbeResult, SyncTrackItem
from mirror_monitor.report import render_changes_markdown, render_latest_diff_markdown, render_summary_markdown
from mirror_monitor.storage import MonitorStorage
from mirror_monitor.tracker import _poll_once, merge_pending_items, run_watch_official


class FakeHttpClient:
    """Deterministic fake client to test multi-tick SJTU sync transitions."""

    def __init__(self, script: list[dict]) -> None:
        self.script = script
        self.step = 0

    def advance(self) -> None:
        self.step += 1

    async def fetch_html(self, url: str, *, host_group: str, etag: str | None = None, max_redirects: int = 4) -> FetchResult:
        state = self.script[min(self.step, len(self.script) - 1)]
        html = state["pages"].get(url)
        if html is None:
            return FetchResult(url=url, final_url=url, status=404, elapsed_ms=20.0, error="HTTP 404")
        return FetchResult(url=url, final_url=url, status=200, text=html, elapsed_ms=25.0)

    async def probe_artifact(self, url: str, *, host_group: str = "sjtu", max_hops: int = 6) -> ArtifactProbeResult:
        state = self.script[min(self.step, len(self.script) - 1)]
        probe = state["probes"][url]
        return ArtifactProbeResult(
            probed_at=state["now"],
            initial_url=url,
            final_url=probe["final_url"],
            final_status=probe["status"],
            hop_count=probe.get("hops", 2),
            redirect_chain=[],
            classification=probe["classification"],
            content_length=probe.get("cl"),
            elapsed_ms=50.0,
        )


def test_poll_lifecycle_404_window_to_s3_cached():
    cfg = MonitorConfig(data_dir=Path("unused"))
    pkg_url = "https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/torch/"
    whl_url = "https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/torch-2.16.0+cpu.whl"
    meta_url = whl_url + ".metadata"

    item = SyncTrackItem(
        event_id="ev1",
        change_type="file_added",
        package="torch",
        filename="torch-2.16.0+cpu.whl",
        expected_sha256="deadbeef",
        expected_core_metadata="sha256=cafebabe",
        official_upload_time="2026-12-15T01:00:00Z",
        official_detected_at="2026-12-15T01:05:00Z",
        probe_artifact=True,
    )

    sjtu_html_with_file = (
        '<a href="/pytorch-wheels/cpu/torch-2.16.0+cpu.whl#sha256=deadbeef" '
        'data-core-metadata="sha256=cafebabe">torch-2.16.0+cpu.whl</a>'
    )

    fake = FakeHttpClient(
        [
            # Tick 1: SJTU index does not have the file yet
            {"now": "2026-12-15T01:06:00Z", "pages": {pkg_url: "<html><body></body></html>"}, "probes": {}},
            # Tick 2: SJTU index has it, but .whl returns 404 (dangerous window!) and .metadata redirects upstream
            {
                "now": "2026-12-15T01:10:00Z",
                "pages": {pkg_url: sjtu_html_with_file},
                "probes": {
                    whl_url: {"final_url": whl_url, "status": 404, "classification": "broken_404"},
                    meta_url: {
                        "final_url": "https://download.pytorch.org/whl/cpu/torch-2.16.0+cpu.whl.metadata",
                        "status": 200,
                        "classification": "fallback_upstream",
                    },
                },
            },
            # Tick 3: SJTU .whl now serves 200 from s3.jcloud.sjtu.edu.cn!
            {
                "now": "2026-12-15T01:15:00Z",
                "pages": {pkg_url: sjtu_html_with_file},
                "probes": {
                    whl_url: {
                        "final_url": "https://s3.jcloud.sjtu.edu.cn/bucket/pytorch-wheels/cpu/torch-2.16.0+cpu.whl",
                        "status": 200,
                        "classification": "cached_sjtu_s3",
                        "cl": 200000000,
                    },
                },
            },
        ]
    )

    async def _run():
        p1, f1, _ = await _poll_once(fake, cfg, [item])
        assert len(p1) == 1 and len(f1) == 0
        assert p1[0].sjtu_index_synced_at == ""

        fake.advance()
        p2, f2, _ = await _poll_once(fake, cfg, p1)
        assert len(p2) == 1 and len(f2) == 0
        assert p2[0].status == "index_synced"
        assert p2[0].broken_404_count == 1
        assert p2[0].metadata_probe_classification == "fallback_upstream"

        fake.advance()
        p3, f3, _ = await _poll_once(fake, cfg, p2)
        assert len(p3) == 0 and len(f3) == 1
        done = f3[0]
        assert done.status == "completed"
        assert done.last_artifact_classification == "cached_sjtu_s3"
        assert done.broken_404_count == 1
        assert done.broken_404_duration_sec == 300.0
        return done

    completed = asyncio.run(_run())
    md = render_summary_markdown(
        watch_runs=[{"run_at": "2026-12-15T01:05:00Z"}],
        completed_events=[completed],
        pending_items=[],
        full_diffs=[],
        availability_logs=[{"ok": True}],
    )
    assert "`torch`" in md
    assert "`2.16.0+cpu`" in md
    assert "404" in md

    changes_md = render_changes_markdown(completed_events=[completed], pending_items=[])
    assert "torch-2.16.0+cpu.whl" in changes_md
    assert "批次 #1" in changes_md
    assert "S3落盘" in changes_md


def test_storage_inbox_handoff_and_dedup(tmp_path: Path):
    storage = MonitorStorage(tmp_path)
    it1 = SyncTrackItem(
        event_id="e1",
        change_type="file_added",
        package="torch",
        filename="a.whl",
        expected_sha256="abc",
        official_upload_time="2026-12-15T00:00:00Z",
        official_detected_at="2026-12-15T00:05:00Z",
    )
    it2 = SyncTrackItem(
        event_id="e2",
        change_type="drift_missing_in_sjtu",
        package="torch",
        filename="a.whl",
        expected_sha256="abc",
        official_detected_at="2026-12-15T00:06:00Z",
    )
    storage.write_inbox_events([it1], batch_ts="2026-12-15T00:05:00Z")
    assert storage.has_pending_work() is True

    consumed = storage.consume_inbox_events()
    assert len(consumed) == 1
    assert storage.list_inbox_files() == []

    merged = merge_pending_items(consumed, [it2])
    assert len(merged) == 1
    assert merged[0].official_upload_time == "2026-12-15T00:00:00Z"

    latest_md = render_latest_diff_markdown(
        {
            "run_at": "2026-12-15T00:06:00Z",
            "trigger_reason": "test",
            "elapsed_sec": 1.2,
            "content_identical": True,
            "official_pkg_count": 113,
            "sjtu_pkg_count": 113,
            "missing_pkgs_in_sjtu": [],
            "extra_pkgs_in_sjtu": [],
            "totals": {"off_links": 10, "sjtu_links": 10, "off_unique": 10, "sjtu_unique": 10, "off_core_meta": 5, "sjtu_core_meta": 5, "off_upload_time": 5, "sjtu_upload_time": 0},
            "latency_ms": {"official_p50": 100, "official_p95": 200, "sjtu_p50": 150, "sjtu_p95": 300},
            "routes": {"official": {}, "sjtu": {}},
        }
    )
    assert "完全一致" in latest_md


def test_watch_loop_ignores_timestamp_rebuild_and_exits_early_on_change(tmp_path: Path, monkeypatch):
    """Verify multi-tick watch loop stays alive on ETag-only rebuild and exits immediately on true change."""
    from mirror_monitor import tracker as tracker_mod
    from mirror_monitor.models import FileRecord, OfficialSnapshot, PackageSnapshot
    from mirror_monitor.parser import compute_semantic_hash

    storage = MonitorStorage(tmp_path)
    init_file = FileRecord(filename="torch-2.15.0+cpu.whl", href="/whl/cpu/torch-2.15.0+cpu.whl", sha256="aaa")
    init_snap = OfficialSnapshot(
        source_url="https://download.pytorch.org/whl/cpu/",
        updated_at="2026-12-15T00:00:00Z",
        package_count=1,
        packages={
            "torch": PackageSnapshot(
                package="torch",
                etag='"etag-v1"',
                semantic_hash=compute_semantic_hash({"torch-2.15.0+cpu.whl": init_file}),
                total_links=1,
                unique_files=1,
                files={"torch-2.15.0+cpu.whl": init_file},
            )
        },
    )
    storage.save_official_snapshot(init_snap)

    tick_responses = [
        # Tick 1: ETag changed due to <!--TIMESTAMP-->, but exact same wheel content -> 0 changes, keep looping
        {
            "root": '<a href="torch/">torch</a><!--TIMESTAMP 1001-->',
            "torch_etag": '"etag-v2"',
            "torch_html": '<a href="https://download-r2.pytorch.org/whl/cpu/torch-2.15.0+cpu.whl#sha256=aaa">torch-2.15.0+cpu.whl</a><!--TIMESTAMP 1001-->',
        },
        # Tick 2: Real new wheel appears -> must break immediately!
        {
            "root": '<a href="torch/">torch</a><!--TIMESTAMP 1002-->',
            "torch_etag": '"etag-v3"',
            "torch_html": (
                '<a href="https://download-r2.pytorch.org/whl/cpu/torch-2.15.0+cpu.whl#sha256=aaa">torch-2.15.0+cpu.whl</a>'
                '<a href="https://download-r2.pytorch.org/whl/cpu/torch-2.16.0+cpu.whl#sha256=bbb" data-upload-time="2026-12-15T00:01:00Z">torch-2.16.0+cpu.whl</a>'
            ),
        },
    ]

    class FakeWatchClient:
        def __init__(self, _cfg):
            self.root_calls = 0

        async def __aenter__(self):
            return self

        async def __aexit__(self, *args):
            return None

        async def fetch_html(self, url: str, *, host_group: str, etag: str | None = None, max_redirects: int = 4) -> FetchResult:
            if url.endswith("/whl/cpu/"):
                idx = min(self.root_calls, len(tick_responses) - 1)
                self.root_calls += 1
                return FetchResult(url=url, final_url=url, status=200, text=tick_responses[idx]["root"], etag=f'"r{idx}"')
            idx = min(max(0, self.root_calls - 1), len(tick_responses) - 1)
            resp = tick_responses[idx]
            return FetchResult(url=url, final_url=url, status=200, text=resp["torch_html"], etag=resp["torch_etag"])

    monkeypatch.setattr(tracker_mod, "MirrorHttpClient", FakeWatchClient)

    cfg = MonitorConfig(data_dir=tmp_path)
    result = asyncio.run(run_watch_official(cfg, loop_interval_sec=1, loop_duration_sec=30))

    assert result["ticks"] == 2
    assert result["changes_count"] == 1
    assert result["changed_packages"] == ["torch"]
    assert result["needs_track"] is True
    assert len(storage.list_inbox_files()) == 1


def test_daily_and_history_full_diff_archives(tmp_path: Path):
    """Verify daily_full_audit saves permanent dated JSON + MD with per-package breakdown."""
    import json

    storage = MonitorStorage(tmp_path)
    full_rec = {
        "run_at": "2026-12-15T02:17:00Z",  # 2026-12-15 10:17:00 UTC+8
        "trigger_reason": "daily_full_audit",
        "elapsed_sec": 24.5,
        "content_identical": True,
        "official_pkg_count": 2,
        "sjtu_pkg_count": 2,
        "missing_pkgs_in_sjtu": [],
        "extra_pkgs_in_sjtu": [],
        "totals": {
            "off_links": 10,
            "sjtu_links": 10,
            "off_unique": 10,
            "sjtu_unique": 10,
            "off_core_meta": 5,
            "sjtu_core_meta": 5,
            "off_upload_time": 5,
            "sjtu_upload_time": 0,
        },
        "latency_ms": {"official_p50": 25.0, "official_p95": 50.0, "sjtu_p50": 350.0, "sjtu_p95": 700.0},
        "routes": {"official": {"pytorch_r2": 10}, "sjtu": {"sjtu_pytorch": 10}},
        "http_errors": [],
        "file_diffs": [],
        "sha_diffs": [],
        "meta_diffs": [],
        "reqpy_diffs": [],
        "yanked_diffs": [],
        "upload_time_diff_pkg_count": 1,
        "packages_detail": [
            {
                "pkg": "torch",
                "in_official": True,
                "in_sjtu": True,
                "off_status": 200,
                "sjtu_status": 200,
                "off_links": 10,
                "sjtu_links": 10,
                "off_unique": 10,
                "sjtu_unique": 10,
                "off_upload_time": 5,
                "sjtu_upload_time": 0,
                "off_core_meta": 5,
                "sjtu_core_meta": 5,
                "missing_files_count": 0,
                "extra_files_count": 0,
                "sha_diff_count": 0,
                "meta_diff_count": 0,
                "reqpy_diff_count": 0,
                "yanked_diff_count": 0,
                "off_ms": 25.0,
                "sjtu_ms": 350.0,
                "off_routes": {"pytorch_r2": 10},
                "sjtu_routes": {"sjtu_pytorch": 10},
            }
        ],
    }

    diff_md = render_latest_diff_markdown(full_rec)
    assert "全部 1 个包逐包比对归档" in diff_md
    assert "`torch`" in diff_md

    paths = storage.save_full_diff_archive(full_rec, diff_md)
    assert paths["archive_json"] == "data/daily/2026-12-15.json"
    assert paths["archive_report"] == "daily/2026-12-15.md"

    daily_json = tmp_path / "data" / "daily" / "2026-12-15.json"
    daily_md = tmp_path / "reports" / "daily" / "2026-12-15.md"
    assert daily_json.exists() and daily_md.exists()
    saved = json.loads(daily_json.read_text("utf-8"))
    assert len(saved["packages_detail"]) == 1

    # Lean JSONL omits packages_detail but keeps archive links
    full_rec.update(paths)
    storage.append_full_diff(full_rec)
    rows = storage.read_full_diffs()
    assert len(rows) == 1
    assert "packages_detail" not in rows[0]
    assert rows[0]["archive_report"] == "daily/2026-12-15.md"

    summary_md = render_summary_markdown(
        watch_runs=[],
        completed_events=[],
        pending_items=[],
        full_diffs=rows,
        availability_logs=[],
    )
    assert "[报告](daily/2026-12-15.md)" in summary_md
    assert "[JSON](../data/daily/2026-12-15.json)" in summary_md
    assert "每日兜底归档" in summary_md


def test_track_runs_post_sync_verify_after_all_pending_complete(tmp_path: Path, monkeypatch):
    """Verify Step 2 runs post_sync_verify full diff once pending drains to 0 after initial diff=False."""
    from mirror_monitor import tracker as tracker_mod

    storage = MonitorStorage(tmp_path)
    storage.save_pending_items(
        [
            SyncTrackItem(
                event_id="ev-sync",
                change_type="file_removed",
                package="torch",
                filename="old.whl",
                probe_artifact=False,
                official_detected_at="2026-12-17T00:00:00Z",
            )
        ]
    )

    class DummyClient:
        def __init__(self, _cfg):
            pass

        async def __aenter__(self):
            return self

        async def __aexit__(self, *args):
            return None

    diff_reasons: list[str] = []

    async def fake_execute_full_diff(_client, _cfg, trigger_reason: str):
        diff_reasons.append(trigger_reason)
        is_verify = trigger_reason == "post_sync_verify"
        rec = {
            "run_at": "2026-12-17T01:00:00Z" if is_verify else "2026-12-17T00:01:00Z",
            "trigger_reason": trigger_reason,
            "elapsed_sec": 1.0,
            "content_identical": is_verify,
            "official_pkg_count": 1,
            "sjtu_pkg_count": 1,
            "missing_pkgs_in_sjtu": [],
            "extra_pkgs_in_sjtu": [],
            "totals": {"off_links": 1, "sjtu_links": 1, "off_unique": 1, "sjtu_unique": 1, "off_core_meta": 0, "sjtu_core_meta": 0, "off_upload_time": 0, "sjtu_upload_time": 0},
            "latency_ms": {"official_p50": 20.0, "official_p95": 30.0, "sjtu_p50": 100.0, "sjtu_p95": 150.0},
            "routes": {"official": {}, "sjtu": {}},
            "http_errors": [],
            "file_diffs": [],
            "sha_diffs": [],
            "meta_diffs": [],
            "reqpy_diffs": [],
            "yanked_diffs": [],
            "upload_time_diff_pkg_count": 0,
            "packages_detail": [],
        }
        return rec, {}

    async def fake_poll_once(_client, _cfg, pending_items):
        done = []
        for it in pending_items:
            it.status = "completed"
            it.sjtu_index_synced_at = "2026-12-17T00:59:00Z"
            done.append(it)
        return [], done, {"polled_at": "2026-12-17T00:59:00Z", "ok": True, "error_count": 0}

    monkeypatch.setattr(tracker_mod, "MirrorHttpClient", DummyClient)
    monkeypatch.setattr(tracker_mod, "execute_full_diff", fake_execute_full_diff)
    monkeypatch.setattr(tracker_mod, "_poll_once", fake_poll_once)

    res = asyncio.run(
        tracker_mod.run_track_sjtu(
            MonitorConfig(data_dir=tmp_path),
            trigger_reason="official_changed:1_events",
            poll_interval_sec=1,
            max_duration_sec=30,
        )
    )
    assert diff_reasons == ["official_changed:1_events", "post_sync_verify"]
    assert res["completed_count"] == 1
    assert res["pending_remaining"] == 0
    assert res["full_diff_identical"] is True
    summary_text = storage.summary_report_path.read_text("utf-8")
    assert "🟢 满足可替换条件" in summary_text



