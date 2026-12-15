"""Data models for snapshots, change events, sync tracking, and diff reports."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any


def utc_now_iso() -> str:
    """Return current UTC timestamp in ISO-8601 format with Z suffix."""
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def parse_iso_utc(ts: str | None) -> datetime | None:
    """Parse an ISO-8601 UTC timestamp into a timezone-aware datetime."""
    if not ts:
        return None
    text = ts.strip()
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(text)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc)
    except ValueError:
        return None


def seconds_between(start_iso: str | None, end_iso: str | None) -> float | None:
    """Return (end - start) in seconds, or None if either timestamp is invalid."""
    start = parse_iso_utc(start_iso)
    end = parse_iso_utc(end_iso)
    if start is None or end is None:
        return None
    return round((end - start).total_seconds(), 1)


@dataclass
class FileRecord:
    """Normalized metadata for a single wheel/sdist entry in a Simple API index."""

    filename: str
    href: str  # URL without #fragment
    sha256: str = ""
    core_metadata: str = ""
    requires_python: str = ""
    yanked: str = ""
    upload_time: str = ""
    route_kind: str = ""  # e.g., pytorch_r2, pytorch_whl, sjtu_pytorch, sjtu_pypi, pypi_official, nvidia_com, nvidia_cn
    occurrences: int = 1

    def semantic_tuple(self) -> tuple[str, str, str, str, str, int]:
        """Tuple representing package-level semantics, excluding transient HTML comments and upload_time."""
        return (
            self.filename,
            self.sha256,
            self.core_metadata,
            self.requires_python,
            self.yanked,
            self.occurrences,
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "FileRecord":
        return cls(**data)


@dataclass
class PackageSnapshot:
    """Snapshot of a single package index page on the official repository."""

    package: str
    etag: str = ""
    last_modified: str = ""
    semantic_hash: str = ""
    total_links: int = 0
    unique_files: int = 0
    files: dict[str, FileRecord] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "package": self.package,
            "etag": self.etag,
            "last_modified": self.last_modified,
            "semantic_hash": self.semantic_hash,
            "total_links": self.total_links,
            "unique_files": self.unique_files,
            "files": {k: v.to_dict() for k, v in self.files.items()},
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "PackageSnapshot":
        return cls(
            package=data["package"],
            etag=data.get("etag", ""),
            last_modified=data.get("last_modified", ""),
            semantic_hash=data.get("semantic_hash", ""),
            total_links=data.get("total_links", 0),
            unique_files=data.get("unique_files", 0),
            files={k: FileRecord.from_dict(v) for k, v in data.get("files", {}).items()},
        )


@dataclass
class OfficialSnapshot:
    """Baseline snapshot of the entire official CPU index (dynamic package count)."""

    source_url: str
    updated_at: str
    root_etag: str = ""
    root_last_modified: str = ""
    package_count: int = 0
    packages: dict[str, PackageSnapshot] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "source_url": self.source_url,
            "updated_at": self.updated_at,
            "root_etag": self.root_etag,
            "root_last_modified": self.root_last_modified,
            "package_count": self.package_count,
            "packages": {k: v.to_dict() for k, v in self.packages.items()},
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "OfficialSnapshot":
        return cls(
            source_url=data["source_url"],
            updated_at=data["updated_at"],
            root_etag=data.get("root_etag", ""),
            root_last_modified=data.get("root_last_modified", ""),
            package_count=data.get("package_count", len(data.get("packages", {}))),
            packages={k: PackageSnapshot.from_dict(v) for k, v in data.get("packages", {}).items()},
        )


@dataclass
class ArtifactProbeResult:
    """Result of probing a wheel or .metadata file on SJTU without auto-following redirects."""

    probed_at: str
    initial_url: str
    final_url: str
    final_status: int
    hop_count: int
    redirect_chain: list[dict[str, Any]]
    classification: str  # cached_sjtu_s3 | cached_sjtu_local | external_nvidia_cn | fallback_upstream | broken_404 | http_error
    content_length: int | None = None
    elapsed_ms: float = 0.0
    error: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ArtifactProbeResult":
        return cls(**data)


@dataclass
class SyncTrackItem:
    """Tracks a single official change from detection until SJTU sync & artifact caching complete."""

    event_id: str
    change_type: str  # package_added | package_removed | file_added | file_removed | file_modified | drift_missing_in_sjtu | drift_extra_in_sjtu
    package: str
    filename: str = ""
    expected_sha256: str = ""
    expected_core_metadata: str = ""
    expected_requires_python: str = ""
    expected_yanked: str = ""
    modified_fields: list[str] = field(default_factory=list)
    probe_artifact: bool = True

    # Milestone timestamps
    official_upload_time: str = ""   # T0: official data-upload-time or package Last-Modified
    official_detected_at: str = ""   # T1: when Step 1 detected the official change
    sjtu_index_synced_at: str = ""   # T2: when SJTU index matched the official change
    sjtu_artifact_usable_at: str = ""  # T3a: when SJTU .whl first returned 200 (S3 or upstream fallback)
    sjtu_artifact_cached_at: str = ""  # T3b: when SJTU .whl first served from SJTU S3 / local / nvidia.cn

    # Computed lags (seconds)
    index_lag_from_upload_sec: float | None = None
    index_lag_from_detect_sec: float | None = None
    artifact_usable_lag_from_index_sec: float | None = None
    artifact_cache_lag_from_index_sec: float | None = None

    # Risk & observation counters
    status: str = "pending"  # pending | index_synced | completed | completed_fallback | timed_out
    poll_count: int = 0
    last_polled_at: str = ""
    last_artifact_classification: str = ""
    last_artifact_final_url: str = ""
    broken_404_count: int = 0
    broken_404_first_seen_at: str = ""
    broken_404_last_seen_at: str = ""
    broken_404_duration_sec: float | None = None
    metadata_probe_classification: str = ""
    metadata_probe_final_url: str = ""
    notes: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "SyncTrackItem":
        return cls(**data)
