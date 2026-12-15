"""Async HTTP client with HTTP/2 keep-alive, per-mirror rate limiting, and redirect tracing."""

from __future__ import annotations

import asyncio
import random
import time
from dataclasses import dataclass
from typing import Any
from urllib.parse import urljoin, urlparse

import httpx

from .config import MonitorConfig
from .models import ArtifactProbeResult, utc_now_iso

RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}
UPSTREAM_FALLBACK_HOSTS = {
    "download.pytorch.org",
    "download-r2.pytorch.org",
    "files.pythonhosted.org",
    "pypi.nvidia.com",
}


@dataclass
class FetchResult:
    """Result of fetching an HTML index page."""

    url: str
    final_url: str
    status: int
    text: str = ""
    etag: str = ""
    last_modified: str = ""
    elapsed_ms: float = 0.0
    error: str = ""
    not_modified: bool = False


def classify_artifact_destination(final_url: str, final_status: int) -> str:
    """Classify the final endpoint serving a wheel/metadata file from SJTU."""
    if final_status == 404:
        return "broken_404"
    if final_status not in (200, 206):
        return "http_error"

    host = (urlparse(final_url).hostname or "").lower()
    if host.endswith("jcloud.sjtu.edu.cn"):
        return "cached_sjtu_s3"
    if host == "mirror.sjtu.edu.cn":
        return "cached_sjtu_local"
    if host == "pypi.nvidia.cn":
        return "external_nvidia_cn"
    if host in UPSTREAM_FALLBACK_HOSTS:
        return "fallback_upstream"
    return "other_ok"


class MirrorHttpClient:
    """Reusable async HTTP/2 client with separate concurrency controls for official and SJTU."""

    def __init__(self, config: MonitorConfig) -> None:
        self.config = config
        self._official_sem = asyncio.Semaphore(config.official_concurrency)
        self._sjtu_sem = asyncio.Semaphore(config.sjtu_concurrency)
        self._sjtu_pace_lock = asyncio.Lock()
        self._sjtu_last_req_ts: float = 0.0
        self._client: httpx.AsyncClient | None = None

    async def __aenter__(self) -> "MirrorHttpClient":
        limits = httpx.Limits(
            max_connections=max(20, self.config.official_concurrency + self.config.sjtu_concurrency + 4),
            max_keepalive_connections=max(16, self.config.official_concurrency + self.config.sjtu_concurrency),
        )
        timeout = httpx.Timeout(self.config.request_timeout_sec)
        self._client = httpx.AsyncClient(
            http2=True,
            limits=limits,
            timeout=timeout,
            follow_redirects=False,
            headers={"User-Agent": self.config.user_agent},
        )
        return self

    async def __aexit__(self, *exc_info: object) -> None:
        if self._client is not None:
            await self._client.aclose()
            self._client = None

    def _get_client(self) -> httpx.AsyncClient:
        if self._client is None:
            raise RuntimeError("MirrorHttpClient must be used inside an 'async with' block")
        return self._client

    async def _pace_sjtu(self) -> None:
        """Apply polite minimum inter-request spacing for SJTU to avoid SSL reset / rate limiting."""
        min_gap = self.config.sjtu_min_interval_sec
        if min_gap <= 0:
            return
        async with self._sjtu_pace_lock:
            now = time.monotonic()
            wait = min_gap - (now - self._sjtu_last_req_ts)
            if wait > 0:
                await asyncio.sleep(wait + random.uniform(0.0, 0.05))
            self._sjtu_last_req_ts = time.monotonic()

    async def _request_once_with_retry(
        self,
        method: str,
        url: str,
        *,
        host_group: str,
        headers: dict[str, str] | None = None,
    ) -> tuple[httpx.Response | None, float, str]:
        """Execute a single HTTP request (without auto-redirect) with exponential backoff retry."""
        client = self._get_client()
        sem = self._official_sem if host_group == "official" else self._sjtu_sem
        last_err = ""

        for attempt in range(self.config.max_retries + 1):
            async with sem:
                if host_group == "sjtu":
                    await self._pace_sjtu()
                t0 = time.perf_counter()
                try:
                    resp = await client.request(method, url, headers=headers)
                    elapsed_ms = round((time.perf_counter() - t0) * 1000, 1)
                    if resp.status_code in RETRYABLE_STATUS_CODES and attempt < self.config.max_retries:
                        last_err = f"HTTP {resp.status_code}"
                    else:
                        return resp, elapsed_ms, ""
                except (httpx.HTTPError, OSError) as exc:
                    elapsed_ms = round((time.perf_counter() - t0) * 1000, 1)
                    last_err = f"{type(exc).__name__}: {exc}"
                    if attempt >= self.config.max_retries:
                        return None, elapsed_ms, last_err

            backoff = self.config.retry_backoff_base_sec * (2**attempt) + random.uniform(0.1, 0.4)
            await asyncio.sleep(backoff)

        return None, 0.0, last_err

    async def fetch_html(
        self,
        url: str,
        *,
        host_group: str,
        etag: str | None = None,
        max_redirects: int = 4,
    ) -> FetchResult:
        """Fetch an index HTML page with optional If-None-Match conditional request."""
        cur_url = url
        total_ms = 0.0
        extra_headers: dict[str, str] = {}
        if etag:
            extra_headers["If-None-Match"] = etag

        for _ in range(max_redirects + 1):
            resp, ms, err = await self._request_once_with_retry(
                "GET", cur_url, host_group=host_group, headers=extra_headers or None
            )
            total_ms += ms
            if resp is None:
                return FetchResult(
                    url=url,
                    final_url=cur_url,
                    status=0,
                    elapsed_ms=round(total_ms, 1),
                    error=err,
                )

            if resp.status_code in (301, 302, 303, 307, 308):
                loc = resp.headers.get("Location")
                if loc:
                    cur_url = urljoin(cur_url, loc)
                    continue

            if resp.status_code == 304:
                return FetchResult(
                    url=url,
                    final_url=cur_url,
                    status=304,
                    etag=resp.headers.get("ETag", etag or ""),
                    last_modified=resp.headers.get("Last-Modified", ""),
                    elapsed_ms=round(total_ms, 1),
                    not_modified=True,
                )

            if resp.status_code != 200:
                return FetchResult(
                    url=url,
                    final_url=cur_url,
                    status=resp.status_code,
                    etag=resp.headers.get("ETag", ""),
                    last_modified=resp.headers.get("Last-Modified", ""),
                    elapsed_ms=round(total_ms, 1),
                    error=f"HTTP {resp.status_code}",
                )

            return FetchResult(
                url=url,
                final_url=cur_url,
                status=200,
                text=resp.text,
                etag=resp.headers.get("ETag", ""),
                last_modified=resp.headers.get("Last-Modified", ""),
                elapsed_ms=round(total_ms, 1),
            )

        return FetchResult(
            url=url,
            final_url=cur_url,
            status=0,
            elapsed_ms=round(total_ms, 1),
            error="Too many redirects",
        )

    async def probe_artifact(
        self,
        url: str,
        *,
        host_group: str = "sjtu",
        max_hops: int = 6,
    ) -> ArtifactProbeResult:
        """Trace redirects with HEAD (fallback to Range GET on 405) to classify artifact hosting."""
        cur_url = url
        hops: list[dict[str, Any]] = []
        total_ms = 0.0
        probed_at = utc_now_iso()

        for _ in range(max_hops):
            # Only apply SJTU pacing when hitting mirror.sjtu.edu.cn
            cur_host = (urlparse(cur_url).hostname or "").lower()
            hop_group = "sjtu" if cur_host == "mirror.sjtu.edu.cn" else "official"

            resp, ms, err = await self._request_once_with_retry("HEAD", cur_url, host_group=hop_group)
            total_ms += ms

            if resp is not None and resp.status_code == 405:
                resp, ms2, err = await self._request_once_with_retry(
                    "GET", cur_url, host_group=hop_group, headers={"Range": "bytes=0-0"}
                )
                total_ms += ms2

            if resp is None:
                hops.append({"url": cur_url, "status": 0, "error": err, "ms": ms})
                return ArtifactProbeResult(
                    probed_at=probed_at,
                    initial_url=url,
                    final_url=cur_url,
                    final_status=0,
                    hop_count=len(hops),
                    redirect_chain=hops,
                    classification="http_error",
                    elapsed_ms=round(total_ms, 1),
                    error=err,
                )

            loc = resp.headers.get("Location")
            cl_raw = resp.headers.get("Content-Length")
            content_length: int | None = None
            if cl_raw and cl_raw.isdigit():
                content_length = int(cl_raw)

            hops.append(
                {
                    "url": cur_url,
                    "status": resp.status_code,
                    "location": loc,
                    "server": resp.headers.get("Server"),
                    "content_length": content_length,
                    "ms": ms,
                }
            )

            if resp.status_code in (301, 302, 303, 307, 308) and loc:
                cur_url = urljoin(cur_url, loc)
                continue

            classification = classify_artifact_destination(cur_url, resp.status_code)
            return ArtifactProbeResult(
                probed_at=probed_at,
                initial_url=url,
                final_url=cur_url,
                final_status=resp.status_code,
                hop_count=len(hops),
                redirect_chain=hops,
                classification=classification,
                content_length=content_length,
                elapsed_ms=round(total_ms, 1),
                error="" if resp.status_code in (200, 206) else f"HTTP {resp.status_code}",
            )

        return ArtifactProbeResult(
            probed_at=probed_at,
            initial_url=url,
            final_url=cur_url,
            final_status=0,
            hop_count=len(hops),
            redirect_chain=hops,
            classification="http_error",
            elapsed_ms=round(total_ms, 1),
            error="Too many redirects",
        )
