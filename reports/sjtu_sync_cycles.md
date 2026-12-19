# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 20:04:04`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1080` 次 ｜ **可用率**：`99.91%`（成功 `1079` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1928.5 ms` ｜ P95 `4260.1 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 20:03:35 | `success / 0` | 1036 | 39s / 1m 30s / 1m 31s / 24h 37m | 19:xx(80), 18:xx(60), 14:xx(44), 15:xx(43) |
| `pytorch-wheels` | `idle` | 2026-12-19 20:03:35 | `success / 0` | 1051 | 39s / 1m 30s / 1m 31s / 4h 41m | 19:xx(80), 18:xx(60), 20:xx(46), 16:xx(45) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 20:03:35 | `pypi-packages` | `sync_finished` | 2026-12-19 20:03:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:03:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:03:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:02:05 | `pypi-packages` | `sync_finished` | 2026-12-19 20:02:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:02:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:02:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:00:35 | `pypi-packages` | `sync_finished` | 2026-12-19 20:00:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:00:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:00:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:59:05 | `pypi-packages` | `sync_finished` | 2026-12-19 19:59:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:59:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:59:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:57:34 | `pypi-packages` | `sync_finished` | 2026-12-19 19:57:34 | 1m 29s | — | `success` | 0 |
| 2026-12-19 19:57:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:57:34 | 1m 29s | — | `success` | 0 |
| 2026-12-19 19:56:06 | `pypi-packages` | `sync_finished` | 2026-12-19 19:56:05 | 1m 31s | — | `success` | 0 |
| 2026-12-19 19:56:06 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:56:05 | 1m 31s | — | `success` | 0 |
| 2026-12-19 19:54:35 | `pypi-packages` | `sync_finished` | 2026-12-19 19:54:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:54:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:54:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:53:04 | `pypi-packages` | `sync_finished` | 2026-12-19 19:53:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 19:53:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:53:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 19:51:36 | `pypi-packages` | `sync_finished` | 2026-12-19 19:51:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 19:51:36 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:51:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 19:50:04 | `pypi-packages` | `sync_finished` | 2026-12-19 19:50:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:50:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:50:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:48:34 | `pypi-packages` | `sync_finished` | 2026-12-19 19:48:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:48:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:48:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:47:04 | `pypi-packages` | `sync_finished` | 2026-12-19 19:47:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:47:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:47:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:45:34 | `pypi-packages` | `sync_finished` | 2026-12-19 19:45:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:45:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:45:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:44:04 | `pypi-packages` | `sync_finished` | 2026-12-19 19:44:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:44:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:44:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:42:34 | `pypi-packages` | `sync_finished` | 2026-12-19 19:42:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:42:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:42:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:41:04 | `pypi-packages` | `sync_finished` | 2026-12-19 19:41:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:41:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:41:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:39:34 | `pypi-packages` | `sync_finished` | 2026-12-19 19:39:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:39:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:39:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:38:04 | `pypi-packages` | `sync_finished` | 2026-12-19 19:38:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:38:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:38:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:36:34 | `pypi-packages` | `sync_finished` | 2026-12-19 19:36:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:36:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:36:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:35:04 | `pypi-packages` | `sync_finished` | 2026-12-19 19:35:04 | 1m 32s | — | `success` | 0 |
| 2026-12-19 19:35:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:35:04 | 1m 32s | — | `success` | 0 |
| 2026-12-19 19:33:32 | `pypi-packages` | `sync_finished` | 2026-12-19 19:33:32 | 1m 31s | — | `success` | 0 |
| 2026-12-19 19:33:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:33:32 | 1m 31s | — | `success` | 0 |
| 2026-12-19 19:32:01 | `pypi-packages` | `sync_finished` | 2026-12-19 19:32:01 | 1m 29s | — | `success` | 0 |
| 2026-12-19 19:32:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:32:01 | 1m 29s | — | `success` | 0 |
| 2026-12-19 19:30:32 | `pypi-packages` | `sync_finished` | 2026-12-19 19:30:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:30:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:30:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:29:02 | `pypi-packages` | `sync_finished` | 2026-12-19 19:29:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:29:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:29:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:27:32 | `pypi-packages` | `sync_finished` | 2026-12-19 19:27:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:27:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:27:32 | 1m 30s | — | `success` | 0 |
