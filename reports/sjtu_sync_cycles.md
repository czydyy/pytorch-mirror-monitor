# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 12:19:05`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1275` 次 ｜ **可用率**：`99.92%`（成功 `1274` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2040.5 ms` ｜ P95 `4271.8 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 12:18:37 | `success / 0` | 1686 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 23:xx(83), 00:xx(83), 01:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 12:18:37 | `success / 0` | 1701 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 02:xx(84), 20:xx(83), 08:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 12:18:37 | `pypi-packages` | `sync_finished` | 2026-12-20 12:18:37 | 1m 30s | — | `success` | 0 |
| 2026-12-20 12:18:37 | `pytorch-wheels` | `sync_finished` | 2026-12-20 12:18:37 | 1m 30s | — | `success` | 0 |
| 2026-12-20 12:17:07 | `pypi-packages` | `sync_finished` | 2026-12-20 12:17:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 12:17:07 | `pytorch-wheels` | `sync_finished` | 2026-12-20 12:17:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 12:15:37 | `pypi-packages` | `sync_finished` | 2026-12-20 12:15:36 | 1m 31s | — | `success` | 0 |
| 2026-12-20 12:15:37 | `pytorch-wheels` | `sync_finished` | 2026-12-20 12:15:36 | 1m 31s | — | `success` | 0 |
| 2026-12-20 12:14:06 | `pypi-packages` | `sync_finished` | 2026-12-20 12:14:06 | 1m 29s | — | `success` | 0 |
| 2026-12-20 12:14:06 | `pytorch-wheels` | `sync_finished` | 2026-12-20 12:14:06 | 1m 29s | — | `success` | 0 |
| 2026-12-20 12:12:37 | `pypi-packages` | `sync_finished` | 2026-12-20 12:12:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 12:12:37 | `pytorch-wheels` | `sync_finished` | 2026-12-20 12:12:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 12:11:06 | `pypi-packages` | `sync_finished` | 2026-12-20 12:11:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 12:11:06 | `pytorch-wheels` | `sync_finished` | 2026-12-20 12:11:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 12:09:36 | `pypi-packages` | `sync_finished` | 2026-12-20 12:09:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 12:09:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 12:09:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 12:08:06 | `pypi-packages` | `sync_finished` | 2026-12-20 12:08:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 12:08:06 | `pytorch-wheels` | `sync_finished` | 2026-12-20 12:08:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 12:06:36 | `pypi-packages` | `sync_finished` | 2026-12-20 12:06:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 12:06:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 12:06:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 12:05:06 | `pypi-packages` | `sync_finished` | 2026-12-20 12:05:06 | 1m 32s | — | `success` | 0 |
| 2026-12-20 12:05:06 | `pytorch-wheels` | `sync_finished` | 2026-12-20 12:05:06 | 1m 32s | — | `success` | 0 |
| 2026-12-20 12:03:35 | `pypi-packages` | `sync_finished` | 2026-12-20 12:03:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 12:03:35 | `pytorch-wheels` | `sync_finished` | 2026-12-20 12:03:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 12:02:05 | `pypi-packages` | `sync_finished` | 2026-12-20 12:02:05 | 1m 30s | — | `success` | 0 |
| 2026-12-20 12:02:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 12:02:05 | 1m 30s | — | `success` | 0 |
| 2026-12-20 12:00:35 | `pypi-packages` | `sync_finished` | 2026-12-20 12:00:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 12:00:35 | `pytorch-wheels` | `sync_finished` | 2026-12-20 12:00:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:59:05 | `pypi-packages` | `sync_finished` | 2026-12-20 11:59:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:59:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:59:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:57:35 | `pypi-packages` | `sync_finished` | 2026-12-20 11:57:34 | 1m 29s | — | `success` | 0 |
| 2026-12-20 11:57:35 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:57:34 | 1m 29s | — | `success` | 0 |
| 2026-12-20 11:56:05 | `pypi-packages` | `sync_finished` | 2026-12-20 11:56:05 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:56:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:56:05 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:54:35 | `pypi-packages` | `sync_finished` | 2026-12-20 11:54:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:54:35 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:54:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:53:05 | `pypi-packages` | `sync_finished` | 2026-12-20 11:53:05 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:53:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:53:05 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:51:35 | `pypi-packages` | `sync_finished` | 2026-12-20 11:51:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:51:35 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:51:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:50:05 | `pypi-packages` | `sync_finished` | 2026-12-20 11:50:05 | 1m 26s | — | `success` | 0 |
| 2026-12-20 11:50:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:50:05 | 1m 26s | — | `success` | 0 |
| 2026-12-20 11:48:39 | `pypi-packages` | `sync_finished` | 2026-12-20 11:48:39 | 1m 29s | — | `success` | 0 |
| 2026-12-20 11:48:39 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:48:39 | 1m 29s | — | `success` | 0 |
| 2026-12-20 11:47:10 | `pypi-packages` | `sync_finished` | 2026-12-20 11:47:10 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:47:10 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:47:10 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:45:40 | `pypi-packages` | `sync_finished` | 2026-12-20 11:45:40 | 1m 31s | — | `success` | 0 |
| 2026-12-20 11:45:40 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:45:40 | 1m 31s | — | `success` | 0 |
| 2026-12-20 11:44:09 | `pypi-packages` | `sync_finished` | 2026-12-20 11:44:09 | 1m 29s | — | `success` | 0 |
| 2026-12-20 11:44:09 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:44:09 | 1m 29s | — | `success` | 0 |
| 2026-12-20 11:42:40 | `pypi-packages` | `sync_finished` | 2026-12-20 11:42:39 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:42:40 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:42:39 | 1m 30s | — | `success` | 0 |
