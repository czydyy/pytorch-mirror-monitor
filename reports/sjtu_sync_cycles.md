# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 19:02:45`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1353` 次 ｜ **可用率**：`99.93%`（成功 `1352` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2086.3 ms` ｜ P95 `4307.6 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 19:02:17 | `success / 0` | 1946 | 39s / 1m 30s / 1m 31s / 24h 37m | 18:xx(101), 02:xx(84), 13:xx(84), 15:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 19:02:17 | `success / 0` | 1961 | 39s / 1m 30s / 1m 31s / 4h 41m | 18:xx(101), 00:xx(86), 16:xx(85), 02:xx(84) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 19:02:17 | `pypi-packages` | `sync_finished` | 2026-12-20 19:02:17 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:02:17 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:02:17 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:00:47 | `pypi-packages` | `sync_finished` | 2026-12-20 19:00:47 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:00:47 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:00:47 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:59:17 | `pypi-packages` | `sync_finished` | 2026-12-20 18:59:17 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:59:17 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:59:17 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:57:47 | `pypi-packages` | `sync_finished` | 2026-12-20 18:57:47 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:57:47 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:57:47 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:56:17 | `pypi-packages` | `sync_finished` | 2026-12-20 18:56:17 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:56:17 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:56:17 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:54:47 | `pypi-packages` | `sync_finished` | 2026-12-20 18:54:47 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:54:47 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:54:47 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:53:17 | `pypi-packages` | `sync_finished` | 2026-12-20 18:53:16 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:53:17 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:53:16 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:51:47 | `pypi-packages` | `sync_finished` | 2026-12-20 18:51:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:51:47 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:51:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:50:16 | `pypi-packages` | `sync_finished` | 2026-12-20 18:50:16 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:50:16 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:50:16 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:48:46 | `pypi-packages` | `sync_finished` | 2026-12-20 18:48:46 | 52s | — | `success` | 0 |
| 2026-12-20 18:48:46 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:48:46 | 52s | — | `success` | 0 |
| 2026-12-20 18:47:54 | `pypi-packages` | `sync_finished` | 2026-12-20 18:47:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:47:54 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:47:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:46:24 | `pypi-packages` | `sync_finished` | 2026-12-20 18:46:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:46:24 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:46:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:44:54 | `pypi-packages` | `sync_finished` | 2026-12-20 18:44:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:44:54 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:44:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:43:24 | `pypi-packages` | `sync_finished` | 2026-12-20 18:43:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:43:24 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:43:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:41:54 | `pypi-packages` | `sync_finished` | 2026-12-20 18:41:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:41:54 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:41:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:40:24 | `pypi-packages` | `sync_finished` | 2026-12-20 18:40:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:40:24 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:40:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:38:54 | `pypi-packages` | `sync_finished` | 2026-12-20 18:38:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:38:54 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:38:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:37:24 | `pypi-packages` | `sync_finished` | 2026-12-20 18:37:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:37:24 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:37:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:35:54 | `pypi-packages` | `sync_finished` | 2026-12-20 18:35:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:35:54 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:35:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:34:24 | `pypi-packages` | `sync_finished` | 2026-12-20 18:34:24 | 50s | — | `success` | 0 |
| 2026-12-20 18:34:24 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:34:24 | 50s | — | `success` | 0 |
| 2026-12-20 18:33:34 | `pypi-packages` | `sync_finished` | 2026-12-20 18:33:34 | 1m 29s | — | `success` | 0 |
| 2026-12-20 18:33:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:33:34 | 1m 29s | — | `success` | 0 |
| 2026-12-20 18:32:05 | `pypi-packages` | `sync_finished` | 2026-12-20 18:32:05 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:32:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:32:05 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:30:35 | `pypi-packages` | `sync_finished` | 2026-12-20 18:30:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:30:35 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:30:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:29:05 | `pypi-packages` | `sync_finished` | 2026-12-20 18:29:05 | 1m 31s | — | `success` | 0 |
| 2026-12-20 18:29:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:29:05 | 1m 31s | — | `success` | 0 |
| 2026-12-20 18:27:34 | `pypi-packages` | `sync_finished` | 2026-12-20 18:27:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:27:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:27:34 | 1m 30s | — | `success` | 0 |
