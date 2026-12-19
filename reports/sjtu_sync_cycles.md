# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 09:49:10`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`954` 次 ｜ **可用率**：`99.90%`（成功 `953` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1710.3 ms` ｜ P95 `3920.9 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 09:48:42 | `success / 0` | 616 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 23:xx(41), 00:xx(41) |
| `pytorch-wheels` | `idle` | 2026-12-19 09:48:42 | `success / 0` | 631 | 39s / 1m 30s / 1m 35s / 4h 41m | 00:xx(44), 20:xx(43), 01:xx(42), 02:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 09:48:42 | `pypi-packages` | `sync_finished` | 2026-12-19 09:48:42 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:48:42 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:48:42 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:47:12 | `pypi-packages` | `sync_finished` | 2026-12-19 09:47:12 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:47:12 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:47:12 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:45:42 | `pypi-packages` | `sync_finished` | 2026-12-19 09:45:42 | 1m 31s | — | `success` | 0 |
| 2026-12-19 09:45:42 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:45:42 | 1m 31s | — | `success` | 0 |
| 2026-12-19 09:44:11 | `pypi-packages` | `sync_finished` | 2026-12-19 09:44:11 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:44:11 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:44:11 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:42:41 | `pypi-packages` | `sync_finished` | 2026-12-19 09:42:41 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:42:41 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:42:41 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:41:11 | `pypi-packages` | `sync_finished` | 2026-12-19 09:41:11 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:41:11 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:41:11 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:39:41 | `pypi-packages` | `sync_finished` | 2026-12-19 09:39:41 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:39:41 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:39:41 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:38:11 | `pypi-packages` | `sync_finished` | 2026-12-19 09:38:11 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:38:11 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:38:11 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:36:42 | `pypi-packages` | `sync_finished` | 2026-12-19 09:36:42 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:36:42 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:36:42 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:35:12 | `pypi-packages` | `sync_finished` | 2026-12-19 09:35:11 | 52s | — | `success` | 0 |
| 2026-12-19 09:35:12 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:35:11 | 52s | — | `success` | 0 |
| 2026-12-19 09:34:20 | `pypi-packages` | `sync_finished` | 2026-12-19 09:34:20 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:34:20 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:34:20 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:32:50 | `pypi-packages` | `sync_finished` | 2026-12-19 09:32:50 | 1m 29s | — | `success` | 0 |
| 2026-12-19 09:32:50 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:32:50 | 1m 29s | — | `success` | 0 |
| 2026-12-19 09:31:20 | `pypi-packages` | `sync_finished` | 2026-12-19 09:31:20 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:31:20 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:31:20 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:29:51 | `pypi-packages` | `sync_finished` | 2026-12-19 09:29:50 | 1m 31s | — | `success` | 0 |
| 2026-12-19 09:29:51 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:29:50 | 1m 31s | — | `success` | 0 |
| 2026-12-19 09:28:20 | `pypi-packages` | `sync_finished` | 2026-12-19 09:28:19 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:28:20 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:28:19 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:26:50 | `pypi-packages` | `sync_finished` | 2026-12-19 09:26:50 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:26:50 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:26:50 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:25:20 | `pypi-packages` | `sync_finished` | 2026-12-19 09:25:20 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:25:20 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:25:20 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:23:50 | `pypi-packages` | `sync_finished` | 2026-12-19 09:23:50 | 1m 31s | — | `success` | 0 |
| 2026-12-19 09:23:50 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:23:50 | 1m 31s | — | `success` | 0 |
| 2026-12-19 09:22:19 | `pypi-packages` | `sync_finished` | 2026-12-19 09:22:19 | 1m 29s | — | `success` | 0 |
| 2026-12-19 09:22:19 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:22:19 | 1m 29s | — | `success` | 0 |
| 2026-12-19 09:20:50 | `pypi-packages` | `sync_finished` | 2026-12-19 09:20:50 | 49s | — | `success` | 0 |
| 2026-12-19 09:20:50 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:20:50 | 49s | — | `success` | 0 |
| 2026-12-19 09:20:01 | `pypi-packages` | `sync_finished` | 2026-12-19 09:20:00 | 1m 31s | — | `success` | 0 |
| 2026-12-19 09:20:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:20:00 | 1m 31s | — | `success` | 0 |
| 2026-12-19 09:18:30 | `pypi-packages` | `sync_finished` | 2026-12-19 09:18:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:18:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:18:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:17:00 | `pypi-packages` | `sync_finished` | 2026-12-19 09:17:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:17:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:17:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:15:30 | `pypi-packages` | `sync_finished` | 2026-12-19 09:15:30 | 1m 31s | — | `success` | 0 |
| 2026-12-19 09:15:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:15:30 | 1m 31s | — | `success` | 0 |
| 2026-12-19 09:14:00 | `pypi-packages` | `sync_finished` | 2026-12-19 09:13:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:14:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:13:59 | 1m 30s | — | `success` | 0 |
