# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 13:12:47`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`996` 次 ｜ **可用率**：`99.90%`（成功 `995` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1824.1 ms` ｜ P95 `3981.5 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 13:12:19 | `success / 0` | 756 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 12:xx(42), 23:xx(41) |
| `pytorch-wheels` | `idle` | 2026-12-19 13:12:19 | `success / 0` | 771 | 39s / 1m 30s / 1m 31s / 4h 41m | 12:xx(45), 00:xx(44), 20:xx(43), 01:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 13:12:19 | `pypi-packages` | `sync_finished` | 2026-12-19 13:12:19 | 1m 31s | — | `success` | 0 |
| 2026-12-19 13:12:19 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:12:19 | 1m 31s | — | `success` | 0 |
| 2026-12-19 13:10:48 | `pypi-packages` | `sync_finished` | 2026-12-19 13:10:48 | 1m 29s | — | `success` | 0 |
| 2026-12-19 13:10:48 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:10:48 | 1m 29s | — | `success` | 0 |
| 2026-12-19 13:09:19 | `pypi-packages` | `sync_finished` | 2026-12-19 13:09:19 | 1m 31s | — | `success` | 0 |
| 2026-12-19 13:09:19 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:09:19 | 1m 31s | — | `success` | 0 |
| 2026-12-19 13:07:48 | `pypi-packages` | `sync_finished` | 2026-12-19 13:07:48 | 1m 29s | — | `success` | 0 |
| 2026-12-19 13:07:48 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:07:48 | 1m 29s | — | `success` | 0 |
| 2026-12-19 13:06:19 | `pypi-packages` | `sync_finished` | 2026-12-19 13:06:19 | 1m 31s | — | `success` | 0 |
| 2026-12-19 13:06:19 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:06:19 | 1m 31s | — | `success` | 0 |
| 2026-12-19 13:04:48 | `pypi-packages` | `sync_finished` | 2026-12-19 13:04:48 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:04:48 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:04:48 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:03:18 | `pypi-packages` | `sync_finished` | 2026-12-19 13:03:18 | 1m 29s | — | `success` | 0 |
| 2026-12-19 13:03:18 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:03:18 | 1m 29s | — | `success` | 0 |
| 2026-12-19 13:01:49 | `pypi-packages` | `sync_finished` | 2026-12-19 13:01:49 | 1m 31s | — | `success` | 0 |
| 2026-12-19 13:01:49 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:01:49 | 1m 31s | — | `success` | 0 |
| 2026-12-19 13:00:18 | `pypi-packages` | `sync_finished` | 2026-12-19 13:00:18 | 1m 29s | — | `success` | 0 |
| 2026-12-19 13:00:18 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:00:18 | 1m 29s | — | `success` | 0 |
| 2026-12-19 12:58:49 | `pypi-packages` | `sync_finished` | 2026-12-19 12:58:48 | 50s | — | `success` | 0 |
| 2026-12-19 12:58:49 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:58:48 | 50s | — | `success` | 0 |
| 2026-12-19 12:57:58 | `pypi-packages` | `sync_finished` | 2026-12-19 12:57:58 | 1m 29s | — | `success` | 0 |
| 2026-12-19 12:57:58 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:57:58 | 1m 29s | — | `success` | 0 |
| 2026-12-19 12:56:29 | `pypi-packages` | `sync_finished` | 2026-12-19 12:56:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:56:29 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:56:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:54:59 | `pypi-packages` | `sync_finished` | 2026-12-19 12:54:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:54:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:54:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:53:29 | `pypi-packages` | `sync_finished` | 2026-12-19 12:53:29 | 1m 31s | — | `success` | 0 |
| 2026-12-19 12:53:29 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:53:29 | 1m 31s | — | `success` | 0 |
| 2026-12-19 12:51:58 | `pypi-packages` | `sync_finished` | 2026-12-19 12:51:58 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:51:58 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:51:58 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:50:28 | `pypi-packages` | `sync_finished` | 2026-12-19 12:50:28 | 1m 29s | — | `success` | 0 |
| 2026-12-19 12:50:28 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:50:28 | 1m 29s | — | `success` | 0 |
| 2026-12-19 12:48:59 | `pypi-packages` | `sync_finished` | 2026-12-19 12:48:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:48:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:48:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:47:29 | `pypi-packages` | `sync_finished` | 2026-12-19 12:47:28 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:47:29 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:47:28 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:45:59 | `pypi-packages` | `sync_finished` | 2026-12-19 12:45:58 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:45:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:45:58 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:44:29 | `pypi-packages` | `sync_finished` | 2026-12-19 12:44:28 | 50s | — | `success` | 0 |
| 2026-12-19 12:44:29 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:44:28 | 50s | — | `success` | 0 |
| 2026-12-19 12:43:39 | `pypi-packages` | `sync_finished` | 2026-12-19 12:43:39 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:43:39 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:43:39 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:42:09 | `pypi-packages` | `sync_finished` | 2026-12-19 12:42:09 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:42:09 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:42:09 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:40:39 | `pypi-packages` | `sync_finished` | 2026-12-19 12:40:39 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:40:39 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:40:39 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:39:09 | `pypi-packages` | `sync_finished` | 2026-12-19 12:39:08 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:39:09 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:39:08 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:37:38 | `pypi-packages` | `sync_finished` | 2026-12-19 12:37:38 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:37:38 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:37:38 | 1m 30s | — | `success` | 0 |
