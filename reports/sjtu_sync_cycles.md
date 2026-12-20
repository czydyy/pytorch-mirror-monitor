# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 15:49:01`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1314` 次 ｜ **可用率**：`99.92%`（成功 `1313` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2061.9 ms` ｜ P95 `4299.2 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 15:48:33 | `success / 0` | 1816 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 13:xx(84), 23:xx(83), 00:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 15:48:33 | `success / 0` | 1831 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 02:xx(84), 13:xx(84), 20:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 15:48:33 | `pypi-packages` | `sync_finished` | 2026-12-20 15:48:33 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:48:33 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:48:33 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:47:03 | `pypi-packages` | `sync_finished` | 2026-12-20 15:47:03 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:47:03 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:47:03 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:45:33 | `pypi-packages` | `sync_finished` | 2026-12-20 15:45:33 | 1m 31s | — | `success` | 0 |
| 2026-12-20 15:45:33 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:45:33 | 1m 31s | — | `success` | 0 |
| 2026-12-20 15:44:02 | `pypi-packages` | `sync_finished` | 2026-12-20 15:44:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:44:02 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:44:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:42:32 | `pypi-packages` | `sync_finished` | 2026-12-20 15:42:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:42:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:42:32 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:41:03 | `pypi-packages` | `sync_finished` | 2026-12-20 15:41:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:41:03 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:41:02 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:39:33 | `pypi-packages` | `sync_finished` | 2026-12-20 15:39:33 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:39:33 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:39:33 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:38:03 | `pypi-packages` | `sync_finished` | 2026-12-20 15:38:03 | 1m 31s | — | `success` | 0 |
| 2026-12-20 15:38:03 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:38:03 | 1m 31s | — | `success` | 0 |
| 2026-12-20 15:36:32 | `pypi-packages` | `sync_finished` | 2026-12-20 15:36:32 | 1m 29s | — | `success` | 0 |
| 2026-12-20 15:36:32 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:36:32 | 1m 29s | — | `success` | 0 |
| 2026-12-20 15:35:03 | `pypi-packages` | `sync_finished` | 2026-12-20 15:35:02 | 1m 26s | — | `success` | 0 |
| 2026-12-20 15:35:03 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:35:02 | 1m 26s | — | `success` | 0 |
| 2026-12-20 15:33:36 | `pypi-packages` | `sync_finished` | 2026-12-20 15:33:36 | 1m 31s | — | `success` | 0 |
| 2026-12-20 15:33:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:33:36 | 1m 31s | — | `success` | 0 |
| 2026-12-20 15:32:05 | `pypi-packages` | `sync_finished` | 2026-12-20 15:32:05 | 1m 29s | — | `success` | 0 |
| 2026-12-20 15:32:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:32:05 | 1m 29s | — | `success` | 0 |
| 2026-12-20 15:30:36 | `pypi-packages` | `sync_finished` | 2026-12-20 15:30:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:30:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:30:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:29:06 | `pypi-packages` | `sync_finished` | 2026-12-20 15:29:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:29:06 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:29:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:27:36 | `pypi-packages` | `sync_finished` | 2026-12-20 15:27:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:27:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:27:36 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:26:06 | `pypi-packages` | `sync_finished` | 2026-12-20 15:26:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:26:06 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:26:06 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:24:36 | `pypi-packages` | `sync_finished` | 2026-12-20 15:24:36 | 1m 31s | — | `success` | 0 |
| 2026-12-20 15:24:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:24:36 | 1m 31s | — | `success` | 0 |
| 2026-12-20 15:23:05 | `pypi-packages` | `sync_finished` | 2026-12-20 15:23:05 | 1m 29s | — | `success` | 0 |
| 2026-12-20 15:23:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:23:05 | 1m 29s | — | `success` | 0 |
| 2026-12-20 15:21:36 | `pypi-packages` | `sync_finished` | 2026-12-20 15:21:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:21:36 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:21:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:20:06 | `pypi-packages` | `sync_finished` | 2026-12-20 15:20:06 | 1m 19s | — | `success` | 0 |
| 2026-12-20 15:20:06 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:20:06 | 1m 19s | — | `success` | 0 |
| 2026-12-20 15:18:47 | `pypi-packages` | `sync_finished` | 2026-12-20 15:18:47 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:18:47 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:18:47 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:17:17 | `pypi-packages` | `sync_finished` | 2026-12-20 15:17:17 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:17:17 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:17:17 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:15:47 | `pypi-packages` | `sync_finished` | 2026-12-20 15:15:47 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:15:47 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:15:47 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:14:17 | `pypi-packages` | `sync_finished` | 2026-12-20 15:14:17 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:14:17 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:14:17 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:12:47 | `pypi-packages` | `sync_finished` | 2026-12-20 15:12:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:12:47 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:12:46 | 1m 30s | — | `success` | 0 |
