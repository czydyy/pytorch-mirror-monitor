# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 17:49:00`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1053` 次 ｜ **可用率**：`99.91%`（成功 `1052` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1912.5 ms` ｜ P95 `4151.7 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 17:48:32 | `success / 0` | 946 | 39s / 1m 30s / 1m 31s / 24h 37m | 14:xx(44), 15:xx(43), 01:xx(42), 02:xx(42) |
| `pytorch-wheels` | `idle` | 2026-12-19 17:48:32 | `success / 0` | 961 | 39s / 1m 30s / 1m 31s / 4h 41m | 16:xx(45), 12:xx(45), 00:xx(44), 20:xx(43) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 17:48:33 | `pypi-packages` | `sync_finished` | 2026-12-19 17:48:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:48:33 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:48:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:47:02 | `pypi-packages` | `sync_finished` | 2026-12-19 17:47:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:47:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:47:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:45:32 | `pypi-packages` | `sync_finished` | 2026-12-19 17:45:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:45:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:45:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:44:02 | `pypi-packages` | `sync_finished` | 2026-12-19 17:44:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:44:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:44:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:42:32 | `pypi-packages` | `sync_finished` | 2026-12-19 17:42:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:42:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:42:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:41:02 | `pypi-packages` | `sync_finished` | 2026-12-19 17:41:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:41:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:41:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:39:32 | `pypi-packages` | `sync_finished` | 2026-12-19 17:39:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:39:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:39:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:38:02 | `pypi-packages` | `sync_finished` | 2026-12-19 17:38:02 | 1m 31s | — | `success` | 0 |
| 2026-12-19 17:38:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:38:02 | 1m 31s | — | `success` | 0 |
| 2026-12-19 17:36:31 | `pypi-packages` | `sync_finished` | 2026-12-19 17:36:31 | 1m 29s | — | `success` | 0 |
| 2026-12-19 17:36:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:36:31 | 1m 29s | — | `success` | 0 |
| 2026-12-19 17:35:02 | `pypi-packages` | `sync_finished` | 2026-12-19 17:35:02 | 1m 29s | — | `success` | 0 |
| 2026-12-19 17:35:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:35:02 | 1m 29s | — | `success` | 0 |
| 2026-12-19 17:33:33 | `pypi-packages` | `sync_finished` | 2026-12-19 17:33:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:33:33 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:33:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:32:03 | `pypi-packages` | `sync_finished` | 2026-12-19 17:32:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:32:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:32:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:30:33 | `pypi-packages` | `sync_finished` | 2026-12-19 17:30:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:30:33 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:30:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:29:03 | `pypi-packages` | `sync_finished` | 2026-12-19 17:29:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:29:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:29:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:27:33 | `pypi-packages` | `sync_finished` | 2026-12-19 17:27:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:27:33 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:27:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:26:03 | `pypi-packages` | `sync_finished` | 2026-12-19 17:26:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:26:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:26:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:24:33 | `pypi-packages` | `sync_finished` | 2026-12-19 17:24:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:24:33 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:24:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:23:03 | `pypi-packages` | `sync_finished` | 2026-12-19 17:23:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:23:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:23:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:21:33 | `pypi-packages` | `sync_finished` | 2026-12-19 17:21:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:21:33 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:21:33 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:20:03 | `pypi-packages` | `sync_finished` | 2026-12-19 17:20:03 | 1m 6s | — | `success` | 0 |
| 2026-12-19 17:20:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:20:03 | 1m 6s | — | `success` | 0 |
| 2026-12-19 17:18:56 | `pypi-packages` | `sync_finished` | 2026-12-19 17:18:56 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:18:56 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:18:56 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:17:26 | `pypi-packages` | `sync_finished` | 2026-12-19 17:17:26 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:17:26 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:17:26 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:15:56 | `pypi-packages` | `sync_finished` | 2026-12-19 17:15:56 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:15:56 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:15:56 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:14:26 | `pypi-packages` | `sync_finished` | 2026-12-19 17:14:26 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:14:26 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:14:26 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:12:56 | `pypi-packages` | `sync_finished` | 2026-12-19 17:12:56 | 1m 30s | — | `success` | 0 |
| 2026-12-19 17:12:56 | `pytorch-wheels` | `sync_finished` | 2026-12-19 17:12:56 | 1m 30s | — | `success` | 0 |
