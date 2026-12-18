# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-18 21:49:02`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`810` 次 ｜ **可用率**：`100.00%`（成功 `810` / 异常 `0`）
- **响应耗时（GitHub Runner 测点）**：P50 `1464.8 ms` ｜ P95 `3014.0 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-18 21:48:35 | `success / 0` | 136 | 1m 6s / 1m 30s / 1m 35s / 24h 37m | 19:xx(40), 20:xx(40), 21:xx(33), 18:xx(20) |
| `pytorch-wheels` | `idle` | 2026-12-18 21:48:35 | `success / 0` | 151 | 1m 6s / 1m 30s / 3h 58m / 4h 41m | 20:xx(43), 19:xx(40), 21:xx(33), 18:xx(20) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-18 21:48:35 | `pypi-packages` | `sync_finished` | 2026-12-18 21:48:35 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:48:35 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:48:35 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:47:05 | `pypi-packages` | `sync_finished` | 2026-12-18 21:47:05 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:47:05 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:47:05 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:45:35 | `pypi-packages` | `sync_finished` | 2026-12-18 21:45:35 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:45:35 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:45:35 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:44:05 | `pypi-packages` | `sync_finished` | 2026-12-18 21:44:05 | 1m 31s | — | `success` | 0 |
| 2026-12-18 21:44:05 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:44:05 | 1m 31s | — | `success` | 0 |
| 2026-12-18 21:42:34 | `pypi-packages` | `sync_finished` | 2026-12-18 21:42:34 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:42:34 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:42:34 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:41:03 | `pypi-packages` | `sync_finished` | 2026-12-18 21:41:03 | 1m 29s | — | `success` | 0 |
| 2026-12-18 21:41:03 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:41:03 | 1m 29s | — | `success` | 0 |
| 2026-12-18 21:39:35 | `pypi-packages` | `sync_finished` | 2026-12-18 21:39:34 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:39:35 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:39:34 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:38:04 | `pypi-packages` | `sync_finished` | 2026-12-18 21:38:04 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:38:04 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:38:04 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:36:34 | `pypi-packages` | `sync_finished` | 2026-12-18 21:36:34 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:36:34 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:36:34 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:35:04 | `pypi-packages` | `sync_finished` | 2026-12-18 21:35:04 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:35:04 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:35:04 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:33:34 | `pypi-packages` | `sync_finished` | 2026-12-18 21:33:34 | 1m 29s | — | `success` | 0 |
| 2026-12-18 21:33:34 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:33:34 | 1m 29s | — | `success` | 0 |
| 2026-12-18 21:32:05 | `pypi-packages` | `sync_finished` | 2026-12-18 21:32:05 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:32:05 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:32:05 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:30:35 | `pypi-packages` | `sync_finished` | 2026-12-18 21:30:35 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:30:35 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:30:35 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:29:05 | `pypi-packages` | `sync_finished` | 2026-12-18 21:29:05 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:29:05 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:29:05 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:27:35 | `pypi-packages` | `sync_finished` | 2026-12-18 21:27:35 | 1m 31s | — | `success` | 0 |
| 2026-12-18 21:27:35 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:27:35 | 1m 31s | — | `success` | 0 |
| 2026-12-18 21:26:04 | `pypi-packages` | `sync_finished` | 2026-12-18 21:26:04 | 1m 29s | — | `success` | 0 |
| 2026-12-18 21:26:04 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:26:04 | 1m 29s | — | `success` | 0 |
| 2026-12-18 21:24:35 | `pypi-packages` | `sync_finished` | 2026-12-18 21:24:35 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:24:35 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:24:35 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:23:05 | `pypi-packages` | `sync_finished` | 2026-12-18 21:23:05 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:23:05 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:23:05 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:21:35 | `pypi-packages` | `sync_finished` | 2026-12-18 21:21:35 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:21:35 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:21:35 | 1m 30s | — | `success` | 0 |
| 2026-12-18 21:20:05 | `pypi-packages` | `sync_finished` | 2026-12-18 21:20:05 | 1m 33s | — | `success` | 0 |
| 2026-12-18 21:20:05 | `pytorch-wheels` | `sync_finished` | 2026-12-18 21:20:05 | 1m 33s | — | `success` | 0 |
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
