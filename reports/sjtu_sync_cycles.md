# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-20 18:48:22`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1350` 次 ｜ **可用率**：`99.93%`（成功 `1349` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `2086.2 ms` ｜ P95 `4308.6 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 18:47:54 | `success / 0` | 1936 | 39s / 1m 30s / 1m 31s / 24h 37m | 18:xx(93), 02:xx(84), 13:xx(84), 15:xx(83) |
| `pytorch-wheels` | `idle` | 2026-12-20 18:47:54 | `success / 0` | 1951 | 39s / 1m 30s / 1m 31s / 4h 41m | 18:xx(93), 00:xx(86), 16:xx(85), 02:xx(84) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 18:47:54 | `pypi-packages` | `sync_finished` | 2026-12-20 18:47:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:47:54 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:47:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:46:24 | `pypi-packages` | `sync_finished` | 2026-12-20 18:46:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:46:24 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:46:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:44:54 | `pypi-packages` | `sync_finished` | 2026-12-20 18:44:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:44:54 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:44:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:43:24 | `pypi-packages` | `sync_finished` | 2026-12-20 18:43:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:43:24 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:43:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:41:54 | `pypi-packages` | `sync_finished` | 2026-12-20 18:41:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:41:54 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:41:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:40:24 | `pypi-packages` | `sync_finished` | 2026-12-20 18:40:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:40:24 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:40:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:38:54 | `pypi-packages` | `sync_finished` | 2026-12-20 18:38:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:38:54 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:38:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:37:24 | `pypi-packages` | `sync_finished` | 2026-12-20 18:37:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:37:24 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:37:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:35:54 | `pypi-packages` | `sync_finished` | 2026-12-20 18:35:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:35:54 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:35:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:34:24 | `pypi-packages` | `sync_finished` | 2026-12-20 18:34:24 | 50s | — | `success` | 0 |
| 2026-12-20 18:34:24 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:34:24 | 50s | — | `success` | 0 |
| 2026-12-20 18:33:34 | `pypi-packages` | `sync_finished` | 2026-12-20 18:33:34 | 1m 29s | — | `success` | 0 |
| 2026-12-20 18:33:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:33:34 | 1m 29s | — | `success` | 0 |
| 2026-12-20 18:32:05 | `pypi-packages` | `sync_finished` | 2026-12-20 18:32:05 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:32:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:32:05 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:30:35 | `pypi-packages` | `sync_finished` | 2026-12-20 18:30:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:30:35 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:30:35 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:29:05 | `pypi-packages` | `sync_finished` | 2026-12-20 18:29:05 | 1m 31s | — | `success` | 0 |
| 2026-12-20 18:29:05 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:29:05 | 1m 31s | — | `success` | 0 |
| 2026-12-20 18:27:34 | `pypi-packages` | `sync_finished` | 2026-12-20 18:27:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:27:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:27:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:26:04 | `pypi-packages` | `sync_finished` | 2026-12-20 18:26:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:26:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:26:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:24:35 | `pypi-packages` | `sync_finished` | 2026-12-20 18:24:34 | 1m 31s | — | `success` | 0 |
| 2026-12-20 18:24:35 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:24:34 | 1m 31s | — | `success` | 0 |
| 2026-12-20 18:23:04 | `pypi-packages` | `sync_finished` | 2026-12-20 18:23:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:23:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:23:04 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:21:34 | `pypi-packages` | `sync_finished` | 2026-12-20 18:21:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:21:34 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:21:34 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:20:04 | `pypi-packages` | `sync_finished` | 2026-12-20 18:20:04 | 1m 8s | — | `success` | 0 |
| 2026-12-20 18:20:04 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:20:04 | 1m 8s | — | `success` | 0 |
| 2026-12-20 18:18:56 | `pypi-packages` | `sync_finished` | 2026-12-20 18:18:55 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:18:56 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:18:55 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:17:26 | `pypi-packages` | `sync_finished` | 2026-12-20 18:17:25 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:17:26 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:17:25 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:15:56 | `pypi-packages` | `sync_finished` | 2026-12-20 18:15:56 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:15:56 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:15:56 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:14:25 | `pypi-packages` | `sync_finished` | 2026-12-20 18:14:25 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:14:25 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:14:25 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:12:55 | `pypi-packages` | `sync_finished` | 2026-12-20 18:12:55 | 1m 30s | — | `success` | 0 |
| 2026-12-20 18:12:55 | `pytorch-wheels` | `sync_finished` | 2026-12-20 18:12:55 | 1m 30s | — | `success` | 0 |
