# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 10:19:02`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1254` 次 ｜ **可用率**：`99.92%`（成功 `1253` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2035.0 ms` ｜ P95 `4280.9 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 10:18:34 | `success / 0` | 1616 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 23:xx(83), 00:xx(83), 01:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 10:18:34 | `success / 0` | 1631 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 02:xx(84), 20:xx(83), 08:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 10:18:34 | `pypi-packages` | `sync_finished` | 2026-12-20 10:18:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:18:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 10:18:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:17:04 | `pypi-packages` | `sync_finished` | 2026-12-20 10:17:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:17:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 10:17:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:15:34 | `pypi-packages` | `sync_finished` | 2026-12-20 10:15:34 | 1m 31s | — | `success` | 0 |
| 2026-12-20 10:15:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 10:15:34 | 1m 31s | — | `success` | 0 |
| 2026-12-20 10:14:04 | `pypi-packages` | `sync_finished` | 2026-12-20 10:14:03 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:14:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 10:14:03 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:12:33 | `pypi-packages` | `sync_finished` | 2026-12-20 10:12:33 | 1m 29s | — | `success` | 0 |
| 2026-12-20 10:12:33 | `pytorch-wheels` | `sync_finished` | 2026-12-20 10:12:33 | 1m 29s | — | `success` | 0 |
| 2026-12-20 10:11:04 | `pypi-packages` | `sync_finished` | 2026-12-20 10:11:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:11:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 10:11:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:09:34 | `pypi-packages` | `sync_finished` | 2026-12-20 10:09:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:09:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 10:09:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:08:04 | `pypi-packages` | `sync_finished` | 2026-12-20 10:08:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:08:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 10:08:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:06:34 | `pypi-packages` | `sync_finished` | 2026-12-20 10:06:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:06:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 10:06:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:05:04 | `pypi-packages` | `sync_finished` | 2026-12-20 10:05:04 | 1m 31s | — | `success` | 0 |
| 2026-12-20 10:05:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 10:05:04 | 1m 31s | — | `success` | 0 |
| 2026-12-20 10:03:33 | `pypi-packages` | `sync_finished` | 2026-12-20 10:03:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:03:33 | `pytorch-wheels` | `sync_finished` | 2026-12-20 10:03:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:02:02 | `pypi-packages` | `sync_finished` | 2026-12-20 10:02:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:02:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 10:02:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:00:33 | `pypi-packages` | `sync_finished` | 2026-12-20 10:00:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:00:33 | `pytorch-wheels` | `sync_finished` | 2026-12-20 10:00:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:59:02 | `pypi-packages` | `sync_finished` | 2026-12-20 09:59:02 | 1m 31s | — | `success` | 0 |
| 2026-12-20 09:59:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:59:02 | 1m 31s | — | `success` | 0 |
| 2026-12-20 09:57:32 | `pypi-packages` | `sync_finished` | 2026-12-20 09:57:31 | 1m 29s | — | `success` | 0 |
| 2026-12-20 09:57:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:57:31 | 1m 29s | — | `success` | 0 |
| 2026-12-20 09:56:02 | `pypi-packages` | `sync_finished` | 2026-12-20 09:56:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:56:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:56:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:54:32 | `pypi-packages` | `sync_finished` | 2026-12-20 09:54:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:54:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:54:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:53:02 | `pypi-packages` | `sync_finished` | 2026-12-20 09:53:02 | 1m 31s | — | `success` | 0 |
| 2026-12-20 09:53:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:53:02 | 1m 31s | — | `success` | 0 |
| 2026-12-20 09:51:31 | `pypi-packages` | `sync_finished` | 2026-12-20 09:51:31 | 1m 29s | — | `success` | 0 |
| 2026-12-20 09:51:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:51:31 | 1m 29s | — | `success` | 0 |
| 2026-12-20 09:50:02 | `pypi-packages` | `sync_finished` | 2026-12-20 09:50:02 | 11m 21s | — | `success` | 0 |
| 2026-12-20 09:50:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:50:02 | 11m 21s | — | `success` | 0 |
| 2026-12-20 09:38:41 | `pypi-packages` | `sync_finished` | 2026-12-20 09:38:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:38:41 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:38:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:37:11 | `pypi-packages` | `sync_finished` | 2026-12-20 09:37:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:37:11 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:37:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:35:41 | `pypi-packages` | `sync_finished` | 2026-12-20 09:35:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:35:41 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:35:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:34:11 | `pypi-packages` | `sync_finished` | 2026-12-20 09:34:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:34:11 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:34:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:32:41 | `pypi-packages` | `sync_finished` | 2026-12-20 09:32:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:32:41 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:32:41 | 1m 30s | — | `success` | 0 |
