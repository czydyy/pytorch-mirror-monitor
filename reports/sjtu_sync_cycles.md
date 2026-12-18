# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 05:19:10`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`900` 次 ｜ **可用率**：`99.89%`（成功 `899` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1567.4 ms` ｜ P95 `3891.4 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 05:18:40 | `success / 0` | 436 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 23:xx(41), 00:xx(41) |
| `pytorch-wheels` | `idle` | 2026-12-19 05:18:40 | `success / 0` | 451 | 39s / 1m 30s / 1m 47s / 4h 41m | 00:xx(44), 20:xx(43), 01:xx(42), 02:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 05:18:40 | `pypi-packages` | `sync_finished` | 2026-12-19 05:18:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:18:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:18:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:17:10 | `pypi-packages` | `sync_finished` | 2026-12-19 05:17:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:17:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:17:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:15:40 | `pypi-packages` | `sync_finished` | 2026-12-19 05:15:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:15:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:15:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:14:10 | `pypi-packages` | `sync_finished` | 2026-12-19 05:14:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:14:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:14:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:12:40 | `pypi-packages` | `sync_finished` | 2026-12-19 05:12:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:12:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:12:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:11:10 | `pypi-packages` | `sync_finished` | 2026-12-19 05:11:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:11:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:11:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:09:40 | `pypi-packages` | `sync_finished` | 2026-12-19 05:09:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:09:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:09:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:08:10 | `pypi-packages` | `sync_finished` | 2026-12-19 05:08:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:08:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:08:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:06:40 | `pypi-packages` | `sync_finished` | 2026-12-19 05:06:39 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:06:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:06:39 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:05:10 | `pypi-packages` | `sync_finished` | 2026-12-19 05:05:10 | 1m 15s | — | `success` | 0 |
| 2026-12-19 05:05:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:05:10 | 1m 15s | — | `success` | 0 |
| 2026-12-19 05:03:55 | `pypi-packages` | `sync_finished` | 2026-12-19 05:03:55 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:03:55 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:03:55 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:02:25 | `pypi-packages` | `sync_finished` | 2026-12-19 05:02:25 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:02:25 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:02:25 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:00:55 | `pypi-packages` | `sync_finished` | 2026-12-19 05:00:55 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:00:55 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:00:55 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:59:25 | `pypi-packages` | `sync_finished` | 2026-12-19 04:59:25 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:59:25 | `pytorch-wheels` | `sync_finished` | 2026-12-19 04:59:25 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:57:55 | `pypi-packages` | `sync_finished` | 2026-12-19 04:57:55 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:57:55 | `pytorch-wheels` | `sync_finished` | 2026-12-19 04:57:55 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:56:25 | `pypi-packages` | `sync_finished` | 2026-12-19 04:56:25 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:56:25 | `pytorch-wheels` | `sync_finished` | 2026-12-19 04:56:25 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:54:55 | `pypi-packages` | `sync_finished` | 2026-12-19 04:54:55 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:54:55 | `pytorch-wheels` | `sync_finished` | 2026-12-19 04:54:55 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:53:25 | `pypi-packages` | `sync_finished` | 2026-12-19 04:53:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:53:25 | `pytorch-wheels` | `sync_finished` | 2026-12-19 04:53:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:51:54 | `pypi-packages` | `sync_finished` | 2026-12-19 04:51:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:51:54 | `pytorch-wheels` | `sync_finished` | 2026-12-19 04:51:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:50:25 | `pypi-packages` | `sync_finished` | 2026-12-19 04:50:25 | 1m 51s | — | `success` | 0 |
| 2026-12-19 04:50:25 | `pytorch-wheels` | `sync_finished` | 2026-12-19 04:50:25 | 1m 51s | — | `success` | 0 |
| 2026-12-19 04:48:34 | `pypi-packages` | `sync_finished` | 2026-12-19 04:48:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:48:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 04:48:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:47:04 | `pypi-packages` | `sync_finished` | 2026-12-19 04:47:03 | 1m 29s | — | `success` | 0 |
| 2026-12-19 04:47:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 04:47:03 | 1m 29s | — | `success` | 0 |
| 2026-12-19 04:45:34 | `pypi-packages` | `sync_finished` | 2026-12-19 04:45:34 | 1m 31s | — | `success` | 0 |
| 2026-12-19 04:45:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 04:45:34 | 1m 31s | — | `success` | 0 |
| 2026-12-19 04:44:03 | `pypi-packages` | `sync_finished` | 2026-12-19 04:44:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:44:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 04:44:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:42:34 | `pypi-packages` | `sync_finished` | 2026-12-19 04:42:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 04:42:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 04:42:34 | 1m 30s | — | `success` | 0 |
