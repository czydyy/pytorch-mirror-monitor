# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-18 20:49:01`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`798` 次 ｜ **可用率**：`100.00%`（成功 `798` / 异常 `0`）
- **响应耗时（GitHub Runner 测点）**：P50 `1454.7 ms` ｜ P95 `2752.5 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-18 20:48:33 | `success / 0` | 96 | 1m 6s / 1m 30s / 9m 17s / 24h 37m | 19:xx(40), 20:xx(33), 18:xx(20), 14:xx(2) |
| `pytorch-wheels` | `idle` | 2026-12-18 20:48:33 | `success / 0` | 111 | 1m 6s / 1m 30s / 3h 59m / 4h 41m | 19:xx(40), 20:xx(36), 18:xx(20), 16:xx(4) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-18 20:48:34 | `pypi-packages` | `sync_finished` | 2026-12-18 20:48:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:48:34 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:48:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:47:04 | `pypi-packages` | `sync_finished` | 2026-12-18 20:47:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:47:04 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:47:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:45:34 | `pypi-packages` | `sync_finished` | 2026-12-18 20:45:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:45:34 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:45:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:44:04 | `pypi-packages` | `sync_finished` | 2026-12-18 20:44:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:44:04 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:44:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:42:33 | `pypi-packages` | `sync_finished` | 2026-12-18 20:42:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:42:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:42:33 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:41:03 | `pypi-packages` | `sync_finished` | 2026-12-18 20:41:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:41:03 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:41:03 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:39:33 | `pypi-packages` | `sync_finished` | 2026-12-18 20:39:33 | 1m 31s | — | `success` | 0 |
| 2026-12-18 20:39:33 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:39:33 | 1m 31s | — | `success` | 0 |
| 2026-12-18 20:38:02 | `pypi-packages` | `sync_finished` | 2026-12-18 20:38:02 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:38:02 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:38:02 | 1m 30s | — | `success` | 0 |
| 2026-12-18 20:36:32 | `pypi-packages` | `sync_finished` | 2026-12-18 20:36:32 | 1m 29s | — | `success` | 0 |
| 2026-12-18 20:36:32 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:36:32 | 1m 29s | — | `success` | 0 |
| 2026-12-18 20:35:03 | `pypi-packages` | `sync_finished` | 2026-12-18 20:35:03 | 1m 36s | — | `success` | 0 |
| 2026-12-18 20:35:03 | `pytorch-wheels` | `sync_finished` | 2026-12-18 20:35:03 | 1m 36s | — | `success` | 0 |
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
