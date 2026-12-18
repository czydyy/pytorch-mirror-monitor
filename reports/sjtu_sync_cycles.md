# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 02:41:52`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`870` 次 ｜ **可用率**：`99.89%`（成功 `869` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1526.4 ms` ｜ P95 `3756.7 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 02:41:23 | `success / 0` | 336 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 23:xx(41), 00:xx(41), 19:xx(40) |
| `pytorch-wheels` | `idle` | 2026-12-19 02:41:23 | `success / 0` | 351 | 39s / 1m 30s / 2h 25m / 4h 41m | 00:xx(44), 20:xx(43), 01:xx(42), 23:xx(41) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 02:41:23 | `pypi-packages` | `sync_finished` | 2026-12-19 02:41:23 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:41:23 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:41:23 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:39:53 | `pypi-packages` | `sync_finished` | 2026-12-19 02:39:53 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:39:53 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:39:53 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:38:23 | `pypi-packages` | `sync_finished` | 2026-12-19 02:38:23 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:38:23 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:38:23 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:36:53 | `pypi-packages` | `sync_finished` | 2026-12-19 02:36:53 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:36:53 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:36:53 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:35:23 | `pypi-packages` | `sync_finished` | 2026-12-19 02:35:23 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:35:23 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:35:23 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:33:53 | `pypi-packages` | `sync_finished` | 2026-12-19 02:33:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:33:53 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:33:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:32:23 | `pypi-packages` | `sync_finished` | 2026-12-19 02:32:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:32:23 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:32:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:30:53 | `pypi-packages` | `sync_finished` | 2026-12-19 02:30:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:30:53 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:30:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:29:22 | `pypi-packages` | `sync_finished` | 2026-12-19 02:29:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:29:22 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:29:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:27:53 | `pypi-packages` | `sync_finished` | 2026-12-19 02:27:53 | 1m 8s | — | `success` | 0 |
| 2026-12-19 02:27:53 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:27:53 | 1m 8s | — | `success` | 0 |
| 2026-12-19 02:26:45 | `pypi-packages` | `sync_finished` | 2026-12-19 02:26:45 | 1m 31s | — | `success` | 0 |
| 2026-12-19 02:26:45 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:26:45 | 1m 31s | — | `success` | 0 |
| 2026-12-19 02:25:14 | `pypi-packages` | `sync_finished` | 2026-12-19 02:25:14 | 1m 29s | — | `success` | 0 |
| 2026-12-19 02:25:14 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:25:14 | 1m 29s | — | `success` | 0 |
| 2026-12-19 02:23:45 | `pypi-packages` | `sync_finished` | 2026-12-19 02:23:45 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:23:45 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:23:45 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:22:15 | `pypi-packages` | `sync_finished` | 2026-12-19 02:22:15 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:22:15 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:22:15 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:20:45 | `pypi-packages` | `sync_finished` | 2026-12-19 02:20:45 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:20:45 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:20:45 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:19:15 | `pypi-packages` | `sync_finished` | 2026-12-19 02:19:15 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:19:15 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:19:15 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:17:45 | `pypi-packages` | `sync_finished` | 2026-12-19 02:17:44 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:17:45 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:17:44 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:16:14 | `pypi-packages` | `sync_finished` | 2026-12-19 02:16:14 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:16:14 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:16:14 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:14:45 | `pypi-packages` | `sync_finished` | 2026-12-19 02:14:44 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:14:45 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:14:44 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:13:14 | `pypi-packages` | `sync_finished` | 2026-12-19 02:13:14 | 39s | — | `success` | 0 |
| 2026-12-19 02:13:14 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:13:14 | 39s | — | `success` | 0 |
| 2026-12-19 02:12:35 | `pypi-packages` | `sync_finished` | 2026-12-19 02:12:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:12:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:12:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:11:05 | `pypi-packages` | `sync_finished` | 2026-12-19 02:11:05 | 1m 41s | — | `success` | 0 |
| 2026-12-19 02:11:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:11:05 | 1m 41s | — | `success` | 0 |
| 2026-12-19 02:09:24 | `pypi-packages` | `sync_finished` | 2026-12-19 02:09:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:09:24 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:09:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:07:54 | `pypi-packages` | `sync_finished` | 2026-12-19 02:07:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:07:54 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:07:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:06:24 | `pypi-packages` | `sync_finished` | 2026-12-19 02:06:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 02:06:24 | `pytorch-wheels` | `sync_finished` | 2026-12-19 02:06:24 | 1m 30s | — | `success` | 0 |
