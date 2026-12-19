# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 12:14:56`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`984` 次 ｜ **可用率**：`99.90%`（成功 `983` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1798.5 ms` ｜ P95 `3961.8 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 12:14:27 | `success / 0` | 716 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 23:xx(41), 00:xx(41) |
| `pytorch-wheels` | `idle` | 2026-12-19 12:14:27 | `success / 0` | 731 | 39s / 1m 30s / 1m 32s / 4h 41m | 00:xx(44), 20:xx(43), 01:xx(42), 02:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 12:14:27 | `pypi-packages` | `sync_finished` | 2026-12-19 12:14:27 | 1m 29s | — | `success` | 0 |
| 2026-12-19 12:14:27 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:14:27 | 1m 29s | — | `success` | 0 |
| 2026-12-19 12:12:58 | `pypi-packages` | `sync_finished` | 2026-12-19 12:12:58 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:12:58 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:12:58 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:11:28 | `pypi-packages` | `sync_finished` | 2026-12-19 12:11:28 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:11:28 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:11:28 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:09:58 | `pypi-packages` | `sync_finished` | 2026-12-19 12:09:58 | 1m 31s | — | `success` | 0 |
| 2026-12-19 12:09:58 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:09:58 | 1m 31s | — | `success` | 0 |
| 2026-12-19 12:08:27 | `pypi-packages` | `sync_finished` | 2026-12-19 12:08:27 | 1m 29s | — | `success` | 0 |
| 2026-12-19 12:08:27 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:08:27 | 1m 29s | — | `success` | 0 |
| 2026-12-19 12:06:58 | `pypi-packages` | `sync_finished` | 2026-12-19 12:06:58 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:06:58 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:06:58 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:05:28 | `pypi-packages` | `sync_finished` | 2026-12-19 12:05:28 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:05:28 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:05:28 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:03:58 | `pypi-packages` | `sync_finished` | 2026-12-19 12:03:58 | 1m 31s | — | `success` | 0 |
| 2026-12-19 12:03:58 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:03:58 | 1m 31s | — | `success` | 0 |
| 2026-12-19 12:02:27 | `pypi-packages` | `sync_finished` | 2026-12-19 12:02:27 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:02:27 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:02:27 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:00:57 | `pypi-packages` | `sync_finished` | 2026-12-19 12:00:57 | 54s | — | `success` | 0 |
| 2026-12-19 12:00:57 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:00:57 | 54s | — | `success` | 0 |
| 2026-12-19 12:00:03 | `pypi-packages` | `sync_finished` | 2026-12-19 12:00:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:00:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:00:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:58:32 | `pypi-packages` | `sync_finished` | 2026-12-19 11:58:32 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:58:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:58:32 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:57:03 | `pypi-packages` | `sync_finished` | 2026-12-19 11:57:03 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:57:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:57:03 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:55:33 | `pypi-packages` | `sync_finished` | 2026-12-19 11:55:32 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:55:33 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:55:32 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:54:03 | `pypi-packages` | `sync_finished` | 2026-12-19 11:54:03 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:54:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:54:03 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:52:32 | `pypi-packages` | `sync_finished` | 2026-12-19 11:52:32 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:52:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:52:32 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:51:03 | `pypi-packages` | `sync_finished` | 2026-12-19 11:51:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:51:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:51:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:49:33 | `pypi-packages` | `sync_finished` | 2026-12-19 11:49:33 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:49:33 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:49:33 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:48:02 | `pypi-packages` | `sync_finished` | 2026-12-19 11:48:02 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:48:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:48:02 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:46:33 | `pypi-packages` | `sync_finished` | 2026-12-19 11:46:33 | 52s | — | `success` | 0 |
| 2026-12-19 11:46:33 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:46:33 | 52s | — | `success` | 0 |
| 2026-12-19 11:45:41 | `pypi-packages` | `sync_finished` | 2026-12-19 11:45:41 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:45:41 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:45:41 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:44:11 | `pypi-packages` | `sync_finished` | 2026-12-19 11:44:11 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:44:11 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:44:11 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:42:42 | `pypi-packages` | `sync_finished` | 2026-12-19 11:42:41 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:42:42 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:42:41 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:41:12 | `pypi-packages` | `sync_finished` | 2026-12-19 11:41:11 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:41:12 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:41:11 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:39:41 | `pypi-packages` | `sync_finished` | 2026-12-19 11:39:41 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:39:41 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:39:41 | 1m 31s | — | `success` | 0 |
