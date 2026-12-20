# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 22:23:59`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1395` 次 ｜ **可用率**：`99.93%`（成功 `1394` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2129.0 ms` ｜ P95 `4333.7 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 22:23:30 | `success / 0` | 2086 | 39s / 1m 30s / 1m 31s / 24h 37m | 19:xx(122), 20:xx(122), 21:xx(121), 18:xx(101) |
| `pytorch-wheels` | `idle` | 2026-12-20 22:23:30 | `success / 0` | 2101 | 39s / 1m 30s / 1m 31s / 4h 41m | 20:xx(125), 19:xx(122), 21:xx(121), 18:xx(101) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 22:23:30 | `pypi-packages` | `sync_finished` | 2026-12-20 22:23:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:23:30 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:23:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:22:00 | `pypi-packages` | `sync_finished` | 2026-12-20 22:22:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:22:00 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:22:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:20:30 | `pypi-packages` | `sync_finished` | 2026-12-20 22:20:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:20:30 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:20:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:19:00 | `pypi-packages` | `sync_finished` | 2026-12-20 22:19:00 | 1m 31s | — | `success` | 0 |
| 2026-12-20 22:19:00 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:19:00 | 1m 31s | — | `success` | 0 |
| 2026-12-20 22:17:29 | `pypi-packages` | `sync_finished` | 2026-12-20 22:17:29 | 1m 29s | — | `success` | 0 |
| 2026-12-20 22:17:29 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:17:29 | 1m 29s | — | `success` | 0 |
| 2026-12-20 22:16:00 | `pypi-packages` | `sync_finished` | 2026-12-20 22:16:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:16:00 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:16:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:14:30 | `pypi-packages` | `sync_finished` | 2026-12-20 22:14:30 | 1m 31s | — | `success` | 0 |
| 2026-12-20 22:14:30 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:14:30 | 1m 31s | — | `success` | 0 |
| 2026-12-20 22:12:59 | `pypi-packages` | `sync_finished` | 2026-12-20 22:12:59 | 1m 29s | — | `success` | 0 |
| 2026-12-20 22:12:59 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:12:59 | 1m 29s | — | `success` | 0 |
| 2026-12-20 22:11:30 | `pypi-packages` | `sync_finished` | 2026-12-20 22:11:30 | 1m 29s | — | `success` | 0 |
| 2026-12-20 22:11:30 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:11:30 | 1m 29s | — | `success` | 0 |
| 2026-12-20 22:10:01 | `pypi-packages` | `sync_finished` | 2026-12-20 22:10:00 | 50s | — | `success` | 0 |
| 2026-12-20 22:10:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:10:00 | 50s | — | `success` | 0 |
| 2026-12-20 22:09:10 | `pypi-packages` | `sync_finished` | 2026-12-20 22:09:10 | 1m 31s | — | `success` | 0 |
| 2026-12-20 22:09:10 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:09:10 | 1m 31s | — | `success` | 0 |
| 2026-12-20 22:07:39 | `pypi-packages` | `sync_finished` | 2026-12-20 22:07:39 | 1m 29s | — | `success` | 0 |
| 2026-12-20 22:07:39 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:07:39 | 1m 29s | — | `success` | 0 |
| 2026-12-20 22:06:10 | `pypi-packages` | `sync_finished` | 2026-12-20 22:06:10 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:06:10 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:06:10 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:04:40 | `pypi-packages` | `sync_finished` | 2026-12-20 22:04:40 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:04:40 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:04:40 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:03:10 | `pypi-packages` | `sync_finished` | 2026-12-20 22:03:10 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:03:10 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:03:10 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:01:40 | `pypi-packages` | `sync_finished` | 2026-12-20 22:01:40 | 1m 31s | — | `success` | 0 |
| 2026-12-20 22:01:40 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:01:40 | 1m 31s | — | `success` | 0 |
| 2026-12-20 22:00:09 | `pypi-packages` | `sync_finished` | 2026-12-20 22:00:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:00:09 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:00:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:58:39 | `pypi-packages` | `sync_finished` | 2026-12-20 21:58:39 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:58:39 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:58:39 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:57:09 | `pypi-packages` | `sync_finished` | 2026-12-20 21:57:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:57:09 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:57:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:55:40 | `pypi-packages` | `sync_finished` | 2026-12-20 21:55:39 | 51s | — | `success` | 0 |
| 2026-12-20 21:55:40 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:55:39 | 51s | — | `success` | 0 |
| 2026-12-20 21:54:48 | `pypi-packages` | `sync_finished` | 2026-12-20 21:54:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:54:48 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:54:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:53:18 | `pypi-packages` | `sync_finished` | 2026-12-20 21:53:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:53:18 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:53:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:51:48 | `pypi-packages` | `sync_finished` | 2026-12-20 21:51:48 | 1m 31s | — | `success` | 0 |
| 2026-12-20 21:51:48 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:51:48 | 1m 31s | — | `success` | 0 |
| 2026-12-20 21:50:17 | `pypi-packages` | `sync_finished` | 2026-12-20 21:50:17 | 1m 29s | — | `success` | 0 |
| 2026-12-20 21:50:17 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:50:17 | 1m 29s | — | `success` | 0 |
| 2026-12-20 21:48:48 | `pypi-packages` | `sync_finished` | 2026-12-20 21:48:48 | 1m 31s | — | `success` | 0 |
| 2026-12-20 21:48:48 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:48:48 | 1m 31s | — | `success` | 0 |
