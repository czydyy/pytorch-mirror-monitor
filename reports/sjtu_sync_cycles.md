# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 23:16:57`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1119` 次 ｜ **可用率**：`99.91%`（成功 `1118` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1955.9 ms` ｜ P95 `4322.3 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 23:16:30 | `success / 0` | 1166 | 39s / 1m 30s / 1m 31s / 24h 37m | 22:xx(81), 19:xx(80), 20:xx(80), 21:xx(80) |
| `pytorch-wheels` | `idle` | 2026-12-19 23:16:30 | `success / 0` | 1181 | 39s / 1m 30s / 1m 31s / 4h 41m | 20:xx(83), 22:xx(81), 19:xx(80), 21:xx(80) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 23:16:30 | `pypi-packages` | `sync_finished` | 2026-12-19 23:16:30 | 1m 31s | — | `success` | 0 |
| 2026-12-19 23:16:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:16:30 | 1m 31s | — | `success` | 0 |
| 2026-12-19 23:14:59 | `pypi-packages` | `sync_finished` | 2026-12-19 23:14:59 | 1m 29s | — | `success` | 0 |
| 2026-12-19 23:14:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:14:59 | 1m 29s | — | `success` | 0 |
| 2026-12-19 23:13:30 | `pypi-packages` | `sync_finished` | 2026-12-19 23:13:29 | 1m 31s | — | `success` | 0 |
| 2026-12-19 23:13:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:13:29 | 1m 31s | — | `success` | 0 |
| 2026-12-19 23:11:59 | `pypi-packages` | `sync_finished` | 2026-12-19 23:11:58 | 1m 29s | — | `success` | 0 |
| 2026-12-19 23:11:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:11:58 | 1m 29s | — | `success` | 0 |
| 2026-12-19 23:10:29 | `pypi-packages` | `sync_finished` | 2026-12-19 23:10:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:10:29 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:10:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:08:59 | `pypi-packages` | `sync_finished` | 2026-12-19 23:08:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:08:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:08:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:07:30 | `pypi-packages` | `sync_finished` | 2026-12-19 23:07:29 | 1m 31s | — | `success` | 0 |
| 2026-12-19 23:07:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:07:29 | 1m 31s | — | `success` | 0 |
| 2026-12-19 23:05:59 | `pypi-packages` | `sync_finished` | 2026-12-19 23:05:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:05:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:05:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:04:29 | `pypi-packages` | `sync_finished` | 2026-12-19 23:04:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:04:29 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:04:29 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:02:59 | `pypi-packages` | `sync_finished` | 2026-12-19 23:02:59 | 48s | — | `success` | 0 |
| 2026-12-19 23:02:59 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:02:59 | 48s | — | `success` | 0 |
| 2026-12-19 23:02:11 | `pypi-packages` | `sync_finished` | 2026-12-19 23:02:10 | 1m 31s | — | `success` | 0 |
| 2026-12-19 23:02:11 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:02:10 | 1m 31s | — | `success` | 0 |
| 2026-12-19 23:00:40 | `pypi-packages` | `sync_finished` | 2026-12-19 23:00:40 | 1m 29s | — | `success` | 0 |
| 2026-12-19 23:00:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:00:40 | 1m 29s | — | `success` | 0 |
| 2026-12-19 22:59:10 | `pypi-packages` | `sync_finished` | 2026-12-19 22:59:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:59:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:59:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:57:40 | `pypi-packages` | `sync_finished` | 2026-12-19 22:57:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:57:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:57:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:56:10 | `pypi-packages` | `sync_finished` | 2026-12-19 22:56:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:56:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:56:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:54:40 | `pypi-packages` | `sync_finished` | 2026-12-19 22:54:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:54:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:54:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:53:10 | `pypi-packages` | `sync_finished` | 2026-12-19 22:53:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:53:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:53:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:51:40 | `pypi-packages` | `sync_finished` | 2026-12-19 22:51:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:51:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:51:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:50:10 | `pypi-packages` | `sync_finished` | 2026-12-19 22:50:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:50:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:50:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:48:40 | `pypi-packages` | `sync_finished` | 2026-12-19 22:48:40 | 50s | — | `success` | 0 |
| 2026-12-19 22:48:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:48:40 | 50s | — | `success` | 0 |
| 2026-12-19 22:47:49 | `pypi-packages` | `sync_finished` | 2026-12-19 22:47:49 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:47:49 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:47:49 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:46:19 | `pypi-packages` | `sync_finished` | 2026-12-19 22:46:19 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:46:19 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:46:19 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:44:49 | `pypi-packages` | `sync_finished` | 2026-12-19 22:44:49 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:44:49 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:44:49 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:43:19 | `pypi-packages` | `sync_finished` | 2026-12-19 22:43:19 | 1m 31s | — | `success` | 0 |
| 2026-12-19 22:43:19 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:43:19 | 1m 31s | — | `success` | 0 |
| 2026-12-19 22:41:48 | `pypi-packages` | `sync_finished` | 2026-12-19 22:41:48 | 1m 29s | — | `success` | 0 |
| 2026-12-19 22:41:48 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:41:48 | 1m 29s | — | `success` | 0 |
