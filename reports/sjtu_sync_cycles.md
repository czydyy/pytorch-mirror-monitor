# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 01:55:44`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1152` 次 ｜ **可用率**：`99.91%`（成功 `1151` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1969.6 ms` ｜ P95 `4308.6 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 01:55:14 | `success / 0` | 1276 | 39s / 1m 30s / 1m 31s / 24h 37m | 23:xx(83), 00:xx(83), 22:xx(81), 19:xx(80) |
| `pytorch-wheels` | `idle` | 2026-12-20 01:55:14 | `success / 0` | 1291 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 20:xx(83), 23:xx(83), 22:xx(81) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 01:55:14 | `pypi-packages` | `sync_finished` | 2026-12-20 01:55:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:55:14 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:55:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:53:44 | `pypi-packages` | `sync_finished` | 2026-12-20 01:53:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:53:44 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:53:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:52:14 | `pypi-packages` | `sync_finished` | 2026-12-20 01:52:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:52:14 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:52:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:50:44 | `pypi-packages` | `sync_finished` | 2026-12-20 01:50:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:50:44 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:50:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:49:14 | `pypi-packages` | `sync_finished` | 2026-12-20 01:49:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:49:14 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:49:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:47:44 | `pypi-packages` | `sync_finished` | 2026-12-20 01:47:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:47:44 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:47:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:46:14 | `pypi-packages` | `sync_finished` | 2026-12-20 01:46:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:46:14 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:46:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:44:44 | `pypi-packages` | `sync_finished` | 2026-12-20 01:44:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:44:44 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:44:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:43:14 | `pypi-packages` | `sync_finished` | 2026-12-20 01:43:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:43:14 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:43:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:41:44 | `pypi-packages` | `sync_finished` | 2026-12-20 01:41:44 | 1m 12s | — | `success` | 0 |
| 2026-12-20 01:41:44 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:41:44 | 1m 12s | — | `success` | 0 |
| 2026-12-20 01:40:32 | `pypi-packages` | `sync_finished` | 2026-12-20 01:40:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:40:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:40:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:39:02 | `pypi-packages` | `sync_finished` | 2026-12-20 01:39:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:39:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:39:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:37:31 | `pypi-packages` | `sync_finished` | 2026-12-20 01:37:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:37:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:37:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:36:01 | `pypi-packages` | `sync_finished` | 2026-12-20 01:36:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:36:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:36:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:34:31 | `pypi-packages` | `sync_finished` | 2026-12-20 01:34:31 | 1m 31s | — | `success` | 0 |
| 2026-12-20 01:34:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:34:31 | 1m 31s | — | `success` | 0 |
| 2026-12-20 01:33:01 | `pypi-packages` | `sync_finished` | 2026-12-20 01:33:00 | 1m 29s | — | `success` | 0 |
| 2026-12-20 01:33:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:33:00 | 1m 29s | — | `success` | 0 |
| 2026-12-20 01:31:31 | `pypi-packages` | `sync_finished` | 2026-12-20 01:31:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:31:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:31:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:30:01 | `pypi-packages` | `sync_finished` | 2026-12-20 01:30:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:30:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:30:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:28:31 | `pypi-packages` | `sync_finished` | 2026-12-20 01:28:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:28:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:28:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:27:01 | `pypi-packages` | `sync_finished` | 2026-12-20 01:27:01 | 49s | — | `success` | 0 |
| 2026-12-20 01:27:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:27:01 | 49s | — | `success` | 0 |
| 2026-12-20 01:26:12 | `pypi-packages` | `sync_finished` | 2026-12-20 01:26:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:26:12 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:26:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:24:42 | `pypi-packages` | `sync_finished` | 2026-12-20 01:24:42 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:24:42 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:24:42 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:23:12 | `pypi-packages` | `sync_finished` | 2026-12-20 01:23:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:23:12 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:23:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:21:42 | `pypi-packages` | `sync_finished` | 2026-12-20 01:21:42 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:21:42 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:21:42 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:20:12 | `pypi-packages` | `sync_finished` | 2026-12-20 01:20:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:20:12 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:20:12 | 1m 30s | — | `success` | 0 |
