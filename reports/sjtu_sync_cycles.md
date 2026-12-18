# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 04:08:06`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`888` 次 ｜ **可用率**：`99.89%`（成功 `887` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1553.5 ms` ｜ P95 `3890.4 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 04:07:38 | `success / 0` | 396 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 23:xx(41), 00:xx(41) |
| `pytorch-wheels` | `idle` | 2026-12-19 04:07:38 | `success / 0` | 411 | 39s / 1m 30s / 1m 47s / 4h 41m | 00:xx(44), 20:xx(43), 01:xx(42), 02:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 04:07:38 | `pypi-packages` | `sync_finished` | 2026-12-19 04:07:38 | 1m 31s | — | `success` | 0 |
| 2026-12-19 04:07:38 | `pytorch-wheels` | `sync_finished` | 2026-12-19 04:07:38 | 1m 31s | — | `success` | 0 |
| 2026-12-19 04:06:07 | `pypi-packages` | `sync_finished` | 2026-12-19 04:06:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:06:07 | `pytorch-wheels` | `sync_finished` | 2026-12-19 04:06:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:04:37 | `pypi-packages` | `sync_finished` | 2026-12-19 04:04:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:04:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 04:04:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:03:07 | `pypi-packages` | `sync_finished` | 2026-12-19 04:03:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:03:07 | `pytorch-wheels` | `sync_finished` | 2026-12-19 04:03:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:01:37 | `pypi-packages` | `sync_finished` | 2026-12-19 04:01:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:01:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 04:01:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:00:07 | `pypi-packages` | `sync_finished` | 2026-12-19 04:00:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:00:07 | `pytorch-wheels` | `sync_finished` | 2026-12-19 04:00:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:58:37 | `pypi-packages` | `sync_finished` | 2026-12-19 03:58:37 | 1m 29s | — | `success` | 0 |
| 2026-12-19 03:58:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:58:37 | 1m 29s | — | `success` | 0 |
| 2026-12-19 03:57:08 | `pypi-packages` | `sync_finished` | 2026-12-19 03:57:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:57:08 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:57:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:55:37 | `pypi-packages` | `sync_finished` | 2026-12-19 03:55:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:55:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:55:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:54:07 | `pypi-packages` | `sync_finished` | 2026-12-19 03:54:07 | 53s | — | `success` | 0 |
| 2026-12-19 03:54:07 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:54:07 | 53s | — | `success` | 0 |
| 2026-12-19 03:53:14 | `pypi-packages` | `sync_finished` | 2026-12-19 03:53:14 | 1m 29s | — | `success` | 0 |
| 2026-12-19 03:53:14 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:53:14 | 1m 29s | — | `success` | 0 |
| 2026-12-19 03:51:45 | `pypi-packages` | `sync_finished` | 2026-12-19 03:51:45 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:51:45 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:51:45 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:50:15 | `pypi-packages` | `sync_finished` | 2026-12-19 03:50:15 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:50:15 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:50:15 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:48:45 | `pypi-packages` | `sync_finished` | 2026-12-19 03:48:45 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:48:45 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:48:45 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:47:15 | `pypi-packages` | `sync_finished` | 2026-12-19 03:47:14 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:47:15 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:47:14 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:45:45 | `pypi-packages` | `sync_finished` | 2026-12-19 03:45:44 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:45:45 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:45:44 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:44:15 | `pypi-packages` | `sync_finished` | 2026-12-19 03:44:14 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:44:15 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:44:14 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:42:44 | `pypi-packages` | `sync_finished` | 2026-12-19 03:42:44 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:42:44 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:42:44 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:41:14 | `pypi-packages` | `sync_finished` | 2026-12-19 03:41:14 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:41:14 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:41:14 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:39:44 | `pypi-packages` | `sync_finished` | 2026-12-19 03:39:44 | 51s | — | `success` | 0 |
| 2026-12-19 03:39:44 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:39:44 | 51s | — | `success` | 0 |
| 2026-12-19 03:38:54 | `pypi-packages` | `sync_finished` | 2026-12-19 03:38:53 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:38:54 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:38:53 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:37:23 | `pypi-packages` | `sync_finished` | 2026-12-19 03:37:23 | 1m 31s | — | `success` | 0 |
| 2026-12-19 03:37:23 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:37:23 | 1m 31s | — | `success` | 0 |
| 2026-12-19 03:35:53 | `pypi-packages` | `sync_finished` | 2026-12-19 03:35:52 | 1m 29s | — | `success` | 0 |
| 2026-12-19 03:35:53 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:35:52 | 1m 29s | — | `success` | 0 |
| 2026-12-19 03:34:23 | `pypi-packages` | `sync_finished` | 2026-12-19 03:34:23 | 1m 31s | — | `success` | 0 |
| 2026-12-19 03:34:23 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:34:23 | 1m 31s | — | `success` | 0 |
| 2026-12-19 03:32:52 | `pypi-packages` | `sync_finished` | 2026-12-19 03:32:52 | 1m 29s | — | `success` | 0 |
| 2026-12-19 03:32:52 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:32:52 | 1m 29s | — | `success` | 0 |
