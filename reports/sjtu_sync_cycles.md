# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-18 23:19:21`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`828` 次 ｜ **可用率**：`100.00%`（成功 `828` / 异常 `0`）
- **响应耗时（GitHub Runner 测点）**：P50 `1476.9 ms` ｜ P95 `3496.6 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-18 23:18:51 | `success / 0` | 196 | 1m 6s / 1m 30s / 1m 35s / 24h 37m | 19:xx(40), 20:xx(40), 21:xx(40), 22:xx(40) |
| `pytorch-wheels` | `idle` | 2026-12-18 23:18:51 | `success / 0` | 211 | 1m 6s / 1m 30s / 3h 57m / 4h 41m | 20:xx(43), 19:xx(40), 21:xx(40), 22:xx(40) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-18 23:18:51 | `pypi-packages` | `sync_finished` | 2026-12-18 23:18:51 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:18:51 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:18:51 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:17:21 | `pypi-packages` | `sync_finished` | 2026-12-18 23:17:21 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:17:21 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:17:21 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:15:51 | `pypi-packages` | `sync_finished` | 2026-12-18 23:15:51 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:15:51 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:15:51 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:14:21 | `pypi-packages` | `sync_finished` | 2026-12-18 23:14:21 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:14:21 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:14:21 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:12:51 | `pypi-packages` | `sync_finished` | 2026-12-18 23:12:51 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:12:51 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:12:51 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:11:21 | `pypi-packages` | `sync_finished` | 2026-12-18 23:11:21 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:11:21 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:11:21 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:09:51 | `pypi-packages` | `sync_finished` | 2026-12-18 23:09:51 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:09:51 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:09:51 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:08:21 | `pypi-packages` | `sync_finished` | 2026-12-18 23:08:21 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:08:21 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:08:21 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:06:51 | `pypi-packages` | `sync_finished` | 2026-12-18 23:06:51 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:06:51 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:06:51 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:05:21 | `pypi-packages` | `sync_finished` | 2026-12-18 23:05:21 | 1m 48s | — | `success` | 0 |
| 2026-12-18 23:05:21 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:05:21 | 1m 48s | — | `success` | 0 |
| 2026-12-18 23:03:33 | `pypi-packages` | `sync_finished` | 2026-12-18 23:03:33 | 1m 31s | — | `success` | 0 |
| 2026-12-18 23:03:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:03:33 | 1m 31s | — | `success` | 0 |
| 2026-12-18 23:02:02 | `pypi-packages` | `sync_finished` | 2026-12-18 23:02:02 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:02:02 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:02:02 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:00:33 | `pypi-packages` | `sync_finished` | 2026-12-18 23:00:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:00:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:00:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:59:03 | `pypi-packages` | `sync_finished` | 2026-12-18 22:59:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:59:03 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:59:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:57:33 | `pypi-packages` | `sync_finished` | 2026-12-18 22:57:32 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:57:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:57:32 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:56:03 | `pypi-packages` | `sync_finished` | 2026-12-18 22:56:02 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:56:03 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:56:02 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:54:33 | `pypi-packages` | `sync_finished` | 2026-12-18 22:54:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:54:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:54:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:53:02 | `pypi-packages` | `sync_finished` | 2026-12-18 22:53:02 | 1m 29s | — | `success` | 0 |
| 2026-12-18 22:53:02 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:53:02 | 1m 29s | — | `success` | 0 |
| 2026-12-18 22:51:33 | `pypi-packages` | `sync_finished` | 2026-12-18 22:51:33 | 1m 31s | — | `success` | 0 |
| 2026-12-18 22:51:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:51:33 | 1m 31s | — | `success` | 0 |
| 2026-12-18 22:50:02 | `pypi-packages` | `sync_finished` | 2026-12-18 22:50:01 | 1m 31s | — | `success` | 0 |
| 2026-12-18 22:50:02 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:50:01 | 1m 31s | — | `success` | 0 |
| 2026-12-18 22:48:30 | `pypi-packages` | `sync_finished` | 2026-12-18 22:48:30 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:48:30 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:48:30 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:47:01 | `pypi-packages` | `sync_finished` | 2026-12-18 22:47:00 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:47:01 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:47:00 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:45:31 | `pypi-packages` | `sync_finished` | 2026-12-18 22:45:30 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:45:31 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:45:30 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:44:01 | `pypi-packages` | `sync_finished` | 2026-12-18 22:44:01 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:44:01 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:44:01 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:42:30 | `pypi-packages` | `sync_finished` | 2026-12-18 22:42:30 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:42:30 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:42:30 | 1m 30s | — | `success` | 0 |
