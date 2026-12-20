# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 20:28:53`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1371` 次 ｜ **可用率**：`99.93%`（成功 `1370` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2119.4 ms` ｜ P95 `4329.7 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 20:28:24 | `success / 0` | 2006 | 39s / 1m 30s / 1m 31s / 24h 37m | 19:xx(122), 18:xx(101), 20:xx(100), 02:xx(84) |
| `pytorch-wheels` | `idle` | 2026-12-20 20:28:24 | `success / 0` | 2021 | 39s / 1m 30s / 1m 31s / 4h 41m | 19:xx(122), 20:xx(103), 18:xx(101), 00:xx(86) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 20:28:24 | `pypi-packages` | `sync_finished` | 2026-12-20 20:28:24 | 1m 29s | — | `success` | 0 |
| 2026-12-20 20:28:24 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:28:24 | 1m 29s | — | `success` | 0 |
| 2026-12-20 20:26:55 | `pypi-packages` | `sync_finished` | 2026-12-20 20:26:55 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:26:55 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:26:55 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:25:25 | `pypi-packages` | `sync_finished` | 2026-12-20 20:25:25 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:25:25 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:25:25 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:23:55 | `pypi-packages` | `sync_finished` | 2026-12-20 20:23:55 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:23:55 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:23:55 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:22:25 | `pypi-packages` | `sync_finished` | 2026-12-20 20:22:25 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:22:25 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:22:25 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:20:55 | `pypi-packages` | `sync_finished` | 2026-12-20 20:20:55 | 1m 31s | — | `success` | 0 |
| 2026-12-20 20:20:55 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:20:55 | 1m 31s | — | `success` | 0 |
| 2026-12-20 20:19:24 | `pypi-packages` | `sync_finished` | 2026-12-20 20:19:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:19:24 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:19:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:17:54 | `pypi-packages` | `sync_finished` | 2026-12-20 20:17:54 | 1m 29s | — | `success` | 0 |
| 2026-12-20 20:17:54 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:17:54 | 1m 29s | — | `success` | 0 |
| 2026-12-20 20:16:25 | `pypi-packages` | `sync_finished` | 2026-12-20 20:16:25 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:16:25 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:16:25 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:14:55 | `pypi-packages` | `sync_finished` | 2026-12-20 20:14:55 | 51s | — | `success` | 0 |
| 2026-12-20 20:14:55 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:14:55 | 51s | — | `success` | 0 |
| 2026-12-20 20:14:04 | `pypi-packages` | `sync_finished` | 2026-12-20 20:14:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:14:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:14:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:12:34 | `pypi-packages` | `sync_finished` | 2026-12-20 20:12:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:12:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:12:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:11:04 | `pypi-packages` | `sync_finished` | 2026-12-20 20:11:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:11:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:11:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:09:34 | `pypi-packages` | `sync_finished` | 2026-12-20 20:09:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:09:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:09:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:08:04 | `pypi-packages` | `sync_finished` | 2026-12-20 20:08:04 | 1m 31s | — | `success` | 0 |
| 2026-12-20 20:08:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:08:04 | 1m 31s | — | `success` | 0 |
| 2026-12-20 20:06:32 | `pypi-packages` | `sync_finished` | 2026-12-20 20:06:32 | 1m 29s | — | `success` | 0 |
| 2026-12-20 20:06:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:06:32 | 1m 29s | — | `success` | 0 |
| 2026-12-20 20:05:03 | `pypi-packages` | `sync_finished` | 2026-12-20 20:05:03 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:05:03 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:05:03 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:03:33 | `pypi-packages` | `sync_finished` | 2026-12-20 20:03:33 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:03:33 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:03:33 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:02:03 | `pypi-packages` | `sync_finished` | 2026-12-20 20:02:03 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:02:03 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:02:03 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:00:33 | `pypi-packages` | `sync_finished` | 2026-12-20 20:00:33 | 50s | — | `success` | 0 |
| 2026-12-20 20:00:33 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:00:33 | 50s | — | `success` | 0 |
| 2026-12-20 19:59:43 | `pypi-packages` | `sync_finished` | 2026-12-20 19:59:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:59:43 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:59:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:58:13 | `pypi-packages` | `sync_finished` | 2026-12-20 19:58:13 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:58:13 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:58:13 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:56:43 | `pypi-packages` | `sync_finished` | 2026-12-20 19:56:43 | 1m 31s | — | `success` | 0 |
| 2026-12-20 19:56:43 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:56:43 | 1m 31s | — | `success` | 0 |
| 2026-12-20 19:55:12 | `pypi-packages` | `sync_finished` | 2026-12-20 19:55:12 | 1m 29s | — | `success` | 0 |
| 2026-12-20 19:55:12 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:55:12 | 1m 29s | — | `success` | 0 |
| 2026-12-20 19:53:43 | `pypi-packages` | `sync_finished` | 2026-12-20 19:53:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:53:43 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:53:43 | 1m 30s | — | `success` | 0 |
