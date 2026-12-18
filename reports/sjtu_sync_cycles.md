# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 02:12:52`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`864` 次 ｜ **可用率**：`99.88%`（成功 `863` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1522.5 ms` ｜ P95 `3728.9 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 02:12:35 | `success / 0` | 316 | 51s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 23:xx(41), 00:xx(41), 19:xx(40) |
| `pytorch-wheels` | `idle` | 2026-12-19 02:12:35 | `success / 0` | 331 | 51s / 1m 30s / 3h 49m / 4h 41m | 00:xx(44), 20:xx(43), 01:xx(42), 23:xx(41) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 02:12:35 | `pypi-packages` | `sync_finished` | 2026-12-19 02:12:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:12:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:12:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:11:05 | `pypi-packages` | `sync_finished` | 2026-12-19 02:11:05 | 1m 41s | — | `success` | 0 |
| 2026-12-19 02:11:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:11:05 | 1m 41s | — | `success` | 0 |
| 2026-12-19 02:09:24 | `pypi-packages` | `sync_finished` | 2026-12-19 02:09:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:09:24 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:09:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:07:54 | `pypi-packages` | `sync_finished` | 2026-12-19 02:07:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:07:54 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:07:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:06:24 | `pypi-packages` | `sync_finished` | 2026-12-19 02:06:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:06:24 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:06:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:04:54 | `pypi-packages` | `sync_finished` | 2026-12-19 02:04:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:04:54 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:04:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:03:24 | `pypi-packages` | `sync_finished` | 2026-12-19 02:03:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:03:24 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:03:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:01:54 | `pypi-packages` | `sync_finished` | 2026-12-19 02:01:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:01:54 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:01:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:00:24 | `pypi-packages` | `sync_finished` | 2026-12-19 02:00:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:00:24 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:00:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:58:54 | `pypi-packages` | `sync_finished` | 2026-12-19 01:58:54 | 54s | — | `success` | 0 |
| 2026-12-19 01:58:54 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:58:54 | 54s | — | `success` | 0 |
| 2026-12-19 01:58:00 | `pypi-packages` | `sync_finished` | 2026-12-19 01:58:00 | 1m 29s | — | `success` | 0 |
| 2026-12-19 01:58:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:58:00 | 1m 29s | — | `success` | 0 |
| 2026-12-19 01:56:31 | `pypi-packages` | `sync_finished` | 2026-12-19 01:56:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:56:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:56:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:55:01 | `pypi-packages` | `sync_finished` | 2026-12-19 01:55:01 | 1m 31s | — | `success` | 0 |
| 2026-12-19 01:55:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:55:01 | 1m 31s | — | `success` | 0 |
| 2026-12-19 01:53:30 | `pypi-packages` | `sync_finished` | 2026-12-19 01:53:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:53:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:53:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:52:00 | `pypi-packages` | `sync_finished` | 2026-12-19 01:52:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:52:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:52:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:50:30 | `pypi-packages` | `sync_finished` | 2026-12-19 01:50:30 | 1m 29s | — | `success` | 0 |
| 2026-12-19 01:50:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:50:30 | 1m 29s | — | `success` | 0 |
| 2026-12-19 01:49:01 | `pypi-packages` | `sync_finished` | 2026-12-19 01:49:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:49:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:49:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:47:31 | `pypi-packages` | `sync_finished` | 2026-12-19 01:47:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:47:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:47:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:46:01 | `pypi-packages` | `sync_finished` | 2026-12-19 01:46:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:46:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:46:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:44:31 | `pypi-packages` | `sync_finished` | 2026-12-19 01:44:31 | 54s | — | `success` | 0 |
| 2026-12-19 01:44:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:44:31 | 54s | — | `success` | 0 |
| 2026-12-19 01:43:36 | `pypi-packages` | `sync_finished` | 2026-12-19 01:43:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:43:36 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:43:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:42:06 | `pypi-packages` | `sync_finished` | 2026-12-19 01:42:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:42:06 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:42:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:40:36 | `pypi-packages` | `sync_finished` | 2026-12-19 01:40:36 | 1m 31s | — | `success` | 0 |
| 2026-12-19 01:40:36 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:40:36 | 1m 31s | — | `success` | 0 |
| 2026-12-19 01:39:05 | `pypi-packages` | `sync_finished` | 2026-12-19 01:39:05 | 1m 29s | — | `success` | 0 |
| 2026-12-19 01:39:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:39:05 | 1m 29s | — | `success` | 0 |
| 2026-12-19 01:37:36 | `pypi-packages` | `sync_finished` | 2026-12-19 01:37:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:37:36 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:37:36 | 1m 30s | — | `success` | 0 |
