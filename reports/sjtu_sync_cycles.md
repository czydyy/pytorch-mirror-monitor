# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 11:02:58`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`969` 次 ｜ **可用率**：`99.90%`（成功 `968` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1791.4 ms` ｜ P95 `3941.3 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 11:02:30 | `success / 0` | 666 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 23:xx(41), 00:xx(41) |
| `pytorch-wheels` | `idle` | 2026-12-19 11:02:30 | `success / 0` | 681 | 39s / 1m 30s / 1m 33s / 4h 41m | 00:xx(44), 20:xx(43), 01:xx(42), 02:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 11:02:30 | `pypi-packages` | `sync_finished` | 2026-12-19 11:02:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:02:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:02:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:01:00 | `pypi-packages` | `sync_finished` | 2026-12-19 11:01:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:01:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:01:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:59:29 | `pypi-packages` | `sync_finished` | 2026-12-19 10:59:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:59:29 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:59:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:58:00 | `pypi-packages` | `sync_finished` | 2026-12-19 10:57:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:58:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:57:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:56:30 | `pypi-packages` | `sync_finished` | 2026-12-19 10:56:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:56:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:56:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:55:00 | `pypi-packages` | `sync_finished` | 2026-12-19 10:54:59 | 1m 31s | — | `success` | 0 |
| 2026-12-19 10:55:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:54:59 | 1m 31s | — | `success` | 0 |
| 2026-12-19 10:53:28 | `pypi-packages` | `sync_finished` | 2026-12-19 10:53:28 | 1m 29s | — | `success` | 0 |
| 2026-12-19 10:53:28 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:53:28 | 1m 29s | — | `success` | 0 |
| 2026-12-19 10:51:59 | `pypi-packages` | `sync_finished` | 2026-12-19 10:51:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:51:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:51:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:50:29 | `pypi-packages` | `sync_finished` | 2026-12-19 10:50:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:50:29 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:50:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:48:59 | `pypi-packages` | `sync_finished` | 2026-12-19 10:48:59 | 53s | — | `success` | 0 |
| 2026-12-19 10:48:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:48:59 | 53s | — | `success` | 0 |
| 2026-12-19 10:48:06 | `pypi-packages` | `sync_finished` | 2026-12-19 10:48:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:48:06 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:48:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:46:36 | `pypi-packages` | `sync_finished` | 2026-12-19 10:46:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:46:36 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:46:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:45:06 | `pypi-packages` | `sync_finished` | 2026-12-19 10:45:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:45:06 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:45:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:43:36 | `pypi-packages` | `sync_finished` | 2026-12-19 10:43:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:43:36 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:43:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:42:06 | `pypi-packages` | `sync_finished` | 2026-12-19 10:42:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:42:06 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:42:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:40:36 | `pypi-packages` | `sync_finished` | 2026-12-19 10:40:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:40:36 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:40:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:39:06 | `pypi-packages` | `sync_finished` | 2026-12-19 10:39:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:39:06 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:39:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:37:36 | `pypi-packages` | `sync_finished` | 2026-12-19 10:37:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:37:36 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:37:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:36:06 | `pypi-packages` | `sync_finished` | 2026-12-19 10:36:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:36:06 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:36:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:34:36 | `pypi-packages` | `sync_finished` | 2026-12-19 10:34:36 | 1m 6s | — | `success` | 0 |
| 2026-12-19 10:34:36 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:34:36 | 1m 6s | — | `success` | 0 |
| 2026-12-19 10:33:30 | `pypi-packages` | `sync_finished` | 2026-12-19 10:33:30 | 1m 31s | — | `success` | 0 |
| 2026-12-19 10:33:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:33:30 | 1m 31s | — | `success` | 0 |
| 2026-12-19 10:31:59 | `pypi-packages` | `sync_finished` | 2026-12-19 10:31:59 | 1m 29s | — | `success` | 0 |
| 2026-12-19 10:31:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:31:59 | 1m 29s | — | `success` | 0 |
| 2026-12-19 10:30:30 | `pypi-packages` | `sync_finished` | 2026-12-19 10:30:29 | 1m 31s | — | `success` | 0 |
| 2026-12-19 10:30:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:30:29 | 1m 31s | — | `success` | 0 |
| 2026-12-19 10:28:59 | `pypi-packages` | `sync_finished` | 2026-12-19 10:28:59 | 1m 29s | — | `success` | 0 |
| 2026-12-19 10:28:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:28:59 | 1m 29s | — | `success` | 0 |
| 2026-12-19 10:27:29 | `pypi-packages` | `sync_finished` | 2026-12-19 10:27:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:27:29 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:27:29 | 1m 30s | — | `success` | 0 |
