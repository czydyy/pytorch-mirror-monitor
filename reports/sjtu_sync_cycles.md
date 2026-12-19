# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 08:22:29`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`936` 次 ｜ **可用率**：`99.89%`（成功 `935` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1664.9 ms` ｜ P95 `3903.9 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 08:22:01 | `success / 0` | 556 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 23:xx(41), 00:xx(41) |
| `pytorch-wheels` | `idle` | 2026-12-19 08:22:01 | `success / 0` | 571 | 39s / 1m 30s / 1m 42s / 4h 41m | 00:xx(44), 20:xx(43), 01:xx(42), 02:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 08:22:02 | `pypi-packages` | `sync_finished` | 2026-12-19 08:22:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:22:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:22:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:20:32 | `pypi-packages` | `sync_finished` | 2026-12-19 08:20:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:20:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:20:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:19:02 | `pypi-packages` | `sync_finished` | 2026-12-19 08:19:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:19:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:19:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:17:31 | `pypi-packages` | `sync_finished` | 2026-12-19 08:17:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:17:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:17:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:16:01 | `pypi-packages` | `sync_finished` | 2026-12-19 08:16:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:16:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:16:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:14:31 | `pypi-packages` | `sync_finished` | 2026-12-19 08:14:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:14:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:14:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:13:01 | `pypi-packages` | `sync_finished` | 2026-12-19 08:13:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:13:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:13:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 08:11:31 | `pypi-packages` | `sync_finished` | 2026-12-19 08:11:31 | 1m 31s | — | `success` | 0 |
| 2026-12-19 08:11:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:11:31 | 1m 31s | — | `success` | 0 |
| 2026-12-19 08:10:00 | `pypi-packages` | `sync_finished` | 2026-12-19 08:10:00 | 1m 29s | — | `success` | 0 |
| 2026-12-19 08:10:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:10:00 | 1m 29s | — | `success` | 0 |
| 2026-12-19 08:08:31 | `pypi-packages` | `sync_finished` | 2026-12-19 08:08:31 | 5m 54s | — | `success` | 0 |
| 2026-12-19 08:08:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 08:08:31 | 5m 54s | — | `success` | 0 |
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
