# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 10:33:57`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`963` 次 ｜ **可用率**：`99.90%`（成功 `962` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1763.0 ms` ｜ P95 `3940.3 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 10:33:30 | `success / 0` | 646 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 23:xx(41), 00:xx(41) |
| `pytorch-wheels` | `idle` | 2026-12-19 10:33:30 | `success / 0` | 661 | 39s / 1m 30s / 1m 34s / 4h 41m | 00:xx(44), 20:xx(43), 01:xx(42), 02:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 10:33:30 | `pypi-packages` | `sync_finished` | 2026-12-19 10:33:30 | 1m 31s | — | `success` | 0 |
| 2026-12-19 10:33:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:33:30 | 1m 31s | — | `success` | 0 |
| 2026-12-19 10:31:59 | `pypi-packages` | `sync_finished` | 2026-12-19 10:31:59 | 1m 29s | — | `success` | 0 |
| 2026-12-19 10:31:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:31:59 | 1m 29s | — | `success` | 0 |
| 2026-12-19 10:30:30 | `pypi-packages` | `sync_finished` | 2026-12-19 10:30:29 | 1m 31s | — | `success` | 0 |
| 2026-12-19 10:30:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:30:29 | 1m 31s | — | `success` | 0 |
| 2026-12-19 10:28:59 | `pypi-packages` | `sync_finished` | 2026-12-19 10:28:59 | 1m 29s | — | `success` | 0 |
| 2026-12-19 10:28:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:28:59 | 1m 29s | — | `success` | 0 |
| 2026-12-19 10:27:29 | `pypi-packages` | `sync_finished` | 2026-12-19 10:27:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:27:29 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:27:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:25:59 | `pypi-packages` | `sync_finished` | 2026-12-19 10:25:59 | 1m 31s | — | `success` | 0 |
| 2026-12-19 10:25:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:25:59 | 1m 31s | — | `success` | 0 |
| 2026-12-19 10:24:29 | `pypi-packages` | `sync_finished` | 2026-12-19 10:24:28 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:24:29 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:24:28 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:22:59 | `pypi-packages` | `sync_finished` | 2026-12-19 10:22:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:22:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:22:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:21:29 | `pypi-packages` | `sync_finished` | 2026-12-19 10:21:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:21:29 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:21:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:19:59 | `pypi-packages` | `sync_finished` | 2026-12-19 10:19:59 | 1m 22s | — | `success` | 0 |
| 2026-12-19 10:19:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:19:59 | 1m 22s | — | `success` | 0 |
| 2026-12-19 10:18:37 | `pypi-packages` | `sync_finished` | 2026-12-19 10:18:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:18:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:18:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:17:07 | `pypi-packages` | `sync_finished` | 2026-12-19 10:17:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:17:07 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:17:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:15:37 | `pypi-packages` | `sync_finished` | 2026-12-19 10:15:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:15:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:15:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:14:07 | `pypi-packages` | `sync_finished` | 2026-12-19 10:14:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:14:07 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:14:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:12:37 | `pypi-packages` | `sync_finished` | 2026-12-19 10:12:37 | 1m 31s | — | `success` | 0 |
| 2026-12-19 10:12:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:12:37 | 1m 31s | — | `success` | 0 |
| 2026-12-19 10:11:06 | `pypi-packages` | `sync_finished` | 2026-12-19 10:11:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:11:06 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:11:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:09:36 | `pypi-packages` | `sync_finished` | 2026-12-19 10:09:36 | 1m 29s | — | `success` | 0 |
| 2026-12-19 10:09:36 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:09:36 | 1m 29s | — | `success` | 0 |
| 2026-12-19 10:08:07 | `pypi-packages` | `sync_finished` | 2026-12-19 10:08:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:08:07 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:08:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:06:37 | `pypi-packages` | `sync_finished` | 2026-12-19 10:06:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:06:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:06:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:05:07 | `pypi-packages` | `sync_finished` | 2026-12-19 10:05:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:05:07 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:05:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:03:37 | `pypi-packages` | `sync_finished` | 2026-12-19 10:03:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:03:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:03:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:02:07 | `pypi-packages` | `sync_finished` | 2026-12-19 10:02:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:02:07 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:02:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:00:37 | `pypi-packages` | `sync_finished` | 2026-12-19 10:00:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 10:00:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 10:00:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:59:06 | `pypi-packages` | `sync_finished` | 2026-12-19 09:59:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:59:06 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:59:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:57:36 | `pypi-packages` | `sync_finished` | 2026-12-19 09:57:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 09:57:36 | `pytorch-wheels` | `sync_finished` | 2026-12-19 09:57:36 | 1m 30s | — | `success` | 0 |
