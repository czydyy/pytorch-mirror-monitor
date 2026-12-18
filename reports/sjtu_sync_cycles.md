# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 01:00:51`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`849` 次 ｜ **可用率**：`100.00%`（成功 `849` / 异常 `0`）
- **响应耗时（GitHub Runner 测点）**：P50 `1510.4 ms` ｜ P95 `3674.3 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 01:00:22 | `success / 0` | 266 | 52s / 1m 30s / 1m 32s / 24h 37m | 23:xx(41), 00:xx(41), 19:xx(40), 20:xx(40) |
| `pytorch-wheels` | `idle` | 2026-12-19 01:00:22 | `success / 0` | 281 | 52s / 1m 30s / 3h 55m / 4h 41m | 00:xx(44), 20:xx(43), 23:xx(41), 19:xx(40) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 01:00:22 | `pypi-packages` | `sync_finished` | 2026-12-19 01:00:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:00:22 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:00:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:58:52 | `pypi-packages` | `sync_finished` | 2026-12-19 00:58:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:58:52 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:58:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:57:22 | `pypi-packages` | `sync_finished` | 2026-12-19 00:57:22 | 1m 29s | — | `success` | 0 |
| 2026-12-19 00:57:22 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:57:22 | 1m 29s | — | `success` | 0 |
| 2026-12-19 00:55:53 | `pypi-packages` | `sync_finished` | 2026-12-19 00:55:53 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:55:53 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:55:53 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:54:23 | `pypi-packages` | `sync_finished` | 2026-12-19 00:54:23 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:54:23 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:54:23 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:52:53 | `pypi-packages` | `sync_finished` | 2026-12-19 00:52:53 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:52:53 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:52:53 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:51:23 | `pypi-packages` | `sync_finished` | 2026-12-19 00:51:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:51:23 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:51:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:49:53 | `pypi-packages` | `sync_finished` | 2026-12-19 00:49:52 | 1m 31s | — | `success` | 0 |
| 2026-12-19 00:49:53 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:49:52 | 1m 31s | — | `success` | 0 |
| 2026-12-19 00:48:22 | `pypi-packages` | `sync_finished` | 2026-12-19 00:48:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:48:22 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:48:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:46:52 | `pypi-packages` | `sync_finished` | 2026-12-19 00:46:52 | 54s | — | `success` | 0 |
| 2026-12-19 00:46:52 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:46:52 | 54s | — | `success` | 0 |
| 2026-12-19 00:45:58 | `pypi-packages` | `sync_finished` | 2026-12-19 00:45:58 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:45:58 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:45:58 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:44:28 | `pypi-packages` | `sync_finished` | 2026-12-19 00:44:28 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:44:28 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:44:28 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:42:58 | `pypi-packages` | `sync_finished` | 2026-12-19 00:42:58 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:42:58 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:42:58 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:41:28 | `pypi-packages` | `sync_finished` | 2026-12-19 00:41:28 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:41:28 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:41:28 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:39:58 | `pypi-packages` | `sync_finished` | 2026-12-19 00:39:58 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:39:58 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:39:58 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:38:28 | `pypi-packages` | `sync_finished` | 2026-12-19 00:38:28 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:38:28 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:38:28 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:36:58 | `pypi-packages` | `sync_finished` | 2026-12-19 00:36:58 | 1m 31s | — | `success` | 0 |
| 2026-12-19 00:36:58 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:36:58 | 1m 31s | — | `success` | 0 |
| 2026-12-19 00:35:27 | `pypi-packages` | `sync_finished` | 2026-12-19 00:35:27 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:35:27 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:35:27 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:33:57 | `pypi-packages` | `sync_finished` | 2026-12-19 00:33:57 | 1m 29s | — | `success` | 0 |
| 2026-12-19 00:33:57 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:33:57 | 1m 29s | — | `success` | 0 |
| 2026-12-19 00:32:28 | `pypi-packages` | `sync_finished` | 2026-12-19 00:32:27 | 52s | — | `success` | 0 |
| 2026-12-19 00:32:28 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:32:27 | 52s | — | `success` | 0 |
| 2026-12-19 00:31:36 | `pypi-packages` | `sync_finished` | 2026-12-19 00:31:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:31:36 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:31:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:30:06 | `pypi-packages` | `sync_finished` | 2026-12-19 00:30:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:30:06 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:30:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:28:36 | `pypi-packages` | `sync_finished` | 2026-12-19 00:28:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:28:36 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:28:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:27:05 | `pypi-packages` | `sync_finished` | 2026-12-19 00:27:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:27:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:27:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:25:35 | `pypi-packages` | `sync_finished` | 2026-12-19 00:25:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:25:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:25:35 | 1m 30s | — | `success` | 0 |
