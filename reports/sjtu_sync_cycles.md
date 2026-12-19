# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 19:04:04`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1068` 次 ｜ **可用率**：`99.91%`（成功 `1067` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1923.1 ms` ｜ P95 `4209.4 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 19:03:34 | `success / 0` | 996 | 39s / 1m 30s / 1m 31s / 24h 37m | 18:xx(60), 14:xx(44), 15:xx(43), 19:xx(43) |
| `pytorch-wheels` | `idle` | 2026-12-19 19:03:34 | `success / 0` | 1011 | 39s / 1m 30s / 1m 31s / 4h 41m | 18:xx(60), 16:xx(45), 12:xx(45), 00:xx(44) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 19:03:35 | `pypi-packages` | `sync_finished` | 2026-12-19 19:03:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:03:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:03:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:02:05 | `pypi-packages` | `sync_finished` | 2026-12-19 19:02:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:02:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:02:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:00:35 | `pypi-packages` | `sync_finished` | 2026-12-19 19:00:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:00:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:00:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:59:05 | `pypi-packages` | `sync_finished` | 2026-12-19 18:59:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:59:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:59:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:57:35 | `pypi-packages` | `sync_finished` | 2026-12-19 18:57:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:57:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:57:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:56:05 | `pypi-packages` | `sync_finished` | 2026-12-19 18:56:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:56:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:56:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:54:35 | `pypi-packages` | `sync_finished` | 2026-12-19 18:54:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:54:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:54:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:53:05 | `pypi-packages` | `sync_finished` | 2026-12-19 18:53:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:53:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:53:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:51:34 | `pypi-packages` | `sync_finished` | 2026-12-19 18:51:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:51:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:51:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:50:05 | `pypi-packages` | `sync_finished` | 2026-12-19 18:50:05 | 1m 31s | — | `success` | 0 |
| 2026-12-19 18:50:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:50:05 | 1m 31s | — | `success` | 0 |
| 2026-12-19 18:48:34 | `pypi-packages` | `sync_finished` | 2026-12-19 18:48:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:48:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:48:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:47:04 | `pypi-packages` | `sync_finished` | 2026-12-19 18:47:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 18:47:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:47:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 18:45:35 | `pypi-packages` | `sync_finished` | 2026-12-19 18:45:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 18:45:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:45:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 18:44:04 | `pypi-packages` | `sync_finished` | 2026-12-19 18:44:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 18:44:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:44:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 18:42:35 | `pypi-packages` | `sync_finished` | 2026-12-19 18:42:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 18:42:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:42:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 18:41:04 | `pypi-packages` | `sync_finished` | 2026-12-19 18:41:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:41:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:41:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:39:34 | `pypi-packages` | `sync_finished` | 2026-12-19 18:39:34 | 1m 29s | — | `success` | 0 |
| 2026-12-19 18:39:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:39:34 | 1m 29s | — | `success` | 0 |
| 2026-12-19 18:38:05 | `pypi-packages` | `sync_finished` | 2026-12-19 18:38:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:38:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:38:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:36:35 | `pypi-packages` | `sync_finished` | 2026-12-19 18:36:34 | 1m 31s | — | `success` | 0 |
| 2026-12-19 18:36:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:36:34 | 1m 31s | — | `success` | 0 |
| 2026-12-19 18:35:04 | `pypi-packages` | `sync_finished` | 2026-12-19 18:35:04 | 1m 14s | — | `success` | 0 |
| 2026-12-19 18:35:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:35:04 | 1m 14s | — | `success` | 0 |
| 2026-12-19 18:33:50 | `pypi-packages` | `sync_finished` | 2026-12-19 18:33:50 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:33:50 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:33:50 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:32:20 | `pypi-packages` | `sync_finished` | 2026-12-19 18:32:20 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:32:20 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:32:20 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:30:50 | `pypi-packages` | `sync_finished` | 2026-12-19 18:30:50 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:30:50 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:30:50 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:29:20 | `pypi-packages` | `sync_finished` | 2026-12-19 18:29:20 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:29:20 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:29:20 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:27:50 | `pypi-packages` | `sync_finished` | 2026-12-19 18:27:50 | 1m 30s | — | `success` | 0 |
| 2026-12-19 18:27:50 | `pytorch-wheels` | `sync_finished` | 2026-12-19 18:27:50 | 1m 30s | — | `success` | 0 |
