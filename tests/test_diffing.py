"""Unit tests for official change detection and dynamic official-vs-SJTU full diffing."""

from mirror_monitor.diffing import build_full_diff_record, detect_official_changes
from mirror_monitor.models import FileRecord, OfficialSnapshot, PackageSnapshot
from mirror_monitor.parser import compute_semantic_hash


def _make_pkg(pkg: str, files_list: list[FileRecord], last_modified: str = "") -> PackageSnapshot:
    fmap = {f.filename: f for f in files_list}
    return PackageSnapshot(
        package=pkg,
        last_modified=last_modified,
        semantic_hash=compute_semantic_hash(fmap),
        total_links=len(fmap),
        unique_files=len(fmap),
        files=fmap,
    )


def test_detect_official_changes_add_remove_modify():
    prev = OfficialSnapshot(
        source_url="https://download.pytorch.org/whl/cpu/",
        updated_at="2026-12-15T00:00:00Z",
        package_count=2,
        packages={
            "torch": _make_pkg(
                "torch",
                [
                    FileRecord(filename="torch-2.15.0+cpu.whl", href="/whl/cpu/a.whl", sha256="aaa"),
                    FileRecord(filename="torch-2.14.0+cpu.whl", href="/whl/cpu/b.whl", sha256="bbb"),
                ],
            ),
            "oldpkg": _make_pkg(
                "oldpkg",
                [FileRecord(filename="oldpkg-1.0.whl", href="/whl/cpu/o.whl", sha256="ooo")],
            ),
        },
    )

    curr = OfficialSnapshot(
        source_url="https://download.pytorch.org/whl/cpu/",
        updated_at="2026-12-15T00:10:00Z",
        package_count=2,
        packages={
            "torch": _make_pkg(
                "torch",
                [
                    FileRecord(
                        filename="torch-2.15.0+cpu.whl",
                        href="/whl/cpu/a.whl",
                        sha256="aaa",
                        yanked="regression",
                    ),
                    FileRecord(
                        filename="torch-2.16.0+cpu.whl",
                        href="/whl/cpu/c.whl",
                        sha256="ccc",
                        upload_time="2026-12-15T00:05:00Z",
                    ),
                ],
            ),
            "newpkg": _make_pkg(
                "newpkg",
                [
                    FileRecord(
                        filename="newpkg-0.1.whl",
                        href="/whl/cpu/n.whl",
                        sha256="nnn",
                        upload_time="2026-12-15T00:08:00Z",
                    )
                ],
            ),
        },
    )

    events = detect_official_changes(prev, curr, detected_at="2026-12-15T00:10:00Z")
    by_key = {(e.change_type, e.package, e.filename): e for e in events}

    assert ("package_added", "newpkg", "") in by_key
    assert ("file_added", "newpkg", "newpkg-0.1.whl") in by_key
    assert ("package_removed", "oldpkg", "") in by_key
    assert ("file_added", "torch", "torch-2.16.0+cpu.whl") in by_key
    assert by_key[("file_added", "torch", "torch-2.16.0+cpu.whl")].official_upload_time == "2026-12-15T00:05:00Z"
    assert ("file_removed", "torch", "torch-2.14.0+cpu.whl") in by_key
    assert ("file_modified", "torch", "torch-2.15.0+cpu.whl") in by_key
    assert by_key[("file_modified", "torch", "torch-2.15.0+cpu.whl")].modified_fields == ["yanked"]


def test_build_full_diff_dynamic_package_union():
    off_files = {
        "torch-2.16.0+cpu.whl": FileRecord(
            filename="torch-2.16.0+cpu.whl",
            href="https://download-r2.pytorch.org/whl/cpu/torch-2.16.0+cpu.whl",
            sha256="1234",
            upload_time="2026-12-15T00:05:00Z",
            route_kind="pytorch_r2",
        )
    }
    sjtu_files = {}

    diff = build_full_diff_record(
        run_at="2026-12-15T00:10:00Z",
        trigger_reason="test",
        elapsed_sec=3.2,
        official_pkgs=["torch", "brand-new-pkg"],
        sjtu_pkgs=["torch", "stale-sjtu-pkg"],
        official_data={
            "torch": (200, 1, off_files, 120.0, ""),
            "brand-new-pkg": (200, 0, {}, 100.0, ""),
        },
        sjtu_data={
            "torch": (200, 0, sjtu_files, 240.0, ""),
            "stale-sjtu-pkg": (200, 0, {}, 200.0, ""),
        },
    )

    assert diff["content_identical"] is False
    assert diff["official_pkg_count"] == 2
    assert diff["sjtu_pkg_count"] == 2
    assert diff["missing_pkgs_in_sjtu"] == ["brand-new-pkg"]
    assert diff["extra_pkgs_in_sjtu"] == ["stale-sjtu-pkg"]
    assert len(diff["file_diffs"]) == 1
    assert diff["file_diffs"][0]["missing_in_sjtu"] == ["torch-2.16.0+cpu.whl"]
