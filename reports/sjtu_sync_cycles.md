# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 07:29:35`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1221` 次 ｜ **可用率**：`99.92%`（成功 `1220` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2016.5 ms` ｜ P95 `4288.4 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 07:29:07 | `success / 0` | 1506 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 23:xx(83), 00:xx(83), 01:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 07:29:07 | `success / 0` | 1521 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 02:xx(84), 20:xx(83), 23:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 07:29:08 | `pypi-packages` | `sync_finished` | 2026-12-20 07:29:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:29:08 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:29:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:27:37 | `pypi-packages` | `sync_finished` | 2026-12-20 07:27:37 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:27:37 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:27:37 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:26:07 | `pypi-packages` | `sync_finished` | 2026-12-20 07:26:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:26:07 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:26:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:24:37 | `pypi-packages` | `sync_finished` | 2026-12-20 07:24:37 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:24:37 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:24:37 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:23:07 | `pypi-packages` | `sync_finished` | 2026-12-20 07:23:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:23:07 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:23:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:21:37 | `pypi-packages` | `sync_finished` | 2026-12-20 07:21:37 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:21:37 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:21:37 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:20:07 | `pypi-packages` | `sync_finished` | 2026-12-20 07:20:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:20:07 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:20:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:18:36 | `pypi-packages` | `sync_finished` | 2026-12-20 07:18:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:18:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:18:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:17:07 | `pypi-packages` | `sync_finished` | 2026-12-20 07:17:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:17:07 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:17:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:15:37 | `pypi-packages` | `sync_finished` | 2026-12-20 07:15:37 | 51s | — | `success` | 0 |
| 2026-12-20 07:15:37 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:15:37 | 51s | — | `success` | 0 |
| 2026-12-20 07:14:46 | `pypi-packages` | `sync_finished` | 2026-12-20 07:14:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:14:46 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:14:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:13:16 | `pypi-packages` | `sync_finished` | 2026-12-20 07:13:16 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:13:16 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:13:16 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:11:46 | `pypi-packages` | `sync_finished` | 2026-12-20 07:11:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:11:46 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:11:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:10:16 | `pypi-packages` | `sync_finished` | 2026-12-20 07:10:16 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:10:16 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:10:16 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:08:46 | `pypi-packages` | `sync_finished` | 2026-12-20 07:08:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:08:46 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:08:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:07:16 | `pypi-packages` | `sync_finished` | 2026-12-20 07:07:16 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:07:16 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:07:16 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:05:46 | `pypi-packages` | `sync_finished` | 2026-12-20 07:05:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:05:46 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:05:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:04:16 | `pypi-packages` | `sync_finished` | 2026-12-20 07:04:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:04:16 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:04:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:02:46 | `pypi-packages` | `sync_finished` | 2026-12-20 07:02:45 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:02:46 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:02:45 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:01:16 | `pypi-packages` | `sync_finished` | 2026-12-20 07:01:15 | 55s | — | `success` | 0 |
| 2026-12-20 07:01:16 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:01:15 | 55s | — | `success` | 0 |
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
