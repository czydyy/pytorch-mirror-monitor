# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 09:39:11`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1248` 次 ｜ **可用率**：`99.92%`（成功 `1247` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2032.4 ms` ｜ P95 `4281.6 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 09:38:41 | `success / 0` | 1596 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 23:xx(83), 00:xx(83), 01:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 09:38:41 | `success / 0` | 1611 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 02:xx(84), 20:xx(83), 08:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 09:38:41 | `pypi-packages` | `sync_finished` | 2026-12-20 09:38:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:38:41 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:38:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:37:11 | `pypi-packages` | `sync_finished` | 2026-12-20 09:37:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:37:11 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:37:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:35:41 | `pypi-packages` | `sync_finished` | 2026-12-20 09:35:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:35:41 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:35:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:34:11 | `pypi-packages` | `sync_finished` | 2026-12-20 09:34:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:34:11 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:34:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:32:41 | `pypi-packages` | `sync_finished` | 2026-12-20 09:32:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:32:41 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:32:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:31:11 | `pypi-packages` | `sync_finished` | 2026-12-20 09:31:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:31:11 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:31:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:29:41 | `pypi-packages` | `sync_finished` | 2026-12-20 09:29:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:29:41 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:29:41 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:28:11 | `pypi-packages` | `sync_finished` | 2026-12-20 09:28:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:28:11 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:28:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:26:41 | `pypi-packages` | `sync_finished` | 2026-12-20 09:26:40 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:26:41 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:26:40 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:25:11 | `pypi-packages` | `sync_finished` | 2026-12-20 09:25:11 | 1m 4s | — | `success` | 0 |
| 2026-12-20 09:25:11 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:25:11 | 1m 4s | — | `success` | 0 |
| 2026-12-20 09:24:07 | `pypi-packages` | `sync_finished` | 2026-12-20 09:24:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:24:07 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:24:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:22:37 | `pypi-packages` | `sync_finished` | 2026-12-20 09:22:37 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:22:37 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:22:37 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:21:07 | `pypi-packages` | `sync_finished` | 2026-12-20 09:21:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:21:07 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:21:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:19:37 | `pypi-packages` | `sync_finished` | 2026-12-20 09:19:37 | 1m 31s | — | `success` | 0 |
| 2026-12-20 09:19:37 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:19:37 | 1m 31s | — | `success` | 0 |
| 2026-12-20 09:18:06 | `pypi-packages` | `sync_finished` | 2026-12-20 09:18:06 | 1m 29s | — | `success` | 0 |
| 2026-12-20 09:18:06 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:18:06 | 1m 29s | — | `success` | 0 |
| 2026-12-20 09:16:37 | `pypi-packages` | `sync_finished` | 2026-12-20 09:16:37 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:16:37 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:16:37 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:15:07 | `pypi-packages` | `sync_finished` | 2026-12-20 09:15:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:15:07 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:15:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:13:37 | `pypi-packages` | `sync_finished` | 2026-12-20 09:13:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:13:37 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:13:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:12:07 | `pypi-packages` | `sync_finished` | 2026-12-20 09:12:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:12:07 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:12:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:10:37 | `pypi-packages` | `sync_finished` | 2026-12-20 09:10:37 | 52s | — | `success` | 0 |
| 2026-12-20 09:10:37 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:10:37 | 52s | — | `success` | 0 |
| 2026-12-20 09:09:45 | `pypi-packages` | `sync_finished` | 2026-12-20 09:09:45 | 1m 31s | — | `success` | 0 |
| 2026-12-20 09:09:45 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:09:45 | 1m 31s | — | `success` | 0 |
| 2026-12-20 09:08:14 | `pypi-packages` | `sync_finished` | 2026-12-20 09:08:14 | 1m 29s | — | `success` | 0 |
| 2026-12-20 09:08:14 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:08:14 | 1m 29s | — | `success` | 0 |
| 2026-12-20 09:06:45 | `pypi-packages` | `sync_finished` | 2026-12-20 09:06:45 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:06:45 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:06:45 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:05:15 | `pypi-packages` | `sync_finished` | 2026-12-20 09:05:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:05:15 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:05:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:03:44 | `pypi-packages` | `sync_finished` | 2026-12-20 09:03:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 09:03:44 | `pytorch-wheels` | `sync_finished` | 2026-12-20 09:03:44 | 1m 30s | — | `success` | 0 |
