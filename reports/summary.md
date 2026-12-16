# PyTorch 官方 CPU 源 vs 交大镜像源 — 动态同步与可替换性评估报告

- **更新时间（UTC+8）**：`2026-12-17 03:33:21`
- **评估结论**：🟡 存在需关注的风险项：最近一次全量比对存在差异（见下方明细）
- **第一步探测总轮次**：`111` 次 ｜ **全量比对总次数**：`7` 次（一致率 `5/7`）｜ **每日兜底归档**：`3` 天（一致 `3/3`）
- **交大 5 分钟常态探活 SLA**：`100.00%`（`294/294`，P50 `1362.0ms` / P95 `2472.5ms`）｜ **高频追踪可用率**：`100.00%`（`253/253`）

---

## 一、同步延迟与周期统计

- **交大同步周期推算**：已观测 1 次同步批次（北京时间 00:xx (1次)），需累计 >= 2 次独立同步批次以推算固定周期
- **累计闭环事件**：`36` 条（正常落盘 `36` ｜ 回源可用 `0` ｜ 超时 `0`）
- **风险事件**：SHA256 异常 `0` 次 ｜ 404 断链窗口 `0` 次 ｜ 当前同步中 `1902` 条

| 延迟指标 | 样本数 | 最小 | 中位数 (P50) | P95 | 最大 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 索引同步延迟 (`T2 - T0` 相对官方上传时间) | 36 | 1h 19m | 1h 21m | 1h 25m | 1h 25m |
| 索引同步延迟 (`T2 - T1` 相对本程序检出时间) | 36 | 43m 43s | 43m 43s | 43m 43s | 43m 43s |
| S3 文件落盘延迟 (`T3 - T2` 相对索引同步) | 20 | 27m 4s | 27m 14s | 28m 8s | 28m 9s |

### 交大后台同步频次实测（源自交大 `lug` 状态接口，详见 [sjtu_sync_cycles.md](sjtu_sync_cycles.md)）

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-16 14:39:06 | `success / 0` | 1 | 23h 57m / 23h 57m / 23h 57m / 23h 57m | 14:xx(2) |
| `pytorch-wheels` | `idle` | 2026-12-17 00:04:49 | `success / 0` | 8 | 3h 49m / 3h 56m / 4h 7m / 4h 9m | 16:xx(2), 20:xx(2), 00:xx(2), 04:xx(1) |

---

## 二、当前正在高频追踪中的变更（1902 条）

| 类型 | 包名 | 文件名 | 检出时间 (UTC+8) | 轮询次数 | 当前状态 | 404 次数 | 最近文件探测 |
| :--- | :--- | :--- | :--- | ---: | :--- | ---: | :--- |
| `file_added` | `nvidia-cublas` | `nvidia_cublas-13.1.2.11-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_added` | `nvidia-cublas` | `nvidia_cublas-13.1.2.11-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_added` | `nvidia-cublas` | `nvidia_cublas-13.10.0.20-py3-none-manylinux1_x86_64.manylinux_2_5_x86_64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_added` | `nvidia-cublas` | `nvidia_cublas-13.10.0.20-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_added` | `nvidia-cublas` | `nvidia_cublas-13.10.0.20-py3-none-win_amd64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_added` | `nvidia-cublas` | `nvidia_cublas-13.10.0.20-py3-none-win_arm64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_added` | `nvidia-cublas` | `nvidia_cublas-13.10.1.6-py3-none-manylinux1_x86_64.manylinux_2_5_x86_64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_added` | `nvidia-cublas` | `nvidia_cublas-13.10.1.6-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_added` | `nvidia-cublas` | `nvidia_cublas-13.11.0.59-py3-none-manylinux1_x86_64.manylinux_2_5_x86_64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_added` | `nvidia-cublas` | `nvidia_cublas-13.11.0.59-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_added` | `nvidia-cublas` | `nvidia_cublas-13.11.0.59-py3-none-win_amd64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_added` | `nvidia-cublas` | `nvidia_cublas-13.11.0.59-py3-none-win_arm64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_added` | `nvidia-cublas` | `nvidia_cublas-13.4.3.11-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_added` | `nvidia-cublas` | `nvidia_cublas-13.4.3.11-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.0.0.19-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.0.0.19-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.0.0.19-py3-none-win_amd64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.0.2.14-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.0.2.14-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.0.2.14-py3-none-win_amd64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.1.0.3-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.1.0.3-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.1.0.3-py3-none-win_amd64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.1.1.3-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.1.1.3-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.1.1.3-py3-none-win_amd64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.2.0.9-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.2.0.9-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.2.0.9-py3-none-win_amd64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.2.1.1-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.2.1.1-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.2.1.1-py3-none-win_amd64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.2.2.2-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.2.2.2-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.2.2.2-py3-none-win_amd64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.3.0.5-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.3.0.5-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.3.0.5-py3-none-win_amd64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.4.0.1-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.4.0.1-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.4.0.1-py3-none-win_amd64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.4.1.1-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.4.1.1-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.4.1.3-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.4.1.3-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.4.1.3-py3-none-win_amd64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.4.2.4-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.4.2.4-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.5.1.27-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |
| `file_modified` | `nvidia-cublas` | `nvidia_cublas-13.5.1.27-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:56:53 | 181 | `pending` | 0 | `—` |

---

## 三、历史官方变更与交大同步明细（最近 50 条）

| 类型 | 包名 | 文件名 | 官方时间 T0 (UTC+8) | 交大索引 T2 (UTC+8) | 索引延迟 (T2-T0) | S3 落盘延迟 (T3-T2) | 404 窗口 | 最终状态 / metadata |
| :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| `file_added` | `torch` | `torch-2.16.0-cp315-cp315t-macosx_14_0_arm64.whl` | 2026-12-16 22:39:38 | 2026-12-17 00:04:41 | 1h 25m | 28m 9s | — | `completed / meta:fallback_upstream` |
| `file_added` | `torch` | `torch-2.16.0-cp315-cp315-macosx_14_0_arm64.whl` | 2026-12-16 22:39:33 | 2026-12-17 00:04:41 | 1h 25m | 28m 8s | — | `completed / meta:fallback_upstream` |
| `file_added` | `torch` | `torch-2.16.0-cp314-cp314t-macosx_14_0_arm64.whl` | 2026-12-16 22:39:26 | 2026-12-17 00:04:41 | 1h 25m | 28m 8s | — | `completed / meta:fallback_upstream` |
| `file_added` | `torch` | `torch-2.16.0-cp314-cp314-macosx_14_0_arm64.whl` | 2026-12-16 22:39:21 | 2026-12-17 00:04:41 | 1h 25m | 28m 7s | — | `completed / meta:fallback_upstream` |
| `file_added` | `torch` | `torch-2.16.0-cp313-cp313-macosx_14_0_arm64.whl` | 2026-12-16 22:39:16 | 2026-12-17 00:04:41 | 1h 25m | 28m 7s | — | `completed / meta:fallback_upstream` |
| `file_added` | `torch` | `torch-2.16.0-cp312-cp312-macosx_14_0_arm64.whl` | 2026-12-16 22:39:12 | 2026-12-17 00:04:41 | 1h 25m | 28m 6s | — | `completed / meta:fallback_upstream` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp315-cp315t-manylinux_2_28_x86_64.whl` | 2026-12-16 22:44:51 | 2026-12-17 00:04:41 | 1h 19m | 28m 6s | — | `completed / meta:fallback_upstream` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp315-cp315t-manylinux_2_28_aarch64.whl` | 2026-12-16 22:44:42 | 2026-12-17 00:04:41 | 1h 19m | 28m 3s | — | `completed / meta:fallback_upstream` |
| `file_added` | `torch` | `torch-2.16.0-cp311-cp311-macosx_14_0_arm64.whl` | 2026-12-16 22:39:07 | 2026-12-17 00:04:41 | 1h 25m | 27m 15s | — | `completed / meta:fallback_upstream` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp315-cp315t-win_amd64.whl` | 2026-12-16 22:44:59 | 2026-12-17 00:04:41 | 1h 19m | 27m 15s | — | `completed / meta:fallback_upstream` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp315-cp315-win_amd64.whl` | 2026-12-16 22:44:36 | 2026-12-17 00:04:41 | 1h 20m | 27m 13s | — | `completed / meta:fallback_upstream` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp315-cp315-manylinux_2_28_x86_64.whl` | 2026-12-16 22:44:28 | 2026-12-17 00:04:41 | 1h 20m | 27m 13s | — | `completed / meta:fallback_upstream` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp315-cp315-manylinux_2_28_aarch64.whl` | 2026-12-16 22:44:19 | 2026-12-17 00:04:41 | 1h 20m | 27m 12s | — | `completed / meta:fallback_upstream` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp314-cp314t-win_amd64.whl` | 2026-12-16 22:44:12 | 2026-12-17 00:04:41 | 1h 20m | 27m 12s | — | `completed / meta:fallback_upstream` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp314-cp314t-manylinux_2_28_x86_64.whl` | 2026-12-16 22:44:04 | 2026-12-17 00:04:41 | 1h 20m | 27m 11s | — | `completed / meta:fallback_upstream` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp314-cp314t-manylinux_2_28_aarch64.whl` | 2026-12-16 22:43:55 | 2026-12-17 00:04:41 | 1h 20m | 27m 11s | — | `completed / meta:fallback_upstream` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp314-cp314t-linux_s390x.whl` | 2026-12-16 22:43:48 | 2026-12-17 00:04:41 | 1h 20m | 27m 10s | — | `completed / meta:fallback_upstream` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp314-cp314-win_amd64.whl` | 2026-12-16 22:43:41 | 2026-12-17 00:04:41 | 1h 21m | 27m 10s | — | `completed / meta:fallback_upstream` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp314-cp314-manylinux_2_28_x86_64.whl` | 2026-12-16 22:43:33 | 2026-12-17 00:04:41 | 1h 21m | 27m 9s | — | `completed / meta:fallback_upstream` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp314-cp314-manylinux_2_28_aarch64.whl` | 2026-12-16 22:43:24 | 2026-12-17 00:04:41 | 1h 21m | 27m 4s | — | `completed / meta:fallback_upstream` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp314-cp314-linux_s390x.whl` | 2026-12-16 22:43:16 | 2026-12-17 00:04:41 | 1h 21m | — | — | `completed` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp313-cp313-win_arm64.whl` | 2026-12-16 22:43:11 | 2026-12-17 00:04:41 | 1h 21m | — | — | `completed` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp313-cp313-win_amd64.whl` | 2026-12-16 22:43:07 | 2026-12-17 00:04:41 | 1h 21m | — | — | `completed` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp313-cp313-manylinux_2_28_x86_64.whl` | 2026-12-16 22:42:59 | 2026-12-17 00:04:41 | 1h 21m | — | — | `completed` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp313-cp313-manylinux_2_28_aarch64.whl` | 2026-12-16 22:42:50 | 2026-12-17 00:04:41 | 1h 21m | — | — | `completed` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp313-cp313-linux_s390x.whl` | 2026-12-16 22:42:41 | 2026-12-17 00:04:41 | 1h 22m | — | — | `completed` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp312-cp312-win_arm64.whl` | 2026-12-16 22:42:35 | 2026-12-17 00:04:41 | 1h 22m | — | — | `completed` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp312-cp312-win_amd64.whl` | 2026-12-16 22:42:30 | 2026-12-17 00:04:41 | 1h 22m | — | — | `completed` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp312-cp312-manylinux_2_28_x86_64.whl` | 2026-12-16 22:42:17 | 2026-12-17 00:04:41 | 1h 22m | — | — | `completed` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp312-cp312-manylinux_2_28_aarch64.whl` | 2026-12-16 22:41:26 | 2026-12-17 00:04:41 | 1h 23m | — | — | `completed` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp312-cp312-linux_s390x.whl` | 2026-12-16 22:41:15 | 2026-12-17 00:04:41 | 1h 23m | — | — | `completed` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp311-cp311-win_arm64.whl` | 2026-12-16 22:41:08 | 2026-12-17 00:04:41 | 1h 23m | — | — | `completed` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp311-cp311-win_amd64.whl` | 2026-12-16 22:41:02 | 2026-12-17 00:04:41 | 1h 23m | — | — | `completed` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp311-cp311-manylinux_2_28_x86_64.whl` | 2026-12-16 22:40:52 | 2026-12-17 00:04:41 | 1h 23m | — | — | `completed` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp311-cp311-manylinux_2_28_aarch64.whl` | 2026-12-16 22:40:34 | 2026-12-17 00:04:41 | 1h 24m | — | — | `completed` |
| `file_added` | `torch` | `torch-2.16.0+cpu-cp311-cp311-linux_s390x.whl` | 2026-12-16 22:40:05 | 2026-12-17 00:04:41 | 1h 24m | — | — | `completed` |

---

## 四、最近 30 次全量动态比对记录（含每日兜底归档）

| 执行时间 (UTC+8) | 触发原因 | 耗时 | 官方/交大包数 | 唯一文件数 (官/交) | 一致 | 缺/多包 | 文件差异包 | SHA 异常 | HTTP 错误 | 延迟 P50 (官/交 ms) | 归档数据 |
| :--- | :--- | ---: | :---: | :---: | :---: | :---: | ---: | ---: | ---: | :---: | :--- |
| 2026-12-17 00:33:10 | `official_changed:375_events` | 23.55s | 113 / 113 | 16709 / 16377 | ⚠️ | 0/0 | 24 | 0 | 0 | 31.4 / 320.8 | [报告](history/2026-12-17_003310_official_changed_375_events.md) / [JSON](../data/history/2026-12-17_003310_official_changed_375_events.json) |
| 2026-12-16 23:21:15 | `official_changed:36_events` | 23.92s | 113 / 113 | 16377 / 16341 | ⚠️ | 0/0 | 1 | 0 | 0 | 20.2 / 347.3 | [报告](history/2026-12-16_232115_official_changed_36_events.md) / [JSON](../data/history/2026-12-16_232115_official_changed_36_events.json) |
| 2026-12-16 21:34:50 | `daily_full_audit` | 29.52s | 113 / 113 | 16341 / 16341 | ✅ | 0/0 | 0 | 0 | 0 | 43.4 / 385.7 | [报告](daily/2026-12-16.md) / [JSON](../data/daily/2026-12-16.json) |
| 2026-12-16 10:17:24 | `daily_full_audit` | 24.86s | 113 / 113 | 16341 / 16341 | ✅ | 0/0 | 0 | 0 | 0 | 43.7 / 342.7 | [报告](daily/2026-12-16.md) / [JSON](../data/daily/2026-12-16.json) |
| 2026-12-15 16:46:10 | `daily_full_audit` | 28.02s | 113 / 113 | 16341 / 16341 | ✅ | 0/0 | 0 | 0 | 0 | 27.8 / 422.5 | [报告](daily/2026-12-15.md) / [JSON](../data/daily/2026-12-15.json) |
| 2026-12-15 16:04:50 | `manual_force_track` | 26.37s | 113 / 113 | 16341 / 16341 | ✅ | 0/0 | 0 | 0 | 0 | 52.6 / 342.3 | — |
| 2026-12-15 16:03:01 | `initial_bootstrap` | 24.34s | 113 / 113 | 16341 / 16341 | ✅ | 0/0 | 0 | 0 | 0 | 24.7 / 361.2 | — |
