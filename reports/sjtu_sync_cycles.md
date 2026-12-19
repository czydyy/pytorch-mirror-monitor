# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 07:00:49`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1215` 次 ｜ **可用率**：`99.92%`（成功 `1214` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2007.8 ms` ｜ P95 `4292.3 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 07:00:21 | `success / 0` | 1486 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 23:xx(83), 00:xx(83), 01:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 07:00:21 | `success / 0` | 1501 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 02:xx(84), 20:xx(83), 23:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 07:00:21 | `pypi-packages` | `sync_finished` | 2026-12-20 07:00:21 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:00:21 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:00:21 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:58:51 | `pypi-packages` | `sync_finished` | 2026-12-20 06:58:51 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:58:51 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:58:51 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:57:21 | `pypi-packages` | `sync_finished` | 2026-12-20 06:57:20 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:57:21 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:57:20 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:55:50 | `pypi-packages` | `sync_finished` | 2026-12-20 06:55:50 | 1m 31s | — | `success` | 0 |
| 2026-12-20 06:55:50 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:55:50 | 1m 31s | — | `success` | 0 |
| 2026-12-20 06:54:20 | `pypi-packages` | `sync_finished` | 2026-12-20 06:54:19 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:54:20 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:54:19 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:52:50 | `pypi-packages` | `sync_finished` | 2026-12-20 06:52:49 | 1m 29s | — | `success` | 0 |
| 2026-12-20 06:52:50 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:52:49 | 1m 29s | — | `success` | 0 |
| 2026-12-20 06:51:20 | `pypi-packages` | `sync_finished` | 2026-12-20 06:51:20 | 1m 31s | — | `success` | 0 |
| 2026-12-20 06:51:20 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:51:20 | 1m 31s | — | `success` | 0 |
| 2026-12-20 06:49:49 | `pypi-packages` | `sync_finished` | 2026-12-20 06:49:49 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:49:49 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:49:49 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:48:19 | `pypi-packages` | `sync_finished` | 2026-12-20 06:48:19 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:48:19 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:48:19 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:46:49 | `pypi-packages` | `sync_finished` | 2026-12-20 06:46:49 | 49s | — | `success` | 0 |
| 2026-12-20 06:46:49 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:46:49 | 49s | — | `success` | 0 |
| 2026-12-20 06:46:01 | `pypi-packages` | `sync_finished` | 2026-12-20 06:46:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:46:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:46:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:44:30 | `pypi-packages` | `sync_finished` | 2026-12-20 06:44:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:44:30 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:44:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:43:00 | `pypi-packages` | `sync_finished` | 2026-12-20 06:43:00 | 1m 31s | — | `success` | 0 |
| 2026-12-20 06:43:00 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:43:00 | 1m 31s | — | `success` | 0 |
| 2026-12-20 06:41:29 | `pypi-packages` | `sync_finished` | 2026-12-20 06:41:29 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:41:29 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:41:29 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:39:59 | `pypi-packages` | `sync_finished` | 2026-12-20 06:39:59 | 1m 29s | — | `success` | 0 |
| 2026-12-20 06:39:59 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:39:59 | 1m 29s | — | `success` | 0 |
| 2026-12-20 06:38:30 | `pypi-packages` | `sync_finished` | 2026-12-20 06:38:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:38:30 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:38:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:37:00 | `pypi-packages` | `sync_finished` | 2026-12-20 06:37:00 | 1m 31s | — | `success` | 0 |
| 2026-12-20 06:37:00 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:37:00 | 1m 31s | — | `success` | 0 |
| 2026-12-20 06:35:29 | `pypi-packages` | `sync_finished` | 2026-12-20 06:35:29 | 1m 29s | — | `success` | 0 |
| 2026-12-20 06:35:29 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:35:29 | 1m 29s | — | `success` | 0 |
| 2026-12-20 06:34:00 | `pypi-packages` | `sync_finished` | 2026-12-20 06:34:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:34:00 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:34:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:32:30 | `pypi-packages` | `sync_finished` | 2026-12-20 06:32:30 | 51s | — | `success` | 0 |
| 2026-12-20 06:32:30 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:32:30 | 51s | — | `success` | 0 |
| 2026-12-20 06:31:39 | `pypi-packages` | `sync_finished` | 2026-12-20 06:31:39 | 1m 29s | — | `success` | 0 |
| 2026-12-20 06:31:39 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:31:39 | 1m 29s | — | `success` | 0 |
| 2026-12-20 06:30:10 | `pypi-packages` | `sync_finished` | 2026-12-20 06:30:09 | 1m 31s | — | `success` | 0 |
| 2026-12-20 06:30:10 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:30:09 | 1m 31s | — | `success` | 0 |
| 2026-12-20 06:28:39 | `pypi-packages` | `sync_finished` | 2026-12-20 06:28:39 | 1m 29s | — | `success` | 0 |
| 2026-12-20 06:28:39 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:28:39 | 1m 29s | — | `success` | 0 |
| 2026-12-20 06:27:09 | `pypi-packages` | `sync_finished` | 2026-12-20 06:27:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:27:09 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:27:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:25:39 | `pypi-packages` | `sync_finished` | 2026-12-20 06:25:39 | 1m 30s | — | `success` | 0 |
| 2026-12-20 06:25:39 | `pytorch-wheels` | `sync_finished` | 2026-12-20 06:25:39 | 1m 30s | — | `success` | 0 |
