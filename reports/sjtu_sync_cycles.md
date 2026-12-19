# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 02:53:27`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1164` 次 ｜ **可用率**：`99.91%`（成功 `1163` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1983.9 ms` ｜ P95 `4304.5 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 02:52:59 | `success / 0` | 1316 | 39s / 1m 30s / 1m 31s / 24h 37m | 23:xx(83), 00:xx(83), 01:xx(83), 22:xx(81) |
| `pytorch-wheels` | `idle` | 2026-12-20 02:52:59 | `success / 0` | 1331 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 20:xx(83), 23:xx(83), 01:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 02:52:59 | `pypi-packages` | `sync_finished` | 2026-12-20 02:52:59 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:52:59 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:52:59 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:51:29 | `pypi-packages` | `sync_finished` | 2026-12-20 02:51:29 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:51:29 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:51:29 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:49:59 | `pypi-packages` | `sync_finished` | 2026-12-20 02:49:59 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:49:59 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:49:59 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:48:29 | `pypi-packages` | `sync_finished` | 2026-12-20 02:48:29 | 1m 31s | — | `success` | 0 |
| 2026-12-20 02:48:29 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:48:29 | 1m 31s | — | `success` | 0 |
| 2026-12-20 02:46:58 | `pypi-packages` | `sync_finished` | 2026-12-20 02:46:58 | 1m 29s | — | `success` | 0 |
| 2026-12-20 02:46:58 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:46:58 | 1m 29s | — | `success` | 0 |
| 2026-12-20 02:45:29 | `pypi-packages` | `sync_finished` | 2026-12-20 02:45:29 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:45:29 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:45:29 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:43:59 | `pypi-packages` | `sync_finished` | 2026-12-20 02:43:59 | 1m 31s | — | `success` | 0 |
| 2026-12-20 02:43:59 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:43:59 | 1m 31s | — | `success` | 0 |
| 2026-12-20 02:42:28 | `pypi-packages` | `sync_finished` | 2026-12-20 02:42:28 | 1m 29s | — | `success` | 0 |
| 2026-12-20 02:42:28 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:42:28 | 1m 29s | — | `success` | 0 |
| 2026-12-20 02:40:59 | `pypi-packages` | `sync_finished` | 2026-12-20 02:40:59 | 1m 31s | — | `success` | 0 |
| 2026-12-20 02:40:59 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:40:59 | 1m 31s | — | `success` | 0 |
| 2026-12-20 02:39:28 | `pypi-packages` | `sync_finished` | 2026-12-20 02:39:28 | 54s | — | `success` | 0 |
| 2026-12-20 02:39:28 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:39:28 | 54s | — | `success` | 0 |
| 2026-12-20 02:38:34 | `pypi-packages` | `sync_finished` | 2026-12-20 02:38:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:38:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:38:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:37:04 | `pypi-packages` | `sync_finished` | 2026-12-20 02:37:04 | 1m 29s | — | `success` | 0 |
| 2026-12-20 02:37:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:37:04 | 1m 29s | — | `success` | 0 |
| 2026-12-20 02:35:34 | `pypi-packages` | `sync_finished` | 2026-12-20 02:35:34 | 1m 31s | — | `success` | 0 |
| 2026-12-20 02:35:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:35:34 | 1m 31s | — | `success` | 0 |
| 2026-12-20 02:34:04 | `pypi-packages` | `sync_finished` | 2026-12-20 02:34:03 | 1m 29s | — | `success` | 0 |
| 2026-12-20 02:34:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:34:03 | 1m 29s | — | `success` | 0 |
| 2026-12-20 02:32:34 | `pypi-packages` | `sync_finished` | 2026-12-20 02:32:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:32:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:32:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:31:04 | `pypi-packages` | `sync_finished` | 2026-12-20 02:31:04 | 1m 31s | — | `success` | 0 |
| 2026-12-20 02:31:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:31:04 | 1m 31s | — | `success` | 0 |
| 2026-12-20 02:29:33 | `pypi-packages` | `sync_finished` | 2026-12-20 02:29:33 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:29:33 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:29:33 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:28:03 | `pypi-packages` | `sync_finished` | 2026-12-20 02:28:03 | 1m 29s | — | `success` | 0 |
| 2026-12-20 02:28:03 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:28:03 | 1m 29s | — | `success` | 0 |
| 2026-12-20 02:26:34 | `pypi-packages` | `sync_finished` | 2026-12-20 02:26:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:26:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:26:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 02:25:04 | `pypi-packages` | `sync_finished` | 2026-12-20 02:25:04 | 51s | — | `success` | 0 |
| 2026-12-20 02:25:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 02:25:04 | 51s | — | `success` | 0 |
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
