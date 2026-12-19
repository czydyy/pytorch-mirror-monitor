# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 19:19:00`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1071` 次 ｜ **可用率**：`99.91%`（成功 `1070` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1925.5 ms` ｜ P95 `4210.5 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 19:18:31 | `success / 0` | 1006 | 39s / 1m 30s / 1m 31s / 24h 37m | 18:xx(60), 19:xx(53), 14:xx(44), 15:xx(43) |
| `pytorch-wheels` | `idle` | 2026-12-19 19:18:31 | `success / 0` | 1021 | 39s / 1m 30s / 1m 31s / 4h 41m | 18:xx(60), 19:xx(53), 16:xx(45), 12:xx(45) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 19:18:32 | `pypi-packages` | `sync_finished` | 2026-12-19 19:18:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:18:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:18:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:17:02 | `pypi-packages` | `sync_finished` | 2026-12-19 19:17:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:17:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:17:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:15:32 | `pypi-packages` | `sync_finished` | 2026-12-19 19:15:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:15:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:15:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:14:02 | `pypi-packages` | `sync_finished` | 2026-12-19 19:14:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:14:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:14:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:12:32 | `pypi-packages` | `sync_finished` | 2026-12-19 19:12:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:12:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:12:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:11:02 | `pypi-packages` | `sync_finished` | 2026-12-19 19:11:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:11:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:11:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:09:32 | `pypi-packages` | `sync_finished` | 2026-12-19 19:09:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:09:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:09:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:08:02 | `pypi-packages` | `sync_finished` | 2026-12-19 19:08:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:08:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:08:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:06:32 | `pypi-packages` | `sync_finished` | 2026-12-19 19:06:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:06:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:06:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:05:02 | `pypi-packages` | `sync_finished` | 2026-12-19 19:05:02 | 1m 27s | — | `success` | 0 |
| 2026-12-19 19:05:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:05:02 | 1m 27s | — | `success` | 0 |
| 2026-12-19 19:03:35 | `pypi-packages` | `sync_finished` | 2026-12-19 19:03:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:03:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:03:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:02:05 | `pypi-packages` | `sync_finished` | 2026-12-19 19:02:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:02:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:02:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:00:35 | `pypi-packages` | `sync_finished` | 2026-12-19 19:00:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:00:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:00:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:59:05 | `pypi-packages` | `sync_finished` | 2026-12-19 18:59:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:59:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:59:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:57:35 | `pypi-packages` | `sync_finished` | 2026-12-19 18:57:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:57:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:57:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:56:05 | `pypi-packages` | `sync_finished` | 2026-12-19 18:56:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:56:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:56:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:54:35 | `pypi-packages` | `sync_finished` | 2026-12-19 18:54:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:54:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:54:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:53:05 | `pypi-packages` | `sync_finished` | 2026-12-19 18:53:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:53:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:53:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:51:34 | `pypi-packages` | `sync_finished` | 2026-12-19 18:51:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:51:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:51:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:50:05 | `pypi-packages` | `sync_finished` | 2026-12-19 18:50:05 | 1m 31s | — | `success` | 0 |
| 2026-12-19 18:50:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:50:05 | 1m 31s | — | `success` | 0 |
| 2026-12-19 18:48:34 | `pypi-packages` | `sync_finished` | 2026-12-19 18:48:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:48:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:48:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:47:04 | `pypi-packages` | `sync_finished` | 2026-12-19 18:47:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 18:47:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:47:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 18:45:35 | `pypi-packages` | `sync_finished` | 2026-12-19 18:45:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 18:45:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:45:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 18:44:04 | `pypi-packages` | `sync_finished` | 2026-12-19 18:44:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 18:44:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:44:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 18:42:35 | `pypi-packages` | `sync_finished` | 2026-12-19 18:42:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 18:42:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:42:35 | 1m 31s | — | `success` | 0 |
