# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 05:49:21`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`906` 次 ｜ **可用率**：`99.89%`（成功 `905` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1573.7 ms` ｜ P95 `3890.6 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 05:48:51 | `success / 0` | 456 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 23:xx(41), 00:xx(41) |
| `pytorch-wheels` | `idle` | 2026-12-19 05:48:51 | `success / 0` | 471 | 39s / 1m 30s / 1m 47s / 4h 41m | 00:xx(44), 20:xx(43), 01:xx(42), 02:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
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
| 2026-12-19 05:26:03 | `pypi-packages` | `sync_finished` | 2026-12-19 05:26:03 | 1m 31s | — | `success` | 0 |
| 2026-12-19 05:26:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:26:03 | 1m 31s | — | `success` | 0 |
| 2026-12-19 05:24:32 | `pypi-packages` | `sync_finished` | 2026-12-19 05:24:32 | 1m 29s | — | `success` | 0 |
| 2026-12-19 05:24:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:24:32 | 1m 29s | — | `success` | 0 |
| 2026-12-19 05:23:03 | `pypi-packages` | `sync_finished` | 2026-12-19 05:23:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:23:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:23:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:21:33 | `pypi-packages` | `sync_finished` | 2026-12-19 05:21:33 | 1m 31s | — | `success` | 0 |
| 2026-12-19 05:21:33 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:21:33 | 1m 31s | — | `success` | 0 |
| 2026-12-19 05:20:02 | `pypi-packages` | `sync_finished` | 2026-12-19 05:20:02 | 1m 22s | — | `success` | 0 |
| 2026-12-19 05:20:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:20:02 | 1m 22s | — | `success` | 0 |
| 2026-12-19 05:18:40 | `pypi-packages` | `sync_finished` | 2026-12-19 05:18:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:18:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:18:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:17:10 | `pypi-packages` | `sync_finished` | 2026-12-19 05:17:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:17:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:17:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:15:40 | `pypi-packages` | `sync_finished` | 2026-12-19 05:15:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:15:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:15:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:14:10 | `pypi-packages` | `sync_finished` | 2026-12-19 05:14:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:14:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:14:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:12:40 | `pypi-packages` | `sync_finished` | 2026-12-19 05:12:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:12:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:12:40 | 1m 30s | — | `success` | 0 |
