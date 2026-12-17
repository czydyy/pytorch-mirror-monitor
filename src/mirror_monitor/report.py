"""Markdown report generator for replaceability assessment and latest full diff."""

from __future__ import annotations

import re
from collections import Counter
from datetime import timedelta, timezone
from typing import Any

from .diffing import percentile
from .models import SyncTrackItem, parse_iso_utc, utc_now_iso

CST = timezone(timedelta(hours=8))


def _fmt_duration(sec: float | None) -> str:
    if sec is None:
        return "—"
    if sec < 0:
        return f"{sec:.0f}s"
    if sec < 60:
        return f"{sec:.0f}s"
    if sec < 3600:
        m, s = divmod(int(round(sec)), 60)
        return f"{m}m {s}s"
    h, rem = divmod(int(round(sec)), 3600)
    m = rem // 60
    return f"{h}h {m}m"


def _fmt_cst(iso_ts: str | None) -> str:
    dt = parse_iso_utc(iso_ts)
    if dt is None:
        return "—"
    return dt.astimezone(CST).strftime("%Y-%m-%d %H:%M:%S")


def _fmt_range(values: list[float]) -> str:
    """Format a list of durations in seconds as a single value or 'min ~ max'."""
    valid = [v for v in values if v is not None and v >= 0]
    if not valid:
        return "—"
    lo = min(valid)
    hi = max(valid)
    if abs(hi - lo) < 2.0:
        return _fmt_duration(lo)
    return f"{_fmt_duration(lo)} ~ {_fmt_duration(hi)}"


def _extract_version_from_filename(package: str, filename: str) -> str:
    """Extract PEP 440 version from a wheel (.whl) or sdist (.tar.gz / .zip) filename."""
    if not filename:
        return ""
    if filename.endswith(".whl"):
        parts = filename[:-4].split("-")
        if len(parts) >= 2:
            return parts[1]
    stem = filename
    for ext in (".tar.gz", ".tar.bz2", ".zip", ".tgz"):
        if stem.endswith(ext):
            stem = stem[: -len(ext)]
            break
    norm_pkg = re.sub(r"[-_.]+", "[-_.]", re.escape(package.lower()))
    m = re.match(rf"^{norm_pkg}-(.+)$", stem, flags=re.IGNORECASE)
    if m:
        return m.group(1)
    parts = stem.rsplit("-", 1)
    return parts[1] if len(parts) == 2 else ""


def _version_sort_key(ver: str) -> tuple[Any, ...]:
    """Natural-ish sort key for version strings."""
    tokens = re.split(r"(\d+)", ver)
    return tuple((0, int(t)) if t.isdigit() else (1, t) for t in tokens if t)


def _format_version_summary(versions: set[str], max_inline: int = 3) -> str:
    """Format a set of extracted versions concisely."""
    clean = sorted({v for v in versions if v}, key=_version_sort_key)
    if not clean:
        return ""
    if len(clean) <= max_inline:
        return ", ".join(f"`{v}`" for v in clean)
    return f"`{clean[0]}` ~ `{clean[-1]}` (共 {len(clean)} 版)"


def _format_artifact_classes(items: list[SyncTrackItem]) -> str:
    """Summarize artifact hosting classifications for a package group."""
    label_map = {
        "cached_sjtu_s3": "S3落盘",
        "cached_sjtu_local": "交大本地",
        "external_nvidia_cn": "nvidia.cn",
        "fallback_upstream": "回源官方",
        "broken_404": "404断链",
        "http_error": "HTTP异常",
    }
    counts = Counter(
        label_map.get(it.last_artifact_classification, it.last_artifact_classification)
        for it in items
        if it.last_artifact_classification
    )
    if not counts:
        return "仅索引同步"
    return " / ".join(f"{k}({v})" for k, v in counts.most_common())


def _group_events_into_sync_batches(events: list[SyncTrackItem]) -> list[dict[str, Any]]:
    """Cluster completed events into SJTU sync waves (within 10 min of T2) and aggregate by package."""
    if not events:
        return []

    def _event_batch_time(ev: SyncTrackItem):
        return parse_iso_utc(ev.sjtu_index_synced_at) or parse_iso_utc(ev.official_detected_at)

    sorted_evs = sorted(events, key=lambda e: (_event_batch_time(e) or parse_iso_utc("1970-01-01T00:00:00Z"), e.package, e.filename))

    raw_batches: list[list[SyncTrackItem]] = []
    batch_anchor_dts = []
    for ev in sorted_evs:
        dt = _event_batch_time(ev)
        if not raw_batches or dt is None or batch_anchor_dts[-1] is None:
            raw_batches.append([ev])
            batch_anchor_dts.append(dt)
        elif abs((dt - batch_anchor_dts[-1]).total_seconds()) <= 600:
            raw_batches[-1].append(ev)
        else:
            raw_batches.append([ev])
            batch_anchor_dts.append(dt)

    batches: list[dict[str, Any]] = []
    for ev_list in reversed(raw_batches):  # Newest sync wave first
        t2_vals = sorted([e.sjtu_index_synced_at for e in ev_list if e.sjtu_index_synced_at])
        t0_vals = sorted([e.official_upload_time for e in ev_list if e.official_upload_time])
        t1_vals = sorted([e.official_detected_at for e in ev_list if e.official_detected_at])
        t3_vals = sorted([e.sjtu_artifact_cached_at for e in ev_list if e.sjtu_artifact_cached_at])

        by_pkg: dict[str, list[SyncTrackItem]] = {}
        for ev in ev_list:
            by_pkg.setdefault(ev.package, []).append(ev)

        pkg_rows: list[dict[str, Any]] = []
        for pkg, items in by_pkg.items():
            added = [x for x in items if x.change_type in ("file_added", "drift_missing_in_sjtu")]
            removed = [x for x in items if x.change_type in ("file_removed", "drift_extra_in_sjtu")]
            modified = [x for x in items if x.change_type == "file_modified"]
            pkg_added = [x for x in items if x.change_type in ("package_added", "drift_missing_pkg")]
            pkg_removed = [x for x in items if x.change_type in ("package_removed", "drift_extra_pkg")]

            added_vers = {_extract_version_from_filename(pkg, x.filename) for x in added}
            removed_vers = {_extract_version_from_filename(pkg, x.filename) for x in removed}
            sha_mods = [x for x in modified if "sha256" in (x.modified_fields or [])]
            sha_mod_vers = {_extract_version_from_filename(pkg, x.filename) for x in sha_mods}
            mod_field_counts = Counter(
                "+".join(sorted(x.modified_fields or ["attr"])) for x in modified
            )

            parts: list[str] = []
            if pkg_added:
                parts.append("**新增整包**")
            if pkg_removed:
                parts.append("**移除整包**")
            if added:
                v_str = _format_version_summary(added_vers)
                parts.append(f"新增 `{len(added)}` ({v_str})" if v_str else f"新增 `{len(added)}`")
            if removed:
                v_str = _format_version_summary(removed_vers)
                parts.append(f"删除 `{len(removed)}` ({v_str})" if v_str else f"删除 `{len(removed)}`")
            if modified:
                if sha_mods:
                    v_str = _format_version_summary(sha_mod_vers)
                    parts.append(f"**覆写sha256** `{len(sha_mods)}` ({v_str})" if v_str else f"**覆写sha256** `{len(sha_mods)}`")
                non_sha = len(modified) - len(sha_mods)
                if non_sha > 0:
                    top_fields = ", ".join(
                        f"{k}:{c}" for k, c in mod_field_counts.most_common(2) if "sha256" not in k
                    )
                    parts.append(f"属性变更 `{non_sha}` ({top_fields})" if top_fields else f"属性变更 `{non_sha}`")

            p_t0 = sorted([x.official_upload_time for x in items if x.official_upload_time])
            p_t1 = sorted([x.official_detected_at for x in items if x.official_detected_at])
            p_t2 = sorted([x.sjtu_index_synced_at for x in items if x.sjtu_index_synced_at])
            lag_t0 = [x.index_lag_from_upload_sec for x in items if x.index_lag_from_upload_sec is not None and x.index_lag_from_upload_sec >= 0]
            lag_t1 = [x.index_lag_from_detect_sec for x in items if x.index_lag_from_detect_sec is not None and x.index_lag_from_detect_sec >= 0]
            usable_lags = [x.artifact_usable_lag_from_index_sec for x in items if x.artifact_usable_lag_from_index_sec is not None and x.artifact_usable_lag_from_index_sec >= 0]
            s3_lags = [x.artifact_cache_lag_from_index_sec for x in items if x.artifact_cache_lag_from_index_sec is not None and x.artifact_cache_lag_from_index_sec >= 0]
            broken_404_cnt = sum(x.broken_404_count for x in items)

            # Priority: real content releases (added / removed / sha256 / new pkg) first, then core PyTorch pkgs, then file count
            is_content_release = bool(added or removed or sha_mods or pkg_added or pkg_removed)
            is_core_pkg = pkg in ("torch", "torchvision", "torchaudio", "triton", "triton-xpu", "triton-rocm", "numpy", "sympy", "filelock", "pillow")
            pkg_rows.append(
                {
                    "pkg": pkg,
                    "total_events": len(items),
                    "added_count": len(added),
                    "removed_count": len(removed),
                    "modified_count": len(modified),
                    "sha_mod_count": len(sha_mods),
                    "is_content_release": is_content_release,
                    "is_core_pkg": is_core_pkg,
                    "summary_text": "；".join(parts) or f"变更 `{len(items)}`",
                    "t0_min": p_t0[0] if p_t0 else "",
                    "t1_min": p_t1[0] if p_t1 else "",
                    "t2_min": p_t2[0] if p_t2 else "",
                    "lag_t0_str": _fmt_range(lag_t0) if lag_t0 else _fmt_range(lag_t1),
                    "usable_lag_str": _fmt_range(usable_lags),
                    "s3_lag_str": _fmt_range(s3_lags),
                    "artifact_status": _format_artifact_classes(items),
                    "broken_404_cnt": broken_404_cnt,
                    "items": items,
                }
            )

        pkg_rows.sort(
            key=lambda r: (
                0 if r["is_content_release"] else 1,
                0 if r["is_core_pkg"] else 1,
                -r["added_count"],
                -r["sha_mod_count"],
                -r["total_events"],
                r["pkg"],
            )
        )

        batches.append(
            {
                "batch_time": t2_vals[0] if t2_vals else (t1_vals[0] if t1_vals else ""),
                "t0_min": t0_vals[0] if t0_vals else "",
                "t1_min": t1_vals[0] if t1_vals else "",
                "t2_min": t2_vals[0] if t2_vals else "",
                "t3_max": t3_vals[-1] if t3_vals else "",
                "total_events": len(ev_list),
                "pkg_count": len(pkg_rows),
                "added_total": sum(r["added_count"] for r in pkg_rows),
                "removed_total": sum(r["removed_count"] for r in pkg_rows),
                "sha_mod_total": sum(r["sha_mod_count"] for r in pkg_rows),
                "attr_mod_total": sum(r["modified_count"] - r["sha_mod_count"] for r in pkg_rows),
                "broken_404_total": sum(r["broken_404_cnt"] for r in pkg_rows),
                "lag_t0_str": _fmt_range([e.index_lag_from_upload_sec for e in ev_list if e.index_lag_from_upload_sec is not None and e.index_lag_from_upload_sec >= 0]),
                "s3_lag_str": _fmt_range([e.artifact_cache_lag_from_index_sec for e in ev_list if e.artifact_cache_lag_from_index_sec is not None and e.artifact_cache_lag_from_index_sec >= 0]),
                "packages": pkg_rows,
            }
        )

    return batches


def render_changes_markdown(
    *,
    completed_events: list[SyncTrackItem],
    pending_items: list[SyncTrackItem],
) -> str:
    """Render standalone reports/changes.md showing complete batch/package/file sync details."""
    now_str = _fmt_cst(utc_now_iso())
    batches = _group_events_into_sync_batches(completed_events)
    lines = [
        "# 官方源变更与交大同步完整台账（按同步批次 & 包归类）",
        "",
        f"- **更新时间（UTC+8）**：`{now_str}`",
        f"- **累计已闭环同步批次**：`{len(batches)}` 批 ｜ **累计事件**：`{len(completed_events)}` 条 ｜ **正在追踪**：`{len(pending_items)}` 条",
        "- **返回总览**：[reports/summary.md](summary.md)",
        "",
    ]

    if pending_items:
        lines.extend(["---", "", f"## 正在同步追踪中（{len(pending_items)} 条）", ""])
        lines.extend(
            [
                "| 类型 | 包名 | 文件名 | 检出时间 T1 (UTC+8) | 当前状态 | 轮询次数 | 404 次数 |",
                "| :--- | :--- | :--- | :--- | :--- | ---: | ---: |",
            ]
        )
        for it in pending_items[:50]:
            lines.append(
                f"| `{it.change_type}` | `{it.package}` | `{it.filename or '—'}` | {_fmt_cst(it.official_detected_at)} | `{it.status}` | {it.poll_count} | {it.broken_404_count} |"
            )
        lines.append("")

    if not batches:
        lines.extend(["---", "", "暂无已闭环的官方变更同步记录。"])
        return "\n".join(lines)

    for idx, b in enumerate(batches, 1):
        lines.extend(
            [
                "---",
                "",
                f"## 批次 #{idx}：交大同步于 `{_fmt_cst(b['batch_time'])}`（共 `{b['pkg_count']}` 个包 / `{b['total_events']}` 条变更）",
                "",
                f"- **变更概况**：新增文件 `{b['added_total']}` ｜ 覆写 SHA256 `{b['sha_mod_total']}` ｜ 删除文件 `{b['removed_total']}` ｜ 仅属性/元数据更新 `{b['attr_mod_total']}`",
                f"- **时间线**：官方最早 `T0 = {_fmt_cst(b['t0_min'])}` → 本程序检出 `T1 = {_fmt_cst(b['t1_min'])}` → 交大索引生效 `T2 = {_fmt_cst(b['t2_min'])}` → 全部落盘 `T3 = {_fmt_cst(b['t3_max'])}`",
                f"- **同步延迟与风险**：索引同步延迟 `{b['lag_t0_str']}` ｜ S3 落盘延迟 `{b['s3_lag_str']}` ｜ 404 断链次数 `{b['broken_404_total']}`",
                "",
                "| 包名 | 变更摘要（含版本号） | 官方 T0 (UTC+8) | 检出 T1 (UTC+8) | 索引延迟 (T2-T0) | 首次可用 | S3 落盘 (T3-T2) | 落盘去向 | 404 |",
                "| :--- | :--- | :--- | :--- | ---: | ---: | ---: | :--- | ---: |",
            ]
        )
        for r in b["packages"]:
            lines.append(
                f"| `{r['pkg']}` | {r['summary_text']} | {_fmt_cst(r['t0_min'])} | {_fmt_cst(r['t1_min'])} | {r['lag_t0_str']} | {r['usable_lag_str']} | {r['s3_lag_str']} | {r['artifact_status']} | {r['broken_404_cnt']} |"
            )

        # Collapsible file-level list for content-changing packages (new/removed/sha256-overwritten files)
        content_pkgs = [r for r in b["packages"] if r["is_content_release"]]
        if content_pkgs:
            lines.extend(["", "<details>", f"<summary>展开本批次 {len(content_pkgs)} 个实质发版/删改包的具体文件名明细</summary>", ""])
            for r in content_pkgs:
                interesting = [
                    it for it in r["items"]
                    if it.change_type != "file_modified" or "sha256" in (it.modified_fields or [])
                ]
                lines.append(f"#### `{r['pkg']}`（{len(interesting)} 条实质文件变更）")
                lines.append("")
                lines.append("| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |")
                lines.append("| :--- | :--- | :--- | :--- | ---: | ---: | :--- |")
                for it in interesting[:40]:
                    st = it.last_artifact_classification or it.status
                    if it.metadata_probe_classification:
                        st += f" / meta:{it.metadata_probe_classification}"
                    lines.append(
                        f"| `{it.change_type}` | `{it.filename or '—'}` | {_fmt_cst(it.official_upload_time)} | {_fmt_cst(it.sjtu_index_synced_at)} | {_fmt_duration(it.artifact_usable_lag_from_index_sec)} | {_fmt_duration(it.artifact_cache_lag_from_index_sec)} | `{st}` |"
                    )
                if len(interesting) > 40:
                    lines.append(f"| … | *其余 {len(interesting) - 40} 个文件已省略，完整记录见 `data/events.jsonl`* | — | — | — | — | — |")
                lines.append("")
            lines.append("</details>")
        lines.append("")

    return "\n".join(lines)


def _infer_sync_cycle(events: list[SyncTrackItem]) -> str:
    """Summarize SJTU sync timestamps (grouped by UTC+8 hour & adjacent cluster gaps)."""
    sync_dts = []
    for ev in events:
        dt = parse_iso_utc(ev.sjtu_index_synced_at)
        if dt is not None:
            sync_dts.append(dt)
    if not sync_dts:
        return "暂无同步事件样本（等待官方源首次更新后自动统计）"

    sync_dts.sort()
    # Cluster sync timestamps within 5 minutes as a single SJTU sync batch
    batches = [sync_dts[0]]
    for dt in sync_dts[1:]:
        if (dt - batches[-1]).total_seconds() > 300:
            batches.append(dt)

    hour_counts = Counter(dt.astimezone(CST).hour for dt in batches)
    top_hours = ", ".join(f"{h:02d}:xx ({cnt}次)" for h, cnt in hour_counts.most_common(6))

    if len(batches) < 2:
        return f"已观测 1 次同步批次（北京时间 {top_hours}），需累计 >= 2 次独立同步批次以推算固定周期"

    gaps_min = [(batches[i] - batches[i - 1]).total_seconds() / 60.0 for i in range(1, len(batches))]
    # Filter out multi-day idle gaps between PyTorch releases (> 24h) when inferring sync cadence
    short_gaps = [g for g in gaps_min if g <= 24 * 60]
    if short_gaps:
        med_gap = percentile(short_gaps, 50)
        return f"观测到 {len(batches)} 次同步批次；24h 内相邻同步间隔中位数约 **{med_gap} 分钟**；高发时段（UTC+8）：{top_hours}"
    return f"观测到 {len(batches)} 次同步批次（间隔均 > 24h，受官方发版节奏影响）；高发时段（UTC+8）：{top_hours}"


def _build_lug_stats_lines(
    lug_state: dict[str, Any] | None,
    lug_cycles: list[dict[str, Any]] | None,
) -> list[str]:
    """Build reusable Markdown lines summarizing SJTU lug worker sync frequencies."""
    workers_state = (lug_state or {}).get("workers", {})
    events = lug_cycles or []
    worker_names = sorted(set(workers_state.keys()) | {str(e.get("worker", "")) for e in events if e.get("worker")})
    if not worker_names:
        return ["暂未采集到交大 `lug` 同步状态数据。"]

    lines: list[str] = [
        "| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |",
        "| :--- | :---: | :--- | :---: | ---: | :---: | :--- |",
    ]
    for w in worker_names:
        st = workers_state.get(w, {})
        w_syncs = [e for e in events if e.get("worker") == w and e.get("event_kind") == "sync_finished"]
        intervals = [
            float(e["interval_sec"])
            for e in w_syncs
            if e.get("interval_sec") is not None and float(e["interval_sec"]) > 0
        ]
        if intervals:
            cycle_str = (
                f"{_fmt_duration(min(intervals))} / "
                f"{_fmt_duration(percentile(intervals, 50))} / "
                f"{_fmt_duration(percentile(intervals, 95))} / "
                f"{_fmt_duration(max(intervals))}"
            )
        else:
            cycle_str = "样本累计中（需 ≥ 2 次完成）"

        # Hour distribution across both baseline + sync_finished timestamps
        finished_ts = [
            parse_iso_utc(e.get("last_finished"))
            for e in events
            if e.get("worker") == w and e.get("event_kind") in ("baseline", "sync_finished")
        ]
        hour_counts = Counter(dt.astimezone(CST).hour for dt in finished_ts if dt is not None)
        top_hours = ", ".join(f"{h:02d}:xx({c})" for h, c in hour_counts.most_common(4)) or "—"

        state_label = st.get("state") or ("idle" if st.get("idle", True) else "running")
        outcome_label = f"{st.get('outcome') or '—'} / {st.get('consecutive_failures', 0)}"
        lines.append(
            f"| `{w}` | `{state_label}` | {_fmt_cst(st.get('last_finished'))} | `{outcome_label}` | {len(w_syncs)} | {cycle_str} | {top_hours} |"
        )
    return lines


def _summarize_sjtu_health(health_logs: list[dict[str, Any]] | None) -> dict[str, Any]:
    """Compute SJTU 24/7 lightweight root-index SLA and latency statistics."""
    logs = health_logs or []
    total = len(logs)
    if total == 0:
        return {"total": 0, "ok": 0, "sla_pct": "—", "p50_ms": None, "p95_ms": None, "max_ms": None, "errors": 0}
    ok_logs = [x for x in logs if x.get("ok")]
    latencies = [float(x["elapsed_ms"]) for x in ok_logs if x.get("elapsed_ms") is not None]
    return {
        "total": total,
        "ok": len(ok_logs),
        "errors": total - len(ok_logs),
        "sla_pct": f"{(len(ok_logs) / total * 100):.2f}%",
        "p50_ms": percentile(latencies, 50),
        "p95_ms": percentile(latencies, 95),
        "max_ms": round(max(latencies), 1) if latencies else None,
    }


def render_sjtu_sync_cycles_markdown(
    *,
    lug_state: dict[str, Any] | None,
    lug_cycles: list[dict[str, Any]],
    health_logs: list[dict[str, Any]] | None = None,
) -> str:
    """Render standalone reports/sjtu_sync_cycles.md (owned by Step 1)."""
    now_str = _fmt_cst(utc_now_iso())
    hs = _summarize_sjtu_health(health_logs)
    lines = [
        "# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告",
        "",
        "- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）",
        "- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）",
        f"- **更新时间（UTC+8）**：`{now_str}`",
        "",
        "## 一、全天候可用率（SLA）实测",
        "",
        f"- **累计探活次数**：`{hs['total']}` 次 ｜ **可用率**：`{hs['sla_pct']}`（成功 `{hs['ok']}` / 异常 `{hs['errors']}`）",
        f"- **响应耗时（GitHub Runner 测点）**：P50 `{hs['p50_ms'] or '—'} ms` ｜ P95 `{hs['p95_ms'] or '—'} ms` ｜ 最大 `{hs['max_ms'] or '—'} ms`",
        "",
        "## 二、同步周期汇总",
        "",
    ]
    lines.extend(_build_lug_stats_lines(lug_state, lug_cycles))
    lines.extend(["", "---", "", "## 三、最近 50 次同步完成 / 失败记录", ""])

    if not lug_cycles:
        lines.append("暂无记录。")
    else:
        lines.extend(
            [
                "| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |",
                "| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |",
            ]
        )
        for ev in reversed(lug_cycles[-50:]):
            lines.append(
                f"| {_fmt_cst(ev.get('observed_at'))} | `{ev.get('worker', '')}` | `{ev.get('event_kind', '')}` | {_fmt_cst(ev.get('last_finished'))} | {_fmt_duration(ev.get('interval_sec'))} | {_fmt_duration(ev.get('observed_run_duration_sec'))} | `{ev.get('outcome', '')}` | {ev.get('consecutive_failures', 0)} |"
            )
    lines.append("")
    return "\n".join(lines)


def render_summary_markdown(
    *,
    watch_runs: list[dict[str, Any]],
    completed_events: list[SyncTrackItem],
    pending_items: list[SyncTrackItem],
    full_diffs: list[dict[str, Any]],
    availability_logs: list[dict[str, Any]],
    sjtu_lug_state: dict[str, Any] | None = None,
    sjtu_sync_cycles: list[dict[str, Any]] | None = None,
    sjtu_health_logs: list[dict[str, Any]] | None = None,
) -> str:
    """Render the main replaceability dashboard reports/summary.md."""
    now_str = _fmt_cst(utc_now_iso())
    latest_diff = full_diffs[-1] if full_diffs else None

    # Compute sync lag distributions
    idx_lags_upload = [
        ev.index_lag_from_upload_sec
        for ev in completed_events
        if ev.index_lag_from_upload_sec is not None and ev.index_lag_from_upload_sec >= 0
    ]
    idx_lags_detect = [
        ev.index_lag_from_detect_sec
        for ev in completed_events
        if ev.index_lag_from_detect_sec is not None and ev.index_lag_from_detect_sec >= 0
    ]
    s3_lags = [
        ev.artifact_cache_lag_from_index_sec
        for ev in completed_events
        if ev.artifact_cache_lag_from_index_sec is not None and ev.artifact_cache_lag_from_index_sec >= 0
    ]
    broken_404_events = [ev for ev in completed_events + pending_items if ev.broken_404_count > 0]
    fallback_events = [ev for ev in completed_events if ev.status == "completed_fallback"]
    timeout_events = [ev for ev in completed_events if ev.status == "timed_out"]

    # Availability & full-diff health
    total_diffs = len(full_diffs)
    identical_diffs = sum(1 for d in full_diffs if d.get("content_identical"))
    daily_diffs = [d for d in full_diffs if str(d.get("trigger_reason", "")).lower().startswith("daily")]
    daily_identical = sum(1 for d in daily_diffs if d.get("content_identical"))
    sha_incident_diffs = sum(1 for d in full_diffs if d.get("sha_diffs"))
    total_polls = len(availability_logs)
    ok_polls = sum(1 for a in availability_logs if a.get("ok"))
    poll_avail_pct = f"{(ok_polls / total_polls * 100):.2f}%" if total_polls else "—"
    hs = _summarize_sjtu_health(sjtu_health_logs)

    # Automated replaceability assessment
    risks: list[str] = []
    if sha_incident_diffs > 0:
        risks.append(f"全量巡检曾发现 {sha_incident_diffs} 次 SHA256 不一致")
    if broken_404_events:
        max_404 = max((e.broken_404_duration_sec or 0.0) for e in broken_404_events)
        risks.append(f"曾出现 {len(broken_404_events)} 次“索引已更新但 .whl 返回 404”窗口（最长 {_fmt_duration(max_404)}）")
    if timeout_events:
        risks.append(f"有 {len(timeout_events)} 条变更超过阈值仍未同步")
    if latest_diff and not latest_diff.get("content_identical"):
        risks.append("最近一次全量比对存在差异（见下方明细）")

    if not full_diffs:
        verdict = "⏳ 尚未完成首次全量比对"
    elif not risks and not completed_events:
        verdict = "🟢 当前双源 100% 一致（持续观测官方发版后的同步周期中）"
    elif not risks:
        verdict = "🟢 满足可替换条件（未观测到 SHA256 异常或 404 断链窗口）"
    else:
        verdict = "🟡 存在需关注的风险项：" + "；".join(risks)

    lines: list[str] = [
        "# PyTorch 官方 CPU 源 vs 交大镜像源 — 动态同步与可替换性评估报告",
        "",
        f"- **更新时间（UTC+8）**：`{now_str}`",
        f"- **评估结论**：{verdict}",
        f"- **第一步探测总轮次**：`{len(watch_runs)}` 次 ｜ **全量比对总次数**：`{total_diffs}` 次（一致率 `{identical_diffs}/{total_diffs}`）｜ **每日兜底归档**：`{len(daily_diffs)}` 天（一致 `{daily_identical}/{len(daily_diffs)}`）",
        f"- **交大 5 分钟常态探活 SLA**：`{hs['sla_pct']}`（`{hs['ok']}/{hs['total']}`，P50 `{hs['p50_ms'] or '—'}ms` / P95 `{hs['p95_ms'] or '—'}ms`）｜ **高频追踪可用率**：`{poll_avail_pct}`（`{ok_polls}/{total_polls}`）",
        "",
        "---",
        "",
        "## 一、同步延迟与周期统计",
        "",
        f"- **交大同步周期推算**：{_infer_sync_cycle(completed_events)}",
        f"- **累计闭环事件**：`{len(completed_events)}` 条（正常落盘 `{sum(1 for e in completed_events if e.status == 'completed')}` ｜ 回源可用 `{len(fallback_events)}` ｜ 超时 `{len(timeout_events)}`）",
        f"- **风险事件**：SHA256 异常 `{sha_incident_diffs}` 次 ｜ 404 断链窗口 `{len(broken_404_events)}` 次 ｜ 当前同步中 `{len(pending_items)}` 条",
        "",
        "| 延迟指标 | 样本数 | 最小 | 中位数 (P50) | P95 | 最大 |",
        "| :--- | ---: | ---: | ---: | ---: | ---: |",
        f"| 索引同步延迟 (`T2 - T0` 相对官方上传时间) | {len(idx_lags_upload)} | {_fmt_duration(min(idx_lags_upload) if idx_lags_upload else None)} | {_fmt_duration(percentile(idx_lags_upload, 50))} | {_fmt_duration(percentile(idx_lags_upload, 95))} | {_fmt_duration(max(idx_lags_upload) if idx_lags_upload else None)} |",
        f"| 索引同步延迟 (`T2 - T1` 相对本程序检出时间) | {len(idx_lags_detect)} | {_fmt_duration(min(idx_lags_detect) if idx_lags_detect else None)} | {_fmt_duration(percentile(idx_lags_detect, 50))} | {_fmt_duration(percentile(idx_lags_detect, 95))} | {_fmt_duration(max(idx_lags_detect) if idx_lags_detect else None)} |",
        f"| S3 文件落盘延迟 (`T3 - T2` 相对索引同步) | {len(s3_lags)} | {_fmt_duration(min(s3_lags) if s3_lags else None)} | {_fmt_duration(percentile(s3_lags, 50))} | {_fmt_duration(percentile(s3_lags, 95))} | {_fmt_duration(max(s3_lags) if s3_lags else None)} |",
        "",
        "### 交大后台同步频次实测（源自交大 `lug` 状态接口，详见 [sjtu_sync_cycles.md](sjtu_sync_cycles.md)）",
        "",
    ]
    lines.extend(_build_lug_stats_lines(sjtu_lug_state, sjtu_sync_cycles))
    lines.append("")

    # Pending items section
    lines.extend(["---", "", f"## 二、当前正在高频追踪中的变更（{len(pending_items)} 条）", ""])
    if not pending_items:
        lines.append("当前无待同步项（交大源与官方源保持一致）。")
    else:
        lines.extend(
            [
                "| 类型 | 包名 | 文件名 | 检出时间 (UTC+8) | 轮询次数 | 当前状态 | 404 次数 | 最近文件探测 |",
                "| :--- | :--- | :--- | :--- | ---: | :--- | ---: | :--- |",
            ]
        )
        for it in pending_items[:50]:
            lines.append(
                f"| `{it.change_type}` | `{it.package}` | `{it.filename or '—'}` | {_fmt_cst(it.official_detected_at)} | {it.poll_count} | `{it.status}` | {it.broken_404_count} | `{it.last_artifact_classification or '—'}` |"
            )
    lines.append("")

    # Completed events timeline — grouped by SJTU sync wave & package so major releases are never buried
    batches = _group_events_into_sync_batches(completed_events)
    lines.extend(
        [
            "---",
            "",
            f"## 三、官方变更与交大同步情况（按同步批次 & 包聚合，共 {len(batches)} 批 / {len(completed_events)} 条）",
            "",
            "👉 **查看每批次逐文件明细与可折叠版本清单**：[reports/changes.md](changes.md)",
            "",
        ]
    )
    if not batches:
        lines.append("暂无已闭环的历史变更事件（等待官方源发生更新）。")
    else:
        for idx, b in enumerate(batches[:10], 1):
            content_pkgs = [r for r in b["packages"] if r["is_content_release"]]
            attr_only_pkgs = [r for r in b["packages"] if not r["is_content_release"]]
            lines.extend(
                [
                    f"### 同步批次 #{idx}：交大同步于 `{_fmt_cst(b['batch_time'])}`（`{b['pkg_count']}` 个包 / `{b['total_events']}` 条变更）",
                    "",
                    f"- **变更构成**：实质发版/删改 `{len(content_pkgs)}` 个包（新增 `{b['added_total']}`、覆写 SHA256 `{b['sha_mod_total']}`、删除 `{b['removed_total']}`）｜ 仅元数据属性更新 `{len(attr_only_pkgs)}` 个包（`{b['attr_mod_total']}` 条）",
                    f"- **同步表现**：索引延迟 `{b['lag_t0_str']}` ｜ S3 落盘延迟 `{b['s3_lag_str']}` ｜ 404 断链 `{b['broken_404_total']}` 次",
                    "",
                    "| 包名 | 变更摘要（含版本号） | 官方 T0 (UTC+8) | 检出 T1 (UTC+8) | 索引延迟 (T2-T0) | 首次可用 | S3 落盘 (T3-T2) | 落盘去向 | 404 |",
                    "| :--- | :--- | :--- | :--- | ---: | ---: | ---: | :--- | ---: |",
                ]
            )
            # Always display all content-changing packages (e.g. torch 2.16.0, numpy 2.5.5, triton-xpu, etc.)
            for r in content_pkgs:
                lines.append(
                    f"| `{r['pkg']}` | {r['summary_text']} | {_fmt_cst(r['t0_min'])} | {_fmt_cst(r['t1_min'])} | {r['lag_t0_str']} | {r['usable_lag_str']} | {r['s3_lag_str']} | {r['artifact_status']} | {r['broken_404_cnt']} |"
                )
            if attr_only_pkgs:
                attr_names = ", ".join(f"`{r['pkg']}`({r['total_events']})" for r in attr_only_pkgs[:8])
                if len(attr_only_pkgs) > 8:
                    attr_names += f" 等共 {len(attr_only_pkgs)} 个包"
                lines.append(
                    f"| *仅元数据属性更新* | {attr_names}（无 `.whl` 内容改动，共 `{sum(r['total_events'] for r in attr_only_pkgs)}` 条） | {_fmt_cst(attr_only_pkgs[0]['t0_min'])} | {_fmt_cst(attr_only_pkgs[0]['t1_min'])} | {attr_only_pkgs[0]['lag_t0_str']} | — | — | 仅索引同步 | 0 |"
                )
            lines.append("")
    lines.append("")

    # Recent full diff history
    lines.extend(["---", "", "## 四、最近 30 次全量动态比对记录（含每日兜底归档）", ""])
    if not full_diffs:
        lines.append("暂无全量比对记录。")
    else:
        lines.extend(
            [
                "| 执行时间 (UTC+8) | 触发原因 | 耗时 | 官方/交大包数 | 唯一文件数 (官/交) | 一致 | 缺/多包 | 文件差异包 | SHA 异常 | HTTP 错误 | 延迟 P50 (官/交 ms) | 归档数据 |",
                "| :--- | :--- | ---: | :---: | :---: | :---: | :---: | ---: | ---: | ---: | :---: | :--- |",
            ]
        )
        for d in reversed(full_diffs[-30:]):
            t = d.get("totals", {})
            lat = d.get("latency_ms", {})
            ok_icon = "✅" if d.get("content_identical") else "⚠️"
            pkg_diff = f"{len(d.get('missing_pkgs_in_sjtu', []))}/{len(d.get('extra_pkgs_in_sjtu', []))}"
            links_parts: list[str] = []
            if d.get("archive_report"):
                links_parts.append(f"[报告]({d['archive_report']})")
            if d.get("archive_json"):
                links_parts.append(f"[JSON](../{d['archive_json']})")
            archive_cell = " / ".join(links_parts) if links_parts else "—"
            lines.append(
                f"| {_fmt_cst(d.get('run_at'))} | `{d.get('trigger_reason', '')}` | {d.get('elapsed_sec', 0)}s | {d.get('official_pkg_count')} / {d.get('sjtu_pkg_count')} | {t.get('off_unique')} / {t.get('sjtu_unique')} | {ok_icon} | {pkg_diff} | {len(d.get('file_diffs', []))} | {len(d.get('sha_diffs', []))} | {len(d.get('http_errors', []))} | {lat.get('official_p50') or '—'} / {lat.get('sjtu_p50') or '—'} | {archive_cell} |"
            )
    lines.append("")
    return "\n".join(lines)


def render_latest_diff_markdown(diff: dict[str, Any]) -> str:
    """Render detailed Markdown report for a single dynamic full comparison."""
    t = diff.get("totals", {})
    lat = diff.get("latency_ms", {})
    routes = diff.get("routes", {})
    lines = [
        "# 最近一次全量动态比对明细",
        "",
        f"- **执行时间（UTC+8）**：`{_fmt_cst(diff.get('run_at'))}`",
        f"- **触发原因**：`{diff.get('trigger_reason', '')}`",
        f"- **总耗时**：`{diff.get('elapsed_sec')}s`",
        f"- **内容一致性**：{'✅ 完全一致（0 差异）' if diff.get('content_identical') else '⚠️ 发现差异'}",
        "",
        "## 核心指标对比",
        "",
        "| 维度 | 官方源 | 交大镜像源 | 差异 |",
        "| :--- | ---: | ---: | ---: |",
        f"| 根索引包总数（动态） | {diff.get('official_pkg_count')} | {diff.get('sjtu_pkg_count')} | 缺 {len(diff.get('missing_pkgs_in_sjtu', []))} / 多 {len(diff.get('extra_pkgs_in_sjtu', []))} |",
        f"| 文件链接总数 | {t.get('off_links')} | {t.get('sjtu_links')} | {(t.get('sjtu_links', 0) - t.get('off_links', 0)):+d} |",
        f"| 唯一文件总数 | {t.get('off_unique')} | {t.get('sjtu_unique')} | {(t.get('sjtu_unique', 0) - t.get('off_unique', 0)):+d} |",
        f"| `data-core-metadata` 数 | {t.get('off_core_meta')} | {t.get('sjtu_core_meta')} | 异常 {len(diff.get('meta_diffs', []))} |",
        f"| `data-upload-time` 数 | {t.get('off_upload_time')} | {t.get('sjtu_upload_time')} | 缺失 {diff.get('upload_time_diff_pkg_count', 0)} 个包 |",
        f"| 响应延迟 P50 / P95 (ms) | {lat.get('official_p50')} / {lat.get('official_p95')} | {lat.get('sjtu_p50')} / {lat.get('sjtu_p95')} | — |",
        "",
        "## 下载路由分布（按链接条数）",
        "",
        f"- **官方源**：`{routes.get('official', {})}`",
        f"- **交大源**：`{routes.get('sjtu', {})}`",
        "",
    ]

    if diff.get("missing_pkgs_in_sjtu"):
        lines.append(f"## 交大缺失的包（{len(diff['missing_pkgs_in_sjtu'])} 个）")
        lines.append("")
        lines.append(", ".join(f"`{p}`" for p in diff["missing_pkgs_in_sjtu"]))
        lines.append("")

    if diff.get("extra_pkgs_in_sjtu"):
        lines.append(f"## 交大多余的包（{len(diff['extra_pkgs_in_sjtu'])} 个）")
        lines.append("")
        lines.append(", ".join(f"`{p}`" for p in diff["extra_pkgs_in_sjtu"]))
        lines.append("")

    if diff.get("file_diffs"):
        lines.extend(["## 文件集合差异明细", "", "| 包名 | 官方唯一文件 | 交大唯一文件 | 交大缺失文件 | 交大多余文件 |", "| :--- | ---: | ---: | :--- | :--- |"])
        for f in diff["file_diffs"]:
            miss = ", ".join(f"`{x}`" for x in f["missing_in_sjtu"][:10])
            if len(f["missing_in_sjtu"]) > 10:
                miss += f" 等共 {len(f['missing_in_sjtu'])} 个"
            extra = ", ".join(f"`{x}`" for x in f["extra_in_sjtu"][:10])
            if len(f["extra_in_sjtu"]) > 10:
                extra += f" 等共 {len(f['extra_in_sjtu'])} 个"
            lines.append(f"| `{f['pkg']}` | {f['off_unique']} | {f['sjtu_unique']} | {miss or '—'} | {extra or '—'} |")
        lines.append("")

    for title, key in (
        ("SHA256 不一致明细", "sha_diffs"),
        ("Core Metadata 不一致明细", "meta_diffs"),
        ("Requires-Python 不一致明细", "reqpy_diffs"),
        ("Yanked 不一致明细", "yanked_diffs"),
    ):
        rows = diff.get(key, [])
        if rows:
            lines.extend([f"## {title}（{len(rows)} 条）", "", "| 包名 | 文件名 | 官方值 | 交大值 |", "| :--- | :--- | :--- | :--- |"])
            for r in rows[:30]:
                lines.append(f"| `{r['pkg']}` | `{r['file']}` | `{r['off']}` | `{r['sjtu']}` |")
            lines.append("")

    if diff.get("http_errors"):
        lines.extend(["## HTTP 请求异常明细", "", "| 包名 | 官方状态 | 官方错误 | 交大状态 | 交大错误 |", "| :--- | :---: | :--- | :---: | :--- |"])
        for e in diff["http_errors"]:
            lines.append(f"| `{e['pkg']}` | `{e['off_status']}` | `{e['off_err']}` | `{e['sjtu_status']}` | `{e['sjtu_err']}` |")
        lines.append("")

    pkg_rows = diff.get("packages_detail") or []
    if pkg_rows:
        lines.extend(
            [
                f"## 全部 {len(pkg_rows)} 个包逐包比对归档",
                "",
                "<details>",
                f"<summary>点击展开全部 {len(pkg_rows)} 个包逐包明细（文件数、差异数、路由与响应耗时）</summary>",
                "",
                "| 包名 | 官方/交大状态 | 唯一文件 (官/交) | 缺/多文件 | SHA/Meta 差异 | `upload-time` (官/交) | 交大路由 | 耗时 ms (官/交) |",
                "| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :---: |",
            ]
        )
        for row in pkg_rows:
            sjtu_route_str = ", ".join(f"{k}:{v}" for k, v in sorted((row.get("sjtu_routes") or {}).items())) or "—"
            lines.append(
                f"| `{row['pkg']}` | {row['off_status']}/{row['sjtu_status']} | {row['off_unique']}/{row['sjtu_unique']} | {row['missing_files_count']}/{row['extra_files_count']} | {row['sha_diff_count']}/{row['meta_diff_count']} | {row['off_upload_time']}/{row['sjtu_upload_time']} | `{sjtu_route_str}` | {row['off_ms']}/{row['sjtu_ms']} |"
            )
        lines.extend(["", "</details>", ""])

    return "\n".join(lines)
