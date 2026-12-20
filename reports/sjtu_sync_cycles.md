# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 14:49:00`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1302` 次 ｜ **可用率**：`99.92%`（成功 `1301` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2050.9 ms` ｜ P95 `4298.2 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 14:48:32 | `success / 0` | 1776 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 13:xx(84), 23:xx(83), 00:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 14:48:32 | `success / 0` | 1791 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 02:xx(84), 13:xx(84), 20:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 14:48:32 | `pypi-packages` | `sync_finished` | 2026-12-20 14:48:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:48:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:48:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:47:02 | `pypi-packages` | `sync_finished` | 2026-12-20 14:47:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:47:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:47:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:45:32 | `pypi-packages` | `sync_finished` | 2026-12-20 14:45:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:45:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:45:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:44:02 | `pypi-packages` | `sync_finished` | 2026-12-20 14:44:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:44:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:44:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:42:32 | `pypi-packages` | `sync_finished` | 2026-12-20 14:42:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:42:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:42:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:41:02 | `pypi-packages` | `sync_finished` | 2026-12-20 14:41:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:41:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:41:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:39:32 | `pypi-packages` | `sync_finished` | 2026-12-20 14:39:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:39:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:39:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:38:02 | `pypi-packages` | `sync_finished` | 2026-12-20 14:38:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:38:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:38:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:36:32 | `pypi-packages` | `sync_finished` | 2026-12-20 14:36:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:36:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:36:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:35:02 | `pypi-packages` | `sync_finished` | 2026-12-20 14:35:02 | 1m 32s | — | `success` | 0 |
| 2026-12-20 14:35:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:35:02 | 1m 32s | — | `success` | 0 |
| 2026-12-20 14:33:30 | `pypi-packages` | `sync_finished` | 2026-12-20 14:33:30 | 1m 29s | — | `success` | 0 |
| 2026-12-20 14:33:30 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:33:30 | 1m 29s | — | `success` | 0 |
| 2026-12-20 14:32:01 | `pypi-packages` | `sync_finished` | 2026-12-20 14:32:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:32:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:32:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:30:31 | `pypi-packages` | `sync_finished` | 2026-12-20 14:30:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:30:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:30:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:29:01 | `pypi-packages` | `sync_finished` | 2026-12-20 14:29:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:29:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:29:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:27:31 | `pypi-packages` | `sync_finished` | 2026-12-20 14:27:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:27:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:27:31 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:26:01 | `pypi-packages` | `sync_finished` | 2026-12-20 14:26:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:26:01 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:26:01 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:24:31 | `pypi-packages` | `sync_finished` | 2026-12-20 14:24:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:24:31 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:24:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:23:00 | `pypi-packages` | `sync_finished` | 2026-12-20 14:23:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:23:00 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:23:00 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:21:30 | `pypi-packages` | `sync_finished` | 2026-12-20 14:21:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:21:30 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:21:30 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:20:00 | `pypi-packages` | `sync_finished` | 2026-12-20 14:20:00 | 4m 22s | — | `success` | 0 |
| 2026-12-20 14:20:00 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:20:00 | 4m 22s | — | `success` | 0 |
| 2026-12-20 14:15:38 | `pypi-packages` | `sync_finished` | 2026-12-20 14:15:38 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:15:38 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:15:38 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:14:08 | `pypi-packages` | `sync_finished` | 2026-12-20 14:14:08 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:14:08 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:14:08 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:12:38 | `pypi-packages` | `sync_finished` | 2026-12-20 14:12:38 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:12:38 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:12:38 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:11:08 | `pypi-packages` | `sync_finished` | 2026-12-20 14:11:08 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:11:08 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:11:08 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:09:38 | `pypi-packages` | `sync_finished` | 2026-12-20 14:09:38 | 1m 30s | — | `success` | 0 |
| 2026-12-20 14:09:38 | `pytorch-wheels` | `sync_finished` | 2026-12-20 14:09:38 | 1m 30s | — | `success` | 0 |
