# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 02:24:41`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1158` 次 ｜ **可用率**：`99.91%`（成功 `1157` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1974.9 ms` ｜ P95 `4306.4 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 02:24:12 | `success / 0` | 1296 | 39s / 1m 30s / 1m 31s / 24h 37m | 23:xx(83), 00:xx(83), 01:xx(83), 22:xx(81) |
| `pytorch-wheels` | `idle` | 2026-12-20 02:24:12 | `success / 0` | 1311 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 20:xx(83), 23:xx(83), 01:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 02:24:13 | `pypi-packages` | `sync_finished` | 2026-12-20 02:24:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:24:13 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:24:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:22:42 | `pypi-packages` | `sync_finished` | 2026-12-20 02:22:42 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:22:42 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:22:42 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:21:12 | `pypi-packages` | `sync_finished` | 2026-12-20 02:21:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:21:12 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:21:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:19:42 | `pypi-packages` | `sync_finished` | 2026-12-20 02:19:42 | 1m 31s | — | `success` | 0 |
| 2026-12-20 02:19:42 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:19:42 | 1m 31s | — | `success` | 0 |
| 2026-12-20 02:18:11 | `pypi-packages` | `sync_finished` | 2026-12-20 02:18:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:18:11 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:18:11 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:16:41 | `pypi-packages` | `sync_finished` | 2026-12-20 02:16:41 | 1m 29s | — | `success` | 0 |
| 2026-12-20 02:16:41 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:16:41 | 1m 29s | — | `success` | 0 |
| 2026-12-20 02:15:12 | `pypi-packages` | `sync_finished` | 2026-12-20 02:15:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:15:12 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:15:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:13:42 | `pypi-packages` | `sync_finished` | 2026-12-20 02:13:42 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:13:42 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:13:42 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:12:12 | `pypi-packages` | `sync_finished` | 2026-12-20 02:12:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:12:12 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:12:12 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:10:42 | `pypi-packages` | `sync_finished` | 2026-12-20 02:10:42 | 56s | — | `success` | 0 |
| 2026-12-20 02:10:42 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:10:42 | 56s | — | `success` | 0 |
| 2026-12-20 02:09:46 | `pypi-packages` | `sync_finished` | 2026-12-20 02:09:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:09:46 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:09:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:08:15 | `pypi-packages` | `sync_finished` | 2026-12-20 02:08:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:08:15 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:08:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:06:45 | `pypi-packages` | `sync_finished` | 2026-12-20 02:06:45 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:06:45 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:06:45 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:05:15 | `pypi-packages` | `sync_finished` | 2026-12-20 02:05:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:05:15 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:05:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:03:46 | `pypi-packages` | `sync_finished` | 2026-12-20 02:03:45 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:03:46 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:03:45 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:02:15 | `pypi-packages` | `sync_finished` | 2026-12-20 02:02:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:02:15 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:02:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:00:45 | `pypi-packages` | `sync_finished` | 2026-12-20 02:00:45 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:00:45 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:00:45 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:59:15 | `pypi-packages` | `sync_finished` | 2026-12-20 01:59:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:59:15 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:59:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:57:45 | `pypi-packages` | `sync_finished` | 2026-12-20 01:57:45 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:57:45 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:57:45 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:56:15 | `pypi-packages` | `sync_finished` | 2026-12-20 01:56:15 | 1m 1s | — | `success` | 0 |
| 2026-12-20 01:56:15 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:56:15 | 1m 1s | — | `success` | 0 |
| 2026-12-20 01:55:14 | `pypi-packages` | `sync_finished` | 2026-12-20 01:55:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:55:14 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:55:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:53:44 | `pypi-packages` | `sync_finished` | 2026-12-20 01:53:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:53:44 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:53:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:52:14 | `pypi-packages` | `sync_finished` | 2026-12-20 01:52:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:52:14 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:52:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:50:44 | `pypi-packages` | `sync_finished` | 2026-12-20 01:50:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:50:44 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:50:44 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:49:14 | `pypi-packages` | `sync_finished` | 2026-12-20 01:49:14 | 1m 30s | — | `success` | 0 |
| 2026-12-20 01:49:14 | `pytorch-wheels` | `sync_finished` | 2026-12-20 01:49:14 | 1m 30s | — | `success` | 0 |
