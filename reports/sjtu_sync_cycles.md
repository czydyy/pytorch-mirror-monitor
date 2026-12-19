# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 00:43:03`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1137` 次 ｜ **可用率**：`99.91%`（成功 `1136` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1967.0 ms` ｜ P95 `4314.7 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 00:42:35 | `success / 0` | 1226 | 39s / 1m 30s / 1m 31s / 24h 37m | 23:xx(83), 22:xx(81), 19:xx(80), 20:xx(80) |
| `pytorch-wheels` | `idle` | 2026-12-20 00:42:35 | `success / 0` | 1241 | 39s / 1m 30s / 1m 31s / 4h 41m | 20:xx(83), 23:xx(83), 22:xx(81), 19:xx(80) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 00:42:35 | `pypi-packages` | `sync_finished` | 2026-12-20 00:42:35 | 1m 31s | — | `success` | 0 |
| 2026-12-20 00:42:35 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:42:35 | 1m 31s | — | `success` | 0 |
| 2026-12-20 00:41:05 | `pypi-packages` | `sync_finished` | 2026-12-20 00:41:04 | 1m 29s | — | `success` | 0 |
| 2026-12-20 00:41:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:41:04 | 1m 29s | — | `success` | 0 |
| 2026-12-20 00:39:35 | `pypi-packages` | `sync_finished` | 2026-12-20 00:39:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:39:35 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:39:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:38:05 | `pypi-packages` | `sync_finished` | 2026-12-20 00:38:05 | 1m 31s | — | `success` | 0 |
| 2026-12-20 00:38:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:38:05 | 1m 31s | — | `success` | 0 |
| 2026-12-20 00:36:34 | `pypi-packages` | `sync_finished` | 2026-12-20 00:36:34 | 1m 29s | — | `success` | 0 |
| 2026-12-20 00:36:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:36:34 | 1m 29s | — | `success` | 0 |
| 2026-12-20 00:35:05 | `pypi-packages` | `sync_finished` | 2026-12-20 00:35:05 | 1m 31s | — | `success` | 0 |
| 2026-12-20 00:35:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:35:05 | 1m 31s | — | `success` | 0 |
| 2026-12-20 00:33:34 | `pypi-packages` | `sync_finished` | 2026-12-20 00:33:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:33:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:33:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:32:04 | `pypi-packages` | `sync_finished` | 2026-12-20 00:32:04 | 1m 29s | — | `success` | 0 |
| 2026-12-20 00:32:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:32:04 | 1m 29s | — | `success` | 0 |
| 2026-12-20 00:30:35 | `pypi-packages` | `sync_finished` | 2026-12-20 00:30:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:30:35 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:30:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:29:05 | `pypi-packages` | `sync_finished` | 2026-12-20 00:29:05 | 51s | — | `success` | 0 |
| 2026-12-20 00:29:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:29:05 | 51s | — | `success` | 0 |
| 2026-12-20 00:28:13 | `pypi-packages` | `sync_finished` | 2026-12-20 00:28:13 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:28:13 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:28:13 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:26:44 | `pypi-packages` | `sync_finished` | 2026-12-20 00:26:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:26:44 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:26:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:25:14 | `pypi-packages` | `sync_finished` | 2026-12-20 00:25:13 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:25:14 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:25:13 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:23:43 | `pypi-packages` | `sync_finished` | 2026-12-20 00:23:43 | 1m 31s | — | `success` | 0 |
| 2026-12-20 00:23:43 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:23:43 | 1m 31s | — | `success` | 0 |
| 2026-12-20 00:22:12 | `pypi-packages` | `sync_finished` | 2026-12-20 00:22:12 | 1m 29s | — | `success` | 0 |
| 2026-12-20 00:22:12 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:22:12 | 1m 29s | — | `success` | 0 |
| 2026-12-20 00:20:43 | `pypi-packages` | `sync_finished` | 2026-12-20 00:20:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:20:43 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:20:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:19:13 | `pypi-packages` | `sync_finished` | 2026-12-20 00:19:13 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:19:13 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:19:13 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:17:43 | `pypi-packages` | `sync_finished` | 2026-12-20 00:17:43 | 1m 31s | — | `success` | 0 |
| 2026-12-20 00:17:43 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:17:43 | 1m 31s | — | `success` | 0 |
| 2026-12-20 00:16:12 | `pypi-packages` | `sync_finished` | 2026-12-20 00:16:12 | 1m 29s | — | `success` | 0 |
| 2026-12-20 00:16:12 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:16:12 | 1m 29s | — | `success` | 0 |
| 2026-12-20 00:14:43 | `pypi-packages` | `sync_finished` | 2026-12-20 00:14:43 | 50s | — | `success` | 0 |
| 2026-12-20 00:14:43 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:14:43 | 50s | — | `success` | 0 |
| 2026-12-20 00:13:54 | `pypi-packages` | `sync_finished` | 2026-12-20 00:13:53 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:13:54 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:13:53 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:12:23 | `pypi-packages` | `sync_finished` | 2026-12-20 00:12:23 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:12:23 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:12:23 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:10:54 | `pypi-packages` | `sync_finished` | 2026-12-20 00:10:53 | 1m 31s | — | `success` | 0 |
| 2026-12-20 00:10:54 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:10:53 | 1m 31s | — | `success` | 0 |
| 2026-12-20 00:09:23 | `pypi-packages` | `sync_finished` | 2026-12-20 00:09:22 | 1m 29s | — | `success` | 0 |
| 2026-12-20 00:09:23 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:09:22 | 1m 29s | — | `success` | 0 |
| 2026-12-20 00:07:53 | `pypi-packages` | `sync_finished` | 2026-12-20 00:07:53 | 1m 30s | — | `success` | 0 |
| 2026-12-20 00:07:53 | `pytorch-wheels` | `sync_finished` | 2026-12-20 00:07:53 | 1m 30s | — | `success` | 0 |
