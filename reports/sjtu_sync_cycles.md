# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 08:51:38`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`942` 次 ｜ **可用率**：`99.89%`（成功 `941` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1677.8 ms` ｜ P95 `3916.5 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 08:51:09 | `success / 0` | 576 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 23:xx(41), 00:xx(41) |
| `pytorch-wheels` | `idle` | 2026-12-19 08:51:09 | `success / 0` | 591 | 39s / 1m 30s / 1m 38s / 4h 41m | 00:xx(44), 20:xx(43), 01:xx(42), 02:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 08:51:09 | `pypi-packages` | `sync_finished` | 2026-12-19 08:51:09 | 1m 29s | — | `success` | 0 |
| 2026-12-19 08:51:09 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:51:09 | 1m 29s | — | `success` | 0 |
| 2026-12-19 08:49:40 | `pypi-packages` | `sync_finished` | 2026-12-19 08:49:39 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:49:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:49:39 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:48:09 | `pypi-packages` | `sync_finished` | 2026-12-19 08:48:09 | 1m 31s | — | `success` | 0 |
| 2026-12-19 08:48:09 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:48:09 | 1m 31s | — | `success` | 0 |
| 2026-12-19 08:46:39 | `pypi-packages` | `sync_finished` | 2026-12-19 08:46:38 | 1m 29s | — | `success` | 0 |
| 2026-12-19 08:46:39 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:46:38 | 1m 29s | — | `success` | 0 |
| 2026-12-19 08:45:09 | `pypi-packages` | `sync_finished` | 2026-12-19 08:45:09 | 1m 31s | — | `success` | 0 |
| 2026-12-19 08:45:09 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:45:09 | 1m 31s | — | `success` | 0 |
| 2026-12-19 08:43:38 | `pypi-packages` | `sync_finished` | 2026-12-19 08:43:38 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:43:38 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:43:38 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:42:08 | `pypi-packages` | `sync_finished` | 2026-12-19 08:42:08 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:42:08 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:42:08 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:40:38 | `pypi-packages` | `sync_finished` | 2026-12-19 08:40:38 | 1m 29s | — | `success` | 0 |
| 2026-12-19 08:40:38 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:40:38 | 1m 29s | — | `success` | 0 |
| 2026-12-19 08:39:09 | `pypi-packages` | `sync_finished` | 2026-12-19 08:39:09 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:39:09 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:39:09 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:37:39 | `pypi-packages` | `sync_finished` | 2026-12-19 08:37:39 | 55s | — | `success` | 0 |
| 2026-12-19 08:37:39 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:37:39 | 55s | — | `success` | 0 |
| 2026-12-19 08:36:44 | `pypi-packages` | `sync_finished` | 2026-12-19 08:36:44 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:36:44 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:36:44 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:35:14 | `pypi-packages` | `sync_finished` | 2026-12-19 08:35:14 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:35:14 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:35:14 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:33:44 | `pypi-packages` | `sync_finished` | 2026-12-19 08:33:44 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:33:44 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:33:44 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:32:14 | `pypi-packages` | `sync_finished` | 2026-12-19 08:32:14 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:32:14 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:32:14 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:30:44 | `pypi-packages` | `sync_finished` | 2026-12-19 08:30:44 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:30:44 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:30:44 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:29:14 | `pypi-packages` | `sync_finished` | 2026-12-19 08:29:14 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:29:14 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:29:14 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:27:44 | `pypi-packages` | `sync_finished` | 2026-12-19 08:27:44 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:27:44 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:27:44 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:26:14 | `pypi-packages` | `sync_finished` | 2026-12-19 08:26:13 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:26:14 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:26:13 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:24:43 | `pypi-packages` | `sync_finished` | 2026-12-19 08:24:43 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:24:43 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:24:43 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:23:14 | `pypi-packages` | `sync_finished` | 2026-12-19 08:23:14 | 1m 12s | — | `success` | 0 |
| 2026-12-19 08:23:14 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:23:14 | 1m 12s | — | `success` | 0 |
| 2026-12-19 08:22:02 | `pypi-packages` | `sync_finished` | 2026-12-19 08:22:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:22:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:22:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:20:32 | `pypi-packages` | `sync_finished` | 2026-12-19 08:20:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:20:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:20:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:19:02 | `pypi-packages` | `sync_finished` | 2026-12-19 08:19:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:19:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:19:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:17:31 | `pypi-packages` | `sync_finished` | 2026-12-19 08:17:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:17:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:17:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:16:01 | `pypi-packages` | `sync_finished` | 2026-12-19 08:16:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:16:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:16:01 | 1m 30s | — | `success` | 0 |
