# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 03:22:13`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1170` 次 ｜ **可用率**：`99.91%`（成功 `1169` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1987.2 ms` ｜ P95 `4303.3 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 03:21:43 | `success / 0` | 1336 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 23:xx(83), 00:xx(83), 01:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 03:21:43 | `success / 0` | 1351 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 02:xx(84), 20:xx(83), 23:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 03:21:43 | `pypi-packages` | `sync_finished` | 2026-12-20 03:21:43 | 1m 29s | — | `success` | 0 |
| 2026-12-20 03:21:43 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:21:43 | 1m 29s | — | `success` | 0 |
| 2026-12-20 03:20:14 | `pypi-packages` | `sync_finished` | 2026-12-20 03:20:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:20:14 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:20:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:18:44 | `pypi-packages` | `sync_finished` | 2026-12-20 03:18:44 | 1m 31s | — | `success` | 0 |
| 2026-12-20 03:18:44 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:18:44 | 1m 31s | — | `success` | 0 |
| 2026-12-20 03:17:13 | `pypi-packages` | `sync_finished` | 2026-12-20 03:17:13 | 1m 29s | — | `success` | 0 |
| 2026-12-20 03:17:13 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:17:13 | 1m 29s | — | `success` | 0 |
| 2026-12-20 03:15:44 | `pypi-packages` | `sync_finished` | 2026-12-20 03:15:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:15:44 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:15:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:14:14 | `pypi-packages` | `sync_finished` | 2026-12-20 03:14:14 | 1m 31s | — | `success` | 0 |
| 2026-12-20 03:14:14 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:14:14 | 1m 31s | — | `success` | 0 |
| 2026-12-20 03:12:43 | `pypi-packages` | `sync_finished` | 2026-12-20 03:12:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:12:43 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:12:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:11:13 | `pypi-packages` | `sync_finished` | 2026-12-20 03:11:13 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:11:13 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:11:13 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:09:43 | `pypi-packages` | `sync_finished` | 2026-12-20 03:09:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:09:43 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:09:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:08:13 | `pypi-packages` | `sync_finished` | 2026-12-20 03:08:13 | 52s | — | `success` | 0 |
| 2026-12-20 03:08:13 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:08:13 | 52s | — | `success` | 0 |
| 2026-12-20 03:07:21 | `pypi-packages` | `sync_finished` | 2026-12-20 03:07:21 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:07:21 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:07:21 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:05:51 | `pypi-packages` | `sync_finished` | 2026-12-20 03:05:50 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:05:51 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:05:50 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:04:21 | `pypi-packages` | `sync_finished` | 2026-12-20 03:04:21 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:04:21 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:04:21 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:02:51 | `pypi-packages` | `sync_finished` | 2026-12-20 03:02:51 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:02:51 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:02:51 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:01:21 | `pypi-packages` | `sync_finished` | 2026-12-20 03:01:20 | 1m 30s | — | `success` | 0 |
| 2026-12-20 03:01:21 | `pytorch-wheels` | `sync_finished` | 2026-12-20 03:01:20 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:59:51 | `pypi-packages` | `sync_finished` | 2026-12-20 02:59:51 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:59:51 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:59:51 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:58:21 | `pypi-packages` | `sync_finished` | 2026-12-20 02:58:21 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:58:21 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:58:21 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:56:51 | `pypi-packages` | `sync_finished` | 2026-12-20 02:56:50 | 1m 31s | — | `success` | 0 |
| 2026-12-20 02:56:51 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:56:50 | 1m 31s | — | `success` | 0 |
| 2026-12-20 02:55:20 | `pypi-packages` | `sync_finished` | 2026-12-20 02:55:20 | 1m 29s | — | `success` | 0 |
| 2026-12-20 02:55:20 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:55:20 | 1m 29s | — | `success` | 0 |
| 2026-12-20 02:53:51 | `pypi-packages` | `sync_finished` | 2026-12-20 02:53:50 | 51s | — | `success` | 0 |
| 2026-12-20 02:53:51 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:53:50 | 51s | — | `success` | 0 |
| 2026-12-20 02:52:59 | `pypi-packages` | `sync_finished` | 2026-12-20 02:52:59 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:52:59 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:52:59 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:51:29 | `pypi-packages` | `sync_finished` | 2026-12-20 02:51:29 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:51:29 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:51:29 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:49:59 | `pypi-packages` | `sync_finished` | 2026-12-20 02:49:59 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:49:59 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:49:59 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:48:29 | `pypi-packages` | `sync_finished` | 2026-12-20 02:48:29 | 1m 31s | — | `success` | 0 |
| 2026-12-20 02:48:29 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:48:29 | 1m 31s | — | `success` | 0 |
| 2026-12-20 02:46:58 | `pypi-packages` | `sync_finished` | 2026-12-20 02:46:58 | 1m 29s | — | `success` | 0 |
| 2026-12-20 02:46:58 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:46:58 | 1m 29s | — | `success` | 0 |
