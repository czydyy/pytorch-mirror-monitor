# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 13:41:42`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1002` 次 ｜ **可用率**：`99.90%`（成功 `1001` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1824.9 ms` ｜ P95 `3980.1 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 13:41:13 | `success / 0` | 776 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 12:xx(42), 23:xx(41) |
| `pytorch-wheels` | `idle` | 2026-12-19 13:41:13 | `success / 0` | 791 | 39s / 1m 30s / 1m 31s / 4h 41m | 12:xx(45), 00:xx(44), 20:xx(43), 01:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 13:41:13 | `pypi-packages` | `sync_finished` | 2026-12-19 13:41:13 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:41:13 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:41:13 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:39:43 | `pypi-packages` | `sync_finished` | 2026-12-19 13:39:43 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:39:43 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:39:43 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:38:13 | `pypi-packages` | `sync_finished` | 2026-12-19 13:38:13 | 1m 29s | — | `success` | 0 |
| 2026-12-19 13:38:13 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:38:13 | 1m 29s | — | `success` | 0 |
| 2026-12-19 13:36:44 | `pypi-packages` | `sync_finished` | 2026-12-19 13:36:44 | 1m 31s | — | `success` | 0 |
| 2026-12-19 13:36:44 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:36:44 | 1m 31s | — | `success` | 0 |
| 2026-12-19 13:35:13 | `pypi-packages` | `sync_finished` | 2026-12-19 13:35:13 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:35:13 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:35:13 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:33:43 | `pypi-packages` | `sync_finished` | 2026-12-19 13:33:43 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:33:43 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:33:43 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:32:13 | `pypi-packages` | `sync_finished` | 2026-12-19 13:32:13 | 1m 29s | — | `success` | 0 |
| 2026-12-19 13:32:13 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:32:13 | 1m 29s | — | `success` | 0 |
| 2026-12-19 13:30:43 | `pypi-packages` | `sync_finished` | 2026-12-19 13:30:43 | 1m 31s | — | `success` | 0 |
| 2026-12-19 13:30:43 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:30:43 | 1m 31s | — | `success` | 0 |
| 2026-12-19 13:29:13 | `pypi-packages` | `sync_finished` | 2026-12-19 13:29:13 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:29:13 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:29:13 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:27:43 | `pypi-packages` | `sync_finished` | 2026-12-19 13:27:42 | 51s | — | `success` | 0 |
| 2026-12-19 13:27:43 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:27:42 | 51s | — | `success` | 0 |
| 2026-12-19 13:26:52 | `pypi-packages` | `sync_finished` | 2026-12-19 13:26:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:26:52 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:26:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:25:21 | `pypi-packages` | `sync_finished` | 2026-12-19 13:25:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:25:21 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:25:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:23:51 | `pypi-packages` | `sync_finished` | 2026-12-19 13:23:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:23:51 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:23:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:22:21 | `pypi-packages` | `sync_finished` | 2026-12-19 13:22:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:22:21 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:22:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:20:51 | `pypi-packages` | `sync_finished` | 2026-12-19 13:20:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:20:51 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:20:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:19:21 | `pypi-packages` | `sync_finished` | 2026-12-19 13:19:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:19:21 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:19:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:17:51 | `pypi-packages` | `sync_finished` | 2026-12-19 13:17:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:17:51 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:17:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:16:21 | `pypi-packages` | `sync_finished` | 2026-12-19 13:16:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:16:21 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:16:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:14:51 | `pypi-packages` | `sync_finished` | 2026-12-19 13:14:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:14:51 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:14:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 13:13:21 | `pypi-packages` | `sync_finished` | 2026-12-19 13:13:21 | 1m 2s | — | `success` | 0 |
| 2026-12-19 13:13:21 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:13:21 | 1m 2s | — | `success` | 0 |
| 2026-12-19 13:12:19 | `pypi-packages` | `sync_finished` | 2026-12-19 13:12:19 | 1m 31s | — | `success` | 0 |
| 2026-12-19 13:12:19 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:12:19 | 1m 31s | — | `success` | 0 |
| 2026-12-19 13:10:48 | `pypi-packages` | `sync_finished` | 2026-12-19 13:10:48 | 1m 29s | — | `success` | 0 |
| 2026-12-19 13:10:48 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:10:48 | 1m 29s | — | `success` | 0 |
| 2026-12-19 13:09:19 | `pypi-packages` | `sync_finished` | 2026-12-19 13:09:19 | 1m 31s | — | `success` | 0 |
| 2026-12-19 13:09:19 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:09:19 | 1m 31s | — | `success` | 0 |
| 2026-12-19 13:07:48 | `pypi-packages` | `sync_finished` | 2026-12-19 13:07:48 | 1m 29s | — | `success` | 0 |
| 2026-12-19 13:07:48 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:07:48 | 1m 29s | — | `success` | 0 |
| 2026-12-19 13:06:19 | `pypi-packages` | `sync_finished` | 2026-12-19 13:06:19 | 1m 31s | — | `success` | 0 |
| 2026-12-19 13:06:19 | `pytorch-wheels` | `sync_finished` | 2026-12-19 13:06:19 | 1m 31s | — | `success` | 0 |
