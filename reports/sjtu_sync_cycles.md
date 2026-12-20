# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 17:49:04`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1338` 次 ｜ **可用率**：`99.93%`（成功 `1337` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2079.9 ms` ｜ P95 `4306.1 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 17:48:36 | `success / 0` | 1896 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 13:xx(84), 15:xx(83), 23:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 17:48:36 | `success / 0` | 1911 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 16:xx(85), 02:xx(84), 13:xx(84) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 17:48:37 | `pypi-packages` | `sync_finished` | 2026-12-20 17:48:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:48:37 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:48:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:47:07 | `pypi-packages` | `sync_finished` | 2026-12-20 17:47:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:47:07 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:47:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:45:37 | `pypi-packages` | `sync_finished` | 2026-12-20 17:45:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:45:37 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:45:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:44:07 | `pypi-packages` | `sync_finished` | 2026-12-20 17:44:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:44:07 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:44:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:42:36 | `pypi-packages` | `sync_finished` | 2026-12-20 17:42:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:42:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:42:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:41:06 | `pypi-packages` | `sync_finished` | 2026-12-20 17:41:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:41:06 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:41:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:39:36 | `pypi-packages` | `sync_finished` | 2026-12-20 17:39:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:39:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:39:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:38:06 | `pypi-packages` | `sync_finished` | 2026-12-20 17:38:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:38:06 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:38:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:36:36 | `pypi-packages` | `sync_finished` | 2026-12-20 17:36:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:36:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:36:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:35:06 | `pypi-packages` | `sync_finished` | 2026-12-20 17:35:06 | 1m 32s | — | `success` | 0 |
| 2026-12-20 17:35:06 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:35:06 | 1m 32s | — | `success` | 0 |
| 2026-12-20 17:33:34 | `pypi-packages` | `sync_finished` | 2026-12-20 17:33:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:33:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:33:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:32:04 | `pypi-packages` | `sync_finished` | 2026-12-20 17:32:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:32:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:32:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:30:34 | `pypi-packages` | `sync_finished` | 2026-12-20 17:30:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:30:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:30:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:29:04 | `pypi-packages` | `sync_finished` | 2026-12-20 17:29:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:29:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:29:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:27:34 | `pypi-packages` | `sync_finished` | 2026-12-20 17:27:34 | 1m 31s | — | `success` | 0 |
| 2026-12-20 17:27:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:27:34 | 1m 31s | — | `success` | 0 |
| 2026-12-20 17:26:03 | `pypi-packages` | `sync_finished` | 2026-12-20 17:26:03 | 1m 29s | — | `success` | 0 |
| 2026-12-20 17:26:03 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:26:03 | 1m 29s | — | `success` | 0 |
| 2026-12-20 17:24:34 | `pypi-packages` | `sync_finished` | 2026-12-20 17:24:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:24:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:24:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:23:04 | `pypi-packages` | `sync_finished` | 2026-12-20 17:23:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:23:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:23:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:21:34 | `pypi-packages` | `sync_finished` | 2026-12-20 17:21:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:21:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:21:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:20:04 | `pypi-packages` | `sync_finished` | 2026-12-20 17:20:04 | 1m 33s | — | `success` | 0 |
| 2026-12-20 17:20:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:20:04 | 1m 33s | — | `success` | 0 |
| 2026-12-20 17:18:31 | `pypi-packages` | `sync_finished` | 2026-12-20 17:18:31 | 1m 31s | — | `success` | 0 |
| 2026-12-20 17:18:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:18:31 | 1m 31s | — | `success` | 0 |
| 2026-12-20 17:17:01 | `pypi-packages` | `sync_finished` | 2026-12-20 17:17:00 | 1m 29s | — | `success` | 0 |
| 2026-12-20 17:17:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:17:00 | 1m 29s | — | `success` | 0 |
| 2026-12-20 17:15:31 | `pypi-packages` | `sync_finished` | 2026-12-20 17:15:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:15:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:15:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:14:01 | `pypi-packages` | `sync_finished` | 2026-12-20 17:14:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:14:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:14:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:12:31 | `pypi-packages` | `sync_finished` | 2026-12-20 17:12:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 17:12:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 17:12:31 | 1m 30s | — | `success` | 0 |
