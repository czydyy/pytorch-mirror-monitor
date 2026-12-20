# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 21:12:12`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1380` 次 ｜ **可用率**：`99.93%`（成功 `1379` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2123.3 ms` ｜ P95 `4333.0 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 21:11:44 | `success / 0` | 2036 | 39s / 1m 30s / 1m 31s / 24h 37m | 19:xx(122), 20:xx(122), 18:xx(101), 21:xx(88) |
| `pytorch-wheels` | `idle` | 2026-12-20 21:11:44 | `success / 0` | 2051 | 39s / 1m 30s / 1m 31s / 4h 41m | 20:xx(125), 19:xx(122), 18:xx(101), 21:xx(88) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 21:11:44 | `pypi-packages` | `sync_finished` | 2026-12-20 21:11:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:11:44 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:11:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:10:14 | `pypi-packages` | `sync_finished` | 2026-12-20 21:10:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:10:14 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:10:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:08:44 | `pypi-packages` | `sync_finished` | 2026-12-20 21:08:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:08:44 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:08:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:07:14 | `pypi-packages` | `sync_finished` | 2026-12-20 21:07:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:07:14 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:07:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:05:44 | `pypi-packages` | `sync_finished` | 2026-12-20 21:05:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:05:44 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:05:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:04:14 | `pypi-packages` | `sync_finished` | 2026-12-20 21:04:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:04:14 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:04:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:02:43 | `pypi-packages` | `sync_finished` | 2026-12-20 21:02:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:02:43 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:02:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:01:14 | `pypi-packages` | `sync_finished` | 2026-12-20 21:01:13 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:01:14 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:01:13 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:59:43 | `pypi-packages` | `sync_finished` | 2026-12-20 20:59:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:59:43 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:59:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:58:13 | `pypi-packages` | `sync_finished` | 2026-12-20 20:58:13 | 54s | — | `success` | 0 |
| 2026-12-20 20:58:13 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:58:13 | 54s | — | `success` | 0 |
| 2026-12-20 20:57:20 | `pypi-packages` | `sync_finished` | 2026-12-20 20:57:20 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:57:20 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:57:20 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:55:50 | `pypi-packages` | `sync_finished` | 2026-12-20 20:55:49 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:55:50 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:55:49 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:54:20 | `pypi-packages` | `sync_finished` | 2026-12-20 20:54:20 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:54:20 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:54:20 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:52:49 | `pypi-packages` | `sync_finished` | 2026-12-20 20:52:49 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:52:49 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:52:49 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:51:19 | `pypi-packages` | `sync_finished` | 2026-12-20 20:51:19 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:51:19 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:51:19 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:49:49 | `pypi-packages` | `sync_finished` | 2026-12-20 20:49:49 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:49:49 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:49:49 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:48:19 | `pypi-packages` | `sync_finished` | 2026-12-20 20:48:19 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:48:19 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:48:19 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:46:49 | `pypi-packages` | `sync_finished` | 2026-12-20 20:46:49 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:46:49 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:46:49 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:45:19 | `pypi-packages` | `sync_finished` | 2026-12-20 20:45:19 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:45:19 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:45:19 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:43:49 | `pypi-packages` | `sync_finished` | 2026-12-20 20:43:49 | 1m 2s | — | `success` | 0 |
| 2026-12-20 20:43:49 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:43:49 | 1m 2s | — | `success` | 0 |
| 2026-12-20 20:42:48 | `pypi-packages` | `sync_finished` | 2026-12-20 20:42:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:42:48 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:42:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:41:18 | `pypi-packages` | `sync_finished` | 2026-12-20 20:41:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:41:18 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:41:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:39:48 | `pypi-packages` | `sync_finished` | 2026-12-20 20:39:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:39:48 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:39:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:38:18 | `pypi-packages` | `sync_finished` | 2026-12-20 20:38:17 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:38:18 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:38:17 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:36:47 | `pypi-packages` | `sync_finished` | 2026-12-20 20:36:47 | 1m 30s | — | `success` | 0 |
| 2026-12-20 20:36:47 | `pytorch-wheels` | `sync_finished` | 2026-12-20 20:36:47 | 1m 30s | — | `success` | 0 |
