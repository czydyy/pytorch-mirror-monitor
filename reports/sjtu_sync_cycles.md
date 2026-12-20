# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 22:09:38`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1392` 次 ｜ **可用率**：`99.93%`（成功 `1391` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2127.2 ms` ｜ P95 `4333.9 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 22:09:10 | `success / 0` | 2076 | 39s / 1m 30s / 1m 31s / 24h 37m | 19:xx(122), 20:xx(122), 21:xx(121), 18:xx(101) |
| `pytorch-wheels` | `idle` | 2026-12-20 22:09:10 | `success / 0` | 2091 | 39s / 1m 30s / 1m 31s / 4h 41m | 20:xx(125), 19:xx(122), 21:xx(121), 18:xx(101) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 22:09:10 | `pypi-packages` | `sync_finished` | 2026-12-20 22:09:10 | 1m 31s | — | `success` | 0 |
| 2026-12-20 22:09:10 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:09:10 | 1m 31s | — | `success` | 0 |
| 2026-12-20 22:07:39 | `pypi-packages` | `sync_finished` | 2026-12-20 22:07:39 | 1m 29s | — | `success` | 0 |
| 2026-12-20 22:07:39 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:07:39 | 1m 29s | — | `success` | 0 |
| 2026-12-20 22:06:10 | `pypi-packages` | `sync_finished` | 2026-12-20 22:06:10 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:06:10 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:06:10 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:04:40 | `pypi-packages` | `sync_finished` | 2026-12-20 22:04:40 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:04:40 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:04:40 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:03:10 | `pypi-packages` | `sync_finished` | 2026-12-20 22:03:10 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:03:10 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:03:10 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:01:40 | `pypi-packages` | `sync_finished` | 2026-12-20 22:01:40 | 1m 31s | — | `success` | 0 |
| 2026-12-20 22:01:40 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:01:40 | 1m 31s | — | `success` | 0 |
| 2026-12-20 22:00:09 | `pypi-packages` | `sync_finished` | 2026-12-20 22:00:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:00:09 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:00:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:58:39 | `pypi-packages` | `sync_finished` | 2026-12-20 21:58:39 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:58:39 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:58:39 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:57:09 | `pypi-packages` | `sync_finished` | 2026-12-20 21:57:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:57:09 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:57:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:55:40 | `pypi-packages` | `sync_finished` | 2026-12-20 21:55:39 | 51s | — | `success` | 0 |
| 2026-12-20 21:55:40 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:55:39 | 51s | — | `success` | 0 |
| 2026-12-20 21:54:48 | `pypi-packages` | `sync_finished` | 2026-12-20 21:54:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:54:48 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:54:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:53:18 | `pypi-packages` | `sync_finished` | 2026-12-20 21:53:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:53:18 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:53:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:51:48 | `pypi-packages` | `sync_finished` | 2026-12-20 21:51:48 | 1m 31s | — | `success` | 0 |
| 2026-12-20 21:51:48 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:51:48 | 1m 31s | — | `success` | 0 |
| 2026-12-20 21:50:17 | `pypi-packages` | `sync_finished` | 2026-12-20 21:50:17 | 1m 29s | — | `success` | 0 |
| 2026-12-20 21:50:17 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:50:17 | 1m 29s | — | `success` | 0 |
| 2026-12-20 21:48:48 | `pypi-packages` | `sync_finished` | 2026-12-20 21:48:48 | 1m 31s | — | `success` | 0 |
| 2026-12-20 21:48:48 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:48:48 | 1m 31s | — | `success` | 0 |
| 2026-12-20 21:47:17 | `pypi-packages` | `sync_finished` | 2026-12-20 21:47:17 | 1m 29s | — | `success` | 0 |
| 2026-12-20 21:47:17 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:47:17 | 1m 29s | — | `success` | 0 |
| 2026-12-20 21:45:48 | `pypi-packages` | `sync_finished` | 2026-12-20 21:45:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:45:48 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:45:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:44:18 | `pypi-packages` | `sync_finished` | 2026-12-20 21:44:18 | 1m 31s | — | `success` | 0 |
| 2026-12-20 21:44:18 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:44:18 | 1m 31s | — | `success` | 0 |
| 2026-12-20 21:42:47 | `pypi-packages` | `sync_finished` | 2026-12-20 21:42:47 | 1m 29s | — | `success` | 0 |
| 2026-12-20 21:42:47 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:42:47 | 1m 29s | — | `success` | 0 |
| 2026-12-20 21:41:18 | `pypi-packages` | `sync_finished` | 2026-12-20 21:41:18 | 51s | — | `success` | 0 |
| 2026-12-20 21:41:18 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:41:18 | 51s | — | `success` | 0 |
| 2026-12-20 21:40:27 | `pypi-packages` | `sync_finished` | 2026-12-20 21:40:27 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:40:27 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:40:27 | 1m 30s | — | `success` | 0 |
| 2026-12-20 21:38:57 | `pypi-packages` | `sync_finished` | 2026-12-20 21:38:56 | 1m 29s | — | `success` | 0 |
| 2026-12-20 21:38:57 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:38:56 | 1m 29s | — | `success` | 0 |
| 2026-12-20 21:37:27 | `pypi-packages` | `sync_finished` | 2026-12-20 21:37:27 | 1m 31s | — | `success` | 0 |
| 2026-12-20 21:37:27 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:37:27 | 1m 31s | — | `success` | 0 |
| 2026-12-20 21:35:56 | `pypi-packages` | `sync_finished` | 2026-12-20 21:35:56 | 1m 29s | — | `success` | 0 |
| 2026-12-20 21:35:56 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:35:56 | 1m 29s | — | `success` | 0 |
| 2026-12-20 21:34:27 | `pypi-packages` | `sync_finished` | 2026-12-20 21:34:27 | 1m 31s | — | `success` | 0 |
| 2026-12-20 21:34:27 | `pytorch-wheels` | `sync_finished` | 2026-12-20 21:34:27 | 1m 31s | — | `success` | 0 |
