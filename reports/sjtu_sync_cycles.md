# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 11:17:21`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`972` 次 ｜ **可用率**：`99.90%`（成功 `971` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1792.3 ms` ｜ P95 `3944.4 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 11:16:52 | `success / 0` | 676 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 23:xx(41), 00:xx(41) |
| `pytorch-wheels` | `idle` | 2026-12-19 11:16:52 | `success / 0` | 691 | 39s / 1m 30s / 1m 33s / 4h 41m | 00:xx(44), 20:xx(43), 01:xx(42), 02:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 11:16:52 | `pypi-packages` | `sync_finished` | 2026-12-19 11:16:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:16:52 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:16:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:15:22 | `pypi-packages` | `sync_finished` | 2026-12-19 11:15:22 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:15:22 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:15:22 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:13:53 | `pypi-packages` | `sync_finished` | 2026-12-19 11:13:53 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:13:53 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:13:53 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:12:22 | `pypi-packages` | `sync_finished` | 2026-12-19 11:12:22 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:12:22 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:12:22 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:10:53 | `pypi-packages` | `sync_finished` | 2026-12-19 11:10:53 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:10:53 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:10:53 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:09:23 | `pypi-packages` | `sync_finished` | 2026-12-19 11:09:23 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:09:23 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:09:23 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:07:52 | `pypi-packages` | `sync_finished` | 2026-12-19 11:07:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:07:52 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:07:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:06:22 | `pypi-packages` | `sync_finished` | 2026-12-19 11:06:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:06:22 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:06:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:04:52 | `pypi-packages` | `sync_finished` | 2026-12-19 11:04:52 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:04:52 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:04:52 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:03:22 | `pypi-packages` | `sync_finished` | 2026-12-19 11:03:22 | 53s | — | `success` | 0 |
| 2026-12-19 11:03:22 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:03:22 | 53s | — | `success` | 0 |
| 2026-12-19 11:02:30 | `pypi-packages` | `sync_finished` | 2026-12-19 11:02:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:02:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:02:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:01:00 | `pypi-packages` | `sync_finished` | 2026-12-19 11:01:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:01:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:01:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:59:29 | `pypi-packages` | `sync_finished` | 2026-12-19 10:59:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:59:29 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:59:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:58:00 | `pypi-packages` | `sync_finished` | 2026-12-19 10:57:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:58:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:57:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:56:30 | `pypi-packages` | `sync_finished` | 2026-12-19 10:56:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:56:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:56:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:55:00 | `pypi-packages` | `sync_finished` | 2026-12-19 10:54:59 | 1m 31s | — | `success` | 0 |
| 2026-12-19 10:55:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:54:59 | 1m 31s | — | `success` | 0 |
| 2026-12-19 10:53:28 | `pypi-packages` | `sync_finished` | 2026-12-19 10:53:28 | 1m 29s | — | `success` | 0 |
| 2026-12-19 10:53:28 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:53:28 | 1m 29s | — | `success` | 0 |
| 2026-12-19 10:51:59 | `pypi-packages` | `sync_finished` | 2026-12-19 10:51:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:51:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:51:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:50:29 | `pypi-packages` | `sync_finished` | 2026-12-19 10:50:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:50:29 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:50:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:48:59 | `pypi-packages` | `sync_finished` | 2026-12-19 10:48:59 | 53s | — | `success` | 0 |
| 2026-12-19 10:48:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:48:59 | 53s | — | `success` | 0 |
| 2026-12-19 10:48:06 | `pypi-packages` | `sync_finished` | 2026-12-19 10:48:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:48:06 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:48:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:46:36 | `pypi-packages` | `sync_finished` | 2026-12-19 10:46:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:46:36 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:46:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:45:06 | `pypi-packages` | `sync_finished` | 2026-12-19 10:45:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:45:06 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:45:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:43:36 | `pypi-packages` | `sync_finished` | 2026-12-19 10:43:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:43:36 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:43:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:42:06 | `pypi-packages` | `sync_finished` | 2026-12-19 10:42:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:42:06 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:42:06 | 1m 30s | — | `success` | 0 |
