# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 21:04:04`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1092` 次 ｜ **可用率**：`99.91%`（成功 `1091` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1935.7 ms` ｜ P95 `4274.9 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 21:03:35 | `success / 0` | 1076 | 39s / 1m 30s / 1m 31s / 24h 37m | 19:xx(80), 20:xx(80), 18:xx(60), 14:xx(44) |
| `pytorch-wheels` | `idle` | 2026-12-19 21:03:35 | `success / 0` | 1091 | 39s / 1m 30s / 1m 31s / 4h 41m | 20:xx(83), 19:xx(80), 18:xx(60), 16:xx(45) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 21:03:35 | `pypi-packages` | `sync_finished` | 2026-12-19 21:03:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 21:03:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:03:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 21:02:05 | `pypi-packages` | `sync_finished` | 2026-12-19 21:02:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:02:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:02:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:00:35 | `pypi-packages` | `sync_finished` | 2026-12-19 21:00:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:00:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:00:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:59:04 | `pypi-packages` | `sync_finished` | 2026-12-19 20:59:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 20:59:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:59:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 20:57:35 | `pypi-packages` | `sync_finished` | 2026-12-19 20:57:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:57:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:57:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:56:05 | `pypi-packages` | `sync_finished` | 2026-12-19 20:56:05 | 1m 31s | — | `success` | 0 |
| 2026-12-19 20:56:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:56:05 | 1m 31s | — | `success` | 0 |
| 2026-12-19 20:54:34 | `pypi-packages` | `sync_finished` | 2026-12-19 20:54:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:54:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:54:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:53:04 | `pypi-packages` | `sync_finished` | 2026-12-19 20:53:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:53:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:53:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:51:35 | `pypi-packages` | `sync_finished` | 2026-12-19 20:51:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:51:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:51:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:50:04 | `pypi-packages` | `sync_finished` | 2026-12-19 20:50:04 | 1m 32s | — | `success` | 0 |
| 2026-12-19 20:50:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:50:04 | 1m 32s | — | `success` | 0 |
| 2026-12-19 20:48:33 | `pypi-packages` | `sync_finished` | 2026-12-19 20:48:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:48:33 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:48:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:47:03 | `pypi-packages` | `sync_finished` | 2026-12-19 20:47:03 | 1m 31s | — | `success` | 0 |
| 2026-12-19 20:47:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:47:03 | 1m 31s | — | `success` | 0 |
| 2026-12-19 20:45:32 | `pypi-packages` | `sync_finished` | 2026-12-19 20:45:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:45:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:45:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:44:01 | `pypi-packages` | `sync_finished` | 2026-12-19 20:44:01 | 1m 28s | — | `success` | 0 |
| 2026-12-19 20:44:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:44:01 | 1m 28s | — | `success` | 0 |
| 2026-12-19 20:42:33 | `pypi-packages` | `sync_finished` | 2026-12-19 20:42:33 | 1m 31s | — | `success` | 0 |
| 2026-12-19 20:42:33 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:42:33 | 1m 31s | — | `success` | 0 |
| 2026-12-19 20:41:02 | `pypi-packages` | `sync_finished` | 2026-12-19 20:41:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:41:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:41:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:39:32 | `pypi-packages` | `sync_finished` | 2026-12-19 20:39:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:39:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:39:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:38:02 | `pypi-packages` | `sync_finished` | 2026-12-19 20:38:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:38:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:38:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:36:32 | `pypi-packages` | `sync_finished` | 2026-12-19 20:36:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:36:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:36:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:35:02 | `pypi-packages` | `sync_finished` | 2026-12-19 20:35:02 | 1m 28s | — | `success` | 0 |
| 2026-12-19 20:35:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:35:02 | 1m 28s | — | `success` | 0 |
| 2026-12-19 20:33:34 | `pypi-packages` | `sync_finished` | 2026-12-19 20:33:34 | 1m 31s | — | `success` | 0 |
| 2026-12-19 20:33:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:33:34 | 1m 31s | — | `success` | 0 |
| 2026-12-19 20:32:03 | `pypi-packages` | `sync_finished` | 2026-12-19 20:32:03 | 1m 29s | — | `success` | 0 |
| 2026-12-19 20:32:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:32:03 | 1m 29s | — | `success` | 0 |
| 2026-12-19 20:30:34 | `pypi-packages` | `sync_finished` | 2026-12-19 20:30:34 | 1m 31s | — | `success` | 0 |
| 2026-12-19 20:30:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:30:34 | 1m 31s | — | `success` | 0 |
| 2026-12-19 20:29:03 | `pypi-packages` | `sync_finished` | 2026-12-19 20:29:02 | 1m 29s | — | `success` | 0 |
| 2026-12-19 20:29:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:29:02 | 1m 29s | — | `success` | 0 |
| 2026-12-19 20:27:34 | `pypi-packages` | `sync_finished` | 2026-12-19 20:27:33 | 1m 31s | — | `success` | 0 |
| 2026-12-19 20:27:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:27:33 | 1m 31s | — | `success` | 0 |
