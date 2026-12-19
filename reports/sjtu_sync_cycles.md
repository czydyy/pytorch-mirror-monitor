# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 22:19:03`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1107` 次 ｜ **可用率**：`99.91%`（成功 `1106` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1945.8 ms` ｜ P95 `4306.2 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 22:18:35 | `success / 0` | 1126 | 39s / 1m 30s / 1m 31s / 24h 37m | 19:xx(80), 20:xx(80), 21:xx(80), 18:xx(60) |
| `pytorch-wheels` | `idle` | 2026-12-19 22:18:35 | `success / 0` | 1141 | 39s / 1m 30s / 1m 31s / 4h 41m | 20:xx(83), 19:xx(80), 21:xx(80), 18:xx(60) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 22:18:35 | `pypi-packages` | `sync_finished` | 2026-12-19 22:18:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:18:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:18:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:17:05 | `pypi-packages` | `sync_finished` | 2026-12-19 22:17:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:17:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:17:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:15:35 | `pypi-packages` | `sync_finished` | 2026-12-19 22:15:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 22:15:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:15:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 22:14:04 | `pypi-packages` | `sync_finished` | 2026-12-19 22:14:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:14:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:14:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:12:35 | `pypi-packages` | `sync_finished` | 2026-12-19 22:12:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:12:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:12:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:11:05 | `pypi-packages` | `sync_finished` | 2026-12-19 22:11:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:11:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:11:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:09:35 | `pypi-packages` | `sync_finished` | 2026-12-19 22:09:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:09:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:09:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:08:05 | `pypi-packages` | `sync_finished` | 2026-12-19 22:08:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:08:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:08:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:06:35 | `pypi-packages` | `sync_finished` | 2026-12-19 22:06:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:06:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:06:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:05:05 | `pypi-packages` | `sync_finished` | 2026-12-19 22:05:04 | 1m 15s | — | `success` | 0 |
| 2026-12-19 22:05:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:05:04 | 1m 15s | — | `success` | 0 |
| 2026-12-19 22:03:49 | `pypi-packages` | `sync_finished` | 2026-12-19 22:03:49 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:03:49 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:03:49 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:02:19 | `pypi-packages` | `sync_finished` | 2026-12-19 22:02:19 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:02:19 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:02:19 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:00:49 | `pypi-packages` | `sync_finished` | 2026-12-19 22:00:49 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:00:49 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:00:49 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:59:19 | `pypi-packages` | `sync_finished` | 2026-12-19 21:59:19 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:59:19 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:59:19 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:57:49 | `pypi-packages` | `sync_finished` | 2026-12-19 21:57:49 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:57:49 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:57:49 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:56:19 | `pypi-packages` | `sync_finished` | 2026-12-19 21:56:18 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:56:19 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:56:18 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:54:48 | `pypi-packages` | `sync_finished` | 2026-12-19 21:54:48 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:54:48 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:54:48 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:53:18 | `pypi-packages` | `sync_finished` | 2026-12-19 21:53:18 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:53:18 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:53:18 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:51:48 | `pypi-packages` | `sync_finished` | 2026-12-19 21:51:48 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:51:48 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:51:48 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:50:19 | `pypi-packages` | `sync_finished` | 2026-12-19 21:50:19 | 1m 45s | — | `success` | 0 |
| 2026-12-19 21:50:19 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:50:19 | 1m 45s | — | `success` | 0 |
| 2026-12-19 21:48:34 | `pypi-packages` | `sync_finished` | 2026-12-19 21:48:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:48:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:48:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:47:04 | `pypi-packages` | `sync_finished` | 2026-12-19 21:47:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:47:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:47:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:45:34 | `pypi-packages` | `sync_finished` | 2026-12-19 21:45:34 | 1m 31s | — | `success` | 0 |
| 2026-12-19 21:45:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:45:34 | 1m 31s | — | `success` | 0 |
| 2026-12-19 21:44:03 | `pypi-packages` | `sync_finished` | 2026-12-19 21:44:03 | 1m 29s | — | `success` | 0 |
| 2026-12-19 21:44:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:44:03 | 1m 29s | — | `success` | 0 |
| 2026-12-19 21:42:34 | `pypi-packages` | `sync_finished` | 2026-12-19 21:42:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:42:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:42:34 | 1m 30s | — | `success` | 0 |
