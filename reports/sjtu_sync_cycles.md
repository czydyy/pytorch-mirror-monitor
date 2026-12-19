# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 10:04:05`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`957` 次 ｜ **可用率**：`99.90%`（成功 `956` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1731.5 ms` ｜ P95 `3930.8 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 10:03:36 | `success / 0` | 626 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 23:xx(41), 00:xx(41) |
| `pytorch-wheels` | `idle` | 2026-12-19 10:03:36 | `success / 0` | 641 | 39s / 1m 30s / 1m 35s / 4h 41m | 00:xx(44), 20:xx(43), 01:xx(42), 02:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 10:03:37 | `pypi-packages` | `sync_finished` | 2026-12-19 10:03:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:03:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:03:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:02:07 | `pypi-packages` | `sync_finished` | 2026-12-19 10:02:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:02:07 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:02:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:00:37 | `pypi-packages` | `sync_finished` | 2026-12-19 10:00:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:00:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:00:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:59:06 | `pypi-packages` | `sync_finished` | 2026-12-19 09:59:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:59:06 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:59:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:57:36 | `pypi-packages` | `sync_finished` | 2026-12-19 09:57:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:57:36 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:57:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:56:06 | `pypi-packages` | `sync_finished` | 2026-12-19 09:56:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:56:06 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:56:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:54:36 | `pypi-packages` | `sync_finished` | 2026-12-19 09:54:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:54:36 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:54:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:53:06 | `pypi-packages` | `sync_finished` | 2026-12-19 09:53:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:53:06 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:53:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:51:35 | `pypi-packages` | `sync_finished` | 2026-12-19 09:51:35 | 1m 29s | — | `success` | 0 |
| 2026-12-19 09:51:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:51:35 | 1m 29s | — | `success` | 0 |
| 2026-12-19 09:50:06 | `pypi-packages` | `sync_finished` | 2026-12-19 09:50:06 | 1m 24s | — | `success` | 0 |
| 2026-12-19 09:50:06 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:50:06 | 1m 24s | — | `success` | 0 |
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
