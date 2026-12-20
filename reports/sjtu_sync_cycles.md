# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 19:45:52`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1362` 次 ｜ **可用率**：`99.93%`（成功 `1361` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2110.6 ms` ｜ P95 `4321.6 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 19:45:24 | `success / 0` | 1976 | 39s / 1m 30s / 1m 31s / 24h 37m | 19:xx(112), 18:xx(101), 02:xx(84), 13:xx(84) |
| `pytorch-wheels` | `idle` | 2026-12-20 19:45:24 | `success / 0` | 1991 | 39s / 1m 30s / 1m 31s / 4h 41m | 19:xx(112), 18:xx(101), 00:xx(86), 16:xx(85) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 19:45:25 | `pypi-packages` | `sync_finished` | 2026-12-20 19:45:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:45:25 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:45:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:43:55 | `pypi-packages` | `sync_finished` | 2026-12-20 19:43:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:43:55 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:43:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:42:25 | `pypi-packages` | `sync_finished` | 2026-12-20 19:42:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:42:25 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:42:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:40:54 | `pypi-packages` | `sync_finished` | 2026-12-20 19:40:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:40:54 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:40:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:39:24 | `pypi-packages` | `sync_finished` | 2026-12-20 19:39:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:39:24 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:39:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:37:54 | `pypi-packages` | `sync_finished` | 2026-12-20 19:37:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:37:54 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:37:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:36:24 | `pypi-packages` | `sync_finished` | 2026-12-20 19:36:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:36:24 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:36:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:34:54 | `pypi-packages` | `sync_finished` | 2026-12-20 19:34:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:34:54 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:34:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:33:24 | `pypi-packages` | `sync_finished` | 2026-12-20 19:33:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:33:24 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:33:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:31:54 | `pypi-packages` | `sync_finished` | 2026-12-20 19:31:53 | 53s | — | `success` | 0 |
| 2026-12-20 19:31:54 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:31:53 | 53s | — | `success` | 0 |
| 2026-12-20 19:31:01 | `pypi-packages` | `sync_finished` | 2026-12-20 19:31:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:31:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:31:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:29:31 | `pypi-packages` | `sync_finished` | 2026-12-20 19:29:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:29:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:29:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:28:01 | `pypi-packages` | `sync_finished` | 2026-12-20 19:28:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:28:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:28:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:26:31 | `pypi-packages` | `sync_finished` | 2026-12-20 19:26:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:26:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:26:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:25:01 | `pypi-packages` | `sync_finished` | 2026-12-20 19:25:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:25:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:25:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:23:31 | `pypi-packages` | `sync_finished` | 2026-12-20 19:23:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:23:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:23:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:22:00 | `pypi-packages` | `sync_finished` | 2026-12-20 19:22:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:22:00 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:22:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:20:30 | `pypi-packages` | `sync_finished` | 2026-12-20 19:20:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:20:30 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:20:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:19:00 | `pypi-packages` | `sync_finished` | 2026-12-20 19:19:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:19:00 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:19:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:17:30 | `pypi-packages` | `sync_finished` | 2026-12-20 19:17:30 | 52s | — | `success` | 0 |
| 2026-12-20 19:17:30 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:17:30 | 52s | — | `success` | 0 |
| 2026-12-20 19:16:39 | `pypi-packages` | `sync_finished` | 2026-12-20 19:16:38 | 1m 31s | — | `success` | 0 |
| 2026-12-20 19:16:39 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:16:38 | 1m 31s | — | `success` | 0 |
| 2026-12-20 19:15:08 | `pypi-packages` | `sync_finished` | 2026-12-20 19:15:07 | 1m 29s | — | `success` | 0 |
| 2026-12-20 19:15:08 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:15:07 | 1m 29s | — | `success` | 0 |
| 2026-12-20 19:13:38 | `pypi-packages` | `sync_finished` | 2026-12-20 19:13:38 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:13:38 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:13:38 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:12:08 | `pypi-packages` | `sync_finished` | 2026-12-20 19:12:08 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:12:08 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:12:08 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:10:38 | `pypi-packages` | `sync_finished` | 2026-12-20 19:10:38 | 1m 30s | — | `success` | 0 |
| 2026-12-20 19:10:38 | `pytorch-wheels` | `sync_finished` | 2026-12-20 19:10:38 | 1m 30s | — | `success` | 0 |
