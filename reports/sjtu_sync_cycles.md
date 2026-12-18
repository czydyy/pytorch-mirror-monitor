# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-18 20:33:55`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`795` 次 ｜ **可用率**：`100.00%`（成功 `795` / 异常 `0`）
- **响应耗时（GitHub Runner 测点）**：P50 `1444.0 ms` ｜ P95 `2718.9 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-18 20:33:27 | `success / 0` | 86 | 1m 6s / 1m 30s / 24m 20s / 24h 37m | 19:xx(40), 20:xx(23), 18:xx(20), 14:xx(2) |
| `pytorch-wheels` | `idle` | 2026-12-18 20:33:27 | `success / 0` | 101 | 1m 6s / 1m 30s / 3h 59m / 4h 41m | 19:xx(40), 20:xx(26), 18:xx(20), 16:xx(4) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-18 20:33:27 | `pypi-packages` | `sync_finished` | 2026-12-18 20:33:27 | 1m 31s | — | `success` | 0 |
| 2026-12-18 20:33:27 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:33:27 | 1m 31s | — | `success` | 0 |
| 2026-12-18 20:31:56 | `pypi-packages` | `sync_finished` | 2026-12-18 20:31:56 | 1m 29s | — | `success` | 0 |
| 2026-12-18 20:31:56 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:31:56 | 1m 29s | — | `success` | 0 |
| 2026-12-18 20:30:27 | `pypi-packages` | `sync_finished` | 2026-12-18 20:30:27 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:30:27 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:30:27 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:28:57 | `pypi-packages` | `sync_finished` | 2026-12-18 20:28:57 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:28:57 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:28:57 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:27:27 | `pypi-packages` | `sync_finished` | 2026-12-18 20:27:26 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:27:27 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:27:26 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:25:57 | `pypi-packages` | `sync_finished` | 2026-12-18 20:25:57 | 1m 31s | — | `success` | 0 |
| 2026-12-18 20:25:57 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:25:57 | 1m 31s | — | `success` | 0 |
| 2026-12-18 20:24:26 | `pypi-packages` | `sync_finished` | 2026-12-18 20:24:26 | 1m 29s | — | `success` | 0 |
| 2026-12-18 20:24:26 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:24:26 | 1m 29s | — | `success` | 0 |
| 2026-12-18 20:22:57 | `pypi-packages` | `sync_finished` | 2026-12-18 20:22:56 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:22:57 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:22:56 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:21:27 | `pypi-packages` | `sync_finished` | 2026-12-18 20:21:27 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:21:27 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:21:27 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:19:57 | `pypi-packages` | `sync_finished` | 2026-12-18 20:19:57 | 1m 24s | — | `success` | 0 |
| 2026-12-18 20:19:57 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:19:57 | 1m 24s | — | `success` | 0 |
| 2026-12-18 20:18:33 | `pypi-packages` | `sync_finished` | 2026-12-18 20:18:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:18:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:18:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:17:04 | `pypi-packages` | `sync_finished` | 2026-12-18 20:17:04 | 1m 31s | — | `success` | 0 |
| 2026-12-18 20:17:04 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:17:04 | 1m 31s | — | `success` | 0 |
| 2026-12-18 20:15:33 | `pypi-packages` | `sync_finished` | 2026-12-18 20:15:33 | 1m 29s | — | `success` | 0 |
| 2026-12-18 20:15:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:15:33 | 1m 29s | — | `success` | 0 |
| 2026-12-18 20:14:04 | `pypi-packages` | `sync_finished` | 2026-12-18 20:14:04 | 1m 31s | — | `success` | 0 |
| 2026-12-18 20:14:04 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:14:04 | 1m 31s | — | `success` | 0 |
| 2026-12-18 20:12:33 | `pypi-packages` | `sync_finished` | 2026-12-18 20:12:33 | 1m 29s | — | `success` | 0 |
| 2026-12-18 20:12:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:12:33 | 1m 29s | — | `success` | 0 |
| 2026-12-18 20:11:03 | `pypi-packages` | `sync_finished` | 2026-12-18 20:11:03 | 1m 31s | — | `success` | 0 |
| 2026-12-18 20:11:03 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:11:03 | 1m 31s | — | `success` | 0 |
| 2026-12-18 20:09:33 | `pypi-packages` | `sync_finished` | 2026-12-18 20:09:32 | 1m 29s | — | `success` | 0 |
| 2026-12-18 20:09:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:09:32 | 1m 29s | — | `success` | 0 |
| 2026-12-18 20:08:03 | `pypi-packages` | `sync_finished` | 2026-12-18 20:08:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:08:03 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:08:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:06:33 | `pypi-packages` | `sync_finished` | 2026-12-18 20:06:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:06:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:06:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:05:03 | `pypi-packages` | `sync_finished` | 2026-12-18 20:05:03 | 1m 8s | — | `success` | 0 |
| 2026-12-18 20:05:03 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:05:03 | 1m 8s | — | `success` | 0 |
| 2026-12-18 20:03:55 | `pypi-packages` | `sync_finished` | 2026-12-18 20:03:55 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:03:55 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:03:55 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:02:25 | `pypi-packages` | `sync_finished` | 2026-12-18 20:02:25 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:02:25 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:02:25 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:00:56 | `pypi-packages` | `sync_finished` | 2026-12-18 20:00:55 | 1m 31s | — | `success` | 0 |
| 2026-12-18 20:00:56 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:00:55 | 1m 31s | — | `success` | 0 |
| 2026-12-18 19:59:25 | `pypi-packages` | `sync_finished` | 2026-12-18 19:59:25 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:59:25 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:59:25 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:57:55 | `pypi-packages` | `sync_finished` | 2026-12-18 19:57:55 | 1m 30s | — | `success` | 0 |
| 2026-12-18 19:57:55 | `pytorch-wheels` | `sync_finished` | 2026-12-18 19:57:55 | 1m 30s | — | `success` | 0 |
