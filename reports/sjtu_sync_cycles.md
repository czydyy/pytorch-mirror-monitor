# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-18 21:19:01`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`804` 次 ｜ **可用率**：`100.00%`（成功 `804` / 异常 `0`）
- **响应耗时（GitHub Runner 测点）**：P50 `1460.2 ms` ｜ P95 `2893.6 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-18 21:18:32 | `success / 0` | 116 | 1m 6s / 1m 30s / 1m 38s / 24h 37m | 19:xx(40), 20:xx(40), 18:xx(20), 21:xx(13) |
| `pytorch-wheels` | `idle` | 2026-12-18 21:18:32 | `success / 0` | 131 | 1m 6s / 1m 30s / 3h 59m / 4h 41m | 20:xx(43), 19:xx(40), 18:xx(20), 21:xx(13) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-18 21:18:32 | `pypi-packages` | `sync_finished` | 2026-12-18 21:18:32 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:18:32 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:18:32 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:17:02 | `pypi-packages` | `sync_finished` | 2026-12-18 21:17:02 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:17:02 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:17:02 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:15:32 | `pypi-packages` | `sync_finished` | 2026-12-18 21:15:32 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:15:32 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:15:32 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:14:03 | `pypi-packages` | `sync_finished` | 2026-12-18 21:14:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:14:03 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:14:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:12:33 | `pypi-packages` | `sync_finished` | 2026-12-18 21:12:33 | 1m 31s | — | `success` | 0 |
| 2026-12-18 21:12:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:12:33 | 1m 31s | — | `success` | 0 |
| 2026-12-18 21:11:02 | `pypi-packages` | `sync_finished` | 2026-12-18 21:11:02 | 1m 29s | — | `success` | 0 |
| 2026-12-18 21:11:02 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:11:02 | 1m 29s | — | `success` | 0 |
| 2026-12-18 21:09:33 | `pypi-packages` | `sync_finished` | 2026-12-18 21:09:32 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:09:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:09:32 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:08:02 | `pypi-packages` | `sync_finished` | 2026-12-18 21:08:02 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:08:02 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:08:02 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:06:32 | `pypi-packages` | `sync_finished` | 2026-12-18 21:06:32 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:06:32 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:06:32 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:05:02 | `pypi-packages` | `sync_finished` | 2026-12-18 21:05:02 | 1m 29s | — | `success` | 0 |
| 2026-12-18 21:05:02 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:05:02 | 1m 29s | — | `success` | 0 |
| 2026-12-18 21:03:33 | `pypi-packages` | `sync_finished` | 2026-12-18 21:03:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:03:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:03:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:02:03 | `pypi-packages` | `sync_finished` | 2026-12-18 21:02:03 | 1m 29s | — | `success` | 0 |
| 2026-12-18 21:02:03 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:02:03 | 1m 29s | — | `success` | 0 |
| 2026-12-18 21:00:34 | `pypi-packages` | `sync_finished` | 2026-12-18 21:00:34 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:00:34 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:00:34 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:59:04 | `pypi-packages` | `sync_finished` | 2026-12-18 20:59:04 | 1m 31s | — | `success` | 0 |
| 2026-12-18 20:59:04 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:59:04 | 1m 31s | — | `success` | 0 |
| 2026-12-18 20:57:33 | `pypi-packages` | `sync_finished` | 2026-12-18 20:57:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:57:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:57:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:56:03 | `pypi-packages` | `sync_finished` | 2026-12-18 20:56:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:56:03 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:56:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:54:33 | `pypi-packages` | `sync_finished` | 2026-12-18 20:54:33 | 1m 28s | — | `success` | 0 |
| 2026-12-18 20:54:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:54:33 | 1m 28s | — | `success` | 0 |
| 2026-12-18 20:53:05 | `pypi-packages` | `sync_finished` | 2026-12-18 20:53:05 | 1m 33s | — | `success` | 0 |
| 2026-12-18 20:53:05 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:53:05 | 1m 33s | — | `success` | 0 |
| 2026-12-18 20:51:33 | `pypi-packages` | `sync_finished` | 2026-12-18 20:51:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:51:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:51:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:50:03 | `pypi-packages` | `sync_finished` | 2026-12-18 20:50:03 | 1m 29s | — | `success` | 0 |
| 2026-12-18 20:50:03 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:50:03 | 1m 29s | — | `success` | 0 |
| 2026-12-18 20:48:34 | `pypi-packages` | `sync_finished` | 2026-12-18 20:48:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:48:34 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:48:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:47:04 | `pypi-packages` | `sync_finished` | 2026-12-18 20:47:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:47:04 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:47:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:45:34 | `pypi-packages` | `sync_finished` | 2026-12-18 20:45:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:45:34 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:45:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:44:04 | `pypi-packages` | `sync_finished` | 2026-12-18 20:44:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:44:04 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:44:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:42:33 | `pypi-packages` | `sync_finished` | 2026-12-18 20:42:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:42:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:42:33 | 1m 30s | — | `success` | 0 |
