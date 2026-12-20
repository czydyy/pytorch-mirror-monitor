# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 16:49:03`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1326` 次 ｜ **可用率**：`99.92%`（成功 `1325` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2064.6 ms` ｜ P95 `4300.3 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 16:48:36 | `success / 0` | 1856 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 13:xx(84), 15:xx(83), 23:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 16:48:36 | `success / 0` | 1871 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 02:xx(84), 13:xx(84), 20:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 16:48:37 | `pypi-packages` | `sync_finished` | 2026-12-20 16:48:36 | 1m 31s | — | `success` | 0 |
| 2026-12-20 16:48:37 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:48:36 | 1m 31s | — | `success` | 0 |
| 2026-12-20 16:47:05 | `pypi-packages` | `sync_finished` | 2026-12-20 16:47:05 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:47:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:47:05 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:45:35 | `pypi-packages` | `sync_finished` | 2026-12-20 16:45:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:45:35 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:45:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:44:05 | `pypi-packages` | `sync_finished` | 2026-12-20 16:44:05 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:44:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:44:05 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:42:35 | `pypi-packages` | `sync_finished` | 2026-12-20 16:42:35 | 1m 31s | — | `success` | 0 |
| 2026-12-20 16:42:35 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:42:35 | 1m 31s | — | `success` | 0 |
| 2026-12-20 16:41:04 | `pypi-packages` | `sync_finished` | 2026-12-20 16:41:04 | 1m 29s | — | `success` | 0 |
| 2026-12-20 16:41:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:41:04 | 1m 29s | — | `success` | 0 |
| 2026-12-20 16:39:35 | `pypi-packages` | `sync_finished` | 2026-12-20 16:39:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:39:35 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:39:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:38:05 | `pypi-packages` | `sync_finished` | 2026-12-20 16:38:05 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:38:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:38:05 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:36:35 | `pypi-packages` | `sync_finished` | 2026-12-20 16:36:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:36:35 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:36:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:35:05 | `pypi-packages` | `sync_finished` | 2026-12-20 16:35:04 | 1m 32s | — | `success` | 0 |
| 2026-12-20 16:35:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:35:04 | 1m 32s | — | `success` | 0 |
| 2026-12-20 16:33:33 | `pypi-packages` | `sync_finished` | 2026-12-20 16:33:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:33:33 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:33:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:32:02 | `pypi-packages` | `sync_finished` | 2026-12-20 16:32:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:32:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:32:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:30:32 | `pypi-packages` | `sync_finished` | 2026-12-20 16:30:32 | 1m 31s | — | `success` | 0 |
| 2026-12-20 16:30:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:30:32 | 1m 31s | — | `success` | 0 |
| 2026-12-20 16:29:01 | `pypi-packages` | `sync_finished` | 2026-12-20 16:29:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:29:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:29:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:27:31 | `pypi-packages` | `sync_finished` | 2026-12-20 16:27:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:27:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:27:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:26:01 | `pypi-packages` | `sync_finished` | 2026-12-20 16:26:01 | 1m 29s | — | `success` | 0 |
| 2026-12-20 16:26:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:26:01 | 1m 29s | — | `success` | 0 |
| 2026-12-20 16:24:32 | `pypi-packages` | `sync_finished` | 2026-12-20 16:24:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:24:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:24:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:23:02 | `pypi-packages` | `sync_finished` | 2026-12-20 16:23:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:23:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:23:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:21:32 | `pypi-packages` | `sync_finished` | 2026-12-20 16:21:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:21:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:21:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:20:02 | `pypi-packages` | `sync_finished` | 2026-12-20 16:20:02 | 1m 27s | — | `success` | 0 |
| 2026-12-20 16:20:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:20:02 | 1m 27s | — | `success` | 0 |
| 2026-12-20 16:18:35 | `pypi-packages` | `sync_finished` | 2026-12-20 16:18:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:18:35 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:18:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:17:05 | `pypi-packages` | `sync_finished` | 2026-12-20 16:17:05 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:17:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:17:05 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:15:35 | `pypi-packages` | `sync_finished` | 2026-12-20 16:15:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:15:35 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:15:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:14:05 | `pypi-packages` | `sync_finished` | 2026-12-20 16:14:05 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:14:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:14:05 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:12:35 | `pypi-packages` | `sync_finished` | 2026-12-20 16:12:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:12:35 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:12:35 | 1m 30s | — | `success` | 0 |
