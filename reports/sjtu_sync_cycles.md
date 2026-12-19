# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 23:02:39`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1116` 次 ｜ **可用率**：`99.91%`（成功 `1115` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1953.3 ms` ｜ P95 `4322.9 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 23:02:10 | `success / 0` | 1156 | 39s / 1m 30s / 1m 31s / 24h 37m | 22:xx(81), 19:xx(80), 20:xx(80), 21:xx(80) |
| `pytorch-wheels` | `idle` | 2026-12-19 23:02:10 | `success / 0` | 1171 | 39s / 1m 30s / 1m 31s / 4h 41m | 20:xx(83), 22:xx(81), 19:xx(80), 21:xx(80) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 23:02:11 | `pypi-packages` | `sync_finished` | 2026-12-19 23:02:10 | 1m 31s | — | `success` | 0 |
| 2026-12-19 23:02:11 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:02:10 | 1m 31s | — | `success` | 0 |
| 2026-12-19 23:00:40 | `pypi-packages` | `sync_finished` | 2026-12-19 23:00:40 | 1m 29s | — | `success` | 0 |
| 2026-12-19 23:00:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:00:40 | 1m 29s | — | `success` | 0 |
| 2026-12-19 22:59:10 | `pypi-packages` | `sync_finished` | 2026-12-19 22:59:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:59:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:59:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:57:40 | `pypi-packages` | `sync_finished` | 2026-12-19 22:57:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:57:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:57:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:56:10 | `pypi-packages` | `sync_finished` | 2026-12-19 22:56:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:56:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:56:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:54:40 | `pypi-packages` | `sync_finished` | 2026-12-19 22:54:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:54:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:54:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:53:10 | `pypi-packages` | `sync_finished` | 2026-12-19 22:53:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:53:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:53:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:51:40 | `pypi-packages` | `sync_finished` | 2026-12-19 22:51:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:51:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:51:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:50:10 | `pypi-packages` | `sync_finished` | 2026-12-19 22:50:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:50:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:50:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:48:40 | `pypi-packages` | `sync_finished` | 2026-12-19 22:48:40 | 50s | — | `success` | 0 |
| 2026-12-19 22:48:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:48:40 | 50s | — | `success` | 0 |
| 2026-12-19 22:47:49 | `pypi-packages` | `sync_finished` | 2026-12-19 22:47:49 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:47:49 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:47:49 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:46:19 | `pypi-packages` | `sync_finished` | 2026-12-19 22:46:19 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:46:19 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:46:19 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:44:49 | `pypi-packages` | `sync_finished` | 2026-12-19 22:44:49 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:44:49 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:44:49 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:43:19 | `pypi-packages` | `sync_finished` | 2026-12-19 22:43:19 | 1m 31s | — | `success` | 0 |
| 2026-12-19 22:43:19 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:43:19 | 1m 31s | — | `success` | 0 |
| 2026-12-19 22:41:48 | `pypi-packages` | `sync_finished` | 2026-12-19 22:41:48 | 1m 29s | — | `success` | 0 |
| 2026-12-19 22:41:48 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:41:48 | 1m 29s | — | `success` | 0 |
| 2026-12-19 22:40:19 | `pypi-packages` | `sync_finished` | 2026-12-19 22:40:19 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:40:19 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:40:19 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:38:49 | `pypi-packages` | `sync_finished` | 2026-12-19 22:38:49 | 1m 31s | — | `success` | 0 |
| 2026-12-19 22:38:49 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:38:49 | 1m 31s | — | `success` | 0 |
| 2026-12-19 22:37:18 | `pypi-packages` | `sync_finished` | 2026-12-19 22:37:18 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:37:18 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:37:18 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:35:48 | `pypi-packages` | `sync_finished` | 2026-12-19 22:35:48 | 1m 29s | — | `success` | 0 |
| 2026-12-19 22:35:48 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:35:48 | 1m 29s | — | `success` | 0 |
| 2026-12-19 22:34:19 | `pypi-packages` | `sync_finished` | 2026-12-19 22:34:19 | 48s | — | `success` | 0 |
| 2026-12-19 22:34:19 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:34:19 | 48s | — | `success` | 0 |
| 2026-12-19 22:33:31 | `pypi-packages` | `sync_finished` | 2026-12-19 22:33:31 | 1m 31s | — | `success` | 0 |
| 2026-12-19 22:33:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:33:31 | 1m 31s | — | `success` | 0 |
| 2026-12-19 22:32:00 | `pypi-packages` | `sync_finished` | 2026-12-19 22:32:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:32:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:32:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:30:30 | `pypi-packages` | `sync_finished` | 2026-12-19 22:30:30 | 1m 29s | — | `success` | 0 |
| 2026-12-19 22:30:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:30:30 | 1m 29s | — | `success` | 0 |
| 2026-12-19 22:29:01 | `pypi-packages` | `sync_finished` | 2026-12-19 22:29:01 | 1m 31s | — | `success` | 0 |
| 2026-12-19 22:29:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:29:01 | 1m 31s | — | `success` | 0 |
| 2026-12-19 22:27:30 | `pypi-packages` | `sync_finished` | 2026-12-19 22:27:30 | 1m 29s | — | `success` | 0 |
| 2026-12-19 22:27:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:27:30 | 1m 29s | — | `success` | 0 |
