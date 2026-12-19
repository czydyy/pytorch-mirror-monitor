# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 07:58:22`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1227` 次 ｜ **可用率**：`99.92%`（成功 `1226` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2019.8 ms` ｜ P95 `4286.4 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 07:57:53 | `success / 0` | 1526 | 39s / 1m 30s / 1m 31s / 24h 37m | 02:xx(84), 23:xx(83), 00:xx(83), 01:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 07:57:53 | `success / 0` | 1541 | 39s / 1m 30s / 1m 31s / 4h 41m | 00:xx(86), 02:xx(84), 20:xx(83), 23:xx(83) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 07:57:53 | `pypi-packages` | `sync_finished` | 2026-12-20 07:57:53 | 1m 31s | — | `success` | 0 |
| 2026-12-20 07:57:53 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:57:53 | 1m 31s | — | `success` | 0 |
| 2026-12-20 07:56:22 | `pypi-packages` | `sync_finished` | 2026-12-20 07:56:22 | 1m 29s | — | `success` | 0 |
| 2026-12-20 07:56:22 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:56:22 | 1m 29s | — | `success` | 0 |
| 2026-12-20 07:54:53 | `pypi-packages` | `sync_finished` | 2026-12-20 07:54:53 | 1m 31s | — | `success` | 0 |
| 2026-12-20 07:54:53 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:54:53 | 1m 31s | — | `success` | 0 |
| 2026-12-20 07:53:22 | `pypi-packages` | `sync_finished` | 2026-12-20 07:53:22 | 1m 29s | — | `success` | 0 |
| 2026-12-20 07:53:22 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:53:22 | 1m 29s | — | `success` | 0 |
| 2026-12-20 07:51:53 | `pypi-packages` | `sync_finished` | 2026-12-20 07:51:53 | 1m 31s | — | `success` | 0 |
| 2026-12-20 07:51:53 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:51:53 | 1m 31s | — | `success` | 0 |
| 2026-12-20 07:50:22 | `pypi-packages` | `sync_finished` | 2026-12-20 07:50:22 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:50:22 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:50:22 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:48:52 | `pypi-packages` | `sync_finished` | 2026-12-20 07:48:52 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:48:52 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:48:52 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:47:22 | `pypi-packages` | `sync_finished` | 2026-12-20 07:47:22 | 1m 29s | — | `success` | 0 |
| 2026-12-20 07:47:22 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:47:22 | 1m 29s | — | `success` | 0 |
| 2026-12-20 07:45:53 | `pypi-packages` | `sync_finished` | 2026-12-20 07:45:53 | 1m 31s | — | `success` | 0 |
| 2026-12-20 07:45:53 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:45:53 | 1m 31s | — | `success` | 0 |
| 2026-12-20 07:44:22 | `pypi-packages` | `sync_finished` | 2026-12-20 07:44:22 | 53s | — | `success` | 0 |
| 2026-12-20 07:44:22 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:44:22 | 53s | — | `success` | 0 |
| 2026-12-20 07:43:29 | `pypi-packages` | `sync_finished` | 2026-12-20 07:43:28 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:43:29 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:43:28 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:41:58 | `pypi-packages` | `sync_finished` | 2026-12-20 07:41:58 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:41:58 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:41:58 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:40:28 | `pypi-packages` | `sync_finished` | 2026-12-20 07:40:28 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:40:28 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:40:28 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:38:58 | `pypi-packages` | `sync_finished` | 2026-12-20 07:38:58 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:38:58 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:38:58 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:37:28 | `pypi-packages` | `sync_finished` | 2026-12-20 07:37:28 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:37:28 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:37:28 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:35:58 | `pypi-packages` | `sync_finished` | 2026-12-20 07:35:58 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:35:58 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:35:58 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:34:28 | `pypi-packages` | `sync_finished` | 2026-12-20 07:34:28 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:34:28 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:34:28 | 1m 30s | — | `success` | 0 |
| 2026-12-20 07:32:58 | `pypi-packages` | `sync_finished` | 2026-12-20 07:32:58 | 1m 31s | — | `success` | 0 |
| 2026-12-20 07:32:58 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:32:58 | 1m 31s | — | `success` | 0 |
| 2026-12-20 07:31:27 | `pypi-packages` | `sync_finished` | 2026-12-20 07:31:27 | 1m 29s | — | `success` | 0 |
| 2026-12-20 07:31:27 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:31:27 | 1m 29s | — | `success` | 0 |
| 2026-12-20 07:29:58 | `pypi-packages` | `sync_finished` | 2026-12-20 07:29:58 | 50s | — | `success` | 0 |
| 2026-12-20 07:29:58 | `pytorch-wheels` | `sync_finished` | 2026-12-20 07:29:58 | 50s | — | `success` | 0 |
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
