# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 17:18:59`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1332` 次 ｜ **可用率**：`99.92%`（成功 `1331` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2068.7 ms` ｜ P95 `4304.7 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 17:18:31 | `success / 0` | 1876 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 13:xx(84), 15:xx(83), 23:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 17:18:31 | `success / 0` | 1891 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 16:xx(85), 02:xx(84), 13:xx(84) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 17:18:31 | `pypi-packages` | `sync_finished` | 2026-12-20 17:18:31 | 1m 31s | — | `success` | 0 |
| 2026-12-20 17:18:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:18:31 | 1m 31s | — | `success` | 0 |
| 2026-12-20 17:17:01 | `pypi-packages` | `sync_finished` | 2026-12-20 17:17:00 | 1m 29s | — | `success` | 0 |
| 2026-12-20 17:17:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:17:00 | 1m 29s | — | `success` | 0 |
| 2026-12-20 17:15:31 | `pypi-packages` | `sync_finished` | 2026-12-20 17:15:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:15:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:15:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:14:01 | `pypi-packages` | `sync_finished` | 2026-12-20 17:14:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:14:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:14:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:12:31 | `pypi-packages` | `sync_finished` | 2026-12-20 17:12:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:12:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:12:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:11:01 | `pypi-packages` | `sync_finished` | 2026-12-20 17:11:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:11:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:11:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:09:31 | `pypi-packages` | `sync_finished` | 2026-12-20 17:09:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:09:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:09:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:08:01 | `pypi-packages` | `sync_finished` | 2026-12-20 17:08:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:08:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:08:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:06:31 | `pypi-packages` | `sync_finished` | 2026-12-20 17:06:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:06:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:06:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:05:01 | `pypi-packages` | `sync_finished` | 2026-12-20 17:05:01 | 1m 27s | — | `success` | 0 |
| 2026-12-20 17:05:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:05:01 | 1m 27s | — | `success` | 0 |
| 2026-12-20 17:03:34 | `pypi-packages` | `sync_finished` | 2026-12-20 17:03:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:03:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:03:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:02:04 | `pypi-packages` | `sync_finished` | 2026-12-20 17:02:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:02:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:02:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:00:33 | `pypi-packages` | `sync_finished` | 2026-12-20 17:00:33 | 1m 29s | — | `success` | 0 |
| 2026-12-20 17:00:33 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:00:33 | 1m 29s | — | `success` | 0 |
| 2026-12-20 16:59:04 | `pypi-packages` | `sync_finished` | 2026-12-20 16:59:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:59:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:59:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:57:34 | `pypi-packages` | `sync_finished` | 2026-12-20 16:57:34 | 1m 31s | — | `success` | 0 |
| 2026-12-20 16:57:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:57:34 | 1m 31s | — | `success` | 0 |
| 2026-12-20 16:56:02 | `pypi-packages` | `sync_finished` | 2026-12-20 16:56:02 | 1m 29s | — | `success` | 0 |
| 2026-12-20 16:56:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:56:02 | 1m 29s | — | `success` | 0 |
| 2026-12-20 16:54:33 | `pypi-packages` | `sync_finished` | 2026-12-20 16:54:33 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:54:33 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:54:33 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:53:03 | `pypi-packages` | `sync_finished` | 2026-12-20 16:53:03 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:53:03 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:53:03 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:51:33 | `pypi-packages` | `sync_finished` | 2026-12-20 16:51:33 | 1m 29s | — | `success` | 0 |
| 2026-12-20 16:51:33 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:51:33 | 1m 29s | — | `success` | 0 |
| 2026-12-20 16:50:04 | `pypi-packages` | `sync_finished` | 2026-12-20 16:50:04 | 1m 27s | — | `success` | 0 |
| 2026-12-20 16:50:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:50:04 | 1m 27s | — | `success` | 0 |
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
