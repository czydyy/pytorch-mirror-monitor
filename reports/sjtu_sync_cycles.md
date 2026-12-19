# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 08:03:05`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`933` 次 ｜ **可用率**：`99.89%`（成功 `932` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1650.3 ms` ｜ P95 `3906.6 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 08:02:37 | `success / 0` | 546 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 23:xx(41), 00:xx(41) |
| `pytorch-wheels` | `idle` | 2026-12-19 08:02:37 | `success / 0` | 561 | 39s / 1m 30s / 1m 41s / 4h 41m | 00:xx(44), 20:xx(43), 01:xx(42), 02:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 08:02:37 | `pypi-packages` | `sync_finished` | 2026-12-19 08:02:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:02:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:02:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:01:07 | `pypi-packages` | `sync_finished` | 2026-12-19 08:01:07 | 1m 31s | — | `success` | 0 |
| 2026-12-19 08:01:07 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:01:07 | 1m 31s | — | `success` | 0 |
| 2026-12-19 07:59:36 | `pypi-packages` | `sync_finished` | 2026-12-19 07:59:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:59:36 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:59:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:58:06 | `pypi-packages` | `sync_finished` | 2026-12-19 07:58:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:58:06 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:58:06 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:56:36 | `pypi-packages` | `sync_finished` | 2026-12-19 07:56:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:56:36 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:56:36 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:55:06 | `pypi-packages` | `sync_finished` | 2026-12-19 07:55:06 | 1m 29s | — | `success` | 0 |
| 2026-12-19 07:55:06 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:55:06 | 1m 29s | — | `success` | 0 |
| 2026-12-19 07:53:37 | `pypi-packages` | `sync_finished` | 2026-12-19 07:53:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:53:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:53:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:52:07 | `pypi-packages` | `sync_finished` | 2026-12-19 07:52:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:52:07 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:52:07 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:50:37 | `pypi-packages` | `sync_finished` | 2026-12-19 07:50:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:50:37 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:50:37 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:49:07 | `pypi-packages` | `sync_finished` | 2026-12-19 07:49:07 | 51s | — | `success` | 0 |
| 2026-12-19 07:49:07 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:49:07 | 51s | — | `success` | 0 |
| 2026-12-19 07:48:16 | `pypi-packages` | `sync_finished` | 2026-12-19 07:48:16 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:48:16 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:48:16 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:46:46 | `pypi-packages` | `sync_finished` | 2026-12-19 07:46:46 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:46:46 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:46:46 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:45:16 | `pypi-packages` | `sync_finished` | 2026-12-19 07:45:15 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:45:16 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:45:15 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:43:46 | `pypi-packages` | `sync_finished` | 2026-12-19 07:43:45 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:43:46 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:43:45 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:42:15 | `pypi-packages` | `sync_finished` | 2026-12-19 07:42:15 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:42:15 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:42:15 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:40:45 | `pypi-packages` | `sync_finished` | 2026-12-19 07:40:45 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:40:45 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:40:45 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:39:15 | `pypi-packages` | `sync_finished` | 2026-12-19 07:39:15 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:39:15 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:39:15 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:37:45 | `pypi-packages` | `sync_finished` | 2026-12-19 07:37:45 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:37:45 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:37:45 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:36:15 | `pypi-packages` | `sync_finished` | 2026-12-19 07:36:15 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:36:15 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:36:15 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:34:45 | `pypi-packages` | `sync_finished` | 2026-12-19 07:34:45 | 51s | — | `success` | 0 |
| 2026-12-19 07:34:45 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:34:45 | 51s | — | `success` | 0 |
| 2026-12-19 07:33:54 | `pypi-packages` | `sync_finished` | 2026-12-19 07:33:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:33:54 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:33:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:32:24 | `pypi-packages` | `sync_finished` | 2026-12-19 07:32:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:32:24 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:32:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:30:54 | `pypi-packages` | `sync_finished` | 2026-12-19 07:30:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:30:54 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:30:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:29:24 | `pypi-packages` | `sync_finished` | 2026-12-19 07:29:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:29:24 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:29:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:27:54 | `pypi-packages` | `sync_finished` | 2026-12-19 07:27:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 07:27:54 | `pytorch-wheels` | `sync_finished` | 2026-12-19 07:27:54 | 1m 30s | — | `success` | 0 |
