# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 12:04:04`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1272` 次 ｜ **可用率**：`99.92%`（成功 `1271` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2039.7 ms` ｜ P95 `4273.6 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 12:03:35 | `success / 0` | 1676 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 23:xx(83), 00:xx(83), 01:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 12:03:35 | `success / 0` | 1691 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 02:xx(84), 20:xx(83), 08:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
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
| 2026-12-20 11:41:10 | `pypi-packages` | `sync_finished` | 2026-12-20 11:41:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:41:10 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:41:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:39:39 | `pypi-packages` | `sync_finished` | 2026-12-20 11:39:39 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:39:39 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:39:39 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:38:09 | `pypi-packages` | `sync_finished` | 2026-12-20 11:38:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:38:09 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:38:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:36:39 | `pypi-packages` | `sync_finished` | 2026-12-20 11:36:39 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:36:39 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:36:39 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:35:09 | `pypi-packages` | `sync_finished` | 2026-12-20 11:35:09 | 1m 17s | — | `success` | 0 |
| 2026-12-20 11:35:09 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:35:09 | 1m 17s | — | `success` | 0 |
| 2026-12-20 11:33:52 | `pypi-packages` | `sync_finished` | 2026-12-20 11:33:52 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:33:52 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:33:52 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:32:22 | `pypi-packages` | `sync_finished` | 2026-12-20 11:32:22 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:32:22 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:32:22 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:30:52 | `pypi-packages` | `sync_finished` | 2026-12-20 11:30:52 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:30:52 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:30:52 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:29:22 | `pypi-packages` | `sync_finished` | 2026-12-20 11:29:22 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:29:22 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:29:22 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:27:52 | `pypi-packages` | `sync_finished` | 2026-12-20 11:27:52 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:27:52 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:27:52 | 1m 30s | — | `success` | 0 |
