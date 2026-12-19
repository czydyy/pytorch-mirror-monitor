# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-19 22:33:59`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`1110` 次 ｜ **可用率**：`99.91%`（成功 `1109` / 异常 `1`）
- **响应耗时（GitHub Runner 测点）**：P50 `1947.7 ms` ｜ P95 `4317.9 ms` ｜ 最大 `7299.8 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-19 22:33:31 | `success / 0` | 1136 | 39s / 1m 30s / 1m 31s / 24h 37m | 19:xx(80), 20:xx(80), 21:xx(80), 22:xx(63) |
| `pytorch-wheels` | `idle` | 2026-12-19 22:33:31 | `success / 0` | 1151 | 39s / 1m 30s / 1m 31s / 4h 41m | 20:xx(83), 19:xx(80), 21:xx(80), 22:xx(63) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-19 22:33:31 | `pypi-packages` | `sync_finished` | 2026-12-19 22:33:31 | 1m 31s | — | `success` | 0 |
| 2026-12-19 22:33:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:33:31 | 1m 31s | — | `success` | 0 |
| 2026-12-19 22:32:00 | `pypi-packages` | `sync_finished` | 2026-12-19 22:32:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:32:00 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:32:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:30:30 | `pypi-packages` | `sync_finished` | 2026-12-19 22:30:30 | 1m 29s | — | `success` | 0 |
| 2026-12-19 22:30:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:30:30 | 1m 29s | — | `success` | 0 |
| 2026-12-19 22:29:01 | `pypi-packages` | `sync_finished` | 2026-12-19 22:29:01 | 1m 31s | — | `success` | 0 |
| 2026-12-19 22:29:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:29:01 | 1m 31s | — | `success` | 0 |
| 2026-12-19 22:27:30 | `pypi-packages` | `sync_finished` | 2026-12-19 22:27:30 | 1m 29s | — | `success` | 0 |
| 2026-12-19 22:27:30 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:27:30 | 1m 29s | — | `success` | 0 |
| 2026-12-19 22:26:01 | `pypi-packages` | `sync_finished` | 2026-12-19 22:26:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:26:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:26:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:24:31 | `pypi-packages` | `sync_finished` | 2026-12-19 22:24:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:24:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:24:31 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:23:01 | `pypi-packages` | `sync_finished` | 2026-12-19 22:23:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:23:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:23:00 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:21:31 | `pypi-packages` | `sync_finished` | 2026-12-19 22:21:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:21:31 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:21:30 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:20:01 | `pypi-packages` | `sync_finished` | 2026-12-19 22:20:00 | 1m 25s | — | `success` | 0 |
| 2026-12-19 22:20:01 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:20:00 | 1m 25s | — | `success` | 0 |
| 2026-12-19 22:18:35 | `pypi-packages` | `sync_finished` | 2026-12-19 22:18:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:18:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:18:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:17:05 | `pypi-packages` | `sync_finished` | 2026-12-19 22:17:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:17:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:17:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:15:35 | `pypi-packages` | `sync_finished` | 2026-12-19 22:15:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 22:15:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:15:35 | 1m 31s | — | `success` | 0 |
| 2026-12-19 22:14:04 | `pypi-packages` | `sync_finished` | 2026-12-19 22:14:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:14:04 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:14:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:12:35 | `pypi-packages` | `sync_finished` | 2026-12-19 22:12:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:12:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:12:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:11:05 | `pypi-packages` | `sync_finished` | 2026-12-19 22:11:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:11:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:11:04 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:09:35 | `pypi-packages` | `sync_finished` | 2026-12-19 22:09:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:09:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:09:35 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:08:05 | `pypi-packages` | `sync_finished` | 2026-12-19 22:08:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:08:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:08:05 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:06:35 | `pypi-packages` | `sync_finished` | 2026-12-19 22:06:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:06:35 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:06:34 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:05:05 | `pypi-packages` | `sync_finished` | 2026-12-19 22:05:04 | 1m 15s | — | `success` | 0 |
| 2026-12-19 22:05:05 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:05:04 | 1m 15s | — | `success` | 0 |
| 2026-12-19 22:03:49 | `pypi-packages` | `sync_finished` | 2026-12-19 22:03:49 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:03:49 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:03:49 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:02:19 | `pypi-packages` | `sync_finished` | 2026-12-19 22:02:19 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:02:19 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:02:19 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:00:49 | `pypi-packages` | `sync_finished` | 2026-12-19 22:00:49 | 1m 30s | — | `success` | 0 |
| 2026-12-19 22:00:49 | `pytorch-wheels` | `sync_finished` | 2026-12-19 22:00:49 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:59:19 | `pypi-packages` | `sync_finished` | 2026-12-19 21:59:19 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:59:19 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:59:19 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:57:49 | `pypi-packages` | `sync_finished` | 2026-12-19 21:57:49 | 1m 30s | — | `success` | 0 |
| 2026-12-19 21:57:49 | `pytorch-wheels` | `sync_finished` | 2026-12-19 21:57:49 | 1m 30s | — | `success` | 0 |
