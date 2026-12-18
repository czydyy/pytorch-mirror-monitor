# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 06:04:00`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`909` 次 ｜ **可用率**：`99.89%`（成功 `908` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1575.1 ms` ｜ P95 `3890.3 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 06:03:32 | `success / 0` | 466 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 23:xx(41), 00:xx(41) |
| `pytorch-wheels` | `idle` | 2026-12-19 06:03:32 | `success / 0` | 481 | 39s / 1m 30s / 1m 46s / 4h 41m | 00:xx(44), 20:xx(43), 01:xx(42), 02:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 06:03:32 | `pypi-packages` | `sync_finished` | 2026-12-19 06:03:32 | 1m 31s | — | `success` | 0 |
| 2026-12-19 06:03:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:03:32 | 1m 31s | — | `success` | 0 |
| 2026-12-19 06:02:01 | `pypi-packages` | `sync_finished` | 2026-12-19 06:02:01 | 1m 29s | — | `success` | 0 |
| 2026-12-19 06:02:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:02:01 | 1m 29s | — | `success` | 0 |
| 2026-12-19 06:00:32 | `pypi-packages` | `sync_finished` | 2026-12-19 06:00:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:00:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:00:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:59:02 | `pypi-packages` | `sync_finished` | 2026-12-19 05:59:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:59:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:59:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:57:32 | `pypi-packages` | `sync_finished` | 2026-12-19 05:57:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:57:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:57:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:56:02 | `pypi-packages` | `sync_finished` | 2026-12-19 05:56:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:56:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:56:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:54:32 | `pypi-packages` | `sync_finished` | 2026-12-19 05:54:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:54:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:54:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:53:02 | `pypi-packages` | `sync_finished` | 2026-12-19 05:53:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:53:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:53:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:51:32 | `pypi-packages` | `sync_finished` | 2026-12-19 05:51:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:51:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:51:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:50:02 | `pypi-packages` | `sync_finished` | 2026-12-19 05:50:02 | 1m 10s | — | `success` | 0 |
| 2026-12-19 05:50:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:50:02 | 1m 10s | — | `success` | 0 |
| 2026-12-19 05:48:52 | `pypi-packages` | `sync_finished` | 2026-12-19 05:48:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:48:52 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:48:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:47:21 | `pypi-packages` | `sync_finished` | 2026-12-19 05:47:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:47:21 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:47:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:45:52 | `pypi-packages` | `sync_finished` | 2026-12-19 05:45:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:45:52 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:45:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:44:21 | `pypi-packages` | `sync_finished` | 2026-12-19 05:44:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:44:21 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:44:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:42:51 | `pypi-packages` | `sync_finished` | 2026-12-19 05:42:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:42:51 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:42:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:41:21 | `pypi-packages` | `sync_finished` | 2026-12-19 05:41:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:41:21 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:41:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:39:51 | `pypi-packages` | `sync_finished` | 2026-12-19 05:39:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:39:51 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:39:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:38:21 | `pypi-packages` | `sync_finished` | 2026-12-19 05:38:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:38:21 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:38:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:36:51 | `pypi-packages` | `sync_finished` | 2026-12-19 05:36:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:36:51 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:36:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:35:22 | `pypi-packages` | `sync_finished` | 2026-12-19 05:35:21 | 1m 49s | — | `success` | 0 |
| 2026-12-19 05:35:22 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:35:21 | 1m 49s | — | `success` | 0 |
| 2026-12-19 05:33:33 | `pypi-packages` | `sync_finished` | 2026-12-19 05:33:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:33:33 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:33:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:32:03 | `pypi-packages` | `sync_finished` | 2026-12-19 05:32:02 | 1m 29s | — | `success` | 0 |
| 2026-12-19 05:32:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:32:02 | 1m 29s | — | `success` | 0 |
| 2026-12-19 05:30:33 | `pypi-packages` | `sync_finished` | 2026-12-19 05:30:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:30:33 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:30:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:29:03 | `pypi-packages` | `sync_finished` | 2026-12-19 05:29:03 | 1m 31s | — | `success` | 0 |
| 2026-12-19 05:29:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:29:03 | 1m 31s | — | `success` | 0 |
| 2026-12-19 05:27:32 | `pypi-packages` | `sync_finished` | 2026-12-19 05:27:32 | 1m 29s | — | `success` | 0 |
| 2026-12-19 05:27:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:27:32 | 1m 29s | — | `success` | 0 |
