# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 12:00:32`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`981` 次 ｜ **可用率**：`99.90%`（成功 `980` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1797.2 ms` ｜ P95 `3948.4 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 12:00:03 | `success / 0` | 706 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 23:xx(41), 00:xx(41) |
| `pytorch-wheels` | `idle` | 2026-12-19 12:00:03 | `success / 0` | 721 | 39s / 1m 30s / 1m 32s / 4h 41m | 00:xx(44), 20:xx(43), 01:xx(42), 02:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 12:00:03 | `pypi-packages` | `sync_finished` | 2026-12-19 12:00:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 12:00:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 12:00:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:58:32 | `pypi-packages` | `sync_finished` | 2026-12-19 11:58:32 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:58:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:58:32 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:57:03 | `pypi-packages` | `sync_finished` | 2026-12-19 11:57:03 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:57:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:57:03 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:55:33 | `pypi-packages` | `sync_finished` | 2026-12-19 11:55:32 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:55:33 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:55:32 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:54:03 | `pypi-packages` | `sync_finished` | 2026-12-19 11:54:03 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:54:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:54:03 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:52:32 | `pypi-packages` | `sync_finished` | 2026-12-19 11:52:32 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:52:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:52:32 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:51:03 | `pypi-packages` | `sync_finished` | 2026-12-19 11:51:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:51:03 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:51:03 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:49:33 | `pypi-packages` | `sync_finished` | 2026-12-19 11:49:33 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:49:33 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:49:33 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:48:02 | `pypi-packages` | `sync_finished` | 2026-12-19 11:48:02 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:48:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:48:02 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:46:33 | `pypi-packages` | `sync_finished` | 2026-12-19 11:46:33 | 52s | — | `success` | 0 |
| 2026-12-19 11:46:33 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:46:33 | 52s | — | `success` | 0 |
| 2026-12-19 11:45:41 | `pypi-packages` | `sync_finished` | 2026-12-19 11:45:41 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:45:41 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:45:41 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:44:11 | `pypi-packages` | `sync_finished` | 2026-12-19 11:44:11 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:44:11 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:44:11 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:42:42 | `pypi-packages` | `sync_finished` | 2026-12-19 11:42:41 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:42:42 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:42:41 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:41:12 | `pypi-packages` | `sync_finished` | 2026-12-19 11:41:11 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:41:12 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:41:11 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:39:41 | `pypi-packages` | `sync_finished` | 2026-12-19 11:39:41 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:39:41 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:39:41 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:38:11 | `pypi-packages` | `sync_finished` | 2026-12-19 11:38:11 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:38:11 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:38:11 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:36:41 | `pypi-packages` | `sync_finished` | 2026-12-19 11:36:41 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:36:41 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:36:41 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:35:11 | `pypi-packages` | `sync_finished` | 2026-12-19 11:35:11 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:35:11 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:35:11 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:33:41 | `pypi-packages` | `sync_finished` | 2026-12-19 11:33:41 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:33:41 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:33:41 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:32:11 | `pypi-packages` | `sync_finished` | 2026-12-19 11:32:11 | 54s | — | `success` | 0 |
| 2026-12-19 11:32:11 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:32:11 | 54s | — | `success` | 0 |
| 2026-12-19 11:31:17 | `pypi-packages` | `sync_finished` | 2026-12-19 11:31:17 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:31:17 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:31:17 | 1m 29s | — | `success` | 0 |
| 2026-12-19 11:29:48 | `pypi-packages` | `sync_finished` | 2026-12-19 11:29:48 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:29:48 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:29:48 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:28:18 | `pypi-packages` | `sync_finished` | 2026-12-19 11:28:18 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:28:18 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:28:18 | 1m 31s | — | `success` | 0 |
| 2026-12-19 11:26:47 | `pypi-packages` | `sync_finished` | 2026-12-19 11:26:47 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:26:47 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:26:47 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:25:17 | `pypi-packages` | `sync_finished` | 2026-12-19 11:25:17 | 1m 30s | — | `success` | 0 |
| 2026-12-19 11:25:17 | `pytorch-wheels` | `sync_finished` | 2026-12-19 11:25:17 | 1m 30s | — | `success` | 0 |
