"""Parsers and canonical semantic fingerprinters for PEP 503 Simple API pages."""

from __future__ import annotations

import hashlib
import json
import re
from email.utils import parsedate_to_datetime
from datetime import timezone
from html.parser import HTMLParser
from urllib.parse import urlparse

from .models import FileRecord


class _AnchorParser(HTMLParser):
    """Lightweight HTML parser that extracts <a> attributes and link text."""

    def __init__(self) -> None:
        super().__init__()
        self.links: list[tuple[dict[str, str], str]] = []
        self._attrs: dict[str, str] | None = None
        self._chunks: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "a":
            self._attrs = {k.lower(): (v or "") for k, v in attrs}
            self._chunks = []

    def handle_data(self, data: str) -> None:
        if self._attrs is not None:
            self._chunks.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "a" and self._attrs is not None:
            text = "".join(self._chunks).strip()
            self.links.append((self._attrs, text))
            self._attrs = None
            self._chunks = []


def parse_http_date_to_iso(http_date: str | None) -> str:
    """Convert an HTTP Last-Modified header date to ISO-8601 UTC string."""
    if not http_date:
        return ""
    try:
        dt = parsedate_to_datetime(http_date)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    except (TypeError, ValueError, IndexError):
        return ""


def classify_href_route(href: str) -> str:
    """Classify the hosting route of a wheel/sdist href."""
    base = href.split("#", 1)[0].strip()
    if base.startswith("/pytorch-wheels/"):
        return "sjtu_pytorch"
    if base.startswith("/pypi-packages/"):
        return "sjtu_pypi"
    if base.startswith("/whl/"):
        return "pytorch_whl"

    parsed = urlparse(base)
    host = (parsed.hostname or "").lower()
    if host == "download-r2.pytorch.org":
        return "pytorch_r2"
    if host == "download.pytorch.org":
        return "pytorch_whl"
    if host == "files.pythonhosted.org":
        return "pypi_official"
    if host == "pypi.nvidia.cn":
        return "nvidia_cn"
    if host == "pypi.nvidia.com":
        return "nvidia_com"
    if host == "mirror.sjtu.edu.cn":
        if parsed.path.startswith("/pypi-packages/"):
            return "sjtu_pypi"
        return "sjtu_pytorch"
    if host:
        return f"external:{host}"
    return "relative"


def extract_sha256_from_href(href: str) -> str:
    """Extract sha256 hex digest from a PEP 503 URL fragment."""
    if "#" not in href:
        return ""
    frag = href.split("#", 1)[1]
    for part in frag.split("&"):
        if part.lower().startswith("sha256="):
            return part.split("=", 1)[1].strip().lower()
    return ""


def extract_comment_marker(html: str) -> str:
    """Extract trailing <!--TIMESTAMP ...--> or <!--SERIAL ...--> comment if present."""
    match = re.search(r"<!--\s*(TIMESTAMP|SERIAL)\s+([^>]+?)\s*-->", html)
    if not match:
        return ""
    return f"{match.group(1)}:{match.group(2).strip()}"


def parse_root_index(html: str) -> list[str]:
    """Parse a PEP 503 root Simple API HTML page into a sorted list of package names."""
    parser = _AnchorParser()
    parser.feed(html)
    names: set[str] = set()
    for attrs, text in parser.links:
        name = text.strip().rstrip("/")
        if not name:
            href = attrs.get("href", "").strip().rstrip("/")
            if href and not href.startswith(("http://", "https://", "?")):
                name = href.rsplit("/", 1)[-1]
        if name and not name.startswith(".") and not name.endswith(".html"):
            names.add(name.lower())
    return sorted(names)


def parse_package_index(html: str) -> tuple[int, dict[str, FileRecord]]:
    """Parse a PEP 503 package page into (total_link_count, {filename: FileRecord})."""
    parser = _AnchorParser()
    parser.feed(html)
    records: dict[str, FileRecord] = {}
    for attrs, text in parser.links:
        filename = text.strip()
        if not filename:
            continue
        raw_href = attrs.get("href", "").strip()
        base_href = raw_href.split("#", 1)[0]
        sha256 = extract_sha256_from_href(raw_href)
        core_meta = attrs.get("data-core-metadata", "").strip() or attrs.get("data-dist-info-metadata", "").strip()
        requires_py = attrs.get("data-requires-python", "").strip()
        yanked = attrs.get("data-yanked", "").strip()
        if "data-yanked" in attrs and not yanked:
            yanked = "true"
        upload_time = attrs.get("data-upload-time", "").strip()
        route_kind = classify_href_route(raw_href)

        if filename in records:
            existing = records[filename]
            existing.occurrences += 1
            if not existing.sha256 and sha256:
                existing.sha256 = sha256
            if not existing.core_metadata and core_meta:
                existing.core_metadata = core_meta
            if not existing.upload_time and upload_time:
                existing.upload_time = upload_time
        else:
            records[filename] = FileRecord(
                filename=filename,
                href=base_href,
                sha256=sha256,
                core_metadata=core_meta,
                requires_python=requires_py,
                yanked=yanked,
                upload_time=upload_time,
                route_kind=route_kind,
                occurrences=1,
            )

    return len(parser.links), records


def compute_semantic_hash(files: dict[str, FileRecord]) -> str:
    """Compute a deterministic hash over package contents, ignoring HTML timestamps & mirror hosts."""
    canonical = [files[name].semantic_tuple() for name in sorted(files)]
    payload = json.dumps(canonical, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()
