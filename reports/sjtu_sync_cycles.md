# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 06:03:19`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1203` 次 ｜ **可用率**：`99.92%`（成功 `1202` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1999.8 ms` ｜ P95 `4300.2 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 06:02:50 | `success / 0` | 1446 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 23:xx(83), 00:xx(83), 01:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 06:02:50 | `success / 0` | 1461 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 02:xx(84), 20:xx(83), 23:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 06:02:50 | `pypi-packages` | `sync_finished` | 2026-12-20 06:02:50 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:02:50 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:02:50 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:01:21 | `pypi-packages` | `sync_finished` | 2026-12-20 06:01:20 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:01:21 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:01:20 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:59:50 | `pypi-packages` | `sync_finished` | 2026-12-20 05:59:50 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:59:50 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:59:50 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:58:20 | `pypi-packages` | `sync_finished` | 2026-12-20 05:58:20 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:58:20 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:58:20 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:56:51 | `pypi-packages` | `sync_finished` | 2026-12-20 05:56:50 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:56:51 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:56:50 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:55:20 | `pypi-packages` | `sync_finished` | 2026-12-20 05:55:20 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:55:20 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:55:20 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:53:50 | `pypi-packages` | `sync_finished` | 2026-12-20 05:53:50 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:53:50 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:53:50 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:52:20 | `pypi-packages` | `sync_finished` | 2026-12-20 05:52:20 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:52:20 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:52:20 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:50:50 | `pypi-packages` | `sync_finished` | 2026-12-20 05:50:50 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:50:50 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:50:50 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:49:20 | `pypi-packages` | `sync_finished` | 2026-12-20 05:49:20 | 50s | — | `success` | 0 |
| 2026-12-20 05:49:20 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:49:20 | 50s | — | `success` | 0 |
| 2026-12-20 05:48:30 | `pypi-packages` | `sync_finished` | 2026-12-20 05:48:30 | 1m 29s | — | `success` | 0 |
| 2026-12-20 05:48:30 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:48:30 | 1m 29s | — | `success` | 0 |
| 2026-12-20 05:47:01 | `pypi-packages` | `sync_finished` | 2026-12-20 05:47:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:47:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:47:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:45:31 | `pypi-packages` | `sync_finished` | 2026-12-20 05:45:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:45:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:45:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:44:01 | `pypi-packages` | `sync_finished` | 2026-12-20 05:44:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:44:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:44:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:42:30 | `pypi-packages` | `sync_finished` | 2026-12-20 05:42:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:42:30 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:42:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:41:00 | `pypi-packages` | `sync_finished` | 2026-12-20 05:41:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:41:00 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:41:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:39:31 | `pypi-packages` | `sync_finished` | 2026-12-20 05:39:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:39:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:39:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:38:00 | `pypi-packages` | `sync_finished` | 2026-12-20 05:38:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:38:00 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:38:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:36:30 | `pypi-packages` | `sync_finished` | 2026-12-20 05:36:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:36:30 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:36:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:35:00 | `pypi-packages` | `sync_finished` | 2026-12-20 05:35:00 | 1m 14s | — | `success` | 0 |
| 2026-12-20 05:35:00 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:35:00 | 1m 14s | — | `success` | 0 |
| 2026-12-20 05:33:46 | `pypi-packages` | `sync_finished` | 2026-12-20 05:33:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:33:46 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:33:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:32:16 | `pypi-packages` | `sync_finished` | 2026-12-20 05:32:16 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:32:16 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:32:16 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:30:46 | `pypi-packages` | `sync_finished` | 2026-12-20 05:30:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:30:46 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:30:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:29:16 | `pypi-packages` | `sync_finished` | 2026-12-20 05:29:16 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:29:16 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:29:16 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:27:46 | `pypi-packages` | `sync_finished` | 2026-12-20 05:27:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 05:27:46 | `pytorch-wheels` | `sync_finished` | 2026-12-20 05:27:46 | 1m 30s | — | `success` | 0 |
