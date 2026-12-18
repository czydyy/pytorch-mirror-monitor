# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 07:19:03`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`924` 次 ｜ **可用率**：`99.89%`（成功 `923` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1630.2 ms` ｜ P95 `3895.8 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 07:18:35 | `success / 0` | 516 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 23:xx(41), 00:xx(41) |
| `pytorch-wheels` | `idle` | 2026-12-19 07:18:35 | `success / 0` | 531 | 39s / 1m 30s / 1m 42s / 4h 41m | 00:xx(44), 20:xx(43), 01:xx(42), 02:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 07:18:35 | `pypi-packages` | `sync_finished` | 2026-12-19 07:18:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 07:18:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:18:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 07:17:04 | `pypi-packages` | `sync_finished` | 2026-12-19 07:17:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 07:17:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:17:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 07:15:35 | `pypi-packages` | `sync_finished` | 2026-12-19 07:15:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:15:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:15:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:14:04 | `pypi-packages` | `sync_finished` | 2026-12-19 07:14:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:14:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:14:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:12:34 | `pypi-packages` | `sync_finished` | 2026-12-19 07:12:34 | 1m 31s | — | `success` | 0 |
| 2026-12-19 07:12:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:12:34 | 1m 31s | — | `success` | 0 |
| 2026-12-19 07:11:04 | `pypi-packages` | `sync_finished` | 2026-12-19 07:11:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:11:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:11:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:09:34 | `pypi-packages` | `sync_finished` | 2026-12-19 07:09:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:09:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:09:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:08:03 | `pypi-packages` | `sync_finished` | 2026-12-19 07:08:03 | 1m 29s | — | `success` | 0 |
| 2026-12-19 07:08:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:08:03 | 1m 29s | — | `success` | 0 |
| 2026-12-19 07:06:34 | `pypi-packages` | `sync_finished` | 2026-12-19 07:06:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:06:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:06:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:05:04 | `pypi-packages` | `sync_finished` | 2026-12-19 07:05:04 | 1m 34s | — | `success` | 0 |
| 2026-12-19 07:05:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:05:04 | 1m 34s | — | `success` | 0 |
| 2026-12-19 07:03:30 | `pypi-packages` | `sync_finished` | 2026-12-19 07:03:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:03:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:03:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:02:00 | `pypi-packages` | `sync_finished` | 2026-12-19 07:02:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:02:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:02:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:00:31 | `pypi-packages` | `sync_finished` | 2026-12-19 07:00:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:00:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:00:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:59:00 | `pypi-packages` | `sync_finished` | 2026-12-19 06:59:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:59:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:59:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:57:31 | `pypi-packages` | `sync_finished` | 2026-12-19 06:57:30 | 1m 31s | — | `success` | 0 |
| 2026-12-19 06:57:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:57:30 | 1m 31s | — | `success` | 0 |
| 2026-12-19 06:56:00 | `pypi-packages` | `sync_finished` | 2026-12-19 06:55:59 | 1m 29s | — | `success` | 0 |
| 2026-12-19 06:56:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:55:59 | 1m 29s | — | `success` | 0 |
| 2026-12-19 06:54:30 | `pypi-packages` | `sync_finished` | 2026-12-19 06:54:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:54:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:54:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:53:00 | `pypi-packages` | `sync_finished` | 2026-12-19 06:53:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:53:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:53:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:51:30 | `pypi-packages` | `sync_finished` | 2026-12-19 06:51:29 | 1m 29s | — | `success` | 0 |
| 2026-12-19 06:51:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:51:29 | 1m 29s | — | `success` | 0 |
| 2026-12-19 06:50:00 | `pypi-packages` | `sync_finished` | 2026-12-19 06:50:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:50:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:50:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:48:30 | `pypi-packages` | `sync_finished` | 2026-12-19 06:48:30 | 1m 29s | — | `success` | 0 |
| 2026-12-19 06:48:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:48:30 | 1m 29s | — | `success` | 0 |
| 2026-12-19 06:47:01 | `pypi-packages` | `sync_finished` | 2026-12-19 06:47:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:47:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:47:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:45:31 | `pypi-packages` | `sync_finished` | 2026-12-19 06:45:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:45:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:45:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:44:01 | `pypi-packages` | `sync_finished` | 2026-12-19 06:44:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:44:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:44:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:42:31 | `pypi-packages` | `sync_finished` | 2026-12-19 06:42:31 | 1m 31s | — | `success` | 0 |
| 2026-12-19 06:42:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:42:31 | 1m 31s | — | `success` | 0 |
