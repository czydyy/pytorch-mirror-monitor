# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 08:55:47`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1239` 次 ｜ **可用率**：`99.92%`（成功 `1238` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2030.9 ms` ｜ P95 `4283.1 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 08:55:18 | `success / 0` | 1566 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 23:xx(83), 00:xx(83), 01:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 08:55:18 | `success / 0` | 1581 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 02:xx(84), 20:xx(83), 23:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 08:55:18 | `pypi-packages` | `sync_finished` | 2026-12-20 08:55:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:55:18 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:55:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:53:48 | `pypi-packages` | `sync_finished` | 2026-12-20 08:53:48 | 1m 29s | — | `success` | 0 |
| 2026-12-20 08:53:48 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:53:48 | 1m 29s | — | `success` | 0 |
| 2026-12-20 08:52:19 | `pypi-packages` | `sync_finished` | 2026-12-20 08:52:19 | 1m 31s | — | `success` | 0 |
| 2026-12-20 08:52:19 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:52:19 | 1m 31s | — | `success` | 0 |
| 2026-12-20 08:50:48 | `pypi-packages` | `sync_finished` | 2026-12-20 08:50:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:50:48 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:50:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:49:18 | `pypi-packages` | `sync_finished` | 2026-12-20 08:49:18 | 1m 29s | — | `success` | 0 |
| 2026-12-20 08:49:18 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:49:18 | 1m 29s | — | `success` | 0 |
| 2026-12-20 08:47:49 | `pypi-packages` | `sync_finished` | 2026-12-20 08:47:49 | 1m 31s | — | `success` | 0 |
| 2026-12-20 08:47:49 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:47:49 | 1m 31s | — | `success` | 0 |
| 2026-12-20 08:46:18 | `pypi-packages` | `sync_finished` | 2026-12-20 08:46:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:46:18 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:46:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:44:48 | `pypi-packages` | `sync_finished` | 2026-12-20 08:44:48 | 1m 29s | — | `success` | 0 |
| 2026-12-20 08:44:48 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:44:48 | 1m 29s | — | `success` | 0 |
| 2026-12-20 08:43:18 | `pypi-packages` | `sync_finished` | 2026-12-20 08:43:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:43:18 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:43:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:41:48 | `pypi-packages` | `sync_finished` | 2026-12-20 08:41:48 | 50s | — | `success` | 0 |
| 2026-12-20 08:41:48 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:41:48 | 50s | — | `success` | 0 |
| 2026-12-20 08:40:58 | `pypi-packages` | `sync_finished` | 2026-12-20 08:40:58 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:40:58 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:40:58 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:39:28 | `pypi-packages` | `sync_finished` | 2026-12-20 08:39:28 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:39:28 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:39:28 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:37:58 | `pypi-packages` | `sync_finished` | 2026-12-20 08:37:57 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:37:58 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:37:57 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:36:28 | `pypi-packages` | `sync_finished` | 2026-12-20 08:36:27 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:36:28 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:36:27 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:34:58 | `pypi-packages` | `sync_finished` | 2026-12-20 08:34:57 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:34:58 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:34:57 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:33:27 | `pypi-packages` | `sync_finished` | 2026-12-20 08:33:27 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:33:27 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:33:27 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:31:57 | `pypi-packages` | `sync_finished` | 2026-12-20 08:31:57 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:31:57 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:31:57 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:30:27 | `pypi-packages` | `sync_finished` | 2026-12-20 08:30:27 | 1m 31s | — | `success` | 0 |
| 2026-12-20 08:30:27 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:30:27 | 1m 31s | — | `success` | 0 |
| 2026-12-20 08:28:56 | `pypi-packages` | `sync_finished` | 2026-12-20 08:28:56 | 1m 29s | — | `success` | 0 |
| 2026-12-20 08:28:56 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:28:56 | 1m 29s | — | `success` | 0 |
| 2026-12-20 08:27:27 | `pypi-packages` | `sync_finished` | 2026-12-20 08:27:27 | 51s | — | `success` | 0 |
| 2026-12-20 08:27:27 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:27:27 | 51s | — | `success` | 0 |
| 2026-12-20 08:26:36 | `pypi-packages` | `sync_finished` | 2026-12-20 08:26:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:26:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:26:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:25:07 | `pypi-packages` | `sync_finished` | 2026-12-20 08:25:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:25:07 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:25:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:23:36 | `pypi-packages` | `sync_finished` | 2026-12-20 08:23:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:23:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:23:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:22:06 | `pypi-packages` | `sync_finished` | 2026-12-20 08:22:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:22:06 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:22:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:20:36 | `pypi-packages` | `sync_finished` | 2026-12-20 08:20:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 08:20:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 08:20:36 | 1m 30s | — | `success` | 0 |
