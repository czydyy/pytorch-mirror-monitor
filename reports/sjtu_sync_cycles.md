# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 18:19:25`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1344` 次 ｜ **可用率**：`99.93%`（成功 `1343` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2083.0 ms` ｜ P95 `4304.9 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 18:18:55 | `success / 0` | 1916 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 13:xx(84), 15:xx(83), 23:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 18:18:55 | `success / 0` | 1931 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 16:xx(85), 02:xx(84), 13:xx(84) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 18:18:56 | `pypi-packages` | `sync_finished` | 2026-12-20 18:18:55 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:18:56 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:18:55 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:17:26 | `pypi-packages` | `sync_finished` | 2026-12-20 18:17:25 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:17:26 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:17:25 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:15:56 | `pypi-packages` | `sync_finished` | 2026-12-20 18:15:56 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:15:56 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:15:56 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:14:25 | `pypi-packages` | `sync_finished` | 2026-12-20 18:14:25 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:14:25 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:14:25 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:12:55 | `pypi-packages` | `sync_finished` | 2026-12-20 18:12:55 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:12:55 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:12:55 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:11:25 | `pypi-packages` | `sync_finished` | 2026-12-20 18:11:25 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:11:25 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:11:25 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:09:55 | `pypi-packages` | `sync_finished` | 2026-12-20 18:09:55 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:09:55 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:09:55 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:08:25 | `pypi-packages` | `sync_finished` | 2026-12-20 18:08:25 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:08:25 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:08:25 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:06:55 | `pypi-packages` | `sync_finished` | 2026-12-20 18:06:55 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:06:55 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:06:55 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:05:25 | `pypi-packages` | `sync_finished` | 2026-12-20 18:05:25 | 1m 53s | — | `success` | 0 |
| 2026-12-20 18:05:25 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:05:25 | 1m 53s | — | `success` | 0 |
| 2026-12-20 18:03:32 | `pypi-packages` | `sync_finished` | 2026-12-20 18:03:32 | 1m 31s | — | `success` | 0 |
| 2026-12-20 18:03:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:03:32 | 1m 31s | — | `success` | 0 |
| 2026-12-20 18:02:01 | `pypi-packages` | `sync_finished` | 2026-12-20 18:02:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:02:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:02:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:00:31 | `pypi-packages` | `sync_finished` | 2026-12-20 18:00:31 | 1m 29s | — | `success` | 0 |
| 2026-12-20 18:00:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:00:31 | 1m 29s | — | `success` | 0 |
| 2026-12-20 17:59:02 | `pypi-packages` | `sync_finished` | 2026-12-20 17:59:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:59:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:59:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:57:32 | `pypi-packages` | `sync_finished` | 2026-12-20 17:57:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:57:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:57:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:56:02 | `pypi-packages` | `sync_finished` | 2026-12-20 17:56:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:56:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:56:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:54:32 | `pypi-packages` | `sync_finished` | 2026-12-20 17:54:31 | 1m 31s | — | `success` | 0 |
| 2026-12-20 17:54:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:54:31 | 1m 31s | — | `success` | 0 |
| 2026-12-20 17:53:01 | `pypi-packages` | `sync_finished` | 2026-12-20 17:53:01 | 1m 29s | — | `success` | 0 |
| 2026-12-20 17:53:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:53:01 | 1m 29s | — | `success` | 0 |
| 2026-12-20 17:51:32 | `pypi-packages` | `sync_finished` | 2026-12-20 17:51:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:51:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:51:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:50:02 | `pypi-packages` | `sync_finished` | 2026-12-20 17:50:02 | 1m 25s | — | `success` | 0 |
| 2026-12-20 17:50:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:50:02 | 1m 25s | — | `success` | 0 |
| 2026-12-20 17:48:37 | `pypi-packages` | `sync_finished` | 2026-12-20 17:48:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:48:37 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:48:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:47:07 | `pypi-packages` | `sync_finished` | 2026-12-20 17:47:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:47:07 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:47:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:45:37 | `pypi-packages` | `sync_finished` | 2026-12-20 17:45:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:45:37 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:45:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:44:07 | `pypi-packages` | `sync_finished` | 2026-12-20 17:44:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:44:07 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:44:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:42:36 | `pypi-packages` | `sync_finished` | 2026-12-20 17:42:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:42:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:42:36 | 1m 30s | — | `success` | 0 |
