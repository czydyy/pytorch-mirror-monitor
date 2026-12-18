# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 00:17:26`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`840` 次 ｜ **可用率**：`100.00%`（成功 `840` / 异常 `0`）
- **响应耗时（GitHub Runner 测点）**：P50 `1498.6 ms` ｜ P95 `3609.0 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 00:16:57 | `success / 0` | 236 | 52s / 1m 30s / 1m 33s / 24h 37m | 23:xx(41), 19:xx(40), 20:xx(40), 21:xx(40) |
| `pytorch-wheels` | `idle` | 2026-12-19 00:16:57 | `success / 0` | 251 | 52s / 1m 30s / 3h 56m / 4h 41m | 20:xx(43), 23:xx(41), 19:xx(40), 21:xx(40) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 00:16:58 | `pypi-packages` | `sync_finished` | 2026-12-19 00:16:57 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:16:58 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:16:57 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:15:28 | `pypi-packages` | `sync_finished` | 2026-12-19 00:15:28 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:15:28 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:15:28 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:13:58 | `pypi-packages` | `sync_finished` | 2026-12-19 00:13:58 | 1m 31s | — | `success` | 0 |
| 2026-12-19 00:13:58 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:13:58 | 1m 31s | — | `success` | 0 |
| 2026-12-19 00:12:27 | `pypi-packages` | `sync_finished` | 2026-12-19 00:12:26 | 1m 29s | — | `success` | 0 |
| 2026-12-19 00:12:27 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:12:26 | 1m 29s | — | `success` | 0 |
| 2026-12-19 00:10:58 | `pypi-packages` | `sync_finished` | 2026-12-19 00:10:58 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:10:58 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:10:58 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:09:28 | `pypi-packages` | `sync_finished` | 2026-12-19 00:09:27 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:09:28 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:09:27 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:07:58 | `pypi-packages` | `sync_finished` | 2026-12-19 00:07:57 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:07:58 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:07:57 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:06:27 | `pypi-packages` | `sync_finished` | 2026-12-19 00:06:27 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:06:27 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:06:27 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:04:57 | `pypi-packages` | `sync_finished` | 2026-12-19 00:04:57 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:04:57 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:04:57 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:03:27 | `pypi-packages` | `sync_finished` | 2026-12-19 00:03:27 | 52s | — | `success` | 0 |
| 2026-12-19 00:03:27 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:03:27 | 52s | — | `success` | 0 |
| 2026-12-19 00:02:35 | `pypi-packages` | `sync_finished` | 2026-12-19 00:02:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 00:02:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:02:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 00:01:04 | `pypi-packages` | `sync_finished` | 2026-12-19 00:01:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 00:01:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:01:04 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:59:35 | `pypi-packages` | `sync_finished` | 2026-12-18 23:59:35 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:59:35 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:59:35 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:58:05 | `pypi-packages` | `sync_finished` | 2026-12-18 23:58:05 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:58:05 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:58:05 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:56:35 | `pypi-packages` | `sync_finished` | 2026-12-18 23:56:35 | 1m 31s | — | `success` | 0 |
| 2026-12-18 23:56:35 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:56:35 | 1m 31s | — | `success` | 0 |
| 2026-12-18 23:55:04 | `pypi-packages` | `sync_finished` | 2026-12-18 23:55:04 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:55:04 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:55:04 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:53:35 | `pypi-packages` | `sync_finished` | 2026-12-18 23:53:35 | 1m 31s | — | `success` | 0 |
| 2026-12-18 23:53:35 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:53:35 | 1m 31s | — | `success` | 0 |
| 2026-12-18 23:52:04 | `pypi-packages` | `sync_finished` | 2026-12-18 23:52:04 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:52:04 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:52:04 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:50:35 | `pypi-packages` | `sync_finished` | 2026-12-18 23:50:35 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:50:35 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:50:35 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:49:05 | `pypi-packages` | `sync_finished` | 2026-12-18 23:49:05 | 1m 1s | — | `success` | 0 |
| 2026-12-18 23:49:05 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:49:05 | 1m 1s | — | `success` | 0 |
| 2026-12-18 23:48:04 | `pypi-packages` | `sync_finished` | 2026-12-18 23:48:04 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:48:04 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:48:04 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:46:35 | `pypi-packages` | `sync_finished` | 2026-12-18 23:46:35 | 1m 31s | — | `success` | 0 |
| 2026-12-18 23:46:35 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:46:35 | 1m 31s | — | `success` | 0 |
| 2026-12-18 23:45:04 | `pypi-packages` | `sync_finished` | 2026-12-18 23:45:04 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:45:04 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:45:04 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:43:34 | `pypi-packages` | `sync_finished` | 2026-12-18 23:43:34 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:43:34 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:43:34 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:42:05 | `pypi-packages` | `sync_finished` | 2026-12-18 23:42:04 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:42:05 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:42:04 | 1m 30s | — | `success` | 0 |
