# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 20:34:01`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1086` 次 ｜ **可用率**：`99.91%`（成功 `1085` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1929.0 ms` ｜ P95 `4266.5 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 20:33:34 | `success / 0` | 1056 | 39s / 1m 30s / 1m 31s / 24h 37m | 19:xx(80), 20:xx(63), 18:xx(60), 14:xx(44) |
| `pytorch-wheels` | `idle` | 2026-12-19 20:33:34 | `success / 0` | 1071 | 39s / 1m 30s / 1m 31s / 4h 41m | 19:xx(80), 20:xx(66), 18:xx(60), 16:xx(45) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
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
| 2026-12-19 20:26:03 | `pypi-packages` | `sync_finished` | 2026-12-19 20:26:02 | 1m 29s | — | `success` | 0 |
| 2026-12-19 20:26:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:26:02 | 1m 29s | — | `success` | 0 |
| 2026-12-19 20:24:33 | `pypi-packages` | `sync_finished` | 2026-12-19 20:24:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:24:33 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:24:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:23:03 | `pypi-packages` | `sync_finished` | 2026-12-19 20:23:03 | 1m 31s | — | `success` | 0 |
| 2026-12-19 20:23:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:23:03 | 1m 31s | — | `success` | 0 |
| 2026-12-19 20:21:32 | `pypi-packages` | `sync_finished` | 2026-12-19 20:21:32 | 1m 29s | — | `success` | 0 |
| 2026-12-19 20:21:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:21:32 | 1m 29s | — | `success` | 0 |
| 2026-12-19 20:20:03 | `pypi-packages` | `sync_finished` | 2026-12-19 20:20:03 | 1m 12s | — | `success` | 0 |
| 2026-12-19 20:20:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:20:03 | 1m 12s | — | `success` | 0 |
| 2026-12-19 20:18:51 | `pypi-packages` | `sync_finished` | 2026-12-19 20:18:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:18:51 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:18:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:17:21 | `pypi-packages` | `sync_finished` | 2026-12-19 20:17:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:17:21 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:17:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:15:51 | `pypi-packages` | `sync_finished` | 2026-12-19 20:15:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:15:51 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:15:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:14:21 | `pypi-packages` | `sync_finished` | 2026-12-19 20:14:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:14:21 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:14:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:12:51 | `pypi-packages` | `sync_finished` | 2026-12-19 20:12:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:12:51 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:12:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:11:21 | `pypi-packages` | `sync_finished` | 2026-12-19 20:11:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:11:21 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:11:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:09:51 | `pypi-packages` | `sync_finished` | 2026-12-19 20:09:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:09:51 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:09:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:08:21 | `pypi-packages` | `sync_finished` | 2026-12-19 20:08:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:08:21 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:08:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:06:51 | `pypi-packages` | `sync_finished` | 2026-12-19 20:06:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:06:51 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:06:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:05:21 | `pypi-packages` | `sync_finished` | 2026-12-19 20:05:21 | 1m 46s | — | `success` | 0 |
| 2026-12-19 20:05:21 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:05:21 | 1m 46s | — | `success` | 0 |
| 2026-12-19 20:03:35 | `pypi-packages` | `sync_finished` | 2026-12-19 20:03:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:03:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:03:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:02:05 | `pypi-packages` | `sync_finished` | 2026-12-19 20:02:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:02:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:02:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:00:35 | `pypi-packages` | `sync_finished` | 2026-12-19 20:00:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 20:00:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 20:00:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:59:05 | `pypi-packages` | `sync_finished` | 2026-12-19 19:59:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:59:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:59:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 19:57:34 | `pypi-packages` | `sync_finished` | 2026-12-19 19:57:34 | 1m 29s | — | `success` | 0 |
| 2026-12-19 19:57:34 | `pytorch-wheels` | `sync_finished` | 2026-12-19 19:57:34 | 1m 29s | — | `success` | 0 |
