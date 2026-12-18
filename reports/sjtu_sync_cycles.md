# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-18 23:48:33`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`834` 次 ｜ **可用率**：`100.00%`（成功 `834` / 异常 `0`）
- **响应耗时（GitHub Runner 测点）**：P50 `1487.3 ms` ｜ P95 `3506.4 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-18 23:48:04 | `success / 0` | 216 | 55s / 1m 30s / 1m 33s / 24h 37m | 19:xx(40), 20:xx(40), 21:xx(40), 22:xx(40) |
| `pytorch-wheels` | `idle` | 2026-12-18 23:48:04 | `success / 0` | 231 | 55s / 1m 30s / 3h 56m / 4h 41m | 20:xx(43), 19:xx(40), 21:xx(40), 22:xx(40) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-18 23:48:04 | `pypi-packages` | `sync_finished` | 2026-12-18 23:48:04 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:48:04 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:48:04 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:46:35 | `pypi-packages` | `sync_finished` | 2026-12-18 23:46:35 | 1m 31s | — | `success` | 0 |
| 2026-12-18 23:46:35 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:46:35 | 1m 31s | — | `success` | 0 |
| 2026-12-18 23:45:04 | `pypi-packages` | `sync_finished` | 2026-12-18 23:45:04 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:45:04 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:45:04 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:43:34 | `pypi-packages` | `sync_finished` | 2026-12-18 23:43:34 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:43:34 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:43:34 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:42:05 | `pypi-packages` | `sync_finished` | 2026-12-18 23:42:04 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:42:05 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:42:04 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:40:34 | `pypi-packages` | `sync_finished` | 2026-12-18 23:40:34 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:40:34 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:40:34 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:39:05 | `pypi-packages` | `sync_finished` | 2026-12-18 23:39:04 | 1m 31s | — | `success` | 0 |
| 2026-12-18 23:39:05 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:39:04 | 1m 31s | — | `success` | 0 |
| 2026-12-18 23:37:33 | `pypi-packages` | `sync_finished` | 2026-12-18 23:37:33 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:37:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:37:33 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:36:05 | `pypi-packages` | `sync_finished` | 2026-12-18 23:36:04 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:36:05 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:36:04 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:34:35 | `pypi-packages` | `sync_finished` | 2026-12-18 23:34:34 | 55s | — | `success` | 0 |
| 2026-12-18 23:34:35 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:34:34 | 55s | — | `success` | 0 |
| 2026-12-18 23:33:39 | `pypi-packages` | `sync_finished` | 2026-12-18 23:33:39 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:33:39 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:33:39 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:32:10 | `pypi-packages` | `sync_finished` | 2026-12-18 23:32:10 | 1m 31s | — | `success` | 0 |
| 2026-12-18 23:32:10 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:32:10 | 1m 31s | — | `success` | 0 |
| 2026-12-18 23:30:39 | `pypi-packages` | `sync_finished` | 2026-12-18 23:30:39 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:30:39 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:30:39 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:29:10 | `pypi-packages` | `sync_finished` | 2026-12-18 23:29:10 | 1m 31s | — | `success` | 0 |
| 2026-12-18 23:29:10 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:29:10 | 1m 31s | — | `success` | 0 |
| 2026-12-18 23:27:39 | `pypi-packages` | `sync_finished` | 2026-12-18 23:27:39 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:27:39 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:27:39 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:26:09 | `pypi-packages` | `sync_finished` | 2026-12-18 23:26:09 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:26:09 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:26:09 | 1m 29s | — | `success` | 0 |
| 2026-12-18 23:24:40 | `pypi-packages` | `sync_finished` | 2026-12-18 23:24:40 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:24:40 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:24:40 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:23:09 | `pypi-packages` | `sync_finished` | 2026-12-18 23:23:09 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:23:09 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:23:09 | 1m 30s | — | `success` | 0 |
| 2026-12-18 23:21:39 | `pypi-packages` | `sync_finished` | 2026-12-18 23:21:39 | 1m 31s | — | `success` | 0 |
| 2026-12-18 23:21:39 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:21:39 | 1m 31s | — | `success` | 0 |
| 2026-12-18 23:20:09 | `pypi-packages` | `sync_finished` | 2026-12-18 23:20:09 | 1m 17s | — | `success` | 0 |
| 2026-12-18 23:20:09 | `pytorch-wheels` | `sync_finished` | 2026-12-18 23:20:09 | 1m 17s | — | `success` | 0 |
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
