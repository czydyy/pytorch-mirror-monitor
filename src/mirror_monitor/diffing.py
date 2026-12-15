"""Diffing engines for official change detection and dynamic full official-vs-SJTU comparison."""

from __future__ import annotations

import hashlib
import math
from typing import Any

from .models import FileRecord, OfficialSnapshot, PackageSnapshot, SyncTrackItem
from .parser import parse_http_date_to_iso


def make_event_id(detected_at: str, change_type: str, package: str, filename: str = "") -> str:
    """Build a deterministic short event ID for a detected change."""
    raw = f"{detected_at}|{change_type}|{package}|{filename}".encode("utf-8")
    digest = hashlib.sha256(raw).hexdigest()[:10]
    ts_compact = detected_at.replace("-", "").replace(":", "")
    return f"{ts_compact}_{change_type}_{package}_{digest}"


def _pick_t0(rec: FileRecord, pkg_snap: PackageSnapshot) -> str:
    """Return best available T0 release timestamp (upload_time > package Last-Modified)."""
    if rec.upload_time:
        return rec.upload_time
    return parse_http_date_to_iso(pkg_snap.last_modified)


def detect_official_changes(
    prev: OfficialSnapshot | None,
    curr: OfficialSnapshot,
    detected_at: str,
    max_artifact_probes_per_package: int = 20,
) -> list[SyncTrackItem]:
    """Compare previous and current official snapshots to emit exact change events.

    Returns an empty list on initial bootstrap (prev is None).
    """
    if prev is None:
        return []

    events: list[SyncTrackItem] = []
    prev_names = set(prev.packages.keys())
    curr_names = set(curr.packages.keys())

    # 1. Newly added packages on official root index
    for pkg in sorted(curr_names - prev_names):
        pkg_snap = curr.packages[pkg]
        t0_pkg = parse_http_date_to_iso(pkg_snap.last_modified)
        events.append(
            SyncTrackItem(
                event_id=make_event_id(detected_at, "package_added", pkg),
                change_type="package_added",
                package=pkg,
                probe_artifact=False,
                official_upload_time=t0_pkg,
                official_detected_at=detected_at,
                notes=f"New package with {pkg_snap.unique_files} unique files",
            )
        )
        # Track every file in the new package; cap HEAD probes if package is huge
        sorted_files = sorted(pkg_snap.files.keys())
        probe_set = set(sorted_files[-max_artifact_probes_per_package:])
        for fn in sorted_files:
            rec = pkg_snap.files[fn]
            events.append(
                SyncTrackItem(
                    event_id=make_event_id(detected_at, "file_added", pkg, fn),
                    change_type="file_added",
                    package=pkg,
                    filename=fn,
                    expected_sha256=rec.sha256,
                    expected_core_metadata=rec.core_metadata,
                    expected_requires_python=rec.requires_python,
                    expected_yanked=rec.yanked,
                    probe_artifact=(fn in probe_set),
                    official_upload_time=_pick_t0(rec, pkg_snap),
                    official_detected_at=detected_at,
                    notes="Added as part of new package",
                )
            )

    # 2. Removed packages on official root index
    for pkg in sorted(prev_names - curr_names):
        events.append(
            SyncTrackItem(
                event_id=make_event_id(detected_at, "package_removed", pkg),
                change_type="package_removed",
                package=pkg,
                probe_artifact=False,
                official_detected_at=detected_at,
                notes=f"Removed package (previously had {prev.packages[pkg].unique_files} unique files)",
            )
        )

    # 3. File-level diffs inside existing packages
    for pkg in sorted(prev_names & curr_names):
        old_snap = prev.packages[pkg]
        new_snap = curr.packages[pkg]
        if old_snap.semantic_hash == new_snap.semantic_hash:
            continue

        old_files = old_snap.files
        new_files = new_snap.files
        old_keys = set(old_files.keys())
        new_keys = set(new_files.keys())

        added_files = sorted(new_keys - old_keys)
        probe_set = set(added_files[-max_artifact_probes_per_package:])
        for fn in added_files:
            rec = new_files[fn]
            events.append(
                SyncTrackItem(
                    event_id=make_event_id(detected_at, "file_added", pkg, fn),
                    change_type="file_added",
                    package=pkg,
                    filename=fn,
                    expected_sha256=rec.sha256,
                    expected_core_metadata=rec.core_metadata,
                    expected_requires_python=rec.requires_python,
                    expected_yanked=rec.yanked,
                    probe_artifact=(fn in probe_set),
                    official_upload_time=_pick_t0(rec, new_snap),
                    official_detected_at=detected_at,
                )
            )

        for fn in sorted(old_keys - new_keys):
            old_rec = old_files[fn]
            events.append(
                SyncTrackItem(
                    event_id=make_event_id(detected_at, "file_removed", pkg, fn),
                    change_type="file_removed",
                    package=pkg,
                    filename=fn,
                    expected_sha256=old_rec.sha256,
                    probe_artifact=False,
                    official_detected_at=detected_at,
                )
            )

        for fn in sorted(old_keys & new_keys):
            old_rec = old_files[fn]
            new_rec = new_files[fn]
            changed: list[str] = []
            if old_rec.sha256 != new_rec.sha256:
                changed.append("sha256")
            if old_rec.core_metadata != new_rec.core_metadata:
                changed.append("core_metadata")
            if old_rec.requires_python != new_rec.requires_python:
                changed.append("requires_python")
            if old_rec.yanked != new_rec.yanked:
                changed.append("yanked")
            if changed:
                events.append(
                    SyncTrackItem(
                        event_id=make_event_id(detected_at, "file_modified", pkg, fn),
                        change_type="file_modified",
                        package=pkg,
                        filename=fn,
                        expected_sha256=new_rec.sha256,
                        expected_core_metadata=new_rec.core_metadata,
                        expected_requires_python=new_rec.requires_python,
                        expected_yanked=new_rec.yanked,
                        modified_fields=changed,
                        probe_artifact=("sha256" in changed),
                        official_upload_time=_pick_t0(new_rec, new_snap),
                        official_detected_at=detected_at,
                        notes=f"Modified fields: {', '.join(changed)}",
                    )
                )

    return events


def percentile(values: list[float], p: float) -> float | None:
    """Compute linear-interpolated percentile p (0..100)."""
    if not values:
        return None
    s = sorted(values)
    if len(s) == 1:
        return round(s[0], 1)
    k = (len(s) - 1) * (p / 100.0)
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return round(s[int(k)], 1)
    return round(s[f] + (s[c] - s[f]) * (k - f), 1)


def build_full_diff_record(
    *,
    run_at: str,
    trigger_reason: str,
    elapsed_sec: float,
    official_pkgs: list[str],
    sjtu_pkgs: list[str],
    official_data: dict[str, tuple[int, int, dict[str, FileRecord], float, str]],
    sjtu_data: dict[str, tuple[int, int, dict[str, FileRecord], float, str]],
) -> dict[str, Any]:
    """Compare ALL packages dynamically (union of official and SJTU root lists).

    official_data / sjtu_data map package -> (http_status, total_links, files_dict, elapsed_ms, error)
    """
    off_set = set(official_pkgs)
    sjtu_set = set(sjtu_pkgs)
    all_pkgs = sorted(off_set | sjtu_set)

    missing_pkgs_in_sjtu = sorted(off_set - sjtu_set)
    extra_pkgs_in_sjtu = sorted(sjtu_set - off_set)

    http_errors: list[dict[str, Any]] = []
    file_diffs: list[dict[str, Any]] = []
    sha_diffs: list[dict[str, Any]] = []
    meta_diffs: list[dict[str, Any]] = []
    reqpy_diffs: list[dict[str, Any]] = []
    yanked_diffs: list[dict[str, Any]] = []
    upload_time_diff_pkgs: list[dict[str, Any]] = []

    off_route_counts: dict[str, int] = {}
    sjtu_route_counts: dict[str, int] = {}
    off_latencies: list[float] = []
    sjtu_latencies: list[float] = []
    packages_detail: list[dict[str, Any]] = []

    total_off_links = 0
    total_sjtu_links = 0
    total_off_unique = 0
    total_sjtu_unique = 0
    total_off_upload_time = 0
    total_sjtu_upload_time = 0
    total_off_core_meta = 0
    total_sjtu_core_meta = 0

    for pkg in all_pkgs:
        o_entry = official_data.get(pkg)
        s_entry = sjtu_data.get(pkg)

        if o_entry is not None:
            o_status, o_links, o_files, o_ms, o_err = o_entry
            if o_ms > 0:
                off_latencies.append(o_ms)
        else:
            o_status, o_links, o_files, o_ms, o_err = (404, 0, {}, 0.0, "not in official root")

        if s_entry is not None:
            s_status, s_links, s_files, s_ms, s_err = s_entry
            if s_ms > 0:
                sjtu_latencies.append(s_ms)
        else:
            s_status, s_links, s_files, s_ms, s_err = (404, 0, {}, 0.0, "not in sjtu root")

        o_pkg_routes: dict[str, int] = {}
        s_pkg_routes: dict[str, int] = {}

        if o_status == 200:
            total_off_links += o_links
            total_off_unique += len(o_files)
            for rec in o_files.values():
                if rec.upload_time:
                    total_off_upload_time += rec.occurrences
                if rec.core_metadata:
                    total_off_core_meta += rec.occurrences
                off_route_counts[rec.route_kind] = off_route_counts.get(rec.route_kind, 0) + rec.occurrences
                o_pkg_routes[rec.route_kind] = o_pkg_routes.get(rec.route_kind, 0) + rec.occurrences

        if s_status == 200:
            total_sjtu_links += s_links
            total_sjtu_unique += len(s_files)
            for rec in s_files.values():
                if rec.upload_time:
                    total_sjtu_upload_time += rec.occurrences
                if rec.core_metadata:
                    total_sjtu_core_meta += rec.occurrences
                sjtu_route_counts[rec.route_kind] = sjtu_route_counts.get(rec.route_kind, 0) + rec.occurrences
                s_pkg_routes[rec.route_kind] = s_pkg_routes.get(rec.route_kind, 0) + rec.occurrences

        pkg_row: dict[str, Any] = {
            "pkg": pkg,
            "in_official": pkg in off_set,
            "in_sjtu": pkg in sjtu_set,
            "off_status": o_status,
            "sjtu_status": s_status,
            "off_links": o_links,
            "sjtu_links": s_links,
            "off_unique": len(o_files),
            "sjtu_unique": len(s_files),
            "off_upload_time": sum(r.occurrences for r in o_files.values() if r.upload_time),
            "sjtu_upload_time": sum(r.occurrences for r in s_files.values() if r.upload_time),
            "off_core_meta": sum(r.occurrences for r in o_files.values() if r.core_metadata),
            "sjtu_core_meta": sum(r.occurrences for r in s_files.values() if r.core_metadata),
            "missing_files_count": 0,
            "extra_files_count": 0,
            "sha_diff_count": 0,
            "meta_diff_count": 0,
            "reqpy_diff_count": 0,
            "yanked_diff_count": 0,
            "off_ms": round(o_ms, 1),
            "sjtu_ms": round(s_ms, 1),
            "off_routes": o_pkg_routes,
            "sjtu_routes": s_pkg_routes,
        }

        # Only record unexpected HTTP errors for packages that exist on that side's root index
        if (pkg in off_set and o_status != 200) or (pkg in sjtu_set and s_status != 200):
            http_errors.append(
                {
                    "pkg": pkg,
                    "off_status": o_status,
                    "off_err": o_err,
                    "sjtu_status": s_status,
                    "sjtu_err": s_err,
                }
            )
            packages_detail.append(pkg_row)
            continue

        if o_status != 200 or s_status != 200:
            packages_detail.append(pkg_row)
            continue

        o_ut_cnt = pkg_row["off_upload_time"]
        s_ut_cnt = pkg_row["sjtu_upload_time"]
        if o_ut_cnt != s_ut_cnt:
            upload_time_diff_pkgs.append({"pkg": pkg, "off": o_ut_cnt, "sjtu": s_ut_cnt})

        o_keys = set(o_files.keys())
        s_keys = set(s_files.keys())
        missing_files = sorted(o_keys - s_keys)
        extra_files = sorted(s_keys - o_keys)
        pkg_row["missing_files_count"] = len(missing_files)
        pkg_row["extra_files_count"] = len(extra_files)
        if missing_files or extra_files:
            file_diffs.append(
                {
                    "pkg": pkg,
                    "off_unique": len(o_files),
                    "sjtu_unique": len(s_files),
                    "missing_in_sjtu": missing_files,
                    "extra_in_sjtu": extra_files,
                }
            )

        for fn in sorted(o_keys & s_keys):
            o_rec = o_files[fn]
            s_rec = s_files[fn]
            if o_rec.sha256 != s_rec.sha256:
                sha_diffs.append({"pkg": pkg, "file": fn, "off": o_rec.sha256, "sjtu": s_rec.sha256})
                pkg_row["sha_diff_count"] += 1
            if o_rec.core_metadata != s_rec.core_metadata:
                meta_diffs.append({"pkg": pkg, "file": fn, "off": o_rec.core_metadata, "sjtu": s_rec.core_metadata})
                pkg_row["meta_diff_count"] += 1
            if o_rec.requires_python != s_rec.requires_python:
                reqpy_diffs.append({"pkg": pkg, "file": fn, "off": o_rec.requires_python, "sjtu": s_rec.requires_python})
                pkg_row["reqpy_diff_count"] += 1
            if o_rec.yanked != s_rec.yanked:
                yanked_diffs.append({"pkg": pkg, "file": fn, "off": o_rec.yanked, "sjtu": s_rec.yanked})
                pkg_row["yanked_diff_count"] += 1

        packages_detail.append(pkg_row)

    content_identical = (
        not missing_pkgs_in_sjtu
        and not extra_pkgs_in_sjtu
        and not http_errors
        and not file_diffs
        and not sha_diffs
        and not meta_diffs
        and not reqpy_diffs
        and not yanked_diffs
    )

    return {
        "run_at": run_at,
        "trigger_reason": trigger_reason,
        "elapsed_sec": round(elapsed_sec, 2),
        "content_identical": content_identical,
        "official_pkg_count": len(official_pkgs),
        "sjtu_pkg_count": len(sjtu_pkgs),
        "missing_pkgs_in_sjtu": missing_pkgs_in_sjtu,
        "extra_pkgs_in_sjtu": extra_pkgs_in_sjtu,
        "totals": {
            "off_links": total_off_links,
            "sjtu_links": total_sjtu_links,
            "off_unique": total_off_unique,
            "sjtu_unique": total_sjtu_unique,
            "off_upload_time": total_off_upload_time,
            "sjtu_upload_time": total_sjtu_upload_time,
            "off_core_meta": total_off_core_meta,
            "sjtu_core_meta": total_sjtu_core_meta,
        },
        "latency_ms": {
            "official_p50": percentile(off_latencies, 50),
            "official_p95": percentile(off_latencies, 95),
            "sjtu_p50": percentile(sjtu_latencies, 50),
            "sjtu_p95": percentile(sjtu_latencies, 95),
        },
        "routes": {
            "official": off_route_counts,
            "sjtu": sjtu_route_counts,
        },
        "http_errors": http_errors,
        "file_diffs": file_diffs,
        "sha_diffs": sha_diffs,
        "meta_diffs": meta_diffs,
        "reqpy_diffs": reqpy_diffs,
        "yanked_diffs": yanked_diffs,
        "upload_time_diff_pkg_count": len(upload_time_diff_pkgs),
        "packages_detail": packages_detail,
    }
