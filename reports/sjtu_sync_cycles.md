# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 13:47:12`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1290` 次 ｜ **可用率**：`99.92%`（成功 `1289` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2043.8 ms` ｜ P95 `4285.6 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 13:46:44 | `success / 0` | 1736 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 23:xx(83), 00:xx(83), 01:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 13:46:44 | `success / 0` | 1751 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 02:xx(84), 20:xx(83), 08:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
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
| 2026-12-20 13:24:52 | `pypi-packages` | `sync_finished` | 2026-12-20 13:24:52 | 1m 29s | — | `success` | 0 |
| 2026-12-20 13:24:52 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:24:52 | 1m 29s | — | `success` | 0 |
| 2026-12-20 13:23:23 | `pypi-packages` | `sync_finished` | 2026-12-20 13:23:23 | 1m 31s | — | `success` | 0 |
| 2026-12-20 13:23:23 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:23:23 | 1m 31s | — | `success` | 0 |
| 2026-12-20 13:21:52 | `pypi-packages` | `sync_finished` | 2026-12-20 13:21:52 | 1m 29s | — | `success` | 0 |
| 2026-12-20 13:21:52 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:21:52 | 1m 29s | — | `success` | 0 |
| 2026-12-20 13:20:23 | `pypi-packages` | `sync_finished` | 2026-12-20 13:20:23 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:20:23 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:20:23 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:18:53 | `pypi-packages` | `sync_finished` | 2026-12-20 13:18:53 | 55s | — | `success` | 0 |
| 2026-12-20 13:18:53 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:18:53 | 55s | — | `success` | 0 |
| 2026-12-20 13:17:58 | `pypi-packages` | `sync_finished` | 2026-12-20 13:17:58 | 1m 31s | — | `success` | 0 |
| 2026-12-20 13:17:58 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:17:58 | 1m 31s | — | `success` | 0 |
| 2026-12-20 13:16:27 | `pypi-packages` | `sync_finished` | 2026-12-20 13:16:27 | 1m 29s | — | `success` | 0 |
| 2026-12-20 13:16:27 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:16:27 | 1m 29s | — | `success` | 0 |
| 2026-12-20 13:14:58 | `pypi-packages` | `sync_finished` | 2026-12-20 13:14:58 | 1m 31s | — | `success` | 0 |
| 2026-12-20 13:14:58 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:14:58 | 1m 31s | — | `success` | 0 |
| 2026-12-20 13:13:27 | `pypi-packages` | `sync_finished` | 2026-12-20 13:13:27 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:13:27 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:13:27 | 1m 30s | — | `success` | 0 |
| 2026-12-20 13:11:57 | `pypi-packages` | `sync_finished` | 2026-12-20 13:11:57 | 1m 29s | — | `success` | 0 |
| 2026-12-20 13:11:57 | `pytorch-wheels` | `sync_finished` | 2026-12-20 13:11:57 | 1m 29s | — | `success` | 0 |
