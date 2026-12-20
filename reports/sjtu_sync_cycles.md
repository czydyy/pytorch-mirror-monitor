# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 22:52:40`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1401` 次 ｜ **可用率**：`99.93%`（成功 `1400` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2130.4 ms` ｜ P95 `4333.5 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 22:52:11 | `success / 0` | 2106 | 39s / 1m 30s / 1m 31s / 24h 37m | 19:xx(122), 20:xx(122), 21:xx(121), 22:xx(118) |
| `pytorch-wheels` | `idle` | 2026-12-20 22:52:11 | `success / 0` | 2121 | 39s / 1m 30s / 1m 31s / 4h 41m | 20:xx(125), 19:xx(122), 21:xx(121), 22:xx(118) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 22:52:12 | `pypi-packages` | `sync_finished` | 2026-12-20 22:52:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:52:12 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:52:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:50:42 | `pypi-packages` | `sync_finished` | 2026-12-20 22:50:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:50:42 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:50:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:49:12 | `pypi-packages` | `sync_finished` | 2026-12-20 22:49:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:49:12 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:49:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:47:41 | `pypi-packages` | `sync_finished` | 2026-12-20 22:47:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:47:41 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:47:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:46:11 | `pypi-packages` | `sync_finished` | 2026-12-20 22:46:11 | 1m 31s | — | `success` | 0 |
| 2026-12-20 22:46:11 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:46:11 | 1m 31s | — | `success` | 0 |
| 2026-12-20 22:44:40 | `pypi-packages` | `sync_finished` | 2026-12-20 22:44:40 | 1m 29s | — | `success` | 0 |
| 2026-12-20 22:44:40 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:44:40 | 1m 29s | — | `success` | 0 |
| 2026-12-20 22:43:11 | `pypi-packages` | `sync_finished` | 2026-12-20 22:43:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:43:11 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:43:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:41:41 | `pypi-packages` | `sync_finished` | 2026-12-20 22:41:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:41:41 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:41:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:40:11 | `pypi-packages` | `sync_finished` | 2026-12-20 22:40:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:40:11 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:40:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:38:41 | `pypi-packages` | `sync_finished` | 2026-12-20 22:38:41 | 52s | — | `success` | 0 |
| 2026-12-20 22:38:41 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:38:41 | 52s | — | `success` | 0 |
| 2026-12-20 22:37:49 | `pypi-packages` | `sync_finished` | 2026-12-20 22:37:49 | 1m 31s | — | `success` | 0 |
| 2026-12-20 22:37:49 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:37:49 | 1m 31s | — | `success` | 0 |
| 2026-12-20 22:36:18 | `pypi-packages` | `sync_finished` | 2026-12-20 22:36:18 | 1m 29s | — | `success` | 0 |
| 2026-12-20 22:36:18 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:36:18 | 1m 29s | — | `success` | 0 |
| 2026-12-20 22:34:49 | `pypi-packages` | `sync_finished` | 2026-12-20 22:34:49 | 1m 31s | — | `success` | 0 |
| 2026-12-20 22:34:49 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:34:49 | 1m 31s | — | `success` | 0 |
| 2026-12-20 22:33:18 | `pypi-packages` | `sync_finished` | 2026-12-20 22:33:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:33:18 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:33:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:31:48 | `pypi-packages` | `sync_finished` | 2026-12-20 22:31:47 | 1m 29s | — | `success` | 0 |
| 2026-12-20 22:31:48 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:31:47 | 1m 29s | — | `success` | 0 |
| 2026-12-20 22:30:18 | `pypi-packages` | `sync_finished` | 2026-12-20 22:30:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:30:18 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:30:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:28:48 | `pypi-packages` | `sync_finished` | 2026-12-20 22:28:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:28:48 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:28:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:27:18 | `pypi-packages` | `sync_finished` | 2026-12-20 22:27:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:27:18 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:27:18 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:25:48 | `pypi-packages` | `sync_finished` | 2026-12-20 22:25:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:25:48 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:25:48 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:24:18 | `pypi-packages` | `sync_finished` | 2026-12-20 22:24:18 | 48s | — | `success` | 0 |
| 2026-12-20 22:24:18 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:24:18 | 48s | — | `success` | 0 |
| 2026-12-20 22:23:30 | `pypi-packages` | `sync_finished` | 2026-12-20 22:23:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:23:30 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:23:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:22:00 | `pypi-packages` | `sync_finished` | 2026-12-20 22:22:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:22:00 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:22:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:20:30 | `pypi-packages` | `sync_finished` | 2026-12-20 22:20:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:20:30 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:20:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 22:19:00 | `pypi-packages` | `sync_finished` | 2026-12-20 22:19:00 | 1m 31s | — | `success` | 0 |
| 2026-12-20 22:19:00 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:19:00 | 1m 31s | — | `success` | 0 |
| 2026-12-20 22:17:29 | `pypi-packages` | `sync_finished` | 2026-12-20 22:17:29 | 1m 29s | — | `success` | 0 |
| 2026-12-20 22:17:29 | `pytorch-wheels` | `sync_finished` | 2026-12-20 22:17:29 | 1m 29s | — | `success` | 0 |
