# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 05:04:01`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1191` 次 ｜ **可用率**：`99.92%`（成功 `1190` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1993.0 ms` ｜ P95 `4303.1 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 05:03:33 | `success / 0` | 1406 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 23:xx(83), 00:xx(83), 01:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 05:03:33 | `success / 0` | 1421 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 02:xx(84), 20:xx(83), 23:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 05:03:33 | `pypi-packages` | `sync_finished` | 2026-12-20 05:03:33 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:03:33 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:03:33 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:02:03 | `pypi-packages` | `sync_finished` | 2026-12-20 05:02:03 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:02:03 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:02:03 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:00:33 | `pypi-packages` | `sync_finished` | 2026-12-20 05:00:33 | 1m 31s | — | `success` | 0 |
| 2026-12-20 05:00:33 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:00:33 | 1m 31s | — | `success` | 0 |
| 2026-12-20 04:59:02 | `pypi-packages` | `sync_finished` | 2026-12-20 04:59:02 | 1m 29s | — | `success` | 0 |
| 2026-12-20 04:59:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:59:02 | 1m 29s | — | `success` | 0 |
| 2026-12-20 04:57:33 | `pypi-packages` | `sync_finished` | 2026-12-20 04:57:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:57:33 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:57:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:56:02 | `pypi-packages` | `sync_finished` | 2026-12-20 04:56:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:56:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:56:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:54:32 | `pypi-packages` | `sync_finished` | 2026-12-20 04:54:32 | 1m 31s | — | `success` | 0 |
| 2026-12-20 04:54:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:54:32 | 1m 31s | — | `success` | 0 |
| 2026-12-20 04:53:01 | `pypi-packages` | `sync_finished` | 2026-12-20 04:53:01 | 1m 29s | — | `success` | 0 |
| 2026-12-20 04:53:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:53:01 | 1m 29s | — | `success` | 0 |
| 2026-12-20 04:51:32 | `pypi-packages` | `sync_finished` | 2026-12-20 04:51:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:51:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:51:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:50:02 | `pypi-packages` | `sync_finished` | 2026-12-20 04:50:02 | 1m 28s | — | `success` | 0 |
| 2026-12-20 04:50:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:50:02 | 1m 28s | — | `success` | 0 |
| 2026-12-20 04:48:34 | `pypi-packages` | `sync_finished` | 2026-12-20 04:48:34 | 1m 29s | — | `success` | 0 |
| 2026-12-20 04:48:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:48:34 | 1m 29s | — | `success` | 0 |
| 2026-12-20 04:47:05 | `pypi-packages` | `sync_finished` | 2026-12-20 04:47:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:47:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:47:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:45:35 | `pypi-packages` | `sync_finished` | 2026-12-20 04:45:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:45:35 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:45:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:44:04 | `pypi-packages` | `sync_finished` | 2026-12-20 04:44:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:44:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:44:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:42:34 | `pypi-packages` | `sync_finished` | 2026-12-20 04:42:34 | 1m 31s | — | `success` | 0 |
| 2026-12-20 04:42:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:42:34 | 1m 31s | — | `success` | 0 |
| 2026-12-20 04:41:04 | `pypi-packages` | `sync_finished` | 2026-12-20 04:41:03 | 1m 29s | — | `success` | 0 |
| 2026-12-20 04:41:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:41:03 | 1m 29s | — | `success` | 0 |
| 2026-12-20 04:39:34 | `pypi-packages` | `sync_finished` | 2026-12-20 04:39:34 | 1m 31s | — | `success` | 0 |
| 2026-12-20 04:39:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:39:34 | 1m 31s | — | `success` | 0 |
| 2026-12-20 04:38:04 | `pypi-packages` | `sync_finished` | 2026-12-20 04:38:03 | 1m 29s | — | `success` | 0 |
| 2026-12-20 04:38:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:38:03 | 1m 29s | — | `success` | 0 |
| 2026-12-20 04:36:34 | `pypi-packages` | `sync_finished` | 2026-12-20 04:36:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:36:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:36:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:35:04 | `pypi-packages` | `sync_finished` | 2026-12-20 04:35:04 | 1m 9s | — | `success` | 0 |
| 2026-12-20 04:35:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:35:04 | 1m 9s | — | `success` | 0 |
| 2026-12-20 04:33:56 | `pypi-packages` | `sync_finished` | 2026-12-20 04:33:55 | 1m 29s | — | `success` | 0 |
| 2026-12-20 04:33:56 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:33:55 | 1m 29s | — | `success` | 0 |
| 2026-12-20 04:32:26 | `pypi-packages` | `sync_finished` | 2026-12-20 04:32:26 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:32:26 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:32:26 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:30:56 | `pypi-packages` | `sync_finished` | 2026-12-20 04:30:56 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:30:56 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:30:56 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:29:26 | `pypi-packages` | `sync_finished` | 2026-12-20 04:29:26 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:29:26 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:29:26 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:27:56 | `pypi-packages` | `sync_finished` | 2026-12-20 04:27:56 | 1m 31s | — | `success` | 0 |
| 2026-12-20 04:27:56 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:27:56 | 1m 31s | — | `success` | 0 |
