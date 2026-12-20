# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 11:34:22`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1266` 次 ｜ **可用率**：`99.92%`（成功 `1265` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2035.2 ms` ｜ P95 `4277.4 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 11:33:52 | `success / 0` | 1656 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 23:xx(83), 00:xx(83), 01:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 11:33:52 | `success / 0` | 1671 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 02:xx(84), 20:xx(83), 08:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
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
| 2026-12-20 11:26:22 | `pypi-packages` | `sync_finished` | 2026-12-20 11:26:22 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:26:22 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:26:22 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:24:52 | `pypi-packages` | `sync_finished` | 2026-12-20 11:24:52 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:24:52 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:24:52 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:23:22 | `pypi-packages` | `sync_finished` | 2026-12-20 11:23:22 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:23:22 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:23:22 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:21:52 | `pypi-packages` | `sync_finished` | 2026-12-20 11:21:52 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:21:52 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:21:52 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:20:22 | `pypi-packages` | `sync_finished` | 2026-12-20 11:20:22 | 1m 41s | — | `success` | 0 |
| 2026-12-20 11:20:22 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:20:22 | 1m 41s | — | `success` | 0 |
| 2026-12-20 11:18:41 | `pypi-packages` | `sync_finished` | 2026-12-20 11:18:41 | 1m 31s | — | `success` | 0 |
| 2026-12-20 11:18:41 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:18:41 | 1m 31s | — | `success` | 0 |
| 2026-12-20 11:17:10 | `pypi-packages` | `sync_finished` | 2026-12-20 11:17:10 | 1m 29s | — | `success` | 0 |
| 2026-12-20 11:17:10 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:17:10 | 1m 29s | — | `success` | 0 |
| 2026-12-20 11:15:41 | `pypi-packages` | `sync_finished` | 2026-12-20 11:15:41 | 1m 31s | — | `success` | 0 |
| 2026-12-20 11:15:41 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:15:41 | 1m 31s | — | `success` | 0 |
| 2026-12-20 11:14:10 | `pypi-packages` | `sync_finished` | 2026-12-20 11:14:10 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:14:10 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:14:10 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:12:40 | `pypi-packages` | `sync_finished` | 2026-12-20 11:12:40 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:12:40 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:12:40 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:11:10 | `pypi-packages` | `sync_finished` | 2026-12-20 11:11:10 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:11:10 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:11:10 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:09:40 | `pypi-packages` | `sync_finished` | 2026-12-20 11:09:40 | 1m 29s | — | `success` | 0 |
| 2026-12-20 11:09:40 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:09:40 | 1m 29s | — | `success` | 0 |
| 2026-12-20 11:08:11 | `pypi-packages` | `sync_finished` | 2026-12-20 11:08:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:08:11 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:08:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:06:41 | `pypi-packages` | `sync_finished` | 2026-12-20 11:06:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:06:41 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:06:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 11:05:11 | `pypi-packages` | `sync_finished` | 2026-12-20 11:05:11 | 16m 39s | — | `success` | 0 |
| 2026-12-20 11:05:11 | `pytorch-wheels` | `sync_finished` | 2026-12-20 11:05:11 | 16m 39s | — | `success` | 0 |
| 2026-12-20 10:48:32 | `pypi-packages` | `sync_finished` | 2026-12-20 10:48:32 | 1m 29s | — | `success` | 0 |
| 2026-12-20 10:48:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 10:48:32 | 1m 29s | — | `success` | 0 |
| 2026-12-20 10:47:03 | `pypi-packages` | `sync_finished` | 2026-12-20 10:47:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:47:03 | `pytorch-wheels` | `sync_finished` | 2026-12-20 10:47:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:45:33 | `pypi-packages` | `sync_finished` | 2026-12-20 10:45:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:45:33 | `pytorch-wheels` | `sync_finished` | 2026-12-20 10:45:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 10:44:02 | `pypi-packages` | `sync_finished` | 2026-12-20 10:44:02 | 1m 31s | — | `success` | 0 |
| 2026-12-20 10:44:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 10:44:02 | 1m 31s | — | `success` | 0 |
| 2026-12-20 10:42:32 | `pypi-packages` | `sync_finished` | 2026-12-20 10:42:31 | 1m 29s | — | `success` | 0 |
| 2026-12-20 10:42:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 10:42:31 | 1m 29s | — | `success` | 0 |
