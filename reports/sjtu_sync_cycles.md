# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 01:26:41`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1146` 次 ｜ **可用率**：`99.91%`（成功 `1145` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1966.3 ms` ｜ P95 `4310.9 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 01:26:12 | `success / 0` | 1256 | 39s / 1m 30s / 1m 31s / 24h 37m | 23:xx(83), 00:xx(83), 22:xx(81), 19:xx(80) |
| `pytorch-wheels` | `idle` | 2026-12-20 01:26:12 | `success / 0` | 1271 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 20:xx(83), 23:xx(83), 22:xx(81) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 01:26:12 | `pypi-packages` | `sync_finished` | 2026-12-20 01:26:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:26:12 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:26:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:24:42 | `pypi-packages` | `sync_finished` | 2026-12-20 01:24:42 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:24:42 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:24:42 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:23:12 | `pypi-packages` | `sync_finished` | 2026-12-20 01:23:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:23:12 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:23:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:21:42 | `pypi-packages` | `sync_finished` | 2026-12-20 01:21:42 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:21:42 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:21:42 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:20:12 | `pypi-packages` | `sync_finished` | 2026-12-20 01:20:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:20:12 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:20:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:18:42 | `pypi-packages` | `sync_finished` | 2026-12-20 01:18:42 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:18:42 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:18:42 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:17:12 | `pypi-packages` | `sync_finished` | 2026-12-20 01:17:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:17:12 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:17:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:15:42 | `pypi-packages` | `sync_finished` | 2026-12-20 01:15:42 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:15:42 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:15:42 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:14:12 | `pypi-packages` | `sync_finished` | 2026-12-20 01:14:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:14:12 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:14:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:12:42 | `pypi-packages` | `sync_finished` | 2026-12-20 01:12:42 | 1m 6s | — | `success` | 0 |
| 2026-12-20 01:12:42 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:12:42 | 1m 6s | — | `success` | 0 |
| 2026-12-20 01:11:36 | `pypi-packages` | `sync_finished` | 2026-12-20 01:11:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:11:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:11:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:10:06 | `pypi-packages` | `sync_finished` | 2026-12-20 01:10:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:10:06 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:10:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:08:36 | `pypi-packages` | `sync_finished` | 2026-12-20 01:08:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:08:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:08:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:07:06 | `pypi-packages` | `sync_finished` | 2026-12-20 01:07:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:07:06 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:07:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:05:36 | `pypi-packages` | `sync_finished` | 2026-12-20 01:05:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:05:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:05:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:04:06 | `pypi-packages` | `sync_finished` | 2026-12-20 01:04:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:04:06 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:04:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:02:36 | `pypi-packages` | `sync_finished` | 2026-12-20 01:02:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:02:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:02:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:01:06 | `pypi-packages` | `sync_finished` | 2026-12-20 01:01:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:01:06 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:01:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:59:36 | `pypi-packages` | `sync_finished` | 2026-12-20 00:59:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:59:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:59:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:58:06 | `pypi-packages` | `sync_finished` | 2026-12-20 00:58:06 | 1m 5s | — | `success` | 0 |
| 2026-12-20 00:58:06 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:58:06 | 1m 5s | — | `success` | 0 |
| 2026-12-20 00:57:01 | `pypi-packages` | `sync_finished` | 2026-12-20 00:57:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:57:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:57:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:55:31 | `pypi-packages` | `sync_finished` | 2026-12-20 00:55:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:55:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:55:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:54:00 | `pypi-packages` | `sync_finished` | 2026-12-20 00:54:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:54:00 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:54:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:52:30 | `pypi-packages` | `sync_finished` | 2026-12-20 00:52:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:52:30 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:52:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:51:00 | `pypi-packages` | `sync_finished` | 2026-12-20 00:51:00 | 1m 31s | — | `success` | 0 |
| 2026-12-20 00:51:00 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:51:00 | 1m 31s | — | `success` | 0 |
