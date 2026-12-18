# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 07:34:23`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`927` 次 ｜ **可用率**：`99.89%`（成功 `926` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1635.3 ms` ｜ P95 `3895.0 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 07:33:54 | `success / 0` | 526 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 23:xx(41), 00:xx(41) |
| `pytorch-wheels` | `idle` | 2026-12-19 07:33:54 | `success / 0` | 541 | 39s / 1m 30s / 1m 43s / 4h 41m | 00:xx(44), 20:xx(43), 01:xx(42), 02:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 07:33:54 | `pypi-packages` | `sync_finished` | 2026-12-19 07:33:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:33:54 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:33:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:32:24 | `pypi-packages` | `sync_finished` | 2026-12-19 07:32:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:32:24 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:32:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:30:54 | `pypi-packages` | `sync_finished` | 2026-12-19 07:30:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:30:54 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:30:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:29:24 | `pypi-packages` | `sync_finished` | 2026-12-19 07:29:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:29:24 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:29:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:27:54 | `pypi-packages` | `sync_finished` | 2026-12-19 07:27:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:27:54 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:27:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:26:24 | `pypi-packages` | `sync_finished` | 2026-12-19 07:26:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:26:24 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:26:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:24:54 | `pypi-packages` | `sync_finished` | 2026-12-19 07:24:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:24:54 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:24:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:23:24 | `pypi-packages` | `sync_finished` | 2026-12-19 07:23:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:23:24 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:23:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:21:54 | `pypi-packages` | `sync_finished` | 2026-12-19 07:21:53 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:21:54 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:21:53 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:20:24 | `pypi-packages` | `sync_finished` | 2026-12-19 07:20:24 | 1m 49s | — | `success` | 0 |
| 2026-12-19 07:20:24 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:20:24 | 1m 49s | — | `success` | 0 |
| 2026-12-19 07:18:35 | `pypi-packages` | `sync_finished` | 2026-12-19 07:18:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 07:18:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:18:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 07:17:04 | `pypi-packages` | `sync_finished` | 2026-12-19 07:17:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 07:17:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:17:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 07:15:35 | `pypi-packages` | `sync_finished` | 2026-12-19 07:15:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:15:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:15:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:14:04 | `pypi-packages` | `sync_finished` | 2026-12-19 07:14:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:14:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:14:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:12:34 | `pypi-packages` | `sync_finished` | 2026-12-19 07:12:34 | 1m 31s | — | `success` | 0 |
| 2026-12-19 07:12:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:12:34 | 1m 31s | — | `success` | 0 |
| 2026-12-19 07:11:04 | `pypi-packages` | `sync_finished` | 2026-12-19 07:11:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:11:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:11:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:09:34 | `pypi-packages` | `sync_finished` | 2026-12-19 07:09:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:09:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:09:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:08:03 | `pypi-packages` | `sync_finished` | 2026-12-19 07:08:03 | 1m 29s | — | `success` | 0 |
| 2026-12-19 07:08:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:08:03 | 1m 29s | — | `success` | 0 |
| 2026-12-19 07:06:34 | `pypi-packages` | `sync_finished` | 2026-12-19 07:06:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:06:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:06:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:05:04 | `pypi-packages` | `sync_finished` | 2026-12-19 07:05:04 | 1m 34s | — | `success` | 0 |
| 2026-12-19 07:05:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:05:04 | 1m 34s | — | `success` | 0 |
| 2026-12-19 07:03:30 | `pypi-packages` | `sync_finished` | 2026-12-19 07:03:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:03:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:03:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:02:00 | `pypi-packages` | `sync_finished` | 2026-12-19 07:02:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:02:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:02:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:00:31 | `pypi-packages` | `sync_finished` | 2026-12-19 07:00:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:00:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:00:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:59:00 | `pypi-packages` | `sync_finished` | 2026-12-19 06:59:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:59:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:59:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:57:31 | `pypi-packages` | `sync_finished` | 2026-12-19 06:57:30 | 1m 31s | — | `success` | 0 |
| 2026-12-19 06:57:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:57:30 | 1m 31s | — | `success` | 0 |
