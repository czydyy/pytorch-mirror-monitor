# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-18 22:48:59`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`822` 次 ｜ **可用率**：`100.00%`（成功 `822` / 异常 `0`）
- **响应耗时（GitHub Runner 测点）**：P50 `1474.1 ms` ｜ P95 `3339.6 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-18 22:48:30 | `success / 0` | 176 | 1m 6s / 1m 30s / 1m 35s / 24h 37m | 19:xx(40), 20:xx(40), 21:xx(40), 22:xx(33) |
| `pytorch-wheels` | `idle` | 2026-12-18 22:48:30 | `success / 0` | 191 | 1m 6s / 1m 30s / 3h 58m / 4h 41m | 20:xx(43), 19:xx(40), 21:xx(40), 22:xx(33) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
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
| 2026-12-18 22:41:00 | `pypi-packages` | `sync_finished` | 2026-12-18 22:41:00 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:41:00 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:41:00 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:39:30 | `pypi-packages` | `sync_finished` | 2026-12-18 22:39:30 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:39:30 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:39:30 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:38:01 | `pypi-packages` | `sync_finished` | 2026-12-18 22:38:01 | 1m 31s | — | `success` | 0 |
| 2026-12-18 22:38:01 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:38:01 | 1m 31s | — | `success` | 0 |
| 2026-12-18 22:36:30 | `pypi-packages` | `sync_finished` | 2026-12-18 22:36:30 | 1m 29s | — | `success` | 0 |
| 2026-12-18 22:36:30 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:36:30 | 1m 29s | — | `success` | 0 |
| 2026-12-18 22:35:01 | `pypi-packages` | `sync_finished` | 2026-12-18 22:35:01 | 1m 23s | — | `success` | 0 |
| 2026-12-18 22:35:01 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:35:01 | 1m 23s | — | `success` | 0 |
| 2026-12-18 22:33:37 | `pypi-packages` | `sync_finished` | 2026-12-18 22:33:37 | 1m 29s | — | `success` | 0 |
| 2026-12-18 22:33:37 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:33:37 | 1m 29s | — | `success` | 0 |
| 2026-12-18 22:32:08 | `pypi-packages` | `sync_finished` | 2026-12-18 22:32:08 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:32:08 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:32:08 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:30:38 | `pypi-packages` | `sync_finished` | 2026-12-18 22:30:38 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:30:38 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:30:38 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:29:08 | `pypi-packages` | `sync_finished` | 2026-12-18 22:29:08 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:29:08 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:29:08 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:27:38 | `pypi-packages` | `sync_finished` | 2026-12-18 22:27:38 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:27:38 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:27:38 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:26:08 | `pypi-packages` | `sync_finished` | 2026-12-18 22:26:08 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:26:08 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:26:08 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:24:38 | `pypi-packages` | `sync_finished` | 2026-12-18 22:24:38 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:24:38 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:24:38 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:23:08 | `pypi-packages` | `sync_finished` | 2026-12-18 22:23:07 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:23:08 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:23:07 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:21:38 | `pypi-packages` | `sync_finished` | 2026-12-18 22:21:37 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:21:38 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:21:37 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:20:07 | `pypi-packages` | `sync_finished` | 2026-12-18 22:20:07 | 1m 36s | — | `success` | 0 |
| 2026-12-18 22:20:07 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:20:07 | 1m 36s | — | `success` | 0 |
| 2026-12-18 22:18:31 | `pypi-packages` | `sync_finished` | 2026-12-18 22:18:31 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:18:31 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:18:31 | 1m 30s | — | `success` | 0 |
| 2026-12-18 22:17:01 | `pypi-packages` | `sync_finished` | 2026-12-18 22:17:01 | 1m 29s | — | `success` | 0 |
| 2026-12-18 22:17:01 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:17:01 | 1m 29s | — | `success` | 0 |
| 2026-12-18 22:15:32 | `pypi-packages` | `sync_finished` | 2026-12-18 22:15:32 | 1m 31s | — | `success` | 0 |
| 2026-12-18 22:15:32 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:15:32 | 1m 31s | — | `success` | 0 |
| 2026-12-18 22:14:01 | `pypi-packages` | `sync_finished` | 2026-12-18 22:14:01 | 1m 31s | — | `success` | 0 |
| 2026-12-18 22:14:01 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:14:01 | 1m 31s | — | `success` | 0 |
| 2026-12-18 22:12:31 | `pypi-packages` | `sync_finished` | 2026-12-18 22:12:30 | 1m 29s | — | `success` | 0 |
| 2026-12-18 22:12:31 | `pytorch-wheels` | `sync_finished` | 2026-12-18 22:12:30 | 1m 29s | — | `success` | 0 |
