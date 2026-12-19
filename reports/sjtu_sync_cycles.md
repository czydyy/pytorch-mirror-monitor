# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 00:00:00`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1128` 次 ｜ **可用率**：`99.91%`（成功 `1127` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1962.5 ms` ｜ P95 `4318.8 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 23:59:31 | `success / 0` | 1196 | 39s / 1m 30s / 1m 31s / 24h 37m | 23:xx(83), 22:xx(81), 19:xx(80), 20:xx(80) |
| `pytorch-wheels` | `idle` | 2026-12-19 23:59:31 | `success / 0` | 1211 | 39s / 1m 30s / 1m 31s / 4h 41m | 20:xx(83), 23:xx(83), 22:xx(81), 19:xx(80) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 23:59:32 | `pypi-packages` | `sync_finished` | 2026-12-19 23:59:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:59:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:59:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:58:02 | `pypi-packages` | `sync_finished` | 2026-12-19 23:58:01 | 1m 29s | — | `success` | 0 |
| 2026-12-19 23:58:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:58:01 | 1m 29s | — | `success` | 0 |
| 2026-12-19 23:56:32 | `pypi-packages` | `sync_finished` | 2026-12-19 23:56:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:56:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:56:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:55:02 | `pypi-packages` | `sync_finished` | 2026-12-19 23:55:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:55:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:55:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:53:32 | `pypi-packages` | `sync_finished` | 2026-12-19 23:53:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:53:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:53:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:52:02 | `pypi-packages` | `sync_finished` | 2026-12-19 23:52:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:52:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:52:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:50:32 | `pypi-packages` | `sync_finished` | 2026-12-19 23:50:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:50:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:50:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:49:02 | `pypi-packages` | `sync_finished` | 2026-12-19 23:49:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:49:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:49:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:47:32 | `pypi-packages` | `sync_finished` | 2026-12-19 23:47:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:47:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:47:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:46:02 | `pypi-packages` | `sync_finished` | 2026-12-19 23:46:02 | 49s | — | `success` | 0 |
| 2026-12-19 23:46:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:46:02 | 49s | — | `success` | 0 |
| 2026-12-19 23:45:13 | `pypi-packages` | `sync_finished` | 2026-12-19 23:45:13 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:45:13 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:45:13 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:43:43 | `pypi-packages` | `sync_finished` | 2026-12-19 23:43:42 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:43:43 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:43:42 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:42:13 | `pypi-packages` | `sync_finished` | 2026-12-19 23:42:12 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:42:13 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:42:12 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:40:43 | `pypi-packages` | `sync_finished` | 2026-12-19 23:40:42 | 1m 31s | — | `success` | 0 |
| 2026-12-19 23:40:43 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:40:42 | 1m 31s | — | `success` | 0 |
| 2026-12-19 23:39:12 | `pypi-packages` | `sync_finished` | 2026-12-19 23:39:11 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:39:12 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:39:11 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:37:42 | `pypi-packages` | `sync_finished` | 2026-12-19 23:37:41 | 1m 29s | — | `success` | 0 |
| 2026-12-19 23:37:42 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:37:41 | 1m 29s | — | `success` | 0 |
| 2026-12-19 23:36:12 | `pypi-packages` | `sync_finished` | 2026-12-19 23:36:12 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:36:12 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:36:12 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:34:42 | `pypi-packages` | `sync_finished` | 2026-12-19 23:34:42 | 1m 31s | — | `success` | 0 |
| 2026-12-19 23:34:42 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:34:42 | 1m 31s | — | `success` | 0 |
| 2026-12-19 23:33:11 | `pypi-packages` | `sync_finished` | 2026-12-19 23:33:11 | 1m 29s | — | `success` | 0 |
| 2026-12-19 23:33:11 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:33:11 | 1m 29s | — | `success` | 0 |
| 2026-12-19 23:31:42 | `pypi-packages` | `sync_finished` | 2026-12-19 23:31:42 | 51s | — | `success` | 0 |
| 2026-12-19 23:31:42 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:31:42 | 51s | — | `success` | 0 |
| 2026-12-19 23:30:51 | `pypi-packages` | `sync_finished` | 2026-12-19 23:30:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:30:51 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:30:51 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:29:21 | `pypi-packages` | `sync_finished` | 2026-12-19 23:29:21 | 1m 29s | — | `success` | 0 |
| 2026-12-19 23:29:21 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:29:21 | 1m 29s | — | `success` | 0 |
| 2026-12-19 23:27:52 | `pypi-packages` | `sync_finished` | 2026-12-19 23:27:52 | 1m 31s | — | `success` | 0 |
| 2026-12-19 23:27:52 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:27:52 | 1m 31s | — | `success` | 0 |
| 2026-12-19 23:26:21 | `pypi-packages` | `sync_finished` | 2026-12-19 23:26:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:26:21 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:26:21 | 1m 30s | — | `success` | 0 |
| 2026-12-19 23:24:51 | `pypi-packages` | `sync_finished` | 2026-12-19 23:24:50 | 1m 29s | — | `success` | 0 |
| 2026-12-19 23:24:51 | `pytorch-wheels` | `sync_finished` | 2026-12-19 23:24:50 | 1m 29s | — | `success` | 0 |
