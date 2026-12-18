# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 01:29:38`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`855` 次 ｜ **可用率**：`100.00%`（成功 `855` / 异常 `0`）
- **响应耗时（GitHub Runner 测点）**：P50 `1516.5 ms` ｜ P95 `3728.7 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 01:29:09 | `success / 0` | 286 | 51s / 1m 30s / 1m 31s / 24h 37m | 23:xx(41), 00:xx(41), 19:xx(40), 20:xx(40) |
| `pytorch-wheels` | `idle` | 2026-12-19 01:29:09 | `success / 0` | 301 | 51s / 1m 30s / 3h 55m / 4h 41m | 00:xx(44), 20:xx(43), 23:xx(41), 19:xx(40) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 01:29:10 | `pypi-packages` | `sync_finished` | 2026-12-19 01:29:09 | 1m 29s | — | `success` | 0 |
| 2026-12-19 01:29:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:29:09 | 1m 29s | — | `success` | 0 |
| 2026-12-19 01:27:40 | `pypi-packages` | `sync_finished` | 2026-12-19 01:27:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:27:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:27:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:26:10 | `pypi-packages` | `sync_finished` | 2026-12-19 01:26:10 | 1m 31s | — | `success` | 0 |
| 2026-12-19 01:26:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:26:10 | 1m 31s | — | `success` | 0 |
| 2026-12-19 01:24:39 | `pypi-packages` | `sync_finished` | 2026-12-19 01:24:39 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:24:39 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:24:39 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:23:09 | `pypi-packages` | `sync_finished` | 2026-12-19 01:23:09 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:23:09 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:23:09 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:21:39 | `pypi-packages` | `sync_finished` | 2026-12-19 01:21:39 | 1m 29s | — | `success` | 0 |
| 2026-12-19 01:21:39 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:21:39 | 1m 29s | — | `success` | 0 |
| 2026-12-19 01:20:10 | `pypi-packages` | `sync_finished` | 2026-12-19 01:20:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:20:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:20:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:18:40 | `pypi-packages` | `sync_finished` | 2026-12-19 01:18:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:18:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:18:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:17:10 | `pypi-packages` | `sync_finished` | 2026-12-19 01:17:10 | 1m 31s | — | `success` | 0 |
| 2026-12-19 01:17:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:17:10 | 1m 31s | — | `success` | 0 |
| 2026-12-19 01:15:39 | `pypi-packages` | `sync_finished` | 2026-12-19 01:15:39 | 51s | — | `success` | 0 |
| 2026-12-19 01:15:39 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:15:39 | 51s | — | `success` | 0 |
| 2026-12-19 01:14:48 | `pypi-packages` | `sync_finished` | 2026-12-19 01:14:48 | 1m 31s | — | `success` | 0 |
| 2026-12-19 01:14:48 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:14:48 | 1m 31s | — | `success` | 0 |
| 2026-12-19 01:13:17 | `pypi-packages` | `sync_finished` | 2026-12-19 01:13:17 | 1m 29s | — | `success` | 0 |
| 2026-12-19 01:13:17 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:13:17 | 1m 29s | — | `success` | 0 |
| 2026-12-19 01:11:48 | `pypi-packages` | `sync_finished` | 2026-12-19 01:11:48 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:11:48 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:11:48 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:10:18 | `pypi-packages` | `sync_finished` | 2026-12-19 01:10:18 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:10:18 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:10:18 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:08:48 | `pypi-packages` | `sync_finished` | 2026-12-19 01:08:48 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:08:48 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:08:48 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:07:18 | `pypi-packages` | `sync_finished` | 2026-12-19 01:07:18 | 1m 31s | — | `success` | 0 |
| 2026-12-19 01:07:18 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:07:18 | 1m 31s | — | `success` | 0 |
| 2026-12-19 01:05:47 | `pypi-packages` | `sync_finished` | 2026-12-19 01:05:47 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:05:47 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:05:47 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:04:17 | `pypi-packages` | `sync_finished` | 2026-12-19 01:04:17 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:04:17 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:04:17 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:02:47 | `pypi-packages` | `sync_finished` | 2026-12-19 01:02:47 | 1m 29s | — | `success` | 0 |
| 2026-12-19 01:02:47 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:02:47 | 1m 29s | — | `success` | 0 |
| 2026-12-19 01:01:18 | `pypi-packages` | `sync_finished` | 2026-12-19 01:01:18 | 56s | — | `success` | 0 |
| 2026-12-19 01:01:18 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:01:18 | 56s | — | `success` | 0 |
| 2026-12-19 01:00:22 | `pypi-packages` | `sync_finished` | 2026-12-19 01:00:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 01:00:22 | `pytorch-wheels` | `sync_finished` | 2026-12-19 01:00:22 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:58:52 | `pypi-packages` | `sync_finished` | 2026-12-19 00:58:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:58:52 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:58:52 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:57:22 | `pypi-packages` | `sync_finished` | 2026-12-19 00:57:22 | 1m 29s | — | `success` | 0 |
| 2026-12-19 00:57:22 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:57:22 | 1m 29s | — | `success` | 0 |
| 2026-12-19 00:55:53 | `pypi-packages` | `sync_finished` | 2026-12-19 00:55:53 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:55:53 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:55:53 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:54:23 | `pypi-packages` | `sync_finished` | 2026-12-19 00:54:23 | 1m 30s | — | `success` | 0 |
| 2026-12-19 00:54:23 | `pytorch-wheels` | `sync_finished` | 2026-12-19 00:54:23 | 1m 30s | — | `success` | 0 |
