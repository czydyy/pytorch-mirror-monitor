# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 14:24:50`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1011` 次 ｜ **可用率**：`99.90%`（成功 `1010` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1838.3 ms` ｜ P95 `3992.4 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 14:24:21 | `success / 0` | 806 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 12:xx(42), 13:xx(42) |
| `pytorch-wheels` | `idle` | 2026-12-19 14:24:21 | `success / 0` | 821 | 39s / 1m 30s / 1m 31s / 4h 41m | 12:xx(45), 00:xx(44), 20:xx(43), 01:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 14:24:21 | `pypi-packages` | `sync_finished` | 2026-12-19 14:24:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:24:21 | `pytorch-wheels` | `sync_finished` | 2026-12-19 14:24:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:22:52 | `pypi-packages` | `sync_finished` | 2026-12-19 14:22:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:22:52 | `pytorch-wheels` | `sync_finished` | 2026-12-19 14:22:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:21:22 | `pypi-packages` | `sync_finished` | 2026-12-19 14:21:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:21:22 | `pytorch-wheels` | `sync_finished` | 2026-12-19 14:21:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:19:51 | `pypi-packages` | `sync_finished` | 2026-12-19 14:19:51 | 1m 31s | — | `success` | 0 |
| 2026-12-19 14:19:51 | `pytorch-wheels` | `sync_finished` | 2026-12-19 14:19:51 | 1m 31s | — | `success` | 0 |
| 2026-12-19 14:18:20 | `pypi-packages` | `sync_finished` | 2026-12-19 14:18:20 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:18:20 | `pytorch-wheels` | `sync_finished` | 2026-12-19 14:18:20 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:16:51 | `pypi-packages` | `sync_finished` | 2026-12-19 14:16:50 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:16:51 | `pytorch-wheels` | `sync_finished` | 2026-12-19 14:16:50 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:15:21 | `pypi-packages` | `sync_finished` | 2026-12-19 14:15:20 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:15:21 | `pytorch-wheels` | `sync_finished` | 2026-12-19 14:15:20 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:13:50 | `pypi-packages` | `sync_finished` | 2026-12-19 14:13:50 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:13:50 | `pytorch-wheels` | `sync_finished` | 2026-12-19 14:13:50 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:12:20 | `pypi-packages` | `sync_finished` | 2026-12-19 14:12:20 | 1m 29s | — | `success` | 0 |
| 2026-12-19 14:12:20 | `pytorch-wheels` | `sync_finished` | 2026-12-19 14:12:20 | 1m 29s | — | `success` | 0 |
| 2026-12-19 14:10:52 | `pypi-packages` | `sync_finished` | 2026-12-19 14:10:51 | 53s | — | `success` | 0 |
| 2026-12-19 14:10:52 | `pytorch-wheels` | `sync_finished` | 2026-12-19 14:10:51 | 53s | — | `success` | 0 |
| 2026-12-19 14:09:59 | `pypi-packages` | `sync_finished` | 2026-12-19 14:09:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:09:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 14:09:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:08:29 | `pypi-packages` | `sync_finished` | 2026-12-19 14:08:29 | 1m 29s | — | `success` | 0 |
| 2026-12-19 14:08:29 | `pytorch-wheels` | `sync_finished` | 2026-12-19 14:08:29 | 1m 29s | — | `success` | 0 |
| 2026-12-19 14:07:00 | `pypi-packages` | `sync_finished` | 2026-12-19 14:07:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:07:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 14:07:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:05:30 | `pypi-packages` | `sync_finished` | 2026-12-19 14:05:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:05:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 14:05:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:04:00 | `pypi-packages` | `sync_finished` | 2026-12-19 14:04:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:04:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 14:04:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:02:30 | `pypi-packages` | `sync_finished` | 2026-12-19 14:02:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:02:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 14:02:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:01:00 | `pypi-packages` | `sync_finished` | 2026-12-19 14:01:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 14:01:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 14:01:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:59:30 | `pypi-packages` | `sync_finished` | 2026-12-19 13:59:29 | 1m 31s | — | `success` | 0 |
| 2026-12-19 13:59:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:59:29 | 1m 31s | — | `success` | 0 |
| 2026-12-19 13:57:59 | `pypi-packages` | `sync_finished` | 2026-12-19 13:57:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:57:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:57:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:56:29 | `pypi-packages` | `sync_finished` | 2026-12-19 13:56:28 | 51s | — | `success` | 0 |
| 2026-12-19 13:56:29 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:56:28 | 51s | — | `success` | 0 |
| 2026-12-19 13:55:38 | `pypi-packages` | `sync_finished` | 2026-12-19 13:55:38 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:55:38 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:55:38 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:54:08 | `pypi-packages` | `sync_finished` | 2026-12-19 13:54:08 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:54:08 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:54:08 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:52:38 | `pypi-packages` | `sync_finished` | 2026-12-19 13:52:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:52:38 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:52:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:51:08 | `pypi-packages` | `sync_finished` | 2026-12-19 13:51:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:51:08 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:51:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:49:37 | `pypi-packages` | `sync_finished` | 2026-12-19 13:49:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:49:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:49:37 | 1m 30s | — | `success` | 0 |
