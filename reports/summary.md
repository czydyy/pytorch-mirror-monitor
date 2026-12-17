# PyTorch 官方 CPU 源 vs 交大镜像源 — 动态同步与可替换性评估报告

- **更新时间（UTC+8）**：`2026-12-17 14:33:00`
- **评估结论**：🟢 满足可替换条件（未观测到 SHA256 异常或 404 断链窗口）
- **第一步探测总轮次**：`167` 次 ｜ **全量比对总次数**：`9` 次（一致率 `6/9`）｜ **每日兜底归档**：`4` 天（一致 `4/4`）
- **交大 5 分钟常态探活 SLA**：`100.00%`（`459/459`，P50 `1407.8ms` / P95 `2476.6ms`）｜ **高频追踪可用率**：`100.00%`（`286/286`）

---

## 一、同步延迟与周期统计

- **交大同步周期推算**：观测到 2 次同步批次；24h 内相邻同步间隔中位数约 **238.4 分钟**；高发时段（UTC+8）：00:xx (1次), 04:xx (1次)
- **累计闭环事件**：`1954` 条（正常落盘 `1954` ｜ 回源可用 `0` ｜ 超时 `0`）
- **风险事件**：SHA256 异常 `0` 次 ｜ 404 断链窗口 `0` 次 ｜ 当前同步中 `0` 条

| 延迟指标 | 样本数 | 最小 | 中位数 (P50) | P95 | 最大 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 索引同步延迟 (`T2 - T0` 相对官方上传时间) | 1924 | 1h 19m | 4h 7m | 4h 7m | 4h 7m |
| 索引同步延迟 (`T2 - T1` 相对本程序检出时间) | 1954 | 43m 43s | 3h 58m | 4h 6m | 4h 6m |
| S3 文件落盘延迟 (`T3 - T2` 相对索引同步) | 238 | 11s | 1m 18s | 27m 12s | 28m 9s |

### 交大后台同步频次实测（源自交大 `lug` 状态接口，详见 [sjtu_sync_cycles.md](sjtu_sync_cycles.md)）

| Worker | 当前状态 | 最近同步完成 (UTC+8) | 最近结果 / 连续失败 | 观测同步次数 | 实测同步周期 (最小 / P50 / P95 / 最大) | 高发完成时段 (UTC+8) |
| :--- | :---: | :--- | :---: | ---: | :---: | :--- |
| `pypi-packages` | `idle` | 2026-12-16 14:39:06 | `success / 0` | 1 | 23h 57m / 23h 57m / 23h 57m / 23h 57m | 14:xx(2) |
| `pytorch-wheels` | `idle` | 2026-12-17 12:01:30 | `success / 0` | 11 | 3h 49m / 3h 58m / 4h 6m / 4h 9m | 16:xx(2), 20:xx(2), 00:xx(2), 04:xx(2) |

---

## 二、当前正在高频追踪中的变更（0 条）

当前无待同步项（交大源与官方源保持一致）。

---

## 三、历史官方变更与交大同步明细（最近 50 条）

| 类型 | 包名 | 文件名 | 官方时间 T0 (UTC+8) | 交大索引 T2 (UTC+8) | 索引延迟 (T2-T0) | S3 落盘延迟 (T3-T2) | 404 窗口 | 最终状态 / metadata |
| :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| `file_modified` | `triton-xpu` | `triton_xpu-3.9.1-cp315-cp315t-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | 2026-12-17 01:13:58 | 2026-12-17 04:03:08 | 2h 49m | 4m 46s | — | `completed / meta:cached_sjtu_s3` |
| `file_modified` | `triton-xpu` | `triton_xpu-3.9.1-cp314-cp314t-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | 2026-12-17 01:13:18 | 2026-12-17 04:03:08 | 2h 49m | 4m 46s | — | `completed / meta:cached_sjtu_s3` |
| `file_modified` | `triton-xpu` | `triton_xpu-3.9.1-cp312-abi3-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | 2026-12-17 01:11:18 | 2026-12-17 04:03:08 | 2h 51m | 4m 45s | — | `completed / meta:cached_sjtu_s3` |
| `file_modified` | `triton-xpu` | `triton_xpu-3.9.1-cp311-cp311-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | 2026-12-17 01:10:28 | 2026-12-17 04:03:08 | 2h 52m | 4m 44s | — | `completed / meta:cached_sjtu_s3` |
| `file_added` | `triton-xpu` | `triton_xpu-3.9.1-cp315-cp315t-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | 2026-12-17 01:02:42 | 2026-12-17 04:03:08 | 3h 0m | 4m 44s | — | `completed / meta:fallback_upstream` |
| `file_added` | `triton-xpu` | `triton_xpu-3.9.1-cp314-cp314t-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | 2026-12-17 01:02:35 | 2026-12-17 04:03:08 | 3h 0m | 4m 43s | — | `completed / meta:fallback_upstream` |
| `file_added` | `triton-xpu` | `triton_xpu-3.9.1-cp312-abi3-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | 2026-12-17 01:02:35 | 2026-12-17 04:03:08 | 3h 0m | 4m 42s | — | `completed / meta:fallback_upstream` |
| `file_added` | `triton-xpu` | `triton_xpu-3.9.1-cp311-cp311-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | 2026-12-17 01:02:35 | 2026-12-17 04:03:08 | 3h 0m | 4m 40s | — | `completed / meta:fallback_upstream` |
| `file_modified` | `triton-xpu` | `triton_xpu-3.9.1-cp315-cp315t-win_amd64.whl` | 2026-12-17 01:14:18 | 2026-12-17 04:03:08 | 2h 48m | 3m 49s | — | `completed / meta:cached_sjtu_s3` |
| `file_modified` | `triton-xpu` | `triton_xpu-3.9.1-cp314-cp314t-win_amd64.whl` | 2026-12-17 01:13:39 | 2026-12-17 04:03:08 | 2h 49m | 3m 48s | — | `completed / meta:cached_sjtu_s3` |
| `file_modified` | `triton-xpu` | `triton_xpu-3.9.1-cp312-abi3-win_amd64.whl` | 2026-12-17 01:11:45 | 2026-12-17 04:03:08 | 2h 51m | 3m 47s | — | `completed / meta:cached_sjtu_s3` |
| `file_modified` | `triton-xpu` | `triton_xpu-3.9.1-cp311-cp311-win_amd64.whl` | 2026-12-17 01:10:53 | 2026-12-17 04:03:08 | 2h 52m | 3m 46s | — | `completed / meta:cached_sjtu_s3` |
| `file_added` | `triton-xpu` | `triton_xpu-3.9.1-cp315-cp315t-win_amd64.whl` | 2026-12-17 01:02:44 | 2026-12-17 04:03:08 | 3h 0m | 3m 45s | — | `completed / meta:fallback_upstream` |
| `file_added` | `triton-xpu` | `triton_xpu-3.9.1-cp314-cp314t-win_amd64.whl` | 2026-12-17 01:02:41 | 2026-12-17 04:03:08 | 3h 0m | 3m 44s | — | `completed / meta:fallback_upstream` |
| `file_added` | `triton-xpu` | `triton_xpu-3.9.1-cp312-abi3-win_amd64.whl` | 2026-12-17 01:02:35 | 2026-12-17 04:03:08 | 3h 0m | 3m 43s | — | `completed / meta:fallback_upstream` |
| `file_added` | `triton-xpu` | `triton_xpu-3.9.1-cp311-cp311-win_amd64.whl` | 2026-12-17 01:02:35 | 2026-12-17 04:03:08 | 3h 0m | 3m 40s | — | `completed / meta:fallback_upstream` |
| `file_added` | `spmd-types` | `spmd_types-0.3.2.tar.gz` | 2026-12-16 23:55:18 | 2026-12-17 04:03:08 | 4h 7m | 2m 38s | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.3.4.3.1-py3-none-win_arm64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.3.4.3.1-py3-none-win_amd64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.3.4.3.1-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.3.4.3.1-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.3.4.2.1-py3-none-win_arm64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.3.4.2.1-py3-none-win_amd64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.3.4.2.1-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.3.4.2.1-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.3.4.1.2rc1-py3-none-win_arm64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.3.4.1.2rc1-py3-none-win_amd64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.3.4.1.2rc1-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.3.4.1.2rc1-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.3.3.4.1-py3-none-win_amd64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.3.3.4.1-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.3.3.4.1-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.3.3.3.1-py3-none-win_amd64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.3.3.3.1-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.3.3.3.1-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.2.86-py3-none-win_amd64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.2.86-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.2.86-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.2.75-py3-none-win_amd64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.2.75-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.2.75-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.2.27-py3-none-win_amd64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.2.27-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.2.27-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.1.78-py3-none-win_amd64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.1.78-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.1.78-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.1.115-py3-none-win_amd64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.1.115-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |
| `file_modified` | `nvidia-cuda-cccl` | `nvidia_cuda_cccl-13.1.115-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 4h 7m | — | — | `completed` |

---

## 四、最近 30 次全量动态比对记录（含每日兜底归档）

| 执行时间 (UTC+8) | 触发原因 | 耗时 | 官方/交大包数 | 唯一文件数 (官/交) | 一致 | 缺/多包 | 文件差异包 | SHA 异常 | HTTP 错误 | 延迟 P50 (官/交 ms) | 归档数据 |
| :--- | :--- | ---: | :---: | :---: | :---: | :---: | ---: | ---: | ---: | :---: | :--- |
| 2026-12-17 14:32:34 | `daily_full_audit` | 25.67s | 113 / 113 | 16717 / 16717 | ✅ | 0/0 | 0 | 0 | 0 | 36.5 / 364.9 | [报告](daily/2026-12-17.md) / [JSON](../data/daily/2026-12-17.json) |
| 2026-12-17 03:33:41 | `official_changed:8_events` | 25.07s | 113 / 113 | 16717 / 16377 | ⚠️ | 0/0 | 25 | 0 | 0 | 60.0 / 313.3 | [报告](history/2026-12-17_033341_official_changed_8_events.md) / [JSON](../data/history/2026-12-17_033341_official_changed_8_events.json) |
| 2026-12-17 00:33:10 | `official_changed:375_events` | 23.55s | 113 / 113 | 16709 / 16377 | ⚠️ | 0/0 | 24 | 0 | 0 | 31.4 / 320.8 | [报告](history/2026-12-17_003310_official_changed_375_events.md) / [JSON](../data/history/2026-12-17_003310_official_changed_375_events.json) |
| 2026-12-16 23:21:15 | `official_changed:36_events` | 23.92s | 113 / 113 | 16377 / 16341 | ⚠️ | 0/0 | 1 | 0 | 0 | 20.2 / 347.3 | [报告](history/2026-12-16_232115_official_changed_36_events.md) / [JSON](../data/history/2026-12-16_232115_official_changed_36_events.json) |
| 2026-12-16 21:34:50 | `daily_full_audit` | 29.52s | 113 / 113 | 16341 / 16341 | ✅ | 0/0 | 0 | 0 | 0 | 43.4 / 385.7 | [报告](daily/2026-12-16.md) / [JSON](../data/daily/2026-12-16.json) |
| 2026-12-16 10:17:24 | `daily_full_audit` | 24.86s | 113 / 113 | 16341 / 16341 | ✅ | 0/0 | 0 | 0 | 0 | 43.7 / 342.7 | [报告](daily/2026-12-16.md) / [JSON](../data/daily/2026-12-16.json) |
| 2026-12-15 16:46:10 | `daily_full_audit` | 28.02s | 113 / 113 | 16341 / 16341 | ✅ | 0/0 | 0 | 0 | 0 | 27.8 / 422.5 | [报告](daily/2026-12-15.md) / [JSON](../data/daily/2026-12-15.json) |
| 2026-12-15 16:04:50 | `manual_force_track` | 26.37s | 113 / 113 | 16341 / 16341 | ✅ | 0/0 | 0 | 0 | 0 | 52.6 / 342.3 | — |
| 2026-12-15 16:03:01 | `initial_bootstrap` | 24.34s | 113 / 113 | 16341 / 16341 | ✅ | 0/0 | 0 | 0 | 0 | 24.7 / 361.2 | — |
