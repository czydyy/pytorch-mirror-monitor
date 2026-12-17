"""Step 1 (official watcher) and Step 2 (dynamic full diff + 60s SJTU sync tracker)."""

from __future__ import annotations

import asyncio
import logging
import time
from typing import Any
from urllib.parse import urljoin

from .config import MonitorConfig
from .diffing import build_full_diff_record, detect_official_changes, make_event_id
from .http_client import FetchResult, MirrorHttpClient
from .models import (
    FileRecord,
    OfficialSnapshot,
    PackageSnapshot,
    SyncTrackItem,
    seconds_between,
    utc_now_iso,
)
from .parser import compute_semantic_hash, parse_package_index, parse_root_index
from .report import (
    render_changes_markdown,
    render_latest_diff_markdown,
    render_sjtu_sync_cycles_markdown,
    render_summary_markdown,
)
from .sjtu_lug import poll_sjtu_lug_once
from .storage import MonitorStorage

logger = logging.getLogger(__name__)

DOMESTIC_CACHED_CLASSES = {"cached_sjtu_s3", "cached_sjtu_local", "external_nvidia_cn", "other_ok"}


def _item_dedup_key(item: SyncTrackItem) -> tuple[str, str, str]:
    """Normalize change_type families so inbox + full-diff drift do not duplicate tracking."""
    kind = item.change_type
    if kind in ("file_added", "drift_missing_in_sjtu"):
        kind = "sync_present_file"
    elif kind in ("file_removed", "drift_extra_in_sjtu"):
        kind = "sync_absent_file"
    elif kind in ("package_added", "drift_missing_pkg"):
        kind = "sync_present_pkg"
    elif kind in ("package_removed", "drift_extra_pkg"):
        kind = "sync_absent_pkg"
    return (kind, item.package, item.filename)


def merge_pending_items(existing: list[SyncTrackItem], incoming: list[SyncTrackItem]) -> list[SyncTrackItem]:
    """Merge newly arrived events into pending list while preserving earliest T0/T1 metadata."""
    merged: dict[tuple[str, str, str], SyncTrackItem] = {}
    for item in existing:
        merged[_item_dedup_key(item)] = item

    for item in incoming:
        key = _item_dedup_key(item)
        if key not in merged:
            merged[key] = item
        else:
            cur = merged[key]
            # Refresh expected checksums if official updated the same file again before sync completed
            if item.expected_sha256 and item.expected_sha256 != cur.expected_sha256:
                cur.expected_sha256 = item.expected_sha256
                cur.expected_core_metadata = item.expected_core_metadata
                cur.expected_requires_python = item.expected_requires_python
                cur.expected_yanked = item.expected_yanked
                cur.status = "pending"
                cur.sjtu_index_synced_at = ""
            if item.official_upload_time and not cur.official_upload_time:
                cur.official_upload_time = item.official_upload_time
            if item.probe_artifact and not cur.probe_artifact:
                cur.probe_artifact = True

    return list(merged.values())


def drift_items_from_full_diff(
    diff_record: dict[str, Any],
    official_files_by_pkg: dict[str, dict[str, FileRecord]],
    detected_at: str,
    max_artifact_probes_per_package: int = 20,
) -> list[SyncTrackItem]:
    """Convert any discrepancy found in a dynamic full diff into SyncTrackItems."""
    items: list[SyncTrackItem] = []

    for pkg in diff_record.get("missing_pkgs_in_sjtu", []):
        items.append(
            SyncTrackItem(
                event_id=make_event_id(detected_at, "drift_missing_pkg", pkg),
                change_type="drift_missing_pkg",
                package=pkg,
                probe_artifact=False,
                official_detected_at=detected_at,
                notes="Package present in official root but missing in SJTU root",
            )
        )

    for pkg in diff_record.get("extra_pkgs_in_sjtu", []):
        items.append(
            SyncTrackItem(
                event_id=make_event_id(detected_at, "drift_extra_pkg", pkg),
                change_type="drift_extra_pkg",
                package=pkg,
                probe_artifact=False,
                official_detected_at=detected_at,
                notes="Package present in SJTU root but absent in official root",
            )
        )

    for entry in diff_record.get("file_diffs", []):
        pkg = entry["pkg"]
        off_files = official_files_by_pkg.get(pkg, {})
        missing = entry.get("missing_in_sjtu", [])
        probe_set = set(missing[-max_artifact_probes_per_package:])
        for fn in missing:
            rec = off_files.get(fn)
            items.append(
                SyncTrackItem(
                    event_id=make_event_id(detected_at, "drift_missing_in_sjtu", pkg, fn),
                    change_type="drift_missing_in_sjtu",
                    package=pkg,
                    filename=fn,
                    expected_sha256=rec.sha256 if rec else "",
                    expected_core_metadata=rec.core_metadata if rec else "",
                    expected_requires_python=rec.requires_python if rec else "",
                    expected_yanked=rec.yanked if rec else "",
                    probe_artifact=(fn in probe_set),
                    official_upload_time=rec.upload_time if rec else "",
                    official_detected_at=detected_at,
                    notes="Detected during dynamic full comparison",
                )
            )
        for fn in entry.get("extra_in_sjtu", []):
            items.append(
                SyncTrackItem(
                    event_id=make_event_id(detected_at, "drift_extra_in_sjtu", pkg, fn),
                    change_type="drift_extra_in_sjtu",
                    package=pkg,
                    filename=fn,
                    probe_artifact=False,
                    official_detected_at=detected_at,
                    notes="Extra file on SJTU not present on official",
                )
            )

    # Also track any attribute / sha256 drift discovered by full diff
    attr_drift_map: dict[tuple[str, str], list[str]] = {}
    for field_name, key in (
        ("sha256", "sha_diffs"),
        ("core_metadata", "meta_diffs"),
        ("requires_python", "reqpy_diffs"),
        ("yanked", "yanked_diffs"),
    ):
        for d in diff_record.get(key, []):
            attr_drift_map.setdefault((d["pkg"], d["file"]), []).append(field_name)

    for (pkg, fn), fields in sorted(attr_drift_map.items()):
        rec = official_files_by_pkg.get(pkg, {}).get(fn)
        items.append(
            SyncTrackItem(
                event_id=make_event_id(detected_at, "file_modified", pkg, fn),
                change_type="file_modified",
                package=pkg,
                filename=fn,
                expected_sha256=rec.sha256 if rec else "",
                expected_core_metadata=rec.core_metadata if rec else "",
                expected_requires_python=rec.requires_python if rec else "",
                expected_yanked=rec.yanked if rec else "",
                modified_fields=fields,
                probe_artifact=("sha256" in fields),
                official_upload_time=rec.upload_time if rec else "",
                official_detected_at=detected_at,
                notes=f"Attribute drift detected during full comparison: {', '.join(fields)}",
            )
        )

    return items


async def _watch_single_tick(
    client: MirrorHttpClient,
    config: MonitorConfig,
    prev_snapshot: OfficialSnapshot | None,
) -> tuple[OfficialSnapshot, list[SyncTrackItem], dict[str, Any]]:
    """Run one official-only probe using an active HTTP/2 client."""
    t0 = time.perf_counter()
    detected_at = utc_now_iso()

    root_res = await client.fetch_html(config.official_url, host_group="official")
    if root_res.status != 200:
        raise RuntimeError(f"Failed to fetch official root {config.official_url}: {root_res.error}")

    official_pkgs = parse_root_index(root_res.text)

    async def _fetch_pkg(pkg: str) -> tuple[str, FetchResult]:
        prev_pkg = prev_snapshot.packages.get(pkg) if prev_snapshot else None
        etag = prev_pkg.etag if prev_pkg and prev_pkg.etag else None
        res = await client.fetch_html(f"{config.official_url}{pkg}/", host_group="official", etag=etag)
        return pkg, res

    fetched = await asyncio.gather(*[_fetch_pkg(p) for p in official_pkgs])

    packages: dict[str, PackageSnapshot] = {}
    http_304_count = 0
    http_200_count = 0
    error_pkgs: list[dict[str, Any]] = []

    for pkg, res in fetched:
        prev_pkg = prev_snapshot.packages.get(pkg) if prev_snapshot else None
        if res.not_modified and prev_pkg is not None:
            http_304_count += 1
            packages[pkg] = prev_pkg
        elif res.status == 200:
            http_200_count += 1
            total_links, files = parse_package_index(res.text)
            packages[pkg] = PackageSnapshot(
                package=pkg,
                etag=res.etag,
                last_modified=res.last_modified,
                semantic_hash=compute_semantic_hash(files),
                total_links=total_links,
                unique_files=len(files),
                files=files,
            )
        else:
            error_pkgs.append({"pkg": pkg, "status": res.status, "error": res.error})
            if prev_pkg is not None:
                packages[pkg] = prev_pkg

    curr_snapshot = OfficialSnapshot(
        source_url=config.official_url,
        updated_at=detected_at,
        root_etag=root_res.etag,
        root_last_modified=root_res.last_modified,
        package_count=len(packages),
        packages=packages,
    )

    changes = detect_official_changes(
        prev_snapshot,
        curr_snapshot,
        detected_at,
        max_artifact_probes_per_package=config.max_artifact_probes_per_package,
    )

    tick_info = {
        "detected_at": detected_at,
        "elapsed_sec": round(time.perf_counter() - t0, 2),
        "official_pkg_count": len(official_pkgs),
        "http_304_count": http_304_count,
        "http_200_count": http_200_count,
        "error_pkgs": error_pkgs,
    }
    return curr_snapshot, changes, tick_info


async def run_watch_official(
    config: MonitorConfig,
    *,
    loop_interval_sec: int = 0,
    loop_duration_sec: int = 0,
) -> dict[str, Any]:
    """Step 1: Fast, official-only dynamic probe (single-shot or high-frequency continuous loop).

    When loop_interval_sec > 0 and loop_duration_sec > 0, keeps one HTTP/2 connection warm and
    probes every loop_interval_sec seconds up to loop_duration_sec, exiting immediately as soon
    as bootstrap completes or any true official package/file change is detected.
    """
    run_t0 = time.perf_counter()
    storage = MonitorStorage(config.data_dir)
    storage.ensure_dirs()

    prev_snapshot = storage.load_official_snapshot()
    is_bootstrap = prev_snapshot is None
    lug_state = storage.load_sjtu_lug_state()
    lug_events_added = 0
    health_probes_done = 0
    health_probe_errors = 0
    last_lug_poll_monotonic: float | None = None
    last_health_poll_monotonic: float | None = None

    ticks = 0
    total_304 = 0
    total_200 = 0
    all_errors: list[dict[str, Any]] = []
    changes: list[SyncTrackItem] = []
    curr_snapshot = prev_snapshot
    last_tick_info: dict[str, Any] = {}

    async with MirrorHttpClient(config) as client:
        while True:
            tick_start = time.perf_counter()
            ticks += 1

            # Poll SJTU lug worker status every 60s to capture running -> idle duration & exact cycle
            if (
                last_lug_poll_monotonic is None
                or (tick_start - last_lug_poll_monotonic) >= config.sjtu_lug_poll_interval_sec
            ):
                lug_state, new_lug_events, lug_err = await poll_sjtu_lug_once(client, config, lug_state)
                last_lug_poll_monotonic = time.perf_counter()
                if not lug_err and new_lug_events:
                    storage.append_sjtu_sync_cycles(new_lug_events)
                    lug_events_added += len(new_lug_events)
                    logger.info("Recorded %d SJTU lug sync-cycle event(s)", len(new_lug_events))

            # Lightweight SJTU /pytorch-wheels/cpu/ SLA health probe every 5 min (300s)
            if (
                last_health_poll_monotonic is None
                or (tick_start - last_health_poll_monotonic) >= config.sjtu_health_poll_interval_sec
            ):
                h_res = await client.fetch_html(config.sjtu_url, host_group="sjtu")
                last_health_poll_monotonic = time.perf_counter()
                h_ok = h_res.status == 200
                h_pkg_count = len(parse_root_index(h_res.text)) if h_ok else 0
                if not h_ok:
                    health_probe_errors += 1
                health_probes_done += 1
                storage.append_sjtu_health(
                    {
                        "probed_at": utc_now_iso(),
                        "status": h_res.status,
                        "ok": h_ok,
                        "elapsed_ms": h_res.elapsed_ms,
                        "sjtu_pkg_count": h_pkg_count,
                        "error": h_res.error,
                    }
                )

            try:
                curr_snapshot, tick_changes, last_tick_info = await _watch_single_tick(client, config, prev_snapshot)
            except Exception as exc:
                logger.warning("Watch tick %d failed: %s", ticks, exc)
                all_errors.append({"tick": ticks, "error": str(exc)})
                if loop_duration_sec <= 0 or loop_interval_sec <= 0 or prev_snapshot is None:
                    raise
                elapsed_total = time.perf_counter() - run_t0
                remaining = loop_duration_sec - elapsed_total
                if remaining <= 1:
                    break
                await asyncio.sleep(min(loop_interval_sec, remaining))
                continue

            total_304 += last_tick_info["http_304_count"]
            total_200 += last_tick_info["http_200_count"]
            all_errors.extend(last_tick_info["error_pkgs"])
            prev_snapshot = curr_snapshot

            logger.info(
                "Watch tick %d: pkgs=%d 304=%d 200=%d changes=%d (%.2fs)",
                ticks,
                last_tick_info["official_pkg_count"],
                last_tick_info["http_304_count"],
                last_tick_info["http_200_count"],
                len(tick_changes),
                last_tick_info["elapsed_sec"],
            )

            if tick_changes:
                changes = tick_changes
                logger.info("Detected %d official change(s) on tick %d; exiting watch loop immediately!", len(changes), ticks)
                break

            if is_bootstrap:
                break

            if loop_interval_sec <= 0 or loop_duration_sec <= 0:
                break

            elapsed_total = time.perf_counter() - run_t0
            remaining_budget = loop_duration_sec - elapsed_total
            if remaining_budget <= 1:
                break

            tick_cost = time.perf_counter() - tick_start
            sleep_sec = min(max(0.0, loop_interval_sec - tick_cost), remaining_budget)
            if sleep_sec > 0:
                await asyncio.sleep(sleep_sec)

    detected_at = last_tick_info.get("detected_at", utc_now_iso())
    if curr_snapshot is not None:
        storage.save_official_snapshot(curr_snapshot)
    if lug_state or health_probes_done > 0:
        if lug_state:
            storage.save_sjtu_lug_state(lug_state)
        cycles_md = render_sjtu_sync_cycles_markdown(
            lug_state=lug_state,
            lug_cycles=storage.read_sjtu_sync_cycles(),
            health_logs=storage.read_sjtu_health(),
        )
        storage.write_sjtu_cycles_report(cycles_md)
    inbox_path = storage.write_inbox_events(changes, batch_ts=detected_at)

    existing_pending = storage.has_pending_work()
    needs_track = is_bootstrap or bool(changes) or existing_pending
    if is_bootstrap:
        trigger_reason = "initial_bootstrap"
    elif changes:
        trigger_reason = f"official_changed:{len(changes)}_events"
    elif existing_pending:
        trigger_reason = "resume_pending_sync"
    else:
        trigger_reason = "none"

    elapsed_sec = round(time.perf_counter() - run_t0, 2)
    run_record = {
        "run_at": detected_at,
        "elapsed_sec": elapsed_sec,
        "ticks": ticks,
        "loop_interval_sec": loop_interval_sec,
        "is_bootstrap": is_bootstrap,
        "official_pkg_count": last_tick_info.get("official_pkg_count", curr_snapshot.package_count if curr_snapshot else 0),
        "http_304_count": total_304,
        "http_200_count": total_200,
        "error_count": len(all_errors),
        "errors": all_errors[:10],
        "changes_count": len(changes),
        "changed_packages": sorted({c.package for c in changes}),
        "sjtu_lug_events_added": lug_events_added,
        "sjtu_health_probes": health_probes_done,
        "sjtu_health_errors": health_probe_errors,
        "inbox_file": str(inbox_path.name) if inbox_path else "",
        "needs_track": needs_track,
        "trigger_reason": trigger_reason,
    }
    storage.append_watch_run(run_record)
    return run_record


async def execute_full_diff(
    client: MirrorHttpClient,
    config: MonitorConfig,
    trigger_reason: str,
) -> tuple[dict[str, Any], dict[str, dict[str, FileRecord]]]:
    """Execute a dynamic full comparison across (official_root_pkgs ∪ sjtu_root_pkgs)."""
    t0 = time.perf_counter()
    run_at = utc_now_iso()

    off_root_res, sjtu_root_res = await asyncio.gather(
        client.fetch_html(config.official_url, host_group="official"),
        client.fetch_html(config.sjtu_url, host_group="sjtu"),
    )
    if off_root_res.status != 200:
        raise RuntimeError(f"Failed to fetch official root: {off_root_res.error}")
    if sjtu_root_res.status != 200:
        raise RuntimeError(f"Failed to fetch SJTU root: {sjtu_root_res.error}")

    official_pkgs = parse_root_index(off_root_res.text)
    sjtu_pkgs = parse_root_index(sjtu_root_res.text)
    off_set = set(official_pkgs)
    sjtu_set = set(sjtu_pkgs)
    all_pkgs = sorted(off_set | sjtu_set)
    logger.info(
        "Dynamic full diff: official=%d pkgs, sjtu=%d pkgs, union=%d pkgs",
        len(official_pkgs),
        len(sjtu_pkgs),
        len(all_pkgs),
    )

    async def _fetch_side(pkg: str, side: str) -> tuple[str, str, FetchResult]:
        base = config.official_url if side == "official" else config.sjtu_url
        res = await client.fetch_html(f"{base}{pkg}/", host_group=side)
        return pkg, side, res

    tasks = []
    for pkg in all_pkgs:
        if pkg in off_set:
            tasks.append(_fetch_side(pkg, "official"))
        if pkg in sjtu_set:
            tasks.append(_fetch_side(pkg, "sjtu"))

    fetched = await asyncio.gather(*tasks)

    official_data: dict[str, tuple[int, int, dict[str, FileRecord], float, str]] = {}
    sjtu_data: dict[str, tuple[int, int, dict[str, FileRecord], float, str]] = {}
    official_files_by_pkg: dict[str, dict[str, FileRecord]] = {}

    for pkg, side, res in fetched:
        if res.status == 200:
            total_links, files = parse_package_index(res.text)
        else:
            total_links, files = 0, {}
        entry = (res.status, total_links, files, res.elapsed_ms, res.error)
        if side == "official":
            official_data[pkg] = entry
            official_files_by_pkg[pkg] = files
        else:
            sjtu_data[pkg] = entry

    diff_record = build_full_diff_record(
        run_at=run_at,
        trigger_reason=trigger_reason,
        elapsed_sec=time.perf_counter() - t0,
        official_pkgs=official_pkgs,
        sjtu_pkgs=sjtu_pkgs,
        official_data=official_data,
        sjtu_data=sjtu_data,
    )
    return diff_record, official_files_by_pkg


def _file_matches_expected(item: SyncTrackItem, rec: FileRecord) -> bool:
    """Check whether a file entry on SJTU satisfies the expected official state."""
    if item.expected_sha256 and rec.sha256 != item.expected_sha256:
        return False
    if "core_metadata" in item.modified_fields and rec.core_metadata != item.expected_core_metadata:
        return False
    if "requires_python" in item.modified_fields and rec.requires_python != item.expected_requires_python:
        return False
    if "yanked" in item.modified_fields and rec.yanked != item.expected_yanked:
        return False
    return True


async def _poll_once(
    client: MirrorHttpClient,
    config: MonitorConfig,
    pending: list[SyncTrackItem],
) -> tuple[list[SyncTrackItem], list[SyncTrackItem], dict[str, Any]]:
    """Run one high-frequency targeted poll against SJTU for active pending items."""
    tick_t0 = time.perf_counter()
    now_iso = utc_now_iso()

    need_root = any(
        it.change_type in ("package_added", "package_removed", "drift_missing_pkg", "drift_extra_pkg")
        for it in pending
    )
    pkg_targets = sorted(
        {
            it.package
            for it in pending
            if it.change_type
            in (
                "file_added",
                "file_removed",
                "file_modified",
                "drift_missing_in_sjtu",
                "drift_extra_in_sjtu",
            )
        }
    )

    sjtu_root_pkgs: set[str] | None = None
    errors = 0
    latencies_ms: list[float] = []

    if need_root:
        root_res = await client.fetch_html(config.sjtu_url, host_group="sjtu")
        if root_res.elapsed_ms > 0:
            latencies_ms.append(root_res.elapsed_ms)
        if root_res.status == 200:
            sjtu_root_pkgs = set(parse_root_index(root_res.text))
        else:
            errors += 1

    async def _fetch_sjtu_pkg(pkg: str) -> tuple[str, FetchResult]:
        res = await client.fetch_html(f"{config.sjtu_url}{pkg}/", host_group="sjtu")
        return pkg, res

    pkg_results = await asyncio.gather(*[_fetch_sjtu_pkg(p) for p in pkg_targets])
    sjtu_pkg_files: dict[str, tuple[int, str, dict[str, FileRecord]]] = {}
    for pkg, res in pkg_results:
        if res.elapsed_ms > 0:
            latencies_ms.append(res.elapsed_ms)
        if res.status == 200:
            _, files = parse_package_index(res.text)
            sjtu_pkg_files[pkg] = (200, res.final_url, files)
        elif res.status == 404:
            sjtu_pkg_files[pkg] = (404, res.final_url, {})
        else:
            errors += 1
            sjtu_pkg_files[pkg] = (res.status, res.final_url, {})

    still_pending: list[SyncTrackItem] = []
    finished: list[SyncTrackItem] = []
    artifact_probes_done = 0

    for item in pending:
        item.poll_count += 1
        item.last_polled_at = now_iso

        # Safety timeout check (e.g., 7 days)
        age_sec = seconds_between(item.official_detected_at, now_iso)
        if age_sec is not None and age_sec >= config.item_timeout_sec:
            item.status = "timed_out"
            item.notes = (item.notes + "; " if item.notes else "") + f"Timed out after {int(age_sec)}s"
            finished.append(item)
            continue

        # 1. Root package add/remove items
        if item.change_type in ("package_added", "drift_missing_pkg"):
            if sjtu_root_pkgs is not None and item.package in sjtu_root_pkgs:
                item.sjtu_index_synced_at = now_iso
                item.index_lag_from_upload_sec = seconds_between(item.official_upload_time, now_iso)
                item.index_lag_from_detect_sec = seconds_between(item.official_detected_at, now_iso)
                item.status = "completed"
                finished.append(item)
            else:
                still_pending.append(item)
            continue

        if item.change_type in ("package_removed", "drift_extra_pkg"):
            if sjtu_root_pkgs is not None and item.package not in sjtu_root_pkgs:
                item.sjtu_index_synced_at = now_iso
                item.index_lag_from_detect_sec = seconds_between(item.official_detected_at, now_iso)
                item.status = "completed"
                finished.append(item)
            else:
                still_pending.append(item)
            continue

        # 2. File-level items
        pkg_status, pkg_final_url, files = sjtu_pkg_files.get(item.package, (0, "", {}))

        if item.change_type in ("file_removed", "drift_extra_in_sjtu"):
            if pkg_status == 404 or (pkg_status == 200 and item.filename not in files):
                item.sjtu_index_synced_at = now_iso
                item.index_lag_from_detect_sec = seconds_between(item.official_detected_at, now_iso)
                item.status = "completed"
                finished.append(item)
            else:
                still_pending.append(item)
            continue

        # file_added | file_modified | drift_missing_in_sjtu
        if pkg_status != 200:
            still_pending.append(item)
            continue

        sjtu_rec = files.get(item.filename)
        if sjtu_rec is None or not _file_matches_expected(item, sjtu_rec):
            still_pending.append(item)
            continue

        # Index has synced!
        if not item.sjtu_index_synced_at:
            item.sjtu_index_synced_at = now_iso
            item.index_lag_from_upload_sec = seconds_between(item.official_upload_time, now_iso)
            item.index_lag_from_detect_sec = seconds_between(item.official_detected_at, now_iso)
            item.status = "index_synced"

        if not item.probe_artifact:
            item.status = "completed"
            finished.append(item)
            continue

        # Probe actual .whl reachability and S3 cache status on SJTU
        whl_url = urljoin(pkg_final_url, sjtu_rec.href)
        probe = await client.probe_artifact(whl_url, host_group="sjtu")
        artifact_probes_done += 1
        item.last_artifact_classification = probe.classification
        item.last_artifact_final_url = probe.final_url

        # One-time probe of .whl.metadata if core-metadata is declared
        if item.expected_core_metadata and not item.metadata_probe_classification:
            meta_probe = await client.probe_artifact(whl_url + ".metadata", host_group="sjtu")
            item.metadata_probe_classification = meta_probe.classification
            item.metadata_probe_final_url = meta_probe.final_url

        if probe.classification == "broken_404":
            item.broken_404_count += 1
            if not item.broken_404_first_seen_at:
                item.broken_404_first_seen_at = probe.probed_at
            item.broken_404_last_seen_at = probe.probed_at
            item.broken_404_duration_sec = seconds_between(item.broken_404_first_seen_at, probe.probed_at)
            still_pending.append(item)
        elif probe.classification in DOMESTIC_CACHED_CLASSES:
            if not item.sjtu_artifact_usable_at:
                item.sjtu_artifact_usable_at = probe.probed_at
                item.artifact_usable_lag_from_index_sec = seconds_between(item.sjtu_index_synced_at, probe.probed_at)
            item.sjtu_artifact_cached_at = probe.probed_at
            item.artifact_cache_lag_from_index_sec = seconds_between(item.sjtu_index_synced_at, probe.probed_at)
            if item.broken_404_first_seen_at:
                item.broken_404_duration_sec = seconds_between(item.broken_404_first_seen_at, probe.probed_at)
            item.status = "completed"
            finished.append(item)
        elif probe.classification == "fallback_upstream":
            if not item.sjtu_artifact_usable_at:
                item.sjtu_artifact_usable_at = probe.probed_at
                item.artifact_usable_lag_from_index_sec = seconds_between(item.sjtu_index_synced_at, probe.probed_at)
            if item.broken_404_first_seen_at and item.broken_404_duration_sec is None:
                item.broken_404_duration_sec = seconds_between(item.broken_404_first_seen_at, probe.probed_at)
            since_index = seconds_between(item.sjtu_index_synced_at, now_iso)
            if since_index is not None and since_index >= config.fallback_settle_sec:
                item.status = "completed_fallback"
                item.notes = (
                    (item.notes + "; " if item.notes else "")
                    + f"Usable via upstream fallback for >= {config.fallback_settle_sec}s without S3 caching"
                )
                finished.append(item)
            else:
                still_pending.append(item)
        else:
            errors += 1
            still_pending.append(item)

    avail_record = {
        "polled_at": now_iso,
        "elapsed_sec": round(time.perf_counter() - tick_t0, 2),
        "packages_polled": len(pkg_targets),
        "root_polled": need_root,
        "artifact_probes": artifact_probes_done,
        "error_count": errors,
        "ok": errors == 0,
        "avg_ms": round(sum(latencies_ms) / len(latencies_ms), 1) if latencies_ms else None,
        "pending_remaining": len(still_pending),
        "completed_this_tick": len(finished),
    }
    return still_pending, finished, avail_record


async def run_full_diff_only(config: MonitorConfig, trigger_reason: str = "manual") -> dict[str, Any]:
    """Run a standalone dynamic full diff, save full archive (JSON + MD), and regenerate reports."""
    storage = MonitorStorage(config.data_dir)
    storage.ensure_dirs()

    async with MirrorHttpClient(config) as client:
        diff_record, _ = await execute_full_diff(client, config, trigger_reason=trigger_reason)

    diff_md = render_latest_diff_markdown(diff_record)
    archive_paths = storage.save_full_diff_archive(diff_record, diff_md)
    diff_record.update(archive_paths)
    storage.append_full_diff(diff_record)
    _regenerate_reports(storage, latest_diff=diff_record)
    return {k: v for k, v in diff_record.items() if k != "packages_detail"}


async def run_track_sjtu(
    config: MonitorConfig,
    *,
    trigger_reason: str = "change_detected",
    skip_initial_full_diff: bool = False,
    poll_interval_sec: int | None = None,
    max_duration_sec: int | None = None,
) -> dict[str, Any]:
    """Step 2: Run immediate dynamic full comparison + 60s high-frequency tracking until synced."""
    run_t0 = time.perf_counter()
    interval = poll_interval_sec if poll_interval_sec is not None else config.poll_interval_sec
    max_dur = max_duration_sec if max_duration_sec is not None else config.max_track_duration_sec

    storage = MonitorStorage(config.data_dir)
    storage.ensure_dirs()

    # 1. Load existing pending queue + consume Step 1 inbox
    pending = storage.load_pending_items()
    inbox_items = storage.consume_inbox_events()
    pending = merge_pending_items(pending, inbox_items)
    logger.info("Loaded %d pending items (%d new from inbox)", len(pending), len(inbox_items))

    latest_diff: dict[str, Any] | None = None
    total_completed = 0
    ticks = 0

    async with MirrorHttpClient(config) as client:
        # 2. Immediately execute a dynamic full comparison (official root ∪ SJTU root)
        if not skip_initial_full_diff:
            latest_diff, official_files_by_pkg = await execute_full_diff(client, config, trigger_reason=trigger_reason)
            diff_md = render_latest_diff_markdown(latest_diff)
            archive_paths = storage.save_full_diff_archive(latest_diff, diff_md)
            latest_diff.update(archive_paths)
            storage.append_full_diff(latest_diff)
            drift_items = drift_items_from_full_diff(
                latest_diff,
                official_files_by_pkg,
                detected_at=latest_diff["run_at"],
                max_artifact_probes_per_package=config.max_artifact_probes_per_package,
            )
            if drift_items:
                logger.info("Dynamic full diff found %d drift items to track", len(drift_items))
                pending = merge_pending_items(pending, drift_items)
            storage.save_pending_items(pending)
            _regenerate_reports(storage, latest_diff=latest_diff)

        # 3. High-frequency polling loop (default every 60s) until all items sync or max_dur reached
        while pending:
            tick_start = time.perf_counter()
            ticks += 1
            pending, finished, avail_record = await _poll_once(client, config, pending)
            storage.append_availability(avail_record)

            if finished:
                total_completed += len(finished)
                storage.append_completed_events(finished)
                logger.info(
                    "Tick %d: %d items finished, %d remaining",
                    ticks,
                    len(finished),
                    len(pending),
                )
            else:
                logger.info(
                    "Tick %d: 0 finished, %d still pending (errors=%d)",
                    ticks,
                    len(pending),
                    avail_record["error_count"],
                )

            storage.save_pending_items(pending)
            if finished or ticks % 10 == 0:
                _regenerate_reports(storage, latest_diff=latest_diff)

            if not pending:
                break

            elapsed_total = time.perf_counter() - run_t0
            remaining_budget = max_dur - elapsed_total
            if remaining_budget <= 1:
                logger.info("Reached max track duration (%ds); handing off %d pending items to next run", max_dur, len(pending))
                break

            tick_cost = time.perf_counter() - tick_start
            sleep_sec = min(max(0.0, interval - tick_cost), remaining_budget)
            if sleep_sec > 0:
                await asyncio.sleep(sleep_sec)

        # 4. Post-sync convergence verification: when all tracked items finished syncing
        #    and the most recent full diff showed lag/differences (or was skipped), run one
        #    closing full diff so reports/summary.md immediately reflects the converged state.
        if total_completed > 0 and not pending and (
            latest_diff is None or not latest_diff.get("content_identical")
        ):
            logger.info(
                "All tracked items synced (completed=%d); running post_sync_verify full diff...",
                total_completed,
            )
            verify_diff, _ = await execute_full_diff(client, config, trigger_reason="post_sync_verify")
            verify_md = render_latest_diff_markdown(verify_diff)
            verify_paths = storage.save_full_diff_archive(verify_diff, verify_md)
            verify_diff.update(verify_paths)
            storage.append_full_diff(verify_diff)
            latest_diff = verify_diff

    storage.save_pending_items(pending)
    _regenerate_reports(storage, latest_diff=latest_diff)

    return {
        "trigger_reason": trigger_reason,
        "elapsed_sec": round(time.perf_counter() - run_t0, 2),
        "full_diff_ran": latest_diff is not None,
        "full_diff_identical": latest_diff.get("content_identical") if latest_diff else None,
        "official_pkg_count": latest_diff.get("official_pkg_count") if latest_diff else None,
        "sjtu_pkg_count": latest_diff.get("sjtu_pkg_count") if latest_diff else None,
        "ticks": ticks,
        "completed_count": total_completed,
        "pending_remaining": len(pending),
    }


def _regenerate_reports(storage: MonitorStorage, latest_diff: dict[str, Any] | None = None) -> None:
    """Rebuild summary.md, changes.md, and latest_diff.md from stored JSON/JSONL files."""
    diffs = storage.read_full_diffs()
    completed = storage.read_completed_events()
    pending = storage.load_pending_items()
    if latest_diff is None and diffs:
        latest_diff = diffs[-1]
    summary_md = render_summary_markdown(
        watch_runs=storage.read_watch_runs(),
        completed_events=completed,
        pending_items=pending,
        full_diffs=diffs,
        availability_logs=storage.read_availability(),
        sjtu_lug_state=storage.load_sjtu_lug_state(),
        sjtu_sync_cycles=storage.read_sjtu_sync_cycles(),
        sjtu_health_logs=storage.read_sjtu_health(),
    )
    changes_md = render_changes_markdown(
        completed_events=completed,
        pending_items=pending,
    )
    latest_diff_md = render_latest_diff_markdown(latest_diff) if latest_diff else None
    storage.write_reports(summary_md, latest_diff_md, changes_md)
