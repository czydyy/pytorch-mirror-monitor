# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 04:05:42`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1179` 次 ｜ **可用率**：`99.92%`（成功 `1178` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1987.0 ms` ｜ P95 `4306.0 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 04:05:12 | `success / 0` | 1366 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 23:xx(83), 00:xx(83), 01:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 04:05:12 | `success / 0` | 1381 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 02:xx(84), 20:xx(83), 23:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 04:05:12 | `pypi-packages` | `sync_finished` | 2026-12-20 04:05:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:05:12 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:05:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:03:42 | `pypi-packages` | `sync_finished` | 2026-12-20 04:03:42 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:03:42 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:03:42 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:02:12 | `pypi-packages` | `sync_finished` | 2026-12-20 04:02:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:02:12 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:02:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 04:00:42 | `pypi-packages` | `sync_finished` | 2026-12-20 04:00:42 | 1m 29s | — | `success` | 0 |
| 2026-12-20 04:00:42 | `pytorch-wheels` | `sync_finished` | 2026-12-20 04:00:42 | 1m 29s | — | `success` | 0 |
| 2026-12-20 03:59:13 | `pypi-packages` | `sync_finished` | 2026-12-20 03:59:13 | 1m 31s | — | `success` | 0 |
| 2026-12-20 03:59:13 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:59:13 | 1m 31s | — | `success` | 0 |
| 2026-12-20 03:57:42 | `pypi-packages` | `sync_finished` | 2026-12-20 03:57:42 | 1m 29s | — | `success` | 0 |
| 2026-12-20 03:57:42 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:57:42 | 1m 29s | — | `success` | 0 |
| 2026-12-20 03:56:13 | `pypi-packages` | `sync_finished` | 2026-12-20 03:56:13 | 1m 31s | — | `success` | 0 |
| 2026-12-20 03:56:13 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:56:13 | 1m 31s | — | `success` | 0 |
| 2026-12-20 03:54:42 | `pypi-packages` | `sync_finished` | 2026-12-20 03:54:42 | 1m 29s | — | `success` | 0 |
| 2026-12-20 03:54:42 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:54:42 | 1m 29s | — | `success` | 0 |
| 2026-12-20 03:53:13 | `pypi-packages` | `sync_finished` | 2026-12-20 03:53:13 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:53:13 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:53:13 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:51:43 | `pypi-packages` | `sync_finished` | 2026-12-20 03:51:43 | 54s | — | `success` | 0 |
| 2026-12-20 03:51:43 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:51:43 | 54s | — | `success` | 0 |
| 2026-12-20 03:50:49 | `pypi-packages` | `sync_finished` | 2026-12-20 03:50:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:50:49 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:50:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:49:19 | `pypi-packages` | `sync_finished` | 2026-12-20 03:49:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:49:19 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:49:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:47:49 | `pypi-packages` | `sync_finished` | 2026-12-20 03:47:49 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:47:49 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:47:49 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:46:18 | `pypi-packages` | `sync_finished` | 2026-12-20 03:46:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:46:18 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:46:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:44:48 | `pypi-packages` | `sync_finished` | 2026-12-20 03:44:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:44:48 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:44:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:43:18 | `pypi-packages` | `sync_finished` | 2026-12-20 03:43:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:43:18 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:43:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:41:48 | `pypi-packages` | `sync_finished` | 2026-12-20 03:41:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:41:48 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:41:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:40:18 | `pypi-packages` | `sync_finished` | 2026-12-20 03:40:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:40:18 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:40:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:38:48 | `pypi-packages` | `sync_finished` | 2026-12-20 03:38:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:38:48 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:38:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:37:18 | `pypi-packages` | `sync_finished` | 2026-12-20 03:37:18 | 1m 9s | — | `success` | 0 |
| 2026-12-20 03:37:18 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:37:18 | 1m 9s | — | `success` | 0 |
| 2026-12-20 03:36:09 | `pypi-packages` | `sync_finished` | 2026-12-20 03:36:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:36:09 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:36:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:34:39 | `pypi-packages` | `sync_finished` | 2026-12-20 03:34:39 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:34:39 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:34:39 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:33:09 | `pypi-packages` | `sync_finished` | 2026-12-20 03:33:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:33:09 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:33:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:31:39 | `pypi-packages` | `sync_finished` | 2026-12-20 03:31:39 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:31:39 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:31:39 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:30:09 | `pypi-packages` | `sync_finished` | 2026-12-20 03:30:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:30:09 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:30:09 | 1m 30s | — | `success` | 0 |
