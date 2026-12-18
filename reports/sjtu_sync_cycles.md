# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 03:24:58`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`879` 次 ｜ **可用率**：`99.89%`（成功 `878` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1542.0 ms` ｜ P95 `3821.9 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 03:24:30 | `success / 0` | 366 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 23:xx(41), 00:xx(41) |
| `pytorch-wheels` | `idle` | 2026-12-19 03:24:30 | `success / 0` | 381 | 39s / 1m 30s / 31m 51s / 4h 41m | 00:xx(44), 20:xx(43), 01:xx(42), 02:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 03:24:30 | `pypi-packages` | `sync_finished` | 2026-12-19 03:24:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:24:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:24:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:23:00 | `pypi-packages` | `sync_finished` | 2026-12-19 03:23:00 | 1m 31s | — | `success` | 0 |
| 2026-12-19 03:23:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:23:00 | 1m 31s | — | `success` | 0 |
| 2026-12-19 03:21:29 | `pypi-packages` | `sync_finished` | 2026-12-19 03:21:29 | 1m 29s | — | `success` | 0 |
| 2026-12-19 03:21:29 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:21:29 | 1m 29s | — | `success` | 0 |
| 2026-12-19 03:20:00 | `pypi-packages` | `sync_finished` | 2026-12-19 03:20:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:20:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:20:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:18:30 | `pypi-packages` | `sync_finished` | 2026-12-19 03:18:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:18:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:18:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:17:00 | `pypi-packages` | `sync_finished` | 2026-12-19 03:17:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:17:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:17:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:15:30 | `pypi-packages` | `sync_finished` | 2026-12-19 03:15:30 | 1m 31s | — | `success` | 0 |
| 2026-12-19 03:15:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:15:30 | 1m 31s | — | `success` | 0 |
| 2026-12-19 03:13:59 | `pypi-packages` | `sync_finished` | 2026-12-19 03:13:59 | 1m 29s | — | `success` | 0 |
| 2026-12-19 03:13:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:13:59 | 1m 29s | — | `success` | 0 |
| 2026-12-19 03:12:30 | `pypi-packages` | `sync_finished` | 2026-12-19 03:12:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:12:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:12:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:10:59 | `pypi-packages` | `sync_finished` | 2026-12-19 03:10:59 | 53s | — | `success` | 0 |
| 2026-12-19 03:10:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:10:59 | 53s | — | `success` | 0 |
| 2026-12-19 03:10:06 | `pypi-packages` | `sync_finished` | 2026-12-19 03:10:06 | 1m 29s | — | `success` | 0 |
| 2026-12-19 03:10:06 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:10:06 | 1m 29s | — | `success` | 0 |
| 2026-12-19 03:08:37 | `pypi-packages` | `sync_finished` | 2026-12-19 03:08:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:08:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:08:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:07:07 | `pypi-packages` | `sync_finished` | 2026-12-19 03:07:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:07:07 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:07:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:05:37 | `pypi-packages` | `sync_finished` | 2026-12-19 03:05:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:05:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:05:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:04:07 | `pypi-packages` | `sync_finished` | 2026-12-19 03:04:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:04:07 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:04:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:02:37 | `pypi-packages` | `sync_finished` | 2026-12-19 03:02:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:02:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:02:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:01:07 | `pypi-packages` | `sync_finished` | 2026-12-19 03:01:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 03:01:07 | `pytorch-wheels` | `sync_finished` | 2026-12-19 03:01:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:59:37 | `pypi-packages` | `sync_finished` | 2026-12-19 02:59:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:59:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:59:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:58:07 | `pypi-packages` | `sync_finished` | 2026-12-19 02:58:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:58:07 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:58:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:56:37 | `pypi-packages` | `sync_finished` | 2026-12-19 02:56:37 | 54s | — | `success` | 0 |
| 2026-12-19 02:56:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:56:37 | 54s | — | `success` | 0 |
| 2026-12-19 02:55:43 | `pypi-packages` | `sync_finished` | 2026-12-19 02:55:43 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:55:43 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:55:43 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:54:13 | `pypi-packages` | `sync_finished` | 2026-12-19 02:54:13 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:54:13 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:54:13 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:52:42 | `pypi-packages` | `sync_finished` | 2026-12-19 02:52:42 | 1m 31s | — | `success` | 0 |
| 2026-12-19 02:52:42 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:52:42 | 1m 31s | — | `success` | 0 |
| 2026-12-19 02:51:12 | `pypi-packages` | `sync_finished` | 2026-12-19 02:51:12 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:51:12 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:51:12 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:49:42 | `pypi-packages` | `sync_finished` | 2026-12-19 02:49:42 | 1m 29s | — | `success` | 0 |
| 2026-12-19 02:49:42 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:49:42 | 1m 29s | — | `success` | 0 |
