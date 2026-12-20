# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 15:34:05`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1311` 次 ｜ **可用率**：`99.92%`（成功 `1310` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2057.2 ms` ｜ P95 `4293.5 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 15:33:36 | `success / 0` | 1806 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 13:xx(84), 23:xx(83), 00:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 15:33:36 | `success / 0` | 1821 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 02:xx(84), 13:xx(84), 20:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 15:33:36 | `pypi-packages` | `sync_finished` | 2026-12-20 15:33:36 | 1m 31s | — | `success` | 0 |
| 2026-12-20 15:33:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:33:36 | 1m 31s | — | `success` | 0 |
| 2026-12-20 15:32:05 | `pypi-packages` | `sync_finished` | 2026-12-20 15:32:05 | 1m 29s | — | `success` | 0 |
| 2026-12-20 15:32:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:32:05 | 1m 29s | — | `success` | 0 |
| 2026-12-20 15:30:36 | `pypi-packages` | `sync_finished` | 2026-12-20 15:30:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:30:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:30:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:29:06 | `pypi-packages` | `sync_finished` | 2026-12-20 15:29:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:29:06 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:29:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:27:36 | `pypi-packages` | `sync_finished` | 2026-12-20 15:27:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:27:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:27:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:26:06 | `pypi-packages` | `sync_finished` | 2026-12-20 15:26:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:26:06 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:26:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:24:36 | `pypi-packages` | `sync_finished` | 2026-12-20 15:24:36 | 1m 31s | — | `success` | 0 |
| 2026-12-20 15:24:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:24:36 | 1m 31s | — | `success` | 0 |
| 2026-12-20 15:23:05 | `pypi-packages` | `sync_finished` | 2026-12-20 15:23:05 | 1m 29s | — | `success` | 0 |
| 2026-12-20 15:23:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:23:05 | 1m 29s | — | `success` | 0 |
| 2026-12-20 15:21:36 | `pypi-packages` | `sync_finished` | 2026-12-20 15:21:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:21:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:21:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:20:06 | `pypi-packages` | `sync_finished` | 2026-12-20 15:20:06 | 1m 19s | — | `success` | 0 |
| 2026-12-20 15:20:06 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:20:06 | 1m 19s | — | `success` | 0 |
| 2026-12-20 15:18:47 | `pypi-packages` | `sync_finished` | 2026-12-20 15:18:47 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:18:47 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:18:47 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:17:17 | `pypi-packages` | `sync_finished` | 2026-12-20 15:17:17 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:17:17 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:17:17 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:15:47 | `pypi-packages` | `sync_finished` | 2026-12-20 15:15:47 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:15:47 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:15:47 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:14:17 | `pypi-packages` | `sync_finished` | 2026-12-20 15:14:17 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:14:17 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:14:17 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:12:47 | `pypi-packages` | `sync_finished` | 2026-12-20 15:12:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:12:47 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:12:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:11:17 | `pypi-packages` | `sync_finished` | 2026-12-20 15:11:16 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:11:17 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:11:16 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:09:46 | `pypi-packages` | `sync_finished` | 2026-12-20 15:09:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:09:46 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:09:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:08:16 | `pypi-packages` | `sync_finished` | 2026-12-20 15:08:16 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:08:16 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:08:16 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:06:46 | `pypi-packages` | `sync_finished` | 2026-12-20 15:06:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:06:46 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:06:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:05:17 | `pypi-packages` | `sync_finished` | 2026-12-20 15:05:17 | 1m 45s | — | `success` | 0 |
| 2026-12-20 15:05:17 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:05:17 | 1m 45s | — | `success` | 0 |
| 2026-12-20 15:03:32 | `pypi-packages` | `sync_finished` | 2026-12-20 15:03:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:03:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:03:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:02:01 | `pypi-packages` | `sync_finished` | 2026-12-20 15:02:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:02:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:02:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:00:31 | `pypi-packages` | `sync_finished` | 2026-12-20 15:00:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:00:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:00:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:59:01 | `pypi-packages` | `sync_finished` | 2026-12-20 14:59:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:59:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:59:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:57:31 | `pypi-packages` | `sync_finished` | 2026-12-20 14:57:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:57:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:57:31 | 1m 30s | — | `success` | 0 |
