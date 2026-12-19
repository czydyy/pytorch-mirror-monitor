# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 21:33:59`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1098` 次 ｜ **可用率**：`99.91%`（成功 `1097` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1938.1 ms` ｜ P95 `4292.7 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 21:33:31 | `success / 0` | 1096 | 39s / 1m 30s / 1m 31s / 24h 37m | 19:xx(80), 20:xx(80), 21:xx(63), 18:xx(60) |
| `pytorch-wheels` | `idle` | 2026-12-19 21:33:31 | `success / 0` | 1111 | 39s / 1m 30s / 1m 31s / 4h 41m | 20:xx(83), 19:xx(80), 21:xx(63), 18:xx(60) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 21:33:31 | `pypi-packages` | `sync_finished` | 2026-12-19 21:33:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:33:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:33:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:32:01 | `pypi-packages` | `sync_finished` | 2026-12-19 21:32:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:32:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:32:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:30:31 | `pypi-packages` | `sync_finished` | 2026-12-19 21:30:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:30:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:30:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:29:01 | `pypi-packages` | `sync_finished` | 2026-12-19 21:29:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:29:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:29:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:27:31 | `pypi-packages` | `sync_finished` | 2026-12-19 21:27:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:27:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:27:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:26:01 | `pypi-packages` | `sync_finished` | 2026-12-19 21:26:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:26:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:26:01 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:24:31 | `pypi-packages` | `sync_finished` | 2026-12-19 21:24:30 | 1m 31s | — | `success` | 0 |
| 2026-12-19 21:24:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:24:30 | 1m 31s | — | `success` | 0 |
| 2026-12-19 21:23:00 | `pypi-packages` | `sync_finished` | 2026-12-19 21:22:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:23:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:22:59 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:21:30 | `pypi-packages` | `sync_finished` | 2026-12-19 21:21:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:21:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:21:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:20:00 | `pypi-packages` | `sync_finished` | 2026-12-19 21:20:00 | 1m 24s | — | `success` | 0 |
| 2026-12-19 21:20:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:20:00 | 1m 24s | — | `success` | 0 |
| 2026-12-19 21:18:35 | `pypi-packages` | `sync_finished` | 2026-12-19 21:18:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 21:18:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:18:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 21:17:04 | `pypi-packages` | `sync_finished` | 2026-12-19 21:17:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 21:17:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:17:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 21:15:35 | `pypi-packages` | `sync_finished` | 2026-12-19 21:15:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:15:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:15:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:14:05 | `pypi-packages` | `sync_finished` | 2026-12-19 21:14:05 | 1m 31s | — | `success` | 0 |
| 2026-12-19 21:14:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:14:05 | 1m 31s | — | `success` | 0 |
| 2026-12-19 21:12:34 | `pypi-packages` | `sync_finished` | 2026-12-19 21:12:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:12:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:12:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:11:04 | `pypi-packages` | `sync_finished` | 2026-12-19 21:11:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 21:11:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:11:04 | 1m 29s | — | `success` | 0 |
| 2026-12-19 21:09:35 | `pypi-packages` | `sync_finished` | 2026-12-19 21:09:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:09:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:09:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:08:05 | `pypi-packages` | `sync_finished` | 2026-12-19 21:08:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:08:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:08:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:06:35 | `pypi-packages` | `sync_finished` | 2026-12-19 21:06:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:06:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:06:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:05:05 | `pypi-packages` | `sync_finished` | 2026-12-19 21:05:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:05:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:05:05 | 1m 30s | — | `success` | 0 |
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
