# 官方源变更与交大同步完整台账（按同步批次 & 包归类）

- **更新时间（UTC+8）**：`2026-12-25 17:12:15`
- **累计已闭环同步批次**：`3` 批 ｜ **累计事件**：`1974` 条 ｜ **正在追踪**：`0` 条
- **返回总览**：[reports/summary.md](summary.md)

---

## 批次 #1：交大同步于 `2026-12-25 02:32:51`（共 `1` 个包 / `20` 条变更）

- **变更概况**：新增文件 `20` ｜ 覆写 SHA256 `0` ｜ 删除文件 `0` ｜ 仅属性/元数据更新 `0`
- **时间线**：官方最早 `T0 = 2026-12-25 00:59:04` → 本程序检出 `T1 = 2026-12-25 01:28:43` → 交大索引生效 `T2 = 2026-12-25 02:32:51` → 全部落盘 `T3 = 2026-12-25 02:34:08`
- **同步延迟与风险**：索引同步延迟 `1h 33m ~ 1h 33m` ｜ S3 落盘延迟 `1m 4s ~ 1m 17s` ｜ 404 断链次数 `0`

| 包名 | 变更摘要（含版本号） | 官方 T0 (UTC+8) | 检出 T1 (UTC+8) | 索引延迟 (T2-T0) | 首次可用 | S3 落盘 (T3-T2) | 落盘去向 | 404 |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | :--- | ---: |
| `executorch` | 新增 `20` (`1.7.0`, `1.7.0+cpu`) | 2026-12-25 00:59:04 | 2026-12-25 01:28:43 | 1h 33m ~ 1h 33m | 2s ~ 33s | 1m 4s ~ 1m 17s | S3落盘(20) | 0 |

<details>
<summary>展开本批次 1 个实质发版/删改包的具体文件名明细</summary>

#### `executorch`（20 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `executorch-1.7.0+cpu-cp311-cp311-manylinux_2_28_aarch64.whl` | 2026-12-25 00:59:22 | 2026-12-25 02:32:51 | 2s | 1m 4s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `executorch-1.7.0+cpu-cp311-cp311-manylinux_2_28_x86_64.whl` | 2026-12-25 00:59:23 | 2026-12-25 02:32:51 | 5s | 1m 6s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `executorch-1.7.0+cpu-cp311-cp311-win_amd64.whl` | 2026-12-25 00:59:24 | 2026-12-25 02:32:51 | 7s | 1m 7s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `executorch-1.7.0+cpu-cp312-cp312-manylinux_2_28_aarch64.whl` | 2026-12-25 00:59:24 | 2026-12-25 02:32:51 | 9s | 1m 8s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `executorch-1.7.0+cpu-cp312-cp312-manylinux_2_28_x86_64.whl` | 2026-12-25 00:59:25 | 2026-12-25 02:32:51 | 10s | 1m 8s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `executorch-1.7.0+cpu-cp312-cp312-win_amd64.whl` | 2026-12-25 00:59:26 | 2026-12-25 02:32:51 | 12s | 1m 9s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `executorch-1.7.0+cpu-cp313-cp313-manylinux_2_28_aarch64.whl` | 2026-12-25 00:59:26 | 2026-12-25 02:32:51 | 14s | 1m 9s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `executorch-1.7.0+cpu-cp313-cp313-manylinux_2_28_x86_64.whl` | 2026-12-25 00:59:27 | 2026-12-25 02:32:51 | 15s | 1m 10s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `executorch-1.7.0+cpu-cp313-cp313-win_amd64.whl` | 2026-12-25 00:59:28 | 2026-12-25 02:32:51 | 17s | 1m 10s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `executorch-1.7.0+cpu-cp314-cp314-manylinux_2_28_aarch64.whl` | 2026-12-25 00:59:28 | 2026-12-25 02:32:51 | 19s | 1m 11s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `executorch-1.7.0+cpu-cp314-cp314-manylinux_2_28_x86_64.whl` | 2026-12-25 00:59:29 | 2026-12-25 02:32:51 | 20s | 1m 12s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `executorch-1.7.0+cpu-cp314-cp314-win_amd64.whl` | 2026-12-25 00:59:30 | 2026-12-25 02:32:51 | 21s | 1m 12s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `executorch-1.7.0+cpu-cp315-cp315-manylinux_2_28_aarch64.whl` | 2026-12-25 00:59:31 | 2026-12-25 02:32:51 | 23s | 1m 13s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `executorch-1.7.0+cpu-cp315-cp315-manylinux_2_28_x86_64.whl` | 2026-12-25 00:59:31 | 2026-12-25 02:32:51 | 24s | 1m 13s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `executorch-1.7.0+cpu-cp315-cp315-win_amd64.whl` | 2026-12-25 00:59:32 | 2026-12-25 02:32:51 | 25s | 1m 14s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `executorch-1.7.0-cp311-cp311-macosx_14_0_arm64.whl` | 2026-12-25 00:59:04 | 2026-12-25 02:32:51 | 27s | 1m 15s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `executorch-1.7.0-cp312-cp312-macosx_14_0_arm64.whl` | 2026-12-25 00:59:04 | 2026-12-25 02:32:51 | 28s | 1m 15s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `executorch-1.7.0-cp313-cp313-macosx_14_0_arm64.whl` | 2026-12-25 00:59:05 | 2026-12-25 02:32:51 | 30s | 1m 16s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `executorch-1.7.0-cp314-cp314-macosx_14_0_arm64.whl` | 2026-12-25 00:59:06 | 2026-12-25 02:32:51 | 32s | 1m 17s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `executorch-1.7.0-cp315-cp315-macosx_14_0_arm64.whl` | 2026-12-25 00:59:07 | 2026-12-25 02:32:51 | 33s | 1m 17s | `cached_sjtu_s3 / meta:fallback_upstream` |

</details>

---

## 批次 #2：交大同步于 `2026-12-17 04:03:08`（共 `38` 个包 / `1918` 条变更）

- **变更概况**：新增文件 `370` ｜ 覆写 SHA256 `8` ｜ 删除文件 `30` ｜ 仅属性/元数据更新 `1510`
- **时间线**：官方最早 `T0 = 2026-12-16 23:55:13` → 本程序检出 `T1 = 2026-12-16 23:56:53` → 交大索引生效 `T2 = 2026-12-17 04:03:08` → 全部落盘 `T3 = 2026-12-17 04:07:54`
- **同步延迟与风险**：索引同步延迟 `2h 48m ~ 4h 7m` ｜ S3 落盘延迟 `11s ~ 4m 46s` ｜ 404 断链次数 `0`

| 包名 | 变更摘要（含版本号） | 官方 T0 (UTC+8) | 检出 T1 (UTC+8) | 索引延迟 (T2-T0) | 首次可用 | S3 落盘 (T3-T2) | 落盘去向 | 404 |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | :--- | ---: |
| `numpy` | 新增 `140` (`2.5.5`, `2.6.0rc1`) | 2026-12-16 23:55:14 | 2026-12-17 00:05:04 | 4h 7m | 1m 28s ~ 1m 50s | 1m 28s ~ 1m 50s | S3落盘(20) | 0 |
| `filelock` | 新增 `42` (`4.2.5` ~ `4.6.1` (共 21 版)) | 2026-12-16 23:55:13 | 2026-12-17 00:05:04 | 4h 7m | 1m 8s ~ 1m 25s | 1m 8s ~ 1m 25s | S3落盘(20) | 0 |
| `triton-xpu` | 新增 `8` (`3.9.1`)；**覆写sha256** `8` (`3.9.1`) | 2026-12-17 01:02:35 | 2026-12-17 01:14:27 | 2h 48m ~ 3h 0m | 2m 16s ~ 2m 36s | 3m 40s ~ 4m 46s | S3落盘(16) | 0 |
| `sympy` | 新增 `6` (`1.15.0rc1`, `1.15.0rc2`, `1.15.0rc3`) | 2026-12-16 23:55:18 | 2026-12-17 00:05:04 | 4h 7m | 2m 10s ~ 2m 14s | 2m 10s ~ 2m 14s | S3落盘(6) | 0 |
| `nvidia-cudnn-cu13` | 新增 `37` (`0.0.0a0` ~ `9.30.0.22.dev87760846` (共 22 版))；删除 `30` (`9.22.0.31.dev48605812` ~ `9.28.0.42.dev76646929` (共 19 版))；属性变更 `80` (core_metadata+requires_python:77, core_metadata+requires_python+yanked:3) | 2026-12-16 23:55:14 | 2026-12-16 23:56:53 | 4h 7m | 23s ~ 47s | 23s ~ 47s | S3落盘(20) | 0 |
| `nvidia-cudnn-cu12` | 新增 `21` (`9.26.1.1` ~ `9.30.0.22.dev87760846` (共 8 版))；属性变更 `173` (core_metadata+requires_python:173) | 2026-12-16 23:55:14 | 2026-12-17 00:05:04 | 4h 7m | 1m 51s ~ 1m 56s | 1m 51s ~ 1m 56s | nvidia.cn(20) | 0 |
| `nvidia-cublas` | 新增 `14` (`13.1.2.11` ~ `13.11.0.59` (共 5 版))；属性变更 `62` (core_metadata+requires_python:59, core_metadata:3) | 2026-12-16 23:55:13 | 2026-12-16 23:56:53 | 4h 7m | 11s ~ 15s | 11s ~ 15s | nvidia.cn(14) | 0 |
| `nvidia-cusolver` | 新增 `8` (`12.4.1.2`, `12.4.2.4`)；属性变更 `52` (core_metadata+requires_python:44, core_metadata:8) | 2026-12-16 23:55:14 | 2026-12-16 23:57:17 | 4h 7m | 52s ~ 54s | 52s ~ 54s | nvidia.cn(8) | 0 |
| `nvidia-cusparse` | 新增 `8` (`12.9.4.2`, `12.9.8.2`)；属性变更 `49` (core_metadata+requires_python:41, core_metadata:8) | 2026-12-16 23:55:14 | 2026-12-16 23:57:17 | 4h 7m | 54s ~ 56s | 54s ~ 56s | nvidia.cn(8) | 0 |
| `nvidia-cuda-nvrtc` | 新增 `8` (`13.5.37`, `13.5.79`)；属性变更 `45` (core_metadata+requires_python:38, core_metadata:7) | 2026-12-16 23:55:13 | 2026-12-16 23:56:53 | 4h 7m | 19s | 19s | nvidia.cn(8) | 0 |
| `nvidia-cufft` | 新增 `8` (`12.5.0.14`, `12.5.0.65`)；属性变更 `45` (core_metadata+requires_python:38, core_metadata:7) | 2026-12-16 23:55:14 | 2026-12-16 23:57:17 | 4h 7m | 47s ~ 49s | 47s ~ 49s | nvidia.cn(8) | 0 |
| `nvidia-cuda-runtime` | 新增 `8` (`13.5.37`, `13.5.76`)；属性变更 `44` (core_metadata+requires_python:37, core_metadata:7) | 2026-12-16 23:55:14 | 2026-12-16 23:56:53 | 4h 7m | 21s | 21s | nvidia.cn(8) | 0 |
| `nvidia-curand` | 新增 `8` (`10.4.5.25`, `10.4.5.76`)；属性变更 `42` (core_metadata+requires_python:35, core_metadata:7) | 2026-12-16 23:55:14 | 2026-12-16 23:57:17 | 4h 7m | 50s ~ 52s | 50s ~ 52s | nvidia.cn(8) | 0 |
| `nvidia-nvtx` | 新增 `8` (`13.5.25`, `13.5.76`)；属性变更 `40` (core_metadata+requires_python:35, core_metadata:5) | 2026-12-16 23:55:14 | 2026-12-17 00:05:04 | 4h 7m | 2m 6s ~ 2m 8s | 2m 6s ~ 2m 8s | nvidia.cn(8) | 0 |
| `nvidia-cuda-cupti` | 新增 `8` (`13.5.25`, `13.5.76`)；属性变更 `39` (core_metadata+requires_python:36, core_metadata:3) | 2026-12-16 23:55:13 | 2026-12-16 23:56:53 | 4h 7m | 16s ~ 18s | 16s ~ 18s | nvidia.cn(8) | 0 |
| `nvidia-nvjitlink` | 新增 `8` (`13.5.37`, `13.5.79`)；属性变更 `36` (core_metadata+requires_python:33, core_metadata:3) | 2026-12-16 23:55:14 | 2026-12-16 23:57:17 | 4h 7m | 56s ~ 59s | 56s ~ 59s | nvidia.cn(8) | 0 |
| `nvidia-nvshmem-cu13` | 新增 `6` (`0.0.0a0`, `3.8.0`, `3.9.1`)；属性变更 `18` (core_metadata+requires_python:18) | 2026-12-16 23:55:14 | 2026-12-16 23:57:17 | 4h 7m | 59s ~ 1m 7s | 59s ~ 1m 7s | S3落盘(6) | 0 |
| `nvidia-nccl-cu12` | 新增 `4` (`2.32.6`, `2.32.7`)；属性变更 `51` (core_metadata+requires_python:51) | 2026-12-16 23:55:14 | 2026-12-17 00:05:04 | 4h 7m | 1m 56s | 1m 56s | nvidia.cn(4) | 0 |
| `nvidia-cuda-cccl` | 新增 `4` (`13.3.5.0.6`)；属性变更 `39` (core_metadata+requires_python:36, core_metadata:3) | 2026-12-16 23:55:13 | 2026-12-17 00:20:03 | 4h 7m | 2m 15s | 2m 15s | nvidia.cn(4) | 0 |
| `nvidia-cufile` | 新增 `4` (`1.20.0.107`, `1.20.1.14`)；属性变更 `22` (core_metadata+requires_python:22) | 2026-12-16 23:55:14 | 2026-12-16 23:57:17 | 4h 7m | 49s | 49s | nvidia.cn(4) | 0 |
| `nvidia-nccl-cu13` | 新增 `4` (`2.32.6`, `2.32.7`) | 2026-12-16 23:55:14 | 2026-12-17 00:05:04 | 4h 7m | 1m 58s ~ 2m 4s | 1m 58s ~ 2m 4s | S3落盘(4) | 0 |
| `nvidia-cublas-cu12` | 新增 `2` (`12.9.3.13`)；属性变更 `61` (core_metadata+requires_python:61) | 2026-12-16 23:55:13 | 2026-12-17 00:05:04 | 4h 7m | 1m 50s | 1m 50s | nvidia.cn(2) | 0 |
| `nvidia-nvshmem-cu12` | 新增 `2` (`3.9.1`)；属性变更 `24` (core_metadata+requires_python:24) | 2026-12-16 23:55:14 | 2026-12-17 00:05:04 | 4h 7m | 2m 6s | 2m 6s | nvidia.cn(2) | 0 |
| `mpmath` | 新增 `2` (`1.5.0a2`) | 2026-12-16 23:55:13 | 2026-12-17 00:05:04 | 4h 7m | 1m 26s | 1m 26s | S3落盘(2) | 0 |
| `spmd-types` | 新增 `2` (`0.3.2`) | 2026-12-16 23:55:18 | 2026-12-17 00:05:04 | 4h 7m | 2m 8s | 2m 8s ~ 2m 38s | S3落盘(2) | 0 |
| `nvidia-cuda-nvrtc-cu12` | 属性变更 `57` (core_metadata+requires_python:57) | 2026-12-16 23:55:14 | 2026-12-17 00:05:04 | 4h 7m | — | — | 仅索引同步 | 0 |
| `nvidia-nvjitlink-cu12` | 属性变更 `55` (core_metadata+requires_python:55) | 2026-12-16 23:55:14 | 2026-12-17 00:05:04 | 4h 7m | — | — | 仅索引同步 | 0 |
| `nvidia-cuda-cupti-cu12` | 属性变更 `54` (core_metadata+requires_python:54) | 2026-12-16 23:55:13 | 2026-12-17 00:05:04 | 4h 7m | — | — | 仅索引同步 | 0 |
| `nvidia-cuda-runtime-cu12` | 属性变更 `54` (core_metadata+requires_python:54) | 2026-12-16 23:55:14 | 2026-12-17 00:05:04 | 4h 7m | — | — | 仅索引同步 | 0 |
| `nvidia-cufft-cu12` | 属性变更 `54` (core_metadata+requires_python:54) | 2026-12-16 23:55:14 | 2026-12-17 00:05:04 | 4h 7m | — | — | 仅索引同步 | 0 |
| `nvidia-cusolver-cu12` | 属性变更 `54` (core_metadata+requires_python:54) | 2026-12-16 23:55:14 | 2026-12-17 00:05:04 | 4h 7m | — | — | 仅索引同步 | 0 |
| `nvidia-cusparse-cu12` | 属性变更 `54` (core_metadata+requires_python:54) | 2026-12-16 23:55:14 | 2026-12-17 00:05:04 | 4h 7m | — | — | 仅索引同步 | 0 |
| `nvidia-nvtx-cu12` | 属性变更 `54` (core_metadata+requires_python:54) | 2026-12-16 23:55:14 | 2026-12-17 00:05:04 | 4h 7m | — | — | 仅索引同步 | 0 |
| `nvidia-cuda-cccl-cu12` | 属性变更 `53` (core_metadata+requires_python:53) | 2026-12-16 23:55:13 | 2026-12-17 00:05:04 | 4h 7m | — | — | 仅索引同步 | 0 |
| `nvidia-curand-cu12` | 属性变更 `53` (core_metadata+requires_python:53) | 2026-12-16 23:55:14 | 2026-12-17 00:05:04 | 4h 7m | — | — | 仅索引同步 | 0 |
| `nvidia-cusparselt-cu12` | 属性变更 `18` (core_metadata:18) | 2026-12-16 23:55:14 | 2026-12-17 00:05:04 | 4h 7m | — | — | 仅索引同步 | 0 |
| `nvidia-cusparselt-cu13` | 属性变更 `18` (core_metadata:18) | 2026-12-16 23:55:14 | 2026-12-16 23:57:17 | 4h 7m | — | — | 仅索引同步 | 0 |
| `nvidia-cufile-cu12` | 属性变更 `10` (core_metadata+requires_python:10) | 2026-12-16 23:55:14 | 2026-12-17 00:05:04 | 4h 7m | — | — | 仅索引同步 | 0 |

<details>
<summary>展开本批次 25 个实质发版/删改包的具体文件名明细</summary>

#### `numpy`（140 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `numpy-2.5.5-cp312-cp312-macosx_10_13_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp312-cp312-macosx_11_0_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp312-cp312-macosx_14_0_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp312-cp312-macosx_14_0_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp312-cp312-manylinux_2_27_aarch64.manylinux_2_28_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp312-cp312-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp312-cp312-musllinux_1_2_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp312-cp312-musllinux_1_2_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp312-cp312-win32.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp312-cp312-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp312-cp312-win_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp313-cp313-macosx_10_13_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp313-cp313-macosx_11_0_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp313-cp313-macosx_14_0_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp313-cp313-macosx_14_0_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp313-cp313-manylinux_2_27_aarch64.manylinux_2_28_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp313-cp313-musllinux_1_2_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp313-cp313-musllinux_1_2_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp313-cp313-win32.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp313-cp313-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp313-cp313-win_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp314-cp314-macosx_10_15_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp314-cp314-macosx_11_0_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp314-cp314-macosx_14_0_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp314-cp314-macosx_14_0_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp314-cp314-manylinux_2_27_aarch64.manylinux_2_28_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp314-cp314-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp314-cp314-musllinux_1_2_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp314-cp314-musllinux_1_2_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp314-cp314-win32.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp314-cp314-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp314-cp314-win_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp314-cp314t-macosx_11_0_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp314-cp314t-macosx_14_0_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp314-cp314t-macosx_14_0_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp314-cp314t-manylinux_2_27_aarch64.manylinux_2_28_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp314-cp314t-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp314-cp314t-musllinux_1_2_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `numpy-2.5.5-cp314-cp314t-musllinux_1_2_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| … | *其余 100 个文件已省略，完整记录见 `data/events.jsonl`* | — | — | — | — | — |

#### `filelock`（42 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `filelock-4.2.10-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.2.10.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.2.11-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.2.11.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.2.12-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.2.12.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.2.5-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.2.5.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.2.6-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.2.6.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.2.7-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.2.7.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.2.8-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.2.8.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.2.9-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.2.9.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.3.0-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.3.0.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.3.1-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.3.1.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.3.2-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.3.2.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `filelock-4.3.3-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 8s | 1m 8s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `filelock-4.3.3.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 9s | 1m 9s | `cached_sjtu_s3` |
| `file_added` | `filelock-4.4.0-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 10s | 1m 10s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `filelock-4.4.0.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 11s | 1m 11s | `cached_sjtu_s3` |
| `file_added` | `filelock-4.4.1-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 11s | 1m 11s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `filelock-4.4.1.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 13s | 1m 13s | `cached_sjtu_s3` |
| `file_added` | `filelock-4.4.2-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 13s | 1m 13s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `filelock-4.4.2.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 14s | 1m 14s | `cached_sjtu_s3` |
| `file_added` | `filelock-4.5.0-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 15s | 1m 15s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `filelock-4.5.0.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 16s | 1m 16s | `cached_sjtu_s3` |
| `file_added` | `filelock-4.5.1-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 17s | 1m 17s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `filelock-4.5.1.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 18s | 1m 18s | `cached_sjtu_s3` |
| `file_added` | `filelock-4.5.2-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 19s | 1m 19s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `filelock-4.5.2.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 20s | 1m 20s | `cached_sjtu_s3` |
| `file_added` | `filelock-4.5.3-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 20s | 1m 20s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `filelock-4.5.3.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 22s | 1m 22s | `cached_sjtu_s3` |
| `file_added` | `filelock-4.6.0-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 22s | 1m 22s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `filelock-4.6.0.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 23s | 1m 23s | `cached_sjtu_s3` |
| … | *其余 2 个文件已省略，完整记录见 `data/events.jsonl`* | — | — | — | — | — |

#### `triton-xpu`（16 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `triton_xpu-3.9.1-cp311-cp311-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | 2026-12-17 01:02:35 | 2026-12-17 04:03:08 | 2m 16s | 4m 40s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_modified` | `triton_xpu-3.9.1-cp311-cp311-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | 2026-12-17 01:10:28 | 2026-12-17 04:03:08 | 2m 28s | 4m 44s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `triton_xpu-3.9.1-cp311-cp311-win_amd64.whl` | 2026-12-17 01:02:35 | 2026-12-17 04:03:08 | 2m 18s | 3m 40s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_modified` | `triton_xpu-3.9.1-cp311-cp311-win_amd64.whl` | 2026-12-17 01:10:53 | 2026-12-17 04:03:08 | 2m 31s | 3m 46s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `triton_xpu-3.9.1-cp312-abi3-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | 2026-12-17 01:02:35 | 2026-12-17 04:03:08 | 2m 19s | 4m 42s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_modified` | `triton_xpu-3.9.1-cp312-abi3-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | 2026-12-17 01:11:18 | 2026-12-17 04:03:08 | 2m 32s | 4m 45s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `triton_xpu-3.9.1-cp312-abi3-win_amd64.whl` | 2026-12-17 01:02:35 | 2026-12-17 04:03:08 | 2m 21s | 3m 43s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_modified` | `triton_xpu-3.9.1-cp312-abi3-win_amd64.whl` | 2026-12-17 01:11:45 | 2026-12-17 04:03:08 | 2m 33s | 3m 47s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `triton_xpu-3.9.1-cp314-cp314t-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | 2026-12-17 01:02:35 | 2026-12-17 04:03:08 | 2m 22s | 4m 43s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_modified` | `triton_xpu-3.9.1-cp314-cp314t-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | 2026-12-17 01:13:18 | 2026-12-17 04:03:08 | 2m 33s | 4m 46s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `triton_xpu-3.9.1-cp314-cp314t-win_amd64.whl` | 2026-12-17 01:02:41 | 2026-12-17 04:03:08 | 2m 23s | 3m 44s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_modified` | `triton_xpu-3.9.1-cp314-cp314t-win_amd64.whl` | 2026-12-17 01:13:39 | 2026-12-17 04:03:08 | 2m 34s | 3m 48s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `triton_xpu-3.9.1-cp315-cp315t-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | 2026-12-17 01:02:42 | 2026-12-17 04:03:08 | 2m 25s | 4m 44s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_modified` | `triton_xpu-3.9.1-cp315-cp315t-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | 2026-12-17 01:13:58 | 2026-12-17 04:03:08 | 2m 35s | 4m 46s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `triton_xpu-3.9.1-cp315-cp315t-win_amd64.whl` | 2026-12-17 01:02:44 | 2026-12-17 04:03:08 | 2m 26s | 3m 45s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_modified` | `triton_xpu-3.9.1-cp315-cp315t-win_amd64.whl` | 2026-12-17 01:14:18 | 2026-12-17 04:03:08 | 2m 36s | 3m 49s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |

#### `sympy`（6 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `sympy-1.15.0rc1-py3-none-any.whl` | 2026-12-16 23:55:18 | 2026-12-17 04:03:08 | 2m 10s | 2m 10s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `sympy-1.15.0rc1.tar.gz` | 2026-12-16 23:55:18 | 2026-12-17 04:03:08 | 2m 11s | 2m 11s | `cached_sjtu_s3` |
| `file_added` | `sympy-1.15.0rc2-py3-none-any.whl` | 2026-12-16 23:55:18 | 2026-12-17 04:03:08 | 2m 11s | 2m 11s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `sympy-1.15.0rc2.tar.gz` | 2026-12-16 23:55:18 | 2026-12-17 04:03:08 | 2m 13s | 2m 13s | `cached_sjtu_s3` |
| `file_added` | `sympy-1.15.0rc3-py3-none-any.whl` | 2026-12-16 23:55:18 | 2026-12-17 04:03:08 | 2m 13s | 2m 13s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `sympy-1.15.0rc3.tar.gz` | 2026-12-16 23:55:18 | 2026-12-17 04:03:08 | 2m 14s | 2m 14s | `cached_sjtu_s3` |

#### `nvidia-cudnn-cu13`（67 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `nvidia_cudnn_cu13-0.0.0a0-py2.py3-none-any.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `nvidia_cudnn_cu13-0.0.0a0.tar.gz` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.22.0.31.dev48605812-py3-none-manylinux_2_27_aarch64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.22.0.31.dev48605812-py3-none-manylinux_2_27_x86_64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.22.0.43.dev49631458-py3-none-manylinux_2_27_aarch64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.22.0.43.dev49631458-py3-none-manylinux_2_27_x86_64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.22.0.52.dev50499517-py3-none-manylinux_2_27_aarch64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.22.0.52.dev50499517-py3-none-manylinux_2_27_x86_64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.23.0.35.dev52147906-py3-none-manylinux_2_27_aarch64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.23.0.35.dev52147906-py3-none-manylinux_2_27_x86_64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.24.0.22.dev53613155-py3-none-manylinux_2_27_aarch64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.24.0.22.dev53613155-py3-none-manylinux_2_27_x86_64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.24.0.27.dev54348315-py3-none-manylinux_2_27_aarch64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.24.0.27.dev54348315-py3-none-manylinux_2_27_x86_64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.25.0.15.dev58388748-py3-none-manylinux_2_27_aarch64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.25.0.15.dev58388748-py3-none-manylinux_2_27_x86_64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `nvidia_cudnn_cu13-9.25.0.15.dev58388748.tar.gz` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.25.0.23.dev59823897-py3-none-manylinux_2_27_x86_64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `nvidia_cudnn_cu13-9.25.0.23.dev59823897.tar.gz` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.25.0.24.dev59870862-py3-none-manylinux_2_27_x86_64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `nvidia_cudnn_cu13-9.25.0.24.dev59870862.tar.gz` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.25.0.25.dev60046343-py3-none-manylinux_2_27_aarch64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.25.0.25.dev60046343-py3-none-manylinux_2_27_x86_64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `nvidia_cudnn_cu13-9.25.0.25.dev60046343.tar.gz` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.25.0.28.dev60546696-py3-none-manylinux_2_27_x86_64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `nvidia_cudnn_cu13-9.25.0.28.dev60546696.tar.gz` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.26.0.17.dev59162438-py3-none-manylinux_2_27_aarch64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.26.0.17.dev59162438-py3-none-manylinux_2_27_x86_64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `nvidia_cudnn_cu13-9.26.0.17.dev59162438.tar.gz` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.26.0.28.dev61599045-py3-none-manylinux_2_27_x86_64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `nvidia_cudnn_cu13-9.26.0.28.dev61599045.tar.gz` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `nvidia_cudnn_cu13-9.26.1.1-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `nvidia_cudnn_cu13-9.26.1.1-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `nvidia_cudnn_cu13-9.26.1.1-py3-none-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `nvidia_cudnn_cu13-9.26.1.1-py3-none-win_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.27.0.34.dev68493404-py3-none-manylinux_2_27_x86_64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `nvidia_cudnn_cu13-9.27.0.34.dev68493404.tar.gz` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_removed` | `nvidia_cudnn_cu13-9.27.0.40.dev69722927-py3-none-manylinux_2_27_x86_64.whl` | — | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `nvidia_cudnn_cu13-9.27.0.40.dev69722927.tar.gz` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `nvidia_cudnn_cu13-9.27.0.42-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| … | *其余 27 个文件已省略，完整记录见 `data/events.jsonl`* | — | — | — | — | — |

#### `nvidia-cudnn-cu12`（21 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `nvidia_cudnn_cu12-9.26.1.1-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | — | — | `completed` |
| `file_added` | `nvidia_cudnn_cu12-9.26.1.1-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 51s | 1m 51s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cudnn_cu12-9.26.1.1-py3-none-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 51s | 1m 51s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cudnn_cu12-9.27.0.42-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 52s | 1m 52s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cudnn_cu12-9.27.0.42-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 52s | 1m 52s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cudnn_cu12-9.27.0.42-py3-none-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 52s | 1m 52s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cudnn_cu12-9.28.0.42-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 52s | 1m 52s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cudnn_cu12-9.28.0.42-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 53s | 1m 53s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cudnn_cu12-9.28.0.42-py3-none-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 53s | 1m 53s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cudnn_cu12-9.28.1.1.dev77966261-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 53s | 1m 53s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cudnn_cu12-9.28.1.1.dev77966261-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 54s | 1m 54s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cudnn_cu12-9.28.1.4-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 54s | 1m 54s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cudnn_cu12-9.28.1.4-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 54s | 1m 54s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cudnn_cu12-9.28.1.4-py3-none-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 54s | 1m 54s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cudnn_cu12-9.29.0.35.dev84893002-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 55s | 1m 55s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cudnn_cu12-9.29.0.35.dev84893002-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 55s | 1m 55s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cudnn_cu12-9.29.0.40-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 55s | 1m 55s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cudnn_cu12-9.29.0.40-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 55s | 1m 55s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cudnn_cu12-9.29.0.40-py3-none-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 56s | 1m 56s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cudnn_cu12-9.30.0.22.dev87760846-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 56s | 1m 56s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cudnn_cu12-9.30.0.22.dev87760846-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 56s | 1m 56s | `external_nvidia_cn / meta:external_nvidia_cn` |

#### `nvidia-cublas`（14 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `nvidia_cublas-13.1.2.11-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 11s | 11s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cublas-13.1.2.11-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 12s | 12s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cublas-13.10.0.20-py3-none-manylinux1_x86_64.manylinux_2_5_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 13s | 13s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cublas-13.10.0.20-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 13s | 13s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cublas-13.10.0.20-py3-none-win_amd64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 13s | 13s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cublas-13.10.0.20-py3-none-win_arm64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 13s | 13s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cublas-13.10.1.6-py3-none-manylinux1_x86_64.manylinux_2_5_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 14s | 14s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cublas-13.10.1.6-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 14s | 14s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cublas-13.11.0.59-py3-none-manylinux1_x86_64.manylinux_2_5_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 14s | 14s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cublas-13.11.0.59-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 14s | 14s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cublas-13.11.0.59-py3-none-win_amd64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 15s | 15s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cublas-13.11.0.59-py3-none-win_arm64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 15s | 15s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cublas-13.4.3.11-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 15s | 15s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cublas-13.4.3.11-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 15s | 15s | `external_nvidia_cn / meta:external_nvidia_cn` |

#### `nvidia-cusolver`（8 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `nvidia_cusolver-12.4.1.2-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 52s | 52s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cusolver-12.4.1.2-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 53s | 53s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cusolver-12.4.1.2-py3-none-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 53s | 53s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cusolver-12.4.1.2-py3-none-win_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 53s | 53s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cusolver-12.4.2.4-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 53s | 53s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cusolver-12.4.2.4-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 54s | 54s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cusolver-12.4.2.4-py3-none-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 54s | 54s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cusolver-12.4.2.4-py3-none-win_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 54s | 54s | `external_nvidia_cn / meta:external_nvidia_cn` |

#### `nvidia-cusparse`（8 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `nvidia_cusparse-12.9.4.2-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 54s | 54s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cusparse-12.9.4.2-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 55s | 55s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cusparse-12.9.4.2-py3-none-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 55s | 55s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cusparse-12.9.4.2-py3-none-win_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 55s | 55s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cusparse-12.9.8.2-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 55s | 55s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cusparse-12.9.8.2-py3-none-manylinux_2_24_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 56s | 56s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cusparse-12.9.8.2-py3-none-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 56s | 56s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cusparse-12.9.8.2-py3-none-win_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 56s | 56s | `external_nvidia_cn / meta:external_nvidia_cn` |

#### `nvidia-cuda-nvrtc`（8 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `nvidia_cuda_nvrtc-13.5.37-py3-none-manylinux2010_x86_64.manylinux_2_12_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 19s | 19s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_nvrtc-13.5.37-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 19s | 19s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_nvrtc-13.5.37-py3-none-win_amd64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 19s | 19s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_nvrtc-13.5.37-py3-none-win_arm64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 19s | 19s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_nvrtc-13.5.79-py3-none-manylinux2010_x86_64.manylinux_2_12_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 20s | 20s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_nvrtc-13.5.79-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 20s | 20s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_nvrtc-13.5.79-py3-none-win_amd64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 20s | 20s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_nvrtc-13.5.79-py3-none-win_arm64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 20s | 20s | `external_nvidia_cn / meta:external_nvidia_cn` |

#### `nvidia-cufft`（8 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `nvidia_cufft-12.5.0.14-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 47s | 47s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cufft-12.5.0.14-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 48s | 48s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cufft-12.5.0.14-py3-none-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 48s | 48s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cufft-12.5.0.14-py3-none-win_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 48s | 48s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cufft-12.5.0.65-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 48s | 48s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cufft-12.5.0.65-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 49s | 49s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cufft-12.5.0.65-py3-none-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 49s | 49s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cufft-12.5.0.65-py3-none-win_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 49s | 49s | `external_nvidia_cn / meta:external_nvidia_cn` |

#### `nvidia-cuda-runtime`（8 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `nvidia_cuda_runtime-13.5.37-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 21s | 21s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_runtime-13.5.37-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 21s | 21s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_runtime-13.5.37-py3-none-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 21s | 21s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_runtime-13.5.37-py3-none-win_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 21s | 21s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_runtime-13.5.76-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 22s | 22s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_runtime-13.5.76-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 22s | 22s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_runtime-13.5.76-py3-none-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 22s | 22s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_runtime-13.5.76-py3-none-win_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 22s | 22s | `external_nvidia_cn / meta:external_nvidia_cn` |

#### `nvidia-curand`（8 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `nvidia_curand-10.4.5.25-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 50s | 50s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_curand-10.4.5.25-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 51s | 51s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_curand-10.4.5.25-py3-none-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 51s | 51s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_curand-10.4.5.25-py3-none-win_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 51s | 51s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_curand-10.4.5.76-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 51s | 51s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_curand-10.4.5.76-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 52s | 52s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_curand-10.4.5.76-py3-none-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 52s | 52s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_curand-10.4.5.76-py3-none-win_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 52s | 52s | `external_nvidia_cn / meta:external_nvidia_cn` |

#### `nvidia-nvtx`（8 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `nvidia_nvtx-13.5.25-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 2m 6s | 2m 6s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_nvtx-13.5.25-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 2m 6s | 2m 6s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_nvtx-13.5.25-py3-none-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 2m 7s | 2m 7s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_nvtx-13.5.25-py3-none-win_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 2m 7s | 2m 7s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_nvtx-13.5.76-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 2m 7s | 2m 7s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_nvtx-13.5.76-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 2m 7s | 2m 7s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_nvtx-13.5.76-py3-none-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 2m 8s | 2m 8s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_nvtx-13.5.76-py3-none-win_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 2m 8s | 2m 8s | `external_nvidia_cn / meta:external_nvidia_cn` |

#### `nvidia-cuda-cupti`（8 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `nvidia_cuda_cupti-13.5.25-py3-none-manylinux_2_25_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 16s | 16s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_cupti-13.5.25-py3-none-manylinux_2_25_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 16s | 16s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_cupti-13.5.25-py3-none-win_amd64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 16s | 16s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_cupti-13.5.25-py3-none-win_arm64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 17s | 17s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_cupti-13.5.76-py3-none-manylinux_2_26_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 17s | 17s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_cupti-13.5.76-py3-none-manylinux_2_26_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 18s | 18s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_cupti-13.5.76-py3-none-win_amd64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 18s | 18s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_cupti-13.5.76-py3-none-win_arm64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 18s | 18s | `external_nvidia_cn / meta:external_nvidia_cn` |

#### `nvidia-nvjitlink`（8 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `nvidia_nvjitlink-13.5.37-py3-none-manylinux2010_x86_64.manylinux_2_12_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 56s | 56s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_nvjitlink-13.5.37-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 57s | 57s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_nvjitlink-13.5.37-py3-none-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 57s | 57s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_nvjitlink-13.5.37-py3-none-win_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 58s | 58s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_nvjitlink-13.5.79-py3-none-manylinux2010_x86_64.manylinux_2_12_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 58s | 58s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_nvjitlink-13.5.79-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 58s | 58s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_nvjitlink-13.5.79-py3-none-win_amd64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 58s | 58s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_nvjitlink-13.5.79-py3-none-win_arm64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 59s | 59s | `external_nvidia_cn / meta:external_nvidia_cn` |

#### `nvidia-nvshmem-cu13`（6 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `nvidia_nvshmem_cu13-0.0.0a0-py2.py3-none-any.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 59s | 59s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `nvidia_nvshmem_cu13-0.0.0a0.tar.gz` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 3s | 1m 3s | `cached_sjtu_s3` |
| `file_added` | `nvidia_nvshmem_cu13-3.8.0-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 3s | 1m 3s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `nvidia_nvshmem_cu13-3.8.0-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 4s | 1m 4s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `nvidia_nvshmem_cu13-3.9.1-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 5s | 1m 5s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `nvidia_nvshmem_cu13-3.9.1-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 7s | 1m 7s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |

#### `nvidia-nccl-cu12`（4 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `nvidia_nccl_cu12-2.32.6-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 56s | 1m 56s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_nccl_cu12-2.32.6-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 57s | 1m 57s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_nccl_cu12-2.32.7-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 57s | 1m 57s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_nccl_cu12-2.32.7-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 57s | 1m 57s | `external_nvidia_cn / meta:external_nvidia_cn` |

#### `nvidia-cuda-cccl`（4 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `nvidia_cuda_cccl-13.3.5.0.6-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 2m 15s | 2m 15s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_cccl-13.3.5.0.6-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 2m 15s | 2m 15s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_cccl-13.3.5.0.6-py3-none-win_amd64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 2m 16s | 2m 16s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cuda_cccl-13.3.5.0.6-py3-none-win_arm64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 2m 16s | 2m 16s | `external_nvidia_cn / meta:external_nvidia_cn` |

#### `nvidia-cufile`（4 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `nvidia_cufile-1.20.0.107-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 49s | 49s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cufile-1.20.0.107-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 50s | 50s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cufile-1.20.1.14-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 50s | 50s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cufile-1.20.1.14-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 50s | 50s | `external_nvidia_cn / meta:external_nvidia_cn` |

#### `nvidia-nccl-cu13`（4 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `nvidia_nccl_cu13-2.32.6-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 1m 58s | 1m 58s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `nvidia_nccl_cu13-2.32.6-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 2m 2s | 2m 2s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `nvidia_nccl_cu13-2.32.7-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 2m 3s | 2m 3s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `nvidia_nccl_cu13-2.32.7-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 2m 4s | 2m 4s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |

#### `nvidia-cublas-cu12`（2 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `nvidia_cublas_cu12-12.9.3.13-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 50s | 1m 50s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_cublas_cu12-12.9.3.13-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 51s | 1m 51s | `external_nvidia_cn / meta:external_nvidia_cn` |

#### `nvidia-nvshmem-cu12`（2 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `nvidia_nvshmem_cu12-3.9.1-py3-none-manylinux_2_27_aarch64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 2m 6s | 2m 6s | `external_nvidia_cn / meta:external_nvidia_cn` |
| `file_added` | `nvidia_nvshmem_cu12-3.9.1-py3-none-manylinux_2_27_x86_64.whl` | 2026-12-16 23:55:14 | 2026-12-17 04:03:08 | 2m 6s | 2m 6s | `external_nvidia_cn / meta:external_nvidia_cn` |

#### `mpmath`（2 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `mpmath-1.5.0a2-py3-none-any.whl` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 26s | 1m 26s | `cached_sjtu_s3 / meta:cached_sjtu_s3` |
| `file_added` | `mpmath-1.5.0a2.tar.gz` | 2026-12-16 23:55:13 | 2026-12-17 04:03:08 | 1m 27s | 1m 27s | `cached_sjtu_s3` |

#### `spmd-types`（2 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `spmd_types-0.3.2-py3-none-any.whl` | 2026-12-16 23:55:18 | 2026-12-17 04:03:08 | 2m 8s | 2m 8s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `spmd_types-0.3.2.tar.gz` | 2026-12-16 23:55:18 | 2026-12-17 04:03:08 | 2m 9s | 2m 38s | `cached_sjtu_s3` |

</details>

---

## 批次 #3：交大同步于 `2026-12-17 00:04:41`（共 `1` 个包 / `36` 条变更）

- **变更概况**：新增文件 `36` ｜ 覆写 SHA256 `0` ｜ 删除文件 `0` ｜ 仅属性/元数据更新 `0`
- **时间线**：官方最早 `T0 = 2026-12-16 22:39:07` → 本程序检出 `T1 = 2026-12-16 23:20:58` → 交大索引生效 `T2 = 2026-12-17 00:04:41` → 全部落盘 `T3 = 2026-12-17 00:32:50`
- **同步延迟与风险**：索引同步延迟 `1h 19m ~ 1h 25m` ｜ S3 落盘延迟 `27m 4s ~ 28m 9s` ｜ 404 断链次数 `0`

| 包名 | 变更摘要（含版本号） | 官方 T0 (UTC+8) | 检出 T1 (UTC+8) | 索引延迟 (T2-T0) | 首次可用 | S3 落盘 (T3-T2) | 落盘去向 | 404 |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | :--- | ---: |
| `torch` | 新增 `36` (`2.16.0`, `2.16.0+cpu`) | 2026-12-16 22:39:07 | 2026-12-16 23:20:58 | 1h 19m ~ 1h 25m | 3s ~ 35s | 27m 4s ~ 28m 9s | S3落盘(20) | 0 |

<details>
<summary>展开本批次 1 个实质发版/删改包的具体文件名明细</summary>

#### `torch`（36 条实质文件变更）

| 类型 | 文件名 | 官方 T0 | 交大索引 T2 | 首次可用 | S3 落盘 | 状态 / 去向 |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `file_added` | `torch-2.16.0+cpu-cp311-cp311-linux_s390x.whl` | 2026-12-16 22:40:05 | 2026-12-17 00:04:41 | — | — | `completed` |
| `file_added` | `torch-2.16.0+cpu-cp311-cp311-manylinux_2_28_aarch64.whl` | 2026-12-16 22:40:34 | 2026-12-17 00:04:41 | — | — | `completed` |
| `file_added` | `torch-2.16.0+cpu-cp311-cp311-manylinux_2_28_x86_64.whl` | 2026-12-16 22:40:52 | 2026-12-17 00:04:41 | — | — | `completed` |
| `file_added` | `torch-2.16.0+cpu-cp311-cp311-win_amd64.whl` | 2026-12-16 22:41:02 | 2026-12-17 00:04:41 | — | — | `completed` |
| `file_added` | `torch-2.16.0+cpu-cp311-cp311-win_arm64.whl` | 2026-12-16 22:41:08 | 2026-12-17 00:04:41 | — | — | `completed` |
| `file_added` | `torch-2.16.0+cpu-cp312-cp312-linux_s390x.whl` | 2026-12-16 22:41:15 | 2026-12-17 00:04:41 | — | — | `completed` |
| `file_added` | `torch-2.16.0+cpu-cp312-cp312-manylinux_2_28_aarch64.whl` | 2026-12-16 22:41:26 | 2026-12-17 00:04:41 | — | — | `completed` |
| `file_added` | `torch-2.16.0+cpu-cp312-cp312-manylinux_2_28_x86_64.whl` | 2026-12-16 22:42:17 | 2026-12-17 00:04:41 | — | — | `completed` |
| `file_added` | `torch-2.16.0+cpu-cp312-cp312-win_amd64.whl` | 2026-12-16 22:42:30 | 2026-12-17 00:04:41 | — | — | `completed` |
| `file_added` | `torch-2.16.0+cpu-cp312-cp312-win_arm64.whl` | 2026-12-16 22:42:35 | 2026-12-17 00:04:41 | — | — | `completed` |
| `file_added` | `torch-2.16.0+cpu-cp313-cp313-linux_s390x.whl` | 2026-12-16 22:42:41 | 2026-12-17 00:04:41 | — | — | `completed` |
| `file_added` | `torch-2.16.0+cpu-cp313-cp313-manylinux_2_28_aarch64.whl` | 2026-12-16 22:42:50 | 2026-12-17 00:04:41 | — | — | `completed` |
| `file_added` | `torch-2.16.0+cpu-cp313-cp313-manylinux_2_28_x86_64.whl` | 2026-12-16 22:42:59 | 2026-12-17 00:04:41 | — | — | `completed` |
| `file_added` | `torch-2.16.0+cpu-cp313-cp313-win_amd64.whl` | 2026-12-16 22:43:07 | 2026-12-17 00:04:41 | — | — | `completed` |
| `file_added` | `torch-2.16.0+cpu-cp313-cp313-win_arm64.whl` | 2026-12-16 22:43:11 | 2026-12-17 00:04:41 | — | — | `completed` |
| `file_added` | `torch-2.16.0+cpu-cp314-cp314-linux_s390x.whl` | 2026-12-16 22:43:16 | 2026-12-17 00:04:41 | — | — | `completed` |
| `file_added` | `torch-2.16.0+cpu-cp314-cp314-manylinux_2_28_aarch64.whl` | 2026-12-16 22:43:24 | 2026-12-17 00:04:41 | 3s | 27m 4s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `torch-2.16.0+cpu-cp314-cp314-manylinux_2_28_x86_64.whl` | 2026-12-16 22:43:33 | 2026-12-17 00:04:41 | 5s | 27m 9s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `torch-2.16.0+cpu-cp314-cp314-win_amd64.whl` | 2026-12-16 22:43:41 | 2026-12-17 00:04:41 | 7s | 27m 10s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `torch-2.16.0+cpu-cp314-cp314t-linux_s390x.whl` | 2026-12-16 22:43:48 | 2026-12-17 00:04:41 | 9s | 27m 10s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `torch-2.16.0+cpu-cp314-cp314t-manylinux_2_28_aarch64.whl` | 2026-12-16 22:43:55 | 2026-12-17 00:04:41 | 10s | 27m 11s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `torch-2.16.0+cpu-cp314-cp314t-manylinux_2_28_x86_64.whl` | 2026-12-16 22:44:04 | 2026-12-17 00:04:41 | 13s | 27m 11s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `torch-2.16.0+cpu-cp314-cp314t-win_amd64.whl` | 2026-12-16 22:44:12 | 2026-12-17 00:04:41 | 15s | 27m 12s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `torch-2.16.0+cpu-cp315-cp315-manylinux_2_28_aarch64.whl` | 2026-12-16 22:44:19 | 2026-12-17 00:04:41 | 16s | 27m 12s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `torch-2.16.0+cpu-cp315-cp315-manylinux_2_28_x86_64.whl` | 2026-12-16 22:44:28 | 2026-12-17 00:04:41 | 18s | 27m 13s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `torch-2.16.0+cpu-cp315-cp315-win_amd64.whl` | 2026-12-16 22:44:36 | 2026-12-17 00:04:41 | 19s | 27m 13s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `torch-2.16.0+cpu-cp315-cp315t-manylinux_2_28_aarch64.whl` | 2026-12-16 22:44:42 | 2026-12-17 00:04:41 | 21s | 28m 3s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `torch-2.16.0+cpu-cp315-cp315t-manylinux_2_28_x86_64.whl` | 2026-12-16 22:44:51 | 2026-12-17 00:04:41 | 23s | 28m 6s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `torch-2.16.0+cpu-cp315-cp315t-win_amd64.whl` | 2026-12-16 22:44:59 | 2026-12-17 00:04:41 | 24s | 27m 15s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `torch-2.16.0-cp311-cp311-macosx_14_0_arm64.whl` | 2026-12-16 22:39:07 | 2026-12-17 00:04:41 | 26s | 27m 15s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `torch-2.16.0-cp312-cp312-macosx_14_0_arm64.whl` | 2026-12-16 22:39:12 | 2026-12-17 00:04:41 | 27s | 28m 6s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `torch-2.16.0-cp313-cp313-macosx_14_0_arm64.whl` | 2026-12-16 22:39:16 | 2026-12-17 00:04:41 | 28s | 28m 7s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `torch-2.16.0-cp314-cp314-macosx_14_0_arm64.whl` | 2026-12-16 22:39:21 | 2026-12-17 00:04:41 | 30s | 28m 7s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `torch-2.16.0-cp314-cp314t-macosx_14_0_arm64.whl` | 2026-12-16 22:39:26 | 2026-12-17 00:04:41 | 32s | 28m 8s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `torch-2.16.0-cp315-cp315-macosx_14_0_arm64.whl` | 2026-12-16 22:39:33 | 2026-12-17 00:04:41 | 33s | 28m 8s | `cached_sjtu_s3 / meta:fallback_upstream` |
| `file_added` | `torch-2.16.0-cp315-cp315t-macosx_14_0_arm64.whl` | 2026-12-16 22:39:38 | 2026-12-17 00:04:41 | 35s | 28m 9s | `cached_sjtu_s3 / meta:fallback_upstream` |

</details>
