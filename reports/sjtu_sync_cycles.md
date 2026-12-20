# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 16:04:07`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1317` 次 ｜ **可用率**：`99.92%`（成功 `1316` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2062.8 ms` ｜ P95 `4298.9 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 16:03:38 | `success / 0` | 1826 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 13:xx(84), 15:xx(83), 23:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 16:03:38 | `success / 0` | 1841 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 02:xx(84), 13:xx(84), 20:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 16:03:38 | `pypi-packages` | `sync_finished` | 2026-12-20 16:03:38 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:03:38 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:03:38 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:02:08 | `pypi-packages` | `sync_finished` | 2026-12-20 16:02:08 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:02:08 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:02:08 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:00:38 | `pypi-packages` | `sync_finished` | 2026-12-20 16:00:38 | 1m 30s | — | `success` | 0 |
| 2026-12-20 16:00:38 | `pytorch-wheels` | `sync_finished` | 2026-12-20 16:00:38 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:59:08 | `pypi-packages` | `sync_finished` | 2026-12-20 15:59:08 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:59:08 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:59:08 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:57:38 | `pypi-packages` | `sync_finished` | 2026-12-20 15:57:37 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:57:38 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:57:37 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:56:08 | `pypi-packages` | `sync_finished` | 2026-12-20 15:56:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:56:08 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:56:07 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:54:37 | `pypi-packages` | `sync_finished` | 2026-12-20 15:54:37 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:54:37 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:54:37 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:53:08 | `pypi-packages` | `sync_finished` | 2026-12-20 15:53:08 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:53:08 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:53:08 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:51:38 | `pypi-packages` | `sync_finished` | 2026-12-20 15:51:37 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:51:38 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:51:37 | 1m 30s | — | `success` | 0 |
| 2026-12-20 15:50:08 | `pypi-packages` | `sync_finished` | 2026-12-20 15:50:08 | 1m 34s | — | `success` | 0 |
| 2026-12-20 15:50:08 | `pytorch-wheels` | `sync_finished` | 2026-12-20 15:50:08 | 1m 34s | — | `success` | 0 |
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
