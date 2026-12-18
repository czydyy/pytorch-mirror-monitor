# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-18 18:49:36`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`774` 次 ｜ **可用率**：`100.00%`（成功 `774` / 异常 `0`）
- **响应耗时（GitHub Runner 测点）**：P50 `1421.5 ms` ｜ P95 `2544.6 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-18 18:49:07 | `success / 0` | 16 | 1m 29s / 1m 30s / 24h 36m / 24h 37m | 18:xx(13), 14:xx(2), 15:xx(2) |
| `pytorch-wheels` | `idle` | 2026-12-18 18:49:07 | `success / 0` | 31 | 1m 29s / 3h 55m / 4h 19m / 4h 41m | 18:xx(13), 16:xx(4), 20:xx(3), 00:xx(3) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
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
| 2026-12-18 04:16:01 | `pytorch-wheels` | `sync_finished` | 2026-12-18 04:15:05 | 3h 56m | 29m 30s | `success` | 0 |
| 2026-12-18 00:19:45 | `pytorch-wheels` | `sync_finished` | 2026-12-18 00:18:41 | 3h 59m | 33m 4s | `success` | 0 |
| 2026-12-17 20:19:59 | `pytorch-wheels` | `sync_finished` | 2026-12-17 20:18:51 | 3h 48m | 33m 20s | `success` | 0 |
| 2026-12-17 16:35:03 | `pytorch-wheels` | `sync_finished` | 2026-12-17 16:30:12 | 4h 28m | 40m 7s | `success` | 0 |
| 2026-12-17 15:20:07 | `pypi-packages` | `sync_finished` | 2026-12-17 15:15:57 | 24h 36m | 22m 44s | `success` | 0 |
| 2026-12-17 12:01:49 | `pytorch-wheels` | `sync_finished` | 2026-12-17 12:01:30 | 3h 59m | 30m 39s | `success` | 0 |
| 2026-12-17 08:02:55 | `pytorch-wheels` | `sync_finished` | 2026-12-17 08:01:56 | 3h 58m | 31m 57s | `success` | 0 |
| 2026-12-17 04:05:09 | `pytorch-wheels` | `sync_finished` | 2026-12-17 04:03:56 | 3h 59m | 33m 26s | `success` | 0 |
| 2026-12-17 00:05:03 | `pytorch-wheels` | `sync_finished` | 2026-12-17 00:04:49 | 3h 57m | 29m 49s | `success` | 0 |
| 2026-12-16 20:08:01 | `pytorch-wheels` | `sync_finished` | 2026-12-16 20:07:18 | 3h 56m | 36m 49s | `success` | 0 |
| 2026-12-16 16:10:57 | `pytorch-wheels` | `sync_finished` | 2026-12-16 16:10:56 | 4h 9m | 40m 26s | `success` | 0 |
| 2026-12-16 14:39:34 | `pypi-packages` | `sync_finished` | 2026-12-16 14:39:06 | 23h 57m | 4m 2s | `success` | 0 |
| 2026-12-16 12:02:02 | `pytorch-wheels` | `sync_finished` | 2026-12-16 12:01:01 | 3h 58m | 30m 29s | `success` | 0 |
| 2026-12-16 08:03:28 | `pytorch-wheels` | `sync_finished` | 2026-12-16 08:02:41 | 3h 55m | 32m 3s | `success` | 0 |
| 2026-12-16 04:07:56 | `pytorch-wheels` | `sync_finished` | 2026-12-16 04:07:36 | 4h 3m | 40m 1s | `success` | 0 |
| 2026-12-16 00:03:57 | `pytorch-wheels` | `sync_finished` | 2026-12-16 00:03:49 | 3h 49m | 35m 22s | `success` | 0 |
| 2026-12-15 21:04:18 | `pytorch-wheels` | `sync_finished` | 2026-12-15 20:13:54 | 3h 55m | — | `success` | 0 |
| 2026-12-15 19:23:59 | `pypi-packages` | `baseline` | 2026-12-15 14:41:21 | — | — | `success` | 0 |
| 2026-12-15 19:23:59 | `pytorch-wheels` | `baseline` | 2026-12-15 16:18:37 | — | — | `success` | 0 |
