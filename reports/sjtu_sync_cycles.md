# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-18 19:34:01`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`783` 次 ｜ **可用率**：`100.00%`（成功 `783` / 异常 `0`）
- **响应耗时（GitHub Runner 测点）**：P50 `1434.0 ms` ｜ P95 `2604.8 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-18 19:33:33 | `success / 0` | 46 | 1m 6s / 1m 30s / 18h 30m / 24h 37m | 19:xx(23), 18:xx(20), 14:xx(2), 15:xx(2) |
| `pytorch-wheels` | `idle` | 2026-12-18 19:33:33 | `success / 0` | 61 | 1m 6s / 1m 30s / 4h 3m / 4h 41m | 19:xx(23), 18:xx(20), 16:xx(4), 20:xx(3) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-18 19:33:33 | `pypi-packages` | `sync_finished` | 2026-12-18 19:33:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:33:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:33:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:32:03 | `pypi-packages` | `sync_finished` | 2026-12-18 19:32:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:32:03 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:32:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:30:33 | `pypi-packages` | `sync_finished` | 2026-12-18 19:30:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:30:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:30:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:29:03 | `pypi-packages` | `sync_finished` | 2026-12-18 19:29:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:29:03 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:29:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:27:33 | `pypi-packages` | `sync_finished` | 2026-12-18 19:27:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:27:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:27:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:26:03 | `pypi-packages` | `sync_finished` | 2026-12-18 19:26:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:26:03 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:26:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:24:33 | `pypi-packages` | `sync_finished` | 2026-12-18 19:24:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:24:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:24:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:23:03 | `pypi-packages` | `sync_finished` | 2026-12-18 19:23:03 | 1m 31s | — | `success` | 0 |
| 2026-12-18 19:23:03 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:23:03 | 1m 31s | — | `success` | 0 |
| 2026-12-18 19:21:32 | `pypi-packages` | `sync_finished` | 2026-12-18 19:21:32 | 1m 29s | — | `success` | 0 |
| 2026-12-18 19:21:32 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:21:32 | 1m 29s | — | `success` | 0 |
| 2026-12-18 19:20:03 | `pypi-packages` | `sync_finished` | 2026-12-18 19:20:03 | 1m 22s | — | `success` | 0 |
| 2026-12-18 19:20:03 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:20:03 | 1m 22s | — | `success` | 0 |
| 2026-12-18 19:18:41 | `pypi-packages` | `sync_finished` | 2026-12-18 19:18:41 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:18:41 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:18:41 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:17:11 | `pypi-packages` | `sync_finished` | 2026-12-18 19:17:11 | 1m 31s | — | `success` | 0 |
| 2026-12-18 19:17:11 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:17:11 | 1m 31s | — | `success` | 0 |
| 2026-12-18 19:15:40 | `pypi-packages` | `sync_finished` | 2026-12-18 19:15:40 | 1m 29s | — | `success` | 0 |
| 2026-12-18 19:15:40 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:15:40 | 1m 29s | — | `success` | 0 |
| 2026-12-18 19:14:11 | `pypi-packages` | `sync_finished` | 2026-12-18 19:14:10 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:14:11 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:14:10 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:12:41 | `pypi-packages` | `sync_finished` | 2026-12-18 19:12:40 | 1m 31s | — | `success` | 0 |
| 2026-12-18 19:12:41 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:12:40 | 1m 31s | — | `success` | 0 |
| 2026-12-18 19:11:09 | `pypi-packages` | `sync_finished` | 2026-12-18 19:11:09 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:11:09 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:11:09 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:09:39 | `pypi-packages` | `sync_finished` | 2026-12-18 19:09:39 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:09:39 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:09:39 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:08:09 | `pypi-packages` | `sync_finished` | 2026-12-18 19:08:09 | 1m 29s | — | `success` | 0 |
| 2026-12-18 19:08:09 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:08:09 | 1m 29s | — | `success` | 0 |
| 2026-12-18 19:06:40 | `pypi-packages` | `sync_finished` | 2026-12-18 19:06:40 | 1m 31s | — | `success` | 0 |
| 2026-12-18 19:06:40 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:06:40 | 1m 31s | — | `success` | 0 |
| 2026-12-18 19:05:10 | `pypi-packages` | `sync_finished` | 2026-12-18 19:05:09 | 1m 26s | — | `success` | 0 |
| 2026-12-18 19:05:10 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:05:09 | 1m 26s | — | `success` | 0 |
| 2026-12-18 19:03:43 | `pypi-packages` | `sync_finished` | 2026-12-18 19:03:43 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:03:43 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:03:43 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:02:13 | `pypi-packages` | `sync_finished` | 2026-12-18 19:02:13 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:02:13 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:02:13 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:00:43 | `pypi-packages` | `sync_finished` | 2026-12-18 19:00:43 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:00:43 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:00:43 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:59:13 | `pypi-packages` | `sync_finished` | 2026-12-18 18:59:13 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:59:13 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:59:13 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:57:43 | `pypi-packages` | `sync_finished` | 2026-12-18 18:57:43 | 1m 30s | — | `success` | 0 |
| 2026-12-18 18:57:43 | `pytorch-wheels` | `sync_finished` | 2026-12-18 18:57:43 | 1m 30s | — | `success` | 0 |
