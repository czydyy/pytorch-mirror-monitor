# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 14:01:39`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1293` 次 ｜ **可用率**：`99.92%`（成功 `1292` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2044.2 ms` ｜ P95 `4284.8 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 14:01:11 | `success / 0` | 1746 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 13:xx(84), 23:xx(83), 00:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 14:01:11 | `success / 0` | 1761 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 02:xx(84), 13:xx(84), 20:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 14:01:11 | `pypi-packages` | `sync_finished` | 2026-12-20 14:01:11 | 1m 31s | — | `success` | 0 |
| 2026-12-20 14:01:11 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:01:11 | 1m 31s | — | `success` | 0 |
| 2026-12-20 13:59:41 | `pypi-packages` | `sync_finished` | 2026-12-20 13:59:40 | 1m 29s | — | `success` | 0 |
| 2026-12-20 13:59:41 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:59:40 | 1m 29s | — | `success` | 0 |
| 2026-12-20 13:58:11 | `pypi-packages` | `sync_finished` | 2026-12-20 13:58:11 | 1m 31s | — | `success` | 0 |
| 2026-12-20 13:58:11 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:58:11 | 1m 31s | — | `success` | 0 |
| 2026-12-20 13:56:40 | `pypi-packages` | `sync_finished` | 2026-12-20 13:56:40 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:56:40 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:56:40 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:55:10 | `pypi-packages` | `sync_finished` | 2026-12-20 13:55:10 | 1m 29s | — | `success` | 0 |
| 2026-12-20 13:55:10 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:55:10 | 1m 29s | — | `success` | 0 |
| 2026-12-20 13:53:41 | `pypi-packages` | `sync_finished` | 2026-12-20 13:53:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:53:41 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:53:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:52:11 | `pypi-packages` | `sync_finished` | 2026-12-20 13:52:11 | 1m 31s | — | `success` | 0 |
| 2026-12-20 13:52:11 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:52:11 | 1m 31s | — | `success` | 0 |
| 2026-12-20 13:50:40 | `pypi-packages` | `sync_finished` | 2026-12-20 13:50:40 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:50:40 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:50:40 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:49:11 | `pypi-packages` | `sync_finished` | 2026-12-20 13:49:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:49:11 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:49:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:47:41 | `pypi-packages` | `sync_finished` | 2026-12-20 13:47:41 | 57s | — | `success` | 0 |
| 2026-12-20 13:47:41 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:47:41 | 57s | — | `success` | 0 |
| 2026-12-20 13:46:44 | `pypi-packages` | `sync_finished` | 2026-12-20 13:46:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:46:44 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:46:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:45:14 | `pypi-packages` | `sync_finished` | 2026-12-20 13:45:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:45:14 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:45:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:43:44 | `pypi-packages` | `sync_finished` | 2026-12-20 13:43:43 | 1m 31s | — | `success` | 0 |
| 2026-12-20 13:43:44 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:43:43 | 1m 31s | — | `success` | 0 |
| 2026-12-20 13:42:13 | `pypi-packages` | `sync_finished` | 2026-12-20 13:42:13 | 1m 29s | — | `success` | 0 |
| 2026-12-20 13:42:13 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:42:13 | 1m 29s | — | `success` | 0 |
| 2026-12-20 13:40:43 | `pypi-packages` | `sync_finished` | 2026-12-20 13:40:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:40:43 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:40:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:39:14 | `pypi-packages` | `sync_finished` | 2026-12-20 13:39:13 | 1m 31s | — | `success` | 0 |
| 2026-12-20 13:39:14 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:39:13 | 1m 31s | — | `success` | 0 |
| 2026-12-20 13:37:43 | `pypi-packages` | `sync_finished` | 2026-12-20 13:37:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:37:43 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:37:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:36:12 | `pypi-packages` | `sync_finished` | 2026-12-20 13:36:12 | 1m 29s | — | `success` | 0 |
| 2026-12-20 13:36:12 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:36:12 | 1m 29s | — | `success` | 0 |
| 2026-12-20 13:34:43 | `pypi-packages` | `sync_finished` | 2026-12-20 13:34:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:34:43 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:34:43 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:33:13 | `pypi-packages` | `sync_finished` | 2026-12-20 13:33:13 | 50s | — | `success` | 0 |
| 2026-12-20 13:33:13 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:33:13 | 50s | — | `success` | 0 |
| 2026-12-20 13:32:23 | `pypi-packages` | `sync_finished` | 2026-12-20 13:32:23 | 1m 31s | — | `success` | 0 |
| 2026-12-20 13:32:23 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:32:23 | 1m 31s | — | `success` | 0 |
| 2026-12-20 13:30:52 | `pypi-packages` | `sync_finished` | 2026-12-20 13:30:52 | 1m 29s | — | `success` | 0 |
| 2026-12-20 13:30:52 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:30:52 | 1m 29s | — | `success` | 0 |
| 2026-12-20 13:29:23 | `pypi-packages` | `sync_finished` | 2026-12-20 13:29:23 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:29:23 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:29:23 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:27:53 | `pypi-packages` | `sync_finished` | 2026-12-20 13:27:53 | 1m 31s | — | `success` | 0 |
| 2026-12-20 13:27:53 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:27:53 | 1m 31s | — | `success` | 0 |
| 2026-12-20 13:26:22 | `pypi-packages` | `sync_finished` | 2026-12-20 13:26:22 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:26:22 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:26:22 | 1m 30s | — | `success` | 0 |
