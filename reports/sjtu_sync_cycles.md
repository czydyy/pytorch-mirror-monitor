# 交大镜像站（SJTUG）索引同步频次与全天候可用率报告

- **同步状态来源**：https://mirror.sjtu.edu.cn/lug/v1/manager/summary（每 1 分钟采样）
- **可用率探活目标**：https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/（每 5 分钟轻量探活）
- **更新时间（UTC+8）**：`2026-12-25 17:46:07`

## 一、全天候可用率（SLA）实测

- **累计探活次数**：`2783` 次 ｜ **可用率**：`99.93%`（成功 `2781` / 异常 `2`）
- **响应耗时（GitHub Runner 测点）**：P50 `2566.6 ms` ｜ P95 `4618.1 ms` ｜ 最大 `24005.1 ms`

## 二、同步周期汇总

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-20 23:40:39 | `success / 0` | 2140 | 39s / 1m 30s / 1m 31s / 24h 37m | 22:xx(123), 19:xx(122), 20:xx(122), 21:xx(121) |
| `pytorch-wheels` | `idle` | 2026-12-20 23:40:39 | `success / 0` | 2155 | 39s / 1m 30s / 1m 31s / 4h 41m | 20:xx(125), 22:xx(123), 19:xx(122), 21:xx(121) |

---

## 三、最近 50 次同步完成 / 失败记录

| 观测时间 (UTC+8) | Worker | 事件 | 本次完成时间 (UTC+8) | 距上次间隔 | 观测运行耗时 | 结果 | 连续失败 |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | ---: |
| 2026-12-20 23:40:39 | `pypi-packages` | `sync_finished` | 2026-12-20 23:40:39 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:40:39 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:40:39 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:39:09 | `pypi-packages` | `sync_finished` | 2026-12-20 23:39:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:39:09 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:39:09 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:37:39 | `pypi-packages` | `sync_finished` | 2026-12-20 23:37:39 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:37:39 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:37:39 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:36:09 | `pypi-packages` | `sync_finished` | 2026-12-20 23:36:09 | 54s | — | `success` | 0 |
| 2026-12-20 23:36:09 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:36:09 | 54s | — | `success` | 0 |
| 2026-12-20 23:35:15 | `pypi-packages` | `sync_finished` | 2026-12-20 23:35:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:35:15 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:35:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:33:46 | `pypi-packages` | `sync_finished` | 2026-12-20 23:33:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:33:46 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:33:46 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:32:15 | `pypi-packages` | `sync_finished` | 2026-12-20 23:32:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:32:15 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:32:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:30:46 | `pypi-packages` | `sync_finished` | 2026-12-20 23:30:45 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:30:46 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:30:45 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:29:15 | `pypi-packages` | `sync_finished` | 2026-12-20 23:29:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:29:15 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:29:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:27:45 | `pypi-packages` | `sync_finished` | 2026-12-20 23:27:45 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:27:45 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:27:45 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:26:15 | `pypi-packages` | `sync_finished` | 2026-12-20 23:26:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:26:15 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:26:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:24:45 | `pypi-packages` | `sync_finished` | 2026-12-20 23:24:45 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:24:45 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:24:45 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:23:15 | `pypi-packages` | `sync_finished` | 2026-12-20 23:23:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:23:15 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:23:15 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:21:45 | `pypi-packages` | `sync_finished` | 2026-12-20 23:21:45 | 50s | — | `success` | 0 |
| 2026-12-20 23:21:45 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:21:45 | 50s | — | `success` | 0 |
| 2026-12-20 23:20:54 | `pypi-packages` | `sync_finished` | 2026-12-20 23:20:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:20:54 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:20:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:19:25 | `pypi-packages` | `sync_finished` | 2026-12-20 23:19:25 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:19:25 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:19:25 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:17:55 | `pypi-packages` | `sync_finished` | 2026-12-20 23:17:55 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:17:55 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:17:55 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:16:25 | `pypi-packages` | `sync_finished` | 2026-12-20 23:16:25 | 1m 31s | — | `success` | 0 |
| 2026-12-20 23:16:25 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:16:25 | 1m 31s | — | `success` | 0 |
| 2026-12-20 23:14:54 | `pypi-packages` | `sync_finished` | 2026-12-20 23:14:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:14:54 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:14:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:13:25 | `pypi-packages` | `sync_finished` | 2026-12-20 23:13:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:13:25 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:13:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:11:55 | `pypi-packages` | `sync_finished` | 2026-12-20 23:11:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:11:55 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:11:54 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:10:24 | `pypi-packages` | `sync_finished` | 2026-12-20 23:10:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:10:24 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:10:24 | 1m 30s | — | `success` | 0 |
| 2026-12-20 23:08:55 | `pypi-packages` | `sync_finished` | 2026-12-20 23:08:55 | 1m 31s | — | `success` | 0 |
| 2026-12-20 23:08:55 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:08:55 | 1m 31s | — | `success` | 0 |
| 2026-12-20 23:07:24 | `pypi-packages` | `sync_finished` | 2026-12-20 23:07:24 | 51s | — | `success` | 0 |
| 2026-12-20 23:07:24 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:07:24 | 51s | — | `success` | 0 |
| 2026-12-20 23:06:33 | `pypi-packages` | `sync_finished` | 2026-12-20 23:06:33 | 1m 31s | — | `success` | 0 |
| 2026-12-20 23:06:33 | `pytorch-wheels` | `sync_finished` | 2026-12-20 23:06:33 | 1m 31s | — | `success` | 0 |
