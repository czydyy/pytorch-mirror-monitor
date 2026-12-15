"""Configuration for the PyTorch official vs SJTU mirror monitor."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class MonitorConfig:
    """Runtime settings for official probing, full comparison, and sync tracking."""

    official_url: str = "https://download.pytorch.org/whl/cpu/"
    sjtu_url: str = "https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/"
    sjtu_lug_summary_url: str = "https://mirror.sjtu.edu.cn/lug/v1/manager/summary"
    sjtu_lug_workers: tuple[str, ...] = ("pytorch-wheels", "pypi-packages")
    sjtu_lug_poll_interval_sec: int = 60     # Poll lug status every 1 min to catch running -> idle duration
    sjtu_health_poll_interval_sec: int = 300 # Lightweight SLA health probe to SJTU /cpu/ every 5 min

    # Directory containing state/, inbox/, data/, and reports/
    data_dir: Path = Path("monitor_data")

    # Concurrency & politeness limits (SJTU is stricter than CloudFront)
    official_concurrency: int = 12
    sjtu_concurrency: int = 3
    sjtu_min_interval_sec: float = 0.15

    # Network timeouts & retry settings
    request_timeout_sec: float = 30.0
    max_retries: int = 3
    retry_backoff_base_sec: float = 1.0
    user_agent: str = "pytorch-mirror-monitor/0.1 (+https://github.com/czydyy/pytorch-mirror-monitor)"

    # Step 2 high-frequency tracking settings
    poll_interval_sec: int = 60
    max_track_duration_sec: int = 3 * 3600  # 3 hours per GitHub Actions job
    # If a wheel is indexed on SJTU and returns 200 via upstream fallback (not S3)
    # for longer than this duration, mark as fallback-settled instead of polling forever.
    fallback_settle_sec: int = 3600
    # Safety cap when an item never syncs (7 days)
    item_timeout_sec: int = 7 * 24 * 3600

    # Limit HEAD probes per single new package to avoid flooding when a huge package is added
    max_artifact_probes_per_package: int = 20

    @classmethod
    def from_env(cls, data_dir: Path | None = None) -> "MonitorConfig":
        """Build config with optional environment variable overrides."""
        return cls(
            official_url=os.getenv("MONITOR_OFFICIAL_URL", cls.official_url).rstrip("/") + "/",
            sjtu_url=os.getenv("MONITOR_SJTU_URL", cls.sjtu_url).rstrip("/") + "/",
            sjtu_lug_summary_url=os.getenv("MONITOR_SJTU_LUG_URL", cls.sjtu_lug_summary_url),
            sjtu_lug_poll_interval_sec=int(os.getenv("MONITOR_SJTU_LUG_POLL_INTERVAL_SEC", str(cls.sjtu_lug_poll_interval_sec))),
            sjtu_health_poll_interval_sec=int(os.getenv("MONITOR_SJTU_HEALTH_POLL_INTERVAL_SEC", str(cls.sjtu_health_poll_interval_sec))),
            data_dir=data_dir or Path(os.getenv("MONITOR_DATA_DIR", str(cls.data_dir))),
            official_concurrency=int(os.getenv("MONITOR_OFFICIAL_CONCURRENCY", str(cls.official_concurrency))),
            sjtu_concurrency=int(os.getenv("MONITOR_SJTU_CONCURRENCY", str(cls.sjtu_concurrency))),
            sjtu_min_interval_sec=float(os.getenv("MONITOR_SJTU_MIN_INTERVAL", str(cls.sjtu_min_interval_sec))),
            request_timeout_sec=float(os.getenv("MONITOR_TIMEOUT_SEC", str(cls.request_timeout_sec))),
            max_retries=int(os.getenv("MONITOR_MAX_RETRIES", str(cls.max_retries))),
            poll_interval_sec=int(os.getenv("MONITOR_POLL_INTERVAL_SEC", str(cls.poll_interval_sec))),
            max_track_duration_sec=int(os.getenv("MONITOR_MAX_TRACK_DURATION_SEC", str(cls.max_track_duration_sec))),
            fallback_settle_sec=int(os.getenv("MONITOR_FALLBACK_SETTLE_SEC", str(cls.fallback_settle_sec))),
        )
