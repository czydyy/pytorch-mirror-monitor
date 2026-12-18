# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-18 20:04:25`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`789` 次 ｜ **可用率**：`100.00%`（成功 `789` / 异常 `0`）
- **响应耗时（GitHub Runner 测点）**：P50 `1435.7 ms` ｜ P95 `2628.2 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-18 20:03:55 | `success / 0` | 66 | 1m 6s / 1m 30s / 1h 43m / 24h 37m | 19:xx(40), 18:xx(20), 20:xx(3), 14:xx(2) |
| `pytorch-wheels` | `idle` | 2026-12-18 20:03:55 | `success / 0` | 81 | 1m 6s / 1m 30s / 4h 3m / 4h 41m | 19:xx(40), 18:xx(20), 20:xx(6), 16:xx(4) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-18 20:03:55 | `pypi-packages` | `sync_finished` | 2026-12-18 20:03:55 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:03:55 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:03:55 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:02:25 | `pypi-packages` | `sync_finished` | 2026-12-18 20:02:25 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:02:25 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:02:25 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:00:56 | `pypi-packages` | `sync_finished` | 2026-12-18 20:00:55 | 1m 31s | — | `success` | 0 |
| 2026-12-18 20:00:56 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:00:55 | 1m 31s | — | `success` | 0 |
| 2026-12-18 19:59:25 | `pypi-packages` | `sync_finished` | 2026-12-18 19:59:25 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:59:25 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:59:25 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:57:55 | `pypi-packages` | `sync_finished` | 2026-12-18 19:57:55 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:57:55 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:57:55 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:56:25 | `pypi-packages` | `sync_finished` | 2026-12-18 19:56:25 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:56:25 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:56:25 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:54:55 | `pypi-packages` | `sync_finished` | 2026-12-18 19:54:55 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:54:55 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:54:55 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:53:25 | `pypi-packages` | `sync_finished` | 2026-12-18 19:53:25 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:53:25 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:53:25 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:51:55 | `pypi-packages` | `sync_finished` | 2026-12-18 19:51:55 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:51:55 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:51:55 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:50:25 | `pypi-packages` | `sync_finished` | 2026-12-18 19:50:25 | 1m 35s | — | `success` | 0 |
| 2026-12-18 19:50:25 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:50:25 | 1m 35s | — | `success` | 0 |
| 2026-12-18 19:48:50 | `pypi-packages` | `sync_finished` | 2026-12-18 19:48:50 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:48:50 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:48:50 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:47:20 | `pypi-packages` | `sync_finished` | 2026-12-18 19:47:20 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:47:20 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:47:20 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:45:50 | `pypi-packages` | `sync_finished` | 2026-12-18 19:45:50 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:45:50 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:45:50 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:44:20 | `pypi-packages` | `sync_finished` | 2026-12-18 19:44:20 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:44:20 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:44:20 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:42:50 | `pypi-packages` | `sync_finished` | 2026-12-18 19:42:50 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:42:50 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:42:50 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:41:20 | `pypi-packages` | `sync_finished` | 2026-12-18 19:41:20 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:41:20 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:41:20 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:39:50 | `pypi-packages` | `sync_finished` | 2026-12-18 19:39:50 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:39:50 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:39:50 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:38:20 | `pypi-packages` | `sync_finished` | 2026-12-18 19:38:19 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:38:20 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:38:19 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:36:49 | `pypi-packages` | `sync_finished` | 2026-12-18 19:36:49 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:36:49 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:36:49 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:35:20 | `pypi-packages` | `sync_finished` | 2026-12-18 19:35:20 | 1m 46s | — | `success` | 0 |
| 2026-12-18 19:35:20 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:35:20 | 1m 46s | — | `success` | 0 |
| 2026-12-18 19:33:33 | `pypi-packages` | `sync_finished` | 2026-12-18 19:33:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:33:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:33:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:32:03 | `pypi-packages` | `sync_finished` | 2026-12-18 19:32:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:32:03 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:32:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:30:33 | `pypi-packages` | `sync_finished` | 2026-12-18 19:30:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:30:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:30:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:29:03 | `pypi-packages` | `sync_finished` | 2026-12-18 19:29:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:29:03 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:29:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:27:33 | `pypi-packages` | `sync_finished` | 2026-12-18 19:27:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:27:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:27:33 | 1m 30s | — | `success` | 0 |
