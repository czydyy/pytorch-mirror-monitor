# 最近一次全量动态比对明细

- **执行时间（UTC+8）**：`2026-12-17 00:33:10`
- **触发原因**：`official_changed:375_events`
- **总耗时**：`23.55s`
- **内容一致性**：⚠️ 发现差异

## 核心指标对比

| 维度 | 官方源 | 交大镜像源 | 差异 |
| :--- | ---: | ---: | ---: |
| 根索引包总数（动态） | 113 | 113 | 缺 0 / 多 0 |
| 文件链接总数 | 16742 | 16410 | -332 |
| 唯一文件总数 | 16709 | 16377 | -332 |
| `data-core-metadata` 数 | 11846 | 10020 | 异常 1510 |
| `data-upload-time` 数 | 5316 | 0 | 缺失 59 个包 |
| 响应延迟 P50 / P95 (ms) | 31.4 / 67.9 | 320.8 / 842.7 | — |

## 下载路由分布（按链接条数）

- **官方源**：`{'pytorch_whl': 1264, 'pytorch_r2': 4082, 'pypi_official': 9850, 'nvidia_com': 1546}`
- **交大源**：`{'sjtu_pytorch': 5346, 'sjtu_pypi': 9513, 'nvidia_cn': 1551}`

## 文件集合差异明细

| 包名 | 官方唯一文件 | 交大唯一文件 | 交大缺失文件 | 交大多余文件 |
| :--- | ---: | ---: | :--- | :--- |
| `filelock` | 295 | 253 | `filelock-4.2.10-py3-none-any.whl`, `filelock-4.2.10.tar.gz`, `filelock-4.2.11-py3-none-any.whl`, `filelock-4.2.11.tar.gz`, `filelock-4.2.12-py3-none-any.whl`, `filelock-4.2.12.tar.gz`, `filelock-4.2.5-py3-none-any.whl`, `filelock-4.2.5.tar.gz`, `filelock-4.2.6-py3-none-any.whl`, `filelock-4.2.6.tar.gz` 等共 42 个 | — |
| `mpmath` | 88 | 86 | `mpmath-1.5.0a2-py3-none-any.whl`, `mpmath-1.5.0a2.tar.gz` | — |
| `numpy` | 4438 | 4298 | `numpy-2.5.5-cp312-cp312-macosx_10_13_x86_64.whl`, `numpy-2.5.5-cp312-cp312-macosx_11_0_arm64.whl`, `numpy-2.5.5-cp312-cp312-macosx_14_0_arm64.whl`, `numpy-2.5.5-cp312-cp312-macosx_14_0_x86_64.whl`, `numpy-2.5.5-cp312-cp312-manylinux_2_27_aarch64.manylinux_2_28_aarch64.whl`, `numpy-2.5.5-cp312-cp312-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl`, `numpy-2.5.5-cp312-cp312-musllinux_1_2_aarch64.whl`, `numpy-2.5.5-cp312-cp312-musllinux_1_2_x86_64.whl`, `numpy-2.5.5-cp312-cp312-win32.whl`, `numpy-2.5.5-cp312-cp312-win_amd64.whl` 等共 140 个 | — |
| `nvidia-cublas` | 76 | 62 | `nvidia_cublas-13.1.2.11-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_cublas-13.1.2.11-py3-none-manylinux_2_27_x86_64.whl`, `nvidia_cublas-13.10.0.20-py3-none-manylinux1_x86_64.manylinux_2_5_x86_64.whl`, `nvidia_cublas-13.10.0.20-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl`, `nvidia_cublas-13.10.0.20-py3-none-win_amd64.whl`, `nvidia_cublas-13.10.0.20-py3-none-win_arm64.whl`, `nvidia_cublas-13.10.1.6-py3-none-manylinux1_x86_64.manylinux_2_5_x86_64.whl`, `nvidia_cublas-13.10.1.6-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl`, `nvidia_cublas-13.11.0.59-py3-none-manylinux1_x86_64.manylinux_2_5_x86_64.whl`, `nvidia_cublas-13.11.0.59-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl` 等共 14 个 | — |
| `nvidia-cublas-cu12` | 64 | 62 | `nvidia_cublas_cu12-12.9.3.13-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_cublas_cu12-12.9.3.13-py3-none-manylinux_2_27_x86_64.whl` | — |
| `nvidia-cuda-cccl` | 43 | 39 | `nvidia_cuda_cccl-13.3.5.0.6-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl`, `nvidia_cuda_cccl-13.3.5.0.6-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl`, `nvidia_cuda_cccl-13.3.5.0.6-py3-none-win_amd64.whl`, `nvidia_cuda_cccl-13.3.5.0.6-py3-none-win_arm64.whl` | — |
| `nvidia-cuda-cupti` | 47 | 39 | `nvidia_cuda_cupti-13.5.25-py3-none-manylinux_2_25_aarch64.whl`, `nvidia_cuda_cupti-13.5.25-py3-none-manylinux_2_25_x86_64.whl`, `nvidia_cuda_cupti-13.5.25-py3-none-win_amd64.whl`, `nvidia_cuda_cupti-13.5.25-py3-none-win_arm64.whl`, `nvidia_cuda_cupti-13.5.76-py3-none-manylinux_2_26_aarch64.whl`, `nvidia_cuda_cupti-13.5.76-py3-none-manylinux_2_26_x86_64.whl`, `nvidia_cuda_cupti-13.5.76-py3-none-win_amd64.whl`, `nvidia_cuda_cupti-13.5.76-py3-none-win_arm64.whl` | — |
| `nvidia-cuda-nvrtc` | 53 | 45 | `nvidia_cuda_nvrtc-13.5.37-py3-none-manylinux2010_x86_64.manylinux_2_12_x86_64.whl`, `nvidia_cuda_nvrtc-13.5.37-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl`, `nvidia_cuda_nvrtc-13.5.37-py3-none-win_amd64.whl`, `nvidia_cuda_nvrtc-13.5.37-py3-none-win_arm64.whl`, `nvidia_cuda_nvrtc-13.5.79-py3-none-manylinux2010_x86_64.manylinux_2_12_x86_64.whl`, `nvidia_cuda_nvrtc-13.5.79-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl`, `nvidia_cuda_nvrtc-13.5.79-py3-none-win_amd64.whl`, `nvidia_cuda_nvrtc-13.5.79-py3-none-win_arm64.whl` | — |
| `nvidia-cuda-runtime` | 52 | 44 | `nvidia_cuda_runtime-13.5.37-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl`, `nvidia_cuda_runtime-13.5.37-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl`, `nvidia_cuda_runtime-13.5.37-py3-none-win_amd64.whl`, `nvidia_cuda_runtime-13.5.37-py3-none-win_arm64.whl`, `nvidia_cuda_runtime-13.5.76-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl`, `nvidia_cuda_runtime-13.5.76-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl`, `nvidia_cuda_runtime-13.5.76-py3-none-win_amd64.whl`, `nvidia_cuda_runtime-13.5.76-py3-none-win_arm64.whl` | — |
| `nvidia-cudnn-cu12` | 195 | 174 | `nvidia_cudnn_cu12-9.26.1.1-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_cudnn_cu12-9.26.1.1-py3-none-manylinux_2_27_x86_64.whl`, `nvidia_cudnn_cu12-9.26.1.1-py3-none-win_amd64.whl`, `nvidia_cudnn_cu12-9.27.0.42-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_cudnn_cu12-9.27.0.42-py3-none-manylinux_2_27_x86_64.whl`, `nvidia_cudnn_cu12-9.27.0.42-py3-none-win_amd64.whl`, `nvidia_cudnn_cu12-9.28.0.42-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_cudnn_cu12-9.28.0.42-py3-none-manylinux_2_27_x86_64.whl`, `nvidia_cudnn_cu12-9.28.0.42-py3-none-win_amd64.whl`, `nvidia_cudnn_cu12-9.28.1.1.dev77966261-py3-none-manylinux_2_27_aarch64.whl` 等共 21 个 | — |
| `nvidia-cudnn-cu13` | 117 | 110 | `nvidia_cudnn_cu13-0.0.0a0-py2.py3-none-any.whl`, `nvidia_cudnn_cu13-0.0.0a0.tar.gz`, `nvidia_cudnn_cu13-9.25.0.15.dev58388748.tar.gz`, `nvidia_cudnn_cu13-9.25.0.23.dev59823897.tar.gz`, `nvidia_cudnn_cu13-9.25.0.24.dev59870862.tar.gz`, `nvidia_cudnn_cu13-9.25.0.25.dev60046343.tar.gz`, `nvidia_cudnn_cu13-9.25.0.28.dev60546696.tar.gz`, `nvidia_cudnn_cu13-9.26.0.17.dev59162438.tar.gz`, `nvidia_cudnn_cu13-9.26.0.28.dev61599045.tar.gz`, `nvidia_cudnn_cu13-9.26.1.1-py3-none-manylinux_2_27_aarch64.whl` 等共 37 个 | `nvidia_cudnn_cu13-9.22.0.31.dev48605812-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_cudnn_cu13-9.22.0.31.dev48605812-py3-none-manylinux_2_27_x86_64.whl`, `nvidia_cudnn_cu13-9.22.0.43.dev49631458-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_cudnn_cu13-9.22.0.43.dev49631458-py3-none-manylinux_2_27_x86_64.whl`, `nvidia_cudnn_cu13-9.22.0.52.dev50499517-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_cudnn_cu13-9.22.0.52.dev50499517-py3-none-manylinux_2_27_x86_64.whl`, `nvidia_cudnn_cu13-9.23.0.35.dev52147906-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_cudnn_cu13-9.23.0.35.dev52147906-py3-none-manylinux_2_27_x86_64.whl`, `nvidia_cudnn_cu13-9.24.0.22.dev53613155-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_cudnn_cu13-9.24.0.22.dev53613155-py3-none-manylinux_2_27_x86_64.whl` 等共 30 个 |
| `nvidia-cufft` | 53 | 45 | `nvidia_cufft-12.5.0.14-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl`, `nvidia_cufft-12.5.0.14-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl`, `nvidia_cufft-12.5.0.14-py3-none-win_amd64.whl`, `nvidia_cufft-12.5.0.14-py3-none-win_arm64.whl`, `nvidia_cufft-12.5.0.65-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl`, `nvidia_cufft-12.5.0.65-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl`, `nvidia_cufft-12.5.0.65-py3-none-win_amd64.whl`, `nvidia_cufft-12.5.0.65-py3-none-win_arm64.whl` | — |
| `nvidia-cufile` | 26 | 22 | `nvidia_cufile-1.20.0.107-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_cufile-1.20.0.107-py3-none-manylinux_2_27_x86_64.whl`, `nvidia_cufile-1.20.1.14-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_cufile-1.20.1.14-py3-none-manylinux_2_27_x86_64.whl` | — |
| `nvidia-curand` | 50 | 42 | `nvidia_curand-10.4.5.25-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_curand-10.4.5.25-py3-none-manylinux_2_27_x86_64.whl`, `nvidia_curand-10.4.5.25-py3-none-win_amd64.whl`, `nvidia_curand-10.4.5.25-py3-none-win_arm64.whl`, `nvidia_curand-10.4.5.76-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_curand-10.4.5.76-py3-none-manylinux_2_27_x86_64.whl`, `nvidia_curand-10.4.5.76-py3-none-win_amd64.whl`, `nvidia_curand-10.4.5.76-py3-none-win_arm64.whl` | — |
| `nvidia-cusolver` | 60 | 52 | `nvidia_cusolver-12.4.1.2-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_cusolver-12.4.1.2-py3-none-manylinux_2_27_x86_64.whl`, `nvidia_cusolver-12.4.1.2-py3-none-win_amd64.whl`, `nvidia_cusolver-12.4.1.2-py3-none-win_arm64.whl`, `nvidia_cusolver-12.4.2.4-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_cusolver-12.4.2.4-py3-none-manylinux_2_27_x86_64.whl`, `nvidia_cusolver-12.4.2.4-py3-none-win_amd64.whl`, `nvidia_cusolver-12.4.2.4-py3-none-win_arm64.whl` | — |
| `nvidia-cusparse` | 57 | 49 | `nvidia_cusparse-12.9.4.2-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl`, `nvidia_cusparse-12.9.4.2-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl`, `nvidia_cusparse-12.9.4.2-py3-none-win_amd64.whl`, `nvidia_cusparse-12.9.4.2-py3-none-win_arm64.whl`, `nvidia_cusparse-12.9.8.2-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl`, `nvidia_cusparse-12.9.8.2-py3-none-manylinux_2_24_x86_64.whl`, `nvidia_cusparse-12.9.8.2-py3-none-win_amd64.whl`, `nvidia_cusparse-12.9.8.2-py3-none-win_arm64.whl` | — |
| `nvidia-nccl-cu12` | 55 | 51 | `nvidia_nccl_cu12-2.32.6-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_nccl_cu12-2.32.6-py3-none-manylinux_2_27_x86_64.whl`, `nvidia_nccl_cu12-2.32.7-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_nccl_cu12-2.32.7-py3-none-manylinux_2_27_x86_64.whl` | — |
| `nvidia-nccl-cu13` | 30 | 26 | `nvidia_nccl_cu13-2.32.6-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_nccl_cu13-2.32.6-py3-none-manylinux_2_27_x86_64.whl`, `nvidia_nccl_cu13-2.32.7-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_nccl_cu13-2.32.7-py3-none-manylinux_2_27_x86_64.whl` | — |
| `nvidia-nvjitlink` | 44 | 36 | `nvidia_nvjitlink-13.5.37-py3-none-manylinux2010_x86_64.manylinux_2_12_x86_64.whl`, `nvidia_nvjitlink-13.5.37-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl`, `nvidia_nvjitlink-13.5.37-py3-none-win_amd64.whl`, `nvidia_nvjitlink-13.5.37-py3-none-win_arm64.whl`, `nvidia_nvjitlink-13.5.79-py3-none-manylinux2010_x86_64.manylinux_2_12_x86_64.whl`, `nvidia_nvjitlink-13.5.79-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl`, `nvidia_nvjitlink-13.5.79-py3-none-win_amd64.whl`, `nvidia_nvjitlink-13.5.79-py3-none-win_arm64.whl` | — |
| `nvidia-nvshmem-cu12` | 26 | 24 | `nvidia_nvshmem_cu12-3.9.1-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_nvshmem_cu12-3.9.1-py3-none-manylinux_2_27_x86_64.whl` | — |
| `nvidia-nvshmem-cu13` | 24 | 18 | `nvidia_nvshmem_cu13-0.0.0a0-py2.py3-none-any.whl`, `nvidia_nvshmem_cu13-0.0.0a0.tar.gz`, `nvidia_nvshmem_cu13-3.8.0-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl`, `nvidia_nvshmem_cu13-3.8.0-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl`, `nvidia_nvshmem_cu13-3.9.1-py3-none-manylinux_2_27_aarch64.whl`, `nvidia_nvshmem_cu13-3.9.1-py3-none-manylinux_2_27_x86_64.whl` | — |
| `nvidia-nvtx` | 48 | 40 | `nvidia_nvtx-13.5.25-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl`, `nvidia_nvtx-13.5.25-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl`, `nvidia_nvtx-13.5.25-py3-none-win_amd64.whl`, `nvidia_nvtx-13.5.25-py3-none-win_arm64.whl`, `nvidia_nvtx-13.5.76-py3-none-manylinux2014_aarch64.manylinux_2_17_aarch64.whl`, `nvidia_nvtx-13.5.76-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl`, `nvidia_nvtx-13.5.76-py3-none-win_amd64.whl`, `nvidia_nvtx-13.5.76-py3-none-win_arm64.whl` | — |
| `spmd-types` | 21 | 19 | `spmd_types-0.3.2-py3-none-any.whl`, `spmd_types-0.3.2.tar.gz` | — |
| `sympy` | 126 | 120 | `sympy-1.15.0rc1-py3-none-any.whl`, `sympy-1.15.0rc1.tar.gz`, `sympy-1.15.0rc2-py3-none-any.whl`, `sympy-1.15.0rc2.tar.gz`, `sympy-1.15.0rc3-py3-none-any.whl`, `sympy-1.15.0rc3.tar.gz` | — |

## Core Metadata 不一致明细（1510 条）

| 包名 | 文件名 | 官方值 | 交大值 |
| :--- | :--- | :--- | :--- |
| `nvidia-cublas` | `nvidia_cublas-13.0.0.19-py3-none-manylinux_2_27_aarch64.whl` | `sha256=54f89b6b3b2bb7657314deebaf43bee80f9b36c4dfdc98151bf403f8b1c3f850` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.0.0.19-py3-none-manylinux_2_27_x86_64.whl` | `sha256=54f89b6b3b2bb7657314deebaf43bee80f9b36c4dfdc98151bf403f8b1c3f850` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.0.0.19-py3-none-win_amd64.whl` | `sha256=54f89b6b3b2bb7657314deebaf43bee80f9b36c4dfdc98151bf403f8b1c3f850` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.0.2.14-py3-none-manylinux_2_27_aarch64.whl` | `sha256=33e81aa782e237f736ab1745b1e85800942b94f08249eb76b4a812f85ab8d7ec` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.0.2.14-py3-none-manylinux_2_27_x86_64.whl` | `sha256=33e81aa782e237f736ab1745b1e85800942b94f08249eb76b4a812f85ab8d7ec` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.0.2.14-py3-none-win_amd64.whl` | `sha256=33e81aa782e237f736ab1745b1e85800942b94f08249eb76b4a812f85ab8d7ec` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.1.0.3-py3-none-manylinux_2_27_aarch64.whl` | `sha256=561b0e547a2da463a0a6e4f7715fb4965c578627faa5790be12db26e5c7c9b03` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.1.0.3-py3-none-manylinux_2_27_x86_64.whl` | `sha256=561b0e547a2da463a0a6e4f7715fb4965c578627faa5790be12db26e5c7c9b03` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.1.0.3-py3-none-win_amd64.whl` | `sha256=561b0e547a2da463a0a6e4f7715fb4965c578627faa5790be12db26e5c7c9b03` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.1.1.3-py3-none-manylinux_2_27_aarch64.whl` | `sha256=775b12e0b38858a03e93019f6a18104b10fce80f64f969fe9bb7ed6153ab2804` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.1.1.3-py3-none-manylinux_2_27_x86_64.whl` | `sha256=775b12e0b38858a03e93019f6a18104b10fce80f64f969fe9bb7ed6153ab2804` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.1.1.3-py3-none-win_amd64.whl` | `sha256=775b12e0b38858a03e93019f6a18104b10fce80f64f969fe9bb7ed6153ab2804` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.2.0.9-py3-none-manylinux_2_27_aarch64.whl` | `sha256=2205f08299fe950362c67efa56c8a7f046972e8d395cd3abf35152b0da4033a6` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.2.0.9-py3-none-manylinux_2_27_x86_64.whl` | `sha256=2205f08299fe950362c67efa56c8a7f046972e8d395cd3abf35152b0da4033a6` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.2.0.9-py3-none-win_amd64.whl` | `sha256=2205f08299fe950362c67efa56c8a7f046972e8d395cd3abf35152b0da4033a6` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.2.1.1-py3-none-manylinux_2_27_aarch64.whl` | `sha256=2b4299a8d311e84205f6d86b76345bb71fa507161daebd8c465251edc61a3650` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.2.1.1-py3-none-manylinux_2_27_x86_64.whl` | `sha256=2b4299a8d311e84205f6d86b76345bb71fa507161daebd8c465251edc61a3650` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.2.1.1-py3-none-win_amd64.whl` | `sha256=2b4299a8d311e84205f6d86b76345bb71fa507161daebd8c465251edc61a3650` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.2.2.2-py3-none-manylinux_2_27_aarch64.whl` | `sha256=a31cba5dbf02df77c444bb47bce28c6d2f701450d9862001c724e8d2db027439` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.2.2.2-py3-none-manylinux_2_27_x86_64.whl` | `sha256=a31cba5dbf02df77c444bb47bce28c6d2f701450d9862001c724e8d2db027439` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.2.2.2-py3-none-win_amd64.whl` | `sha256=a31cba5dbf02df77c444bb47bce28c6d2f701450d9862001c724e8d2db027439` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.3.0.5-py3-none-manylinux_2_27_aarch64.whl` | `sha256=4b2bc447a08e6cbb03b3dfc8f5a3a2aa810468079df13e5ee3ea78870108e594` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.3.0.5-py3-none-manylinux_2_27_x86_64.whl` | `sha256=4b2bc447a08e6cbb03b3dfc8f5a3a2aa810468079df13e5ee3ea78870108e594` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.3.0.5-py3-none-win_amd64.whl` | `sha256=4b2bc447a08e6cbb03b3dfc8f5a3a2aa810468079df13e5ee3ea78870108e594` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.4.0.1-py3-none-manylinux_2_27_aarch64.whl` | `sha256=65c8b5a3a0166bb1345130a90a2a3ddca85be083edd95cf0b51fcfed24969191` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.4.0.1-py3-none-manylinux_2_27_x86_64.whl` | `sha256=65c8b5a3a0166bb1345130a90a2a3ddca85be083edd95cf0b51fcfed24969191` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.4.0.1-py3-none-win_amd64.whl` | `sha256=65c8b5a3a0166bb1345130a90a2a3ddca85be083edd95cf0b51fcfed24969191` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.4.1.1-py3-none-manylinux_2_27_aarch64.whl` | `sha256=5710cd070bff65aec3393ee87ab82bf89abee1c2f67f3aa8b4df432124b98127` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.4.1.1-py3-none-manylinux_2_27_x86_64.whl` | `sha256=5710cd070bff65aec3393ee87ab82bf89abee1c2f67f3aa8b4df432124b98127` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.4.1.3-py3-none-manylinux_2_27_aarch64.whl` | `sha256=1f6bd11a1f6e3d24324e70fa6178f3c0f0d464be62fb7b78d167a49ca8750eee` | `` |

## Requires-Python 不一致明细（1413 条）

| 包名 | 文件名 | 官方值 | 交大值 |
| :--- | :--- | :--- | :--- |
| `nvidia-cublas` | `nvidia_cublas-13.0.0.19-py3-none-manylinux_2_27_aarch64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.0.0.19-py3-none-manylinux_2_27_x86_64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.0.0.19-py3-none-win_amd64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.0.2.14-py3-none-manylinux_2_27_aarch64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.0.2.14-py3-none-manylinux_2_27_x86_64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.0.2.14-py3-none-win_amd64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.1.0.3-py3-none-manylinux_2_27_aarch64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.1.0.3-py3-none-manylinux_2_27_x86_64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.1.0.3-py3-none-win_amd64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.1.1.3-py3-none-manylinux_2_27_aarch64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.1.1.3-py3-none-manylinux_2_27_x86_64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.1.1.3-py3-none-win_amd64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.2.0.9-py3-none-manylinux_2_27_aarch64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.2.0.9-py3-none-manylinux_2_27_x86_64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.2.0.9-py3-none-win_amd64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.2.1.1-py3-none-manylinux_2_27_aarch64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.2.1.1-py3-none-manylinux_2_27_x86_64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.2.1.1-py3-none-win_amd64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.2.2.2-py3-none-manylinux_2_27_aarch64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.2.2.2-py3-none-manylinux_2_27_x86_64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.2.2.2-py3-none-win_amd64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.3.0.5-py3-none-manylinux_2_27_aarch64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.3.0.5-py3-none-manylinux_2_27_x86_64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.3.0.5-py3-none-win_amd64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.4.0.1-py3-none-manylinux_2_27_aarch64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.4.0.1-py3-none-manylinux_2_27_x86_64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.4.0.1-py3-none-win_amd64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.4.1.1-py3-none-manylinux_2_27_aarch64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.4.1.1-py3-none-manylinux_2_27_x86_64.whl` | `>=3` | `` |
| `nvidia-cublas` | `nvidia_cublas-13.4.1.3-py3-none-manylinux_2_27_aarch64.whl` | `>=3` | `` |

## Yanked 不一致明细（3 条）

| 包名 | 文件名 | 官方值 | 交大值 |
| :--- | :--- | :--- | :--- |
| `nvidia-cudnn-cu13` | `nvidia_cudnn_cu13-9.25.0.15-py3-none-manylinux_2_27_aarch64.whl` | `true` | `` |
| `nvidia-cudnn-cu13` | `nvidia_cudnn_cu13-9.25.0.15-py3-none-manylinux_2_27_x86_64.whl` | `true` | `` |
| `nvidia-cudnn-cu13` | `nvidia_cudnn_cu13-9.25.0.15-py3-none-win_amd64.whl` | `true` | `` |

## 全部 113 个包逐包比对归档

<details>
<summary>点击展开全部 113 个包逐包明细（文件数、差异数、路由与响应耗时）</summary>

| 包名 | 官方/交大状态 | 唯一文件 (官/交) | 缺/多文件 | SHA/Meta 差异 | `upload-time` (官/交) | 交大路由 | 耗时 ms (官/交) |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| `certifi` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 15.1/315.0 |
| `charset-normalizer` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 16.0/311.7 |
| `cmake` | 200/200 | 3/3 | 0/0 | 0/0 | 3/0 | `sjtu_pytorch:3` | 29.5/427.7 |
| `colorama` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 16.6/317.8 |
| `cuda-bindings` | 200/200 | 29/29 | 0/0 | 0/0 | 29/0 | `sjtu_pytorch:29` | 32.3/393.3 |
| `cuda-pathfinder` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 29.8/307.8 |
| `cuda-python` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 31.4/313.5 |
| `dpcpp-cpp-rt` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 41.4/301.7 |
| `executorch` | 200/200 | 210/210 | 0/0 | 0/0 | 210/0 | `sjtu_pytorch:210` | 42.9/915.8 |
| `fbgemm-gpu` | 200/200 | 199/199 | 0/0 | 0/0 | 204/0 | `sjtu_pytorch:204` | 43.3/959.3 |
| `filelock` | 200/200 | 295/253 | 42/0 | 0/0 | 0/0 | `sjtu_pypi:253` | 30.2/977.3 |
| `fsspec` | 200/200 | 181/181 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:181` | 32.1/491.2 |
| `idna` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 16.1/321.5 |
| `impi-rt` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 40.0/320.5 |
| `importlib-metadata` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 14.1/318.8 |
| `intel-cmplr-lib-rt` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 36.7/309.0 |
| `intel-cmplr-lib-ur` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 42.7/326.2 |
| `intel-cmplr-lic-rt` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 38.0/332.6 |
| `intel-opencl-rt` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 68.1/310.5 |
| `intel-openmp` | 200/200 | 3/3 | 0/0 | 0/0 | 3/0 | `sjtu_pytorch:3` | 32.2/311.3 |
| `intel-pti` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 39.2/311.8 |
| `intel-sycl-rt` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 40.2/314.2 |
| `iopath` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 12.0/332.3 |
| `jinja2` | 200/200 | 4/4 | 0/0 | 0/0 | 4/0 | `sjtu_pytorch:4` | 9.7/317.1 |
| `lightning-utilities` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 21.5/330.4 |
| `lit` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 10.6/319.7 |
| `markupsafe` | 200/200 | 141/141 | 0/0 | 0/0 | 141/0 | `sjtu_pytorch:141` | 10.9/347.5 |
| `mkl` | 200/200 | 102/102 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:102` | 70.3/344.3 |
| `mpmath` | 200/200 | 88/86 | 2/0 | 0/0 | 0/0 | `sjtu_pypi:86` | 14.6/320.9 |
| `mypy-extensions` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 14.5/313.1 |
| `networkx` | 200/200 | 256/256 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:256` | 18.9/570.3 |
| `numpy` | 200/200 | 4438/4298 | 140/0 | 0/0 | 0/0 | `sjtu_pypi:4298` | 51.8/1225.3 |
| `nvidia-cublas` | 200/200 | 76/62 | 14/0 | 0/62 | 0/0 | `nvidia_cn:62` | 42.2/1041.9 |
| `nvidia-cublas-cu12` | 200/200 | 64/62 | 2/0 | 0/61 | 0/0 | `nvidia_cn:62` | 37.7/841.0 |
| `nvidia-cuda-cccl` | 200/200 | 43/39 | 4/0 | 0/39 | 0/0 | `nvidia_cn:39` | 38.8/317.2 |
| `nvidia-cuda-cccl-cu12` | 200/200 | 54/54 | 0/0 | 0/53 | 0/0 | `nvidia_cn:54` | 35.0/315.8 |
| `nvidia-cuda-cupti` | 200/200 | 47/39 | 8/0 | 0/39 | 0/0 | `nvidia_cn:39` | 35.7/316.3 |
| `nvidia-cuda-cupti-cu12` | 200/200 | 55/55 | 0/0 | 0/54 | 0/0 | `nvidia_cn:55` | 34.0/320.4 |
| `nvidia-cuda-nvrtc` | 200/200 | 53/45 | 8/0 | 0/45 | 0/0 | `nvidia_cn:45` | 36.7/319.5 |
| `nvidia-cuda-nvrtc-cu12` | 200/200 | 58/58 | 0/0 | 0/57 | 0/0 | `nvidia_cn:58` | 33.6/327.5 |
| `nvidia-cuda-runtime` | 200/200 | 52/44 | 8/0 | 0/44 | 0/0 | `nvidia_cn:44` | 33.3/330.3 |
| `nvidia-cuda-runtime-cu12` | 200/200 | 55/55 | 0/0 | 0/54 | 0/0 | `nvidia_cn:55` | 12.5/321.4 |
| `nvidia-cudnn-cu11` | 200/200 | 2/2 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:2` | 34.9/320.5 |
| `nvidia-cudnn-cu12` | 200/200 | 195/174 | 21/0 | 0/173 | 0/0 | `nvidia_cn:173, sjtu_pytorch:1` | 19.8/311.9 |
| `nvidia-cudnn-cu13` | 200/200 | 117/110 | 37/30 | 0/80 | 0/0 | `nvidia_cn:110` | 35.0/336.7 |
| `nvidia-cufft` | 200/200 | 53/45 | 8/0 | 0/45 | 0/0 | `nvidia_cn:45` | 36.3/312.8 |
| `nvidia-cufft-cu12` | 200/200 | 55/55 | 0/0 | 0/54 | 0/0 | `nvidia_cn:55` | 16.5/321.6 |
| `nvidia-cufile` | 200/200 | 26/22 | 4/0 | 0/22 | 0/0 | `nvidia_cn:22` | 30.2/330.2 |
| `nvidia-cufile-cu12` | 200/200 | 10/10 | 0/0 | 0/10 | 0/0 | `nvidia_cn:10` | 14.2/311.1 |
| `nvidia-curand` | 200/200 | 50/42 | 8/0 | 0/42 | 0/0 | `nvidia_cn:42` | 35.3/317.8 |
| `nvidia-curand-cu12` | 200/200 | 54/54 | 0/0 | 0/53 | 0/0 | `nvidia_cn:54` | 14.3/327.2 |
| `nvidia-cusolver` | 200/200 | 60/52 | 8/0 | 0/52 | 0/0 | `nvidia_cn:52` | 32.8/323.4 |
| `nvidia-cusolver-cu12` | 200/200 | 55/55 | 0/0 | 0/54 | 0/0 | `nvidia_cn:55` | 10.2/322.5 |
| `nvidia-cusparse` | 200/200 | 57/49 | 8/0 | 0/49 | 0/0 | `nvidia_cn:49` | 32.8/326.0 |
| `nvidia-cusparse-cu12` | 200/200 | 55/55 | 0/0 | 0/54 | 0/0 | `nvidia_cn:55` | 18.7/317.1 |
| `nvidia-cusparselt-cu12` | 200/200 | 18/18 | 0/0 | 0/18 | 0/0 | `nvidia_cn:18` | 18.8/311.5 |
| `nvidia-cusparselt-cu13` | 200/200 | 18/18 | 0/0 | 0/18 | 0/0 | `nvidia_cn:18` | 42.0/313.2 |
| `nvidia-nccl-cu12` | 200/200 | 55/51 | 4/0 | 0/51 | 0/0 | `nvidia_cn:51` | 17.0/314.6 |
| `nvidia-nccl-cu13` | 200/200 | 30/26 | 4/0 | 0/0 | 0/0 | `sjtu_pypi:26` | 15.4/314.2 |
| `nvidia-nvjitlink` | 200/200 | 44/36 | 8/0 | 0/36 | 0/0 | `nvidia_cn:36` | 21.2/325.2 |
| `nvidia-nvjitlink-cu12` | 200/200 | 56/56 | 0/0 | 0/55 | 0/0 | `nvidia_cn:56` | 10.8/319.5 |
| `nvidia-nvshmem-cu12` | 200/200 | 26/24 | 2/0 | 0/24 | 0/0 | `nvidia_cn:24` | 15.9/845.3 |
| `nvidia-nvshmem-cu13` | 200/200 | 24/18 | 6/0 | 0/18 | 0/0 | `nvidia_cn:18` | 51.1/334.0 |
| `nvidia-nvtx` | 200/200 | 48/40 | 8/0 | 0/40 | 0/0 | `nvidia_cn:40` | 48.9/329.3 |
| `nvidia-nvtx-cu12` | 200/200 | 55/55 | 0/0 | 0/54 | 0/0 | `nvidia_cn:55` | 14.5/328.5 |
| `oneccl` | 200/200 | 11/11 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:11` | 106.8/310.2 |
| `oneccl-devel` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 43.9/329.9 |
| `onemkl-sycl-blas` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 43.6/339.6 |
| `onemkl-sycl-dft` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 43.9/331.0 |
| `onemkl-sycl-lapack` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 41.9/327.8 |
| `onemkl-sycl-rng` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 45.0/327.1 |
| `onemkl-sycl-sparse` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 41.2/330.6 |
| `packaging` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 10.7/370.3 |
| `pillow` | 200/200 | 3910/3910 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:3910` | 23.5/496.0 |
| `portalocker` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 26.2/335.1 |
| `pyelftools` | 200/200 | 21/21 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:21` | 12.6/315.3 |
| `pyre-extensions` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 25.1/331.8 |
| `pytorch-triton` | 200/200 | 50/50 | 0/0 | 0/0 | 50/0 | `sjtu_pytorch:50` | 46.8/320.8 |
| `pytorch-triton-rocm` | 200/200 | 78/78 | 0/0 | 0/0 | 78/0 | `sjtu_pytorch:78` | 46.7/310.2 |
| `pytorch-triton-xpu` | 200/200 | 58/58 | 0/0 | 0/0 | 58/0 | `sjtu_pytorch:58` | 78.6/325.0 |
| `requests` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 10.0/331.6 |
| `setuptools` | 200/200 | 4/4 | 0/0 | 0/0 | 4/0 | `sjtu_pytorch:4` | 12.1/310.5 |
| `spmd-types` | 200/200 | 21/19 | 2/0 | 0/0 | 0/0 | `sjtu_pypi:19` | 54.5/316.8 |
| `sympy` | 200/200 | 126/120 | 6/0 | 0/0 | 0/0 | `sjtu_pypi:120` | 11.6/311.1 |
| `tbb` | 200/200 | 94/94 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:94` | 17.1/319.8 |
| `tcmlib` | 200/200 | 8/8 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:8` | 14.4/312.0 |
| `torch` | 200/200 | 1287/1287 | 0/0 | 0/0 | 1291/0 | `sjtu_pytorch:1291` | 14.2/327.9 |
| `torch-cuda80` | 200/200 | 4/4 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:4` | 35.9/314.8 |
| `torch-model-archiver` | 200/200 | 2/2 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:2` | 94.1/328.4 |
| `torch-tb-profiler` | 200/200 | 1/1 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:1` | 43.9/309.6 |
| `torchao` | 200/200 | 49/49 | 0/0 | 0/0 | 49/0 | `sjtu_pytorch:49` | 14.1/315.9 |
| `torchaudio` | 200/200 | 830/830 | 0/0 | 0/0 | 834/0 | `sjtu_pytorch:834` | 11.1/323.1 |
| `torchcodec` | 200/200 | 309/309 | 0/0 | 0/0 | 309/0 | `sjtu_pytorch:309` | 11.6/319.0 |
| `torchcsprng` | 200/200 | 69/69 | 0/0 | 0/0 | 69/0 | `sjtu_pytorch:69` | 36.4/328.9 |
| `torchdata` | 200/200 | 96/96 | 0/0 | 0/0 | 100/0 | `sjtu_pytorch:100` | 11.3/315.7 |
| `torchdistx` | 200/200 | 7/7 | 0/0 | 0/0 | 7/0 | `sjtu_pytorch:7` | 39.8/305.7 |
| `torchmetrics` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 12.5/307.5 |
| `torchrec` | 200/200 | 19/19 | 0/0 | 0/0 | 19/0 | `sjtu_pytorch:19` | 67.8/310.3 |
| `torchrec-cpu` | 200/200 | 6/6 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:6` | 34.2/315.4 |
| `torchserve` | 200/200 | 2/2 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:2` | 40.5/302.2 |
| `torchtext` | 200/200 | 427/427 | 0/0 | 0/0 | 439/0 | `sjtu_pytorch:439` | 14.8/307.6 |
| `torchtune` | 200/200 | 9/9 | 0/0 | 0/0 | 9/0 | `sjtu_pytorch:9` | 28.4/323.7 |
| `torchvision` | 200/200 | 1045/1045 | 0/0 | 0/0 | 1049/0 | `sjtu_pytorch:1049` | 23.2/329.5 |
| `tqdm` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 10.7/298.2 |
| `triton` | 200/200 | 188/188 | 0/0 | 0/0 | 188/0 | `sjtu_pytorch:188` | 17.1/306.1 |
| `triton-rocm` | 200/200 | 34/34 | 0/0 | 0/0 | 34/0 | `sjtu_pytorch:34` | 59.3/299.2 |
| `triton-xpu` | 200/200 | 86/86 | 0/0 | 0/0 | 86/0 | `sjtu_pytorch:86` | 70.5/340.8 |
| `typing-extensions` | 200/200 | 116/116 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:116` | 10.4/315.1 |
| `typing-inspect` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 8.3/323.1 |
| `umf` | 200/200 | 12/12 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:12` | 50.6/328.6 |
| `urllib3` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 8.9/324.4 |
| `xformers` | 200/200 | 12/12 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:12` | 42.3/321.8 |
| `zipp` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 24.3/317.6 |

</details>
