# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-18 19:04:11`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`777` 次 ｜ **可用率**：`100.00%`（成功 `777` / 异常 `0`）
- **响应耗时（GitHub Runner 测点）**：P50 `1427.6 ms` ｜ P95 `2580.9 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-18 19:03:43 | `success / 0` | 26 | 1m 6s / 1m 30s / 24h 27m / 24h 37m | 18:xx(20), 19:xx(3), 14:xx(2), 15:xx(2) |
| `pytorch-wheels` | `idle` | 2026-12-18 19:03:43 | `success / 0` | 41 | 1m 6s / 1m 32s / 4h 9m / 4h 41m | 18:xx(20), 16:xx(4), 20:xx(3), 00:xx(3) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-18 19:03:43 | `pypi-packages` | `sync_finished` | 2026-12-18 19:03:43 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:03:43 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:03:43 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:02:13 | `pypi-packages` | `sync_finished` | 2026-12-18 19:02:13 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:02:13 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:02:13 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:00:43 | `pypi-packages` | `sync_finished` | 2026-12-18 19:00:43 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:00:43 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:00:43 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:59:13 | `pypi-packages` | `sync_finished` | 2026-12-18 18:59:13 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:59:13 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:59:13 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:57:43 | `pypi-packages` | `sync_finished` | 2026-12-18 18:57:43 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:57:43 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:57:43 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:56:13 | `pypi-packages` | `sync_finished` | 2026-12-18 18:56:13 | 1m 29s | — | `success` | 0 |
| 2026-12-18 18:56:13 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:56:13 | 1m 29s | — | `success` | 0 |
| 2026-12-18 18:54:44 | `pypi-packages` | `sync_finished` | 2026-12-18 18:54:44 | 1m 32s | — | `success` | 0 |
| 2026-12-18 18:54:44 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:54:44 | 1m 32s | — | `success` | 0 |
| 2026-12-18 18:53:12 | `pypi-packages` | `sync_finished` | 2026-12-18 18:53:12 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:53:12 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:53:12 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:51:42 | `pypi-packages` | `sync_finished` | 2026-12-18 18:51:42 | 1m 29s | — | `success` | 0 |
| 2026-12-18 18:51:42 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:51:42 | 1m 29s | — | `success` | 0 |
| 2026-12-18 18:50:13 | `pypi-packages` | `sync_finished` | 2026-12-18 18:50:13 | 1m 6s | — | `success` | 0 |
| 2026-12-18 18:50:13 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:50:13 | 1m 6s | — | `success` | 0 |
| 2026-12-18 18:49:07 | `pypi-packages` | `sync_finished` | 2026-12-18 18:49:07 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:49:07 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:49:07 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:47:37 | `pypi-packages` | `sync_finished` | 2026-12-18 18:47:37 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:47:37 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:47:37 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:46:07 | `pypi-packages` | `sync_finished` | 2026-12-18 18:46:07 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:46:07 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:46:07 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:44:37 | `pypi-packages` | `sync_finished` | 2026-12-18 18:44:37 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:44:37 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:44:37 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:43:07 | `pypi-packages` | `sync_finished` | 2026-12-18 18:43:07 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:43:07 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:43:07 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:41:37 | `pypi-packages` | `sync_finished` | 2026-12-18 18:41:37 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:41:37 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:41:37 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:40:07 | `pypi-packages` | `sync_finished` | 2026-12-18 18:40:07 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:40:07 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:40:07 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:38:37 | `pypi-packages` | `sync_finished` | 2026-12-18 18:38:37 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:38:37 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:38:37 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:37:07 | `pypi-packages` | `sync_finished` | 2026-12-18 18:37:07 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:37:07 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:37:07 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:35:37 | `pypi-packages` | `sync_finished` | 2026-12-18 18:35:37 | 31m 51s | — | `success` | 0 |
| 2026-12-18 18:35:37 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:35:37 | 31m 51s | — | `success` | 0 |
| 2026-12-18 18:03:46 | `pypi-packages` | `sync_finished` | 2026-12-18 18:03:46 | 1m 31s | — | `success` | 0 |
| 2026-12-18 18:03:46 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:03:46 | 1m 31s | — | `success` | 0 |
| 2026-12-18 18:02:16 | `pypi-packages` | `sync_finished` | 2026-12-18 18:02:15 | 1m 29s | — | `success` | 0 |
| 2026-12-18 18:02:16 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:02:15 | 1m 29s | — | `success` | 0 |
| 2026-12-18 18:00:46 | `pypi-packages` | `sync_finished` | 2026-12-18 18:00:46 | 2h 7m | — | `success` | 0 |
| 2026-12-18 18:00:46 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:00:46 | 1h 3m | — | `success` | 0 |
| 2026-12-18 16:58:36 | `pytorch-wheels` | `sync_finished` | 2026-12-18 16:57:42 | 4h 41m | 35m 48s | `success` | 0 |
| 2026-12-18 16:05:19 | `pypi-packages` | `sync_finished` | 2026-12-18 15:53:12 | 24h 37m | 47m 48s | `success` | 0 |
| 2026-12-18 12:16:32 | `pytorch-wheels` | `sync_finished` | 2026-12-18 12:16:19 | 4h 3m | 29m 57s | `success` | 0 |
| 2026-12-18 08:14:03 | `pytorch-wheels` | `sync_finished` | 2026-12-18 08:13:05 | 3h 58m | 26m 9s | `success` | 0 |
