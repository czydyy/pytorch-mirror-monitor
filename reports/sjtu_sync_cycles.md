# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 16:05:21`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1032` 次 ｜ **可用率**：`99.90%`（成功 `1031` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1880.6 ms` ｜ P95 `4066.2 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 16:04:52 | `success / 0` | 876 | 39s / 1m 30s / 1m 31s / 24h 37m | 14:xx(44), 15:xx(43), 01:xx(42), 02:xx(42) |
| `pytorch-wheels` | `idle` | 2026-12-19 16:04:52 | `success / 0` | 891 | 39s / 1m 30s / 1m 31s / 4h 41m | 12:xx(45), 00:xx(44), 20:xx(43), 01:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 16:04:53 | `pypi-packages` | `sync_finished` | 2026-12-19 16:04:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 16:04:53 | `pytorch-wheels` | `sync_finished` | 2026-12-19 16:04:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 16:03:22 | `pypi-packages` | `sync_finished` | 2026-12-19 16:03:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 16:03:22 | `pytorch-wheels` | `sync_finished` | 2026-12-19 16:03:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 16:01:52 | `pypi-packages` | `sync_finished` | 2026-12-19 16:01:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 16:01:52 | `pytorch-wheels` | `sync_finished` | 2026-12-19 16:01:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 16:00:22 | `pypi-packages` | `sync_finished` | 2026-12-19 16:00:22 | 1m 31s | — | `success` | 0 |
| 2026-12-19 16:00:22 | `pytorch-wheels` | `sync_finished` | 2026-12-19 16:00:22 | 1m 31s | — | `success` | 0 |
| 2026-12-19 15:58:51 | `pypi-packages` | `sync_finished` | 2026-12-19 15:58:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:58:51 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:58:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:57:22 | `pypi-packages` | `sync_finished` | 2026-12-19 15:57:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:57:22 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:57:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:55:52 | `pypi-packages` | `sync_finished` | 2026-12-19 15:55:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:55:52 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:55:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:54:22 | `pypi-packages` | `sync_finished` | 2026-12-19 15:54:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:54:22 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:54:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:52:52 | `pypi-packages` | `sync_finished` | 2026-12-19 15:52:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:52:52 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:52:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:51:22 | `pypi-packages` | `sync_finished` | 2026-12-19 15:51:22 | 52s | — | `success` | 0 |
| 2026-12-19 15:51:22 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:51:22 | 52s | — | `success` | 0 |
| 2026-12-19 15:50:30 | `pypi-packages` | `sync_finished` | 2026-12-19 15:50:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:50:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:50:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:49:00 | `pypi-packages` | `sync_finished` | 2026-12-19 15:48:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:49:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:48:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:47:30 | `pypi-packages` | `sync_finished` | 2026-12-19 15:47:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:47:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:47:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:45:59 | `pypi-packages` | `sync_finished` | 2026-12-19 15:45:59 | 1m 31s | — | `success` | 0 |
| 2026-12-19 15:45:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:45:59 | 1m 31s | — | `success` | 0 |
| 2026-12-19 15:44:28 | `pypi-packages` | `sync_finished` | 2026-12-19 15:44:28 | 1m 29s | — | `success` | 0 |
| 2026-12-19 15:44:28 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:44:28 | 1m 29s | — | `success` | 0 |
| 2026-12-19 15:43:00 | `pypi-packages` | `sync_finished` | 2026-12-19 15:42:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:43:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:42:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:41:29 | `pypi-packages` | `sync_finished` | 2026-12-19 15:41:29 | 1m 31s | — | `success` | 0 |
| 2026-12-19 15:41:29 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:41:29 | 1m 31s | — | `success` | 0 |
| 2026-12-19 15:39:59 | `pypi-packages` | `sync_finished` | 2026-12-19 15:39:58 | 1m 29s | — | `success` | 0 |
| 2026-12-19 15:39:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:39:58 | 1m 29s | — | `success` | 0 |
| 2026-12-19 15:38:29 | `pypi-packages` | `sync_finished` | 2026-12-19 15:38:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:38:29 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:38:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:36:59 | `pypi-packages` | `sync_finished` | 2026-12-19 15:36:59 | 50s | — | `success` | 0 |
| 2026-12-19 15:36:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:36:59 | 50s | — | `success` | 0 |
| 2026-12-19 15:36:09 | `pypi-packages` | `sync_finished` | 2026-12-19 15:36:09 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:36:09 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:36:09 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:34:39 | `pypi-packages` | `sync_finished` | 2026-12-19 15:34:39 | 1m 31s | — | `success` | 0 |
| 2026-12-19 15:34:39 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:34:39 | 1m 31s | — | `success` | 0 |
| 2026-12-19 15:33:08 | `pypi-packages` | `sync_finished` | 2026-12-19 15:33:08 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:33:08 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:33:08 | 1m 30s | — | `success` | 0 |
| 2026-12-19 15:31:38 | `pypi-packages` | `sync_finished` | 2026-12-19 15:31:38 | 1m 29s | — | `success` | 0 |
| 2026-12-19 15:31:38 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:31:38 | 1m 29s | — | `success` | 0 |
| 2026-12-19 15:30:09 | `pypi-packages` | `sync_finished` | 2026-12-19 15:30:09 | 1m 31s | — | `success` | 0 |
| 2026-12-19 15:30:09 | `pytorch-wheels` | `sync_finished` | 2026-12-19 15:30:09 | 1m 31s | — | `success` | 0 |
