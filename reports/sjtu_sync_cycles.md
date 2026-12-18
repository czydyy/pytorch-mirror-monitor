# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 06:34:09`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`915` 次 ｜ **可用率**：`99.89%`（成功 `914` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1578.2 ms` ｜ P95 `3889.9 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 06:33:41 | `success / 0` | 486 | 39s / 1m 30s / 1m 31s / 24h 37m | 01:xx(42), 02:xx(42), 23:xx(41), 00:xx(41) |
| `pytorch-wheels` | `idle` | 2026-12-19 06:33:41 | `success / 0` | 501 | 39s / 1m 30s / 1m 46s / 4h 41m | 00:xx(44), 20:xx(43), 01:xx(42), 02:xx(42) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 06:33:41 | `pypi-packages` | `sync_finished` | 2026-12-19 06:33:41 | 1m 31s | — | `success` | 0 |
| 2026-12-19 06:33:41 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:33:41 | 1m 31s | — | `success` | 0 |
| 2026-12-19 06:32:10 | `pypi-packages` | `sync_finished` | 2026-12-19 06:32:10 | 1m 29s | — | `success` | 0 |
| 2026-12-19 06:32:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:32:10 | 1m 29s | — | `success` | 0 |
| 2026-12-19 06:30:41 | `pypi-packages` | `sync_finished` | 2026-12-19 06:30:41 | 1m 31s | — | `success` | 0 |
| 2026-12-19 06:30:41 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:30:41 | 1m 31s | — | `success` | 0 |
| 2026-12-19 06:29:10 | `pypi-packages` | `sync_finished` | 2026-12-19 06:29:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:29:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:29:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:27:40 | `pypi-packages` | `sync_finished` | 2026-12-19 06:27:39 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:27:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:27:39 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:26:10 | `pypi-packages` | `sync_finished` | 2026-12-19 06:26:10 | 1m 29s | — | `success` | 0 |
| 2026-12-19 06:26:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:26:10 | 1m 29s | — | `success` | 0 |
| 2026-12-19 06:24:41 | `pypi-packages` | `sync_finished` | 2026-12-19 06:24:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:24:41 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:24:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:23:10 | `pypi-packages` | `sync_finished` | 2026-12-19 06:23:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:23:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:23:10 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:21:40 | `pypi-packages` | `sync_finished` | 2026-12-19 06:21:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:21:40 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:21:40 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:20:10 | `pypi-packages` | `sync_finished` | 2026-12-19 06:20:10 | 1m 16s | — | `success` | 0 |
| 2026-12-19 06:20:10 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:20:10 | 1m 16s | — | `success` | 0 |
| 2026-12-19 06:18:54 | `pypi-packages` | `sync_finished` | 2026-12-19 06:18:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:18:54 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:18:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:17:24 | `pypi-packages` | `sync_finished` | 2026-12-19 06:17:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:17:24 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:17:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:15:54 | `pypi-packages` | `sync_finished` | 2026-12-19 06:15:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:15:54 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:15:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:14:24 | `pypi-packages` | `sync_finished` | 2026-12-19 06:14:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:14:24 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:14:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:12:54 | `pypi-packages` | `sync_finished` | 2026-12-19 06:12:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:12:54 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:12:54 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:11:24 | `pypi-packages` | `sync_finished` | 2026-12-19 06:11:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:11:24 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:11:24 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:09:54 | `pypi-packages` | `sync_finished` | 2026-12-19 06:09:53 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:09:54 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:09:53 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:08:23 | `pypi-packages` | `sync_finished` | 2026-12-19 06:08:23 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:08:23 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:08:23 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:06:53 | `pypi-packages` | `sync_finished` | 2026-12-19 06:06:53 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:06:53 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:06:53 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:05:24 | `pypi-packages` | `sync_finished` | 2026-12-19 06:05:24 | 1m 52s | — | `success` | 0 |
| 2026-12-19 06:05:24 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:05:24 | 1m 52s | — | `success` | 0 |
| 2026-12-19 06:03:32 | `pypi-packages` | `sync_finished` | 2026-12-19 06:03:32 | 1m 31s | — | `success` | 0 |
| 2026-12-19 06:03:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:03:32 | 1m 31s | — | `success` | 0 |
| 2026-12-19 06:02:01 | `pypi-packages` | `sync_finished` | 2026-12-19 06:02:01 | 1m 29s | — | `success` | 0 |
| 2026-12-19 06:02:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:02:01 | 1m 29s | — | `success` | 0 |
| 2026-12-19 06:00:32 | `pypi-packages` | `sync_finished` | 2026-12-19 06:00:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 06:00:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 06:00:32 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:59:02 | `pypi-packages` | `sync_finished` | 2026-12-19 05:59:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:59:02 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:59:02 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:57:32 | `pypi-packages` | `sync_finished` | 2026-12-19 05:57:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 05:57:32 | `pytorch-wheels` | `sync_finished` | 2026-12-19 05:57:31 | 1m 30s | — | `success` | 0 |
