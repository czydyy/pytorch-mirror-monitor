# 最近一次全量动态比对明细

- **执行时间（UTC+8）**：`2026-12-25 01:29:02`
- **触发原因**：`official_changed:20_events`
- **总耗时**：`45.04s`
- **内容一致性**：⚠️ 发现差异

## 核心指标对比

| 维度 | 官方源 | 交大镜像源 | 差异 |
| :--- | ---: | ---: | ---: |
| 根索引包总数（动态） | 113 | 113 | 缺 0 / 多 0 |
| 文件链接总数 | 16770 | 16750 | -20 |
| 唯一文件总数 | 16737 | 16717 | -20 |
| `data-core-metadata` 数 | 11874 | 11854 | 异常 0 |
| `data-upload-time` 数 | 5344 | 0 | 缺失 59 个包 |
| 响应延迟 P50 / P95 (ms) | 25.9 / 51.2 | 595.1 / 873.3 | — |

## 下载路由分布（按链接条数）

- **官方源**：`{'pytorch_whl': 1264, 'pytorch_r2': 4110, 'pypi_official': 9850, 'nvidia_com': 1546}`
- **交大源**：`{'sjtu_pytorch': 5354, 'sjtu_pypi': 9850, 'nvidia_cn': 1546}`

## 文件集合差异明细

| 包名 | 官方唯一文件 | 交大唯一文件 | 交大缺失文件 | 交大多余文件 |
| :--- | ---: | ---: | :--- | :--- |
| `executorch` | 230 | 210 | `executorch-1.7.0+cpu-cp311-cp311-manylinux_2_28_aarch64.whl`, `executorch-1.7.0+cpu-cp311-cp311-manylinux_2_28_x86_64.whl`, `executorch-1.7.0+cpu-cp311-cp311-win_amd64.whl`, `executorch-1.7.0+cpu-cp312-cp312-manylinux_2_28_aarch64.whl`, `executorch-1.7.0+cpu-cp312-cp312-manylinux_2_28_x86_64.whl`, `executorch-1.7.0+cpu-cp312-cp312-win_amd64.whl`, `executorch-1.7.0+cpu-cp313-cp313-manylinux_2_28_aarch64.whl`, `executorch-1.7.0+cpu-cp313-cp313-manylinux_2_28_x86_64.whl`, `executorch-1.7.0+cpu-cp313-cp313-win_amd64.whl`, `executorch-1.7.0+cpu-cp314-cp314-manylinux_2_28_aarch64.whl` 等共 20 个 | — |

## 全部 113 个包逐包比对归档

<details>
<summary>点击展开全部 113 个包逐包明细（文件数、差异数、路由与响应耗时）</summary>

| 包名 | 官方/交大状态 | 唯一文件 (官/交) | 缺/多文件 | SHA/Meta 差异 | `upload-time` (官/交) | 交大路由 | 耗时 ms (官/交) |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| `certifi` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 10.0/1492.7 |
| `charset-normalizer` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 10.5/1308.4 |
| `cmake` | 200/200 | 3/3 | 0/0 | 0/0 | 3/0 | `sjtu_pytorch:3` | 19.8/1111.9 |
| `colorama` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 11.7/590.7 |
| `cuda-bindings` | 200/200 | 29/29 | 0/0 | 0/0 | 29/0 | `sjtu_pytorch:29` | 40.0/579.7 |
| `cuda-pathfinder` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 20.5/593.8 |
| `cuda-python` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 17.4/603.5 |
| `dpcpp-cpp-rt` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 38.0/583.1 |
| `executorch` | 200/200 | 230/210 | 20/0 | 0/0 | 230/0 | `sjtu_pytorch:210` | 40.2/679.9 |
| `fbgemm-gpu` | 200/200 | 199/199 | 0/0 | 0/0 | 204/0 | `sjtu_pytorch:204` | 22.3/689.4 |
| `filelock` | 200/200 | 295/295 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:295` | 14.1/791.3 |
| `fsspec` | 200/200 | 181/181 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:181` | 21.4/750.6 |
| `idna` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 12.0/584.3 |
| `impi-rt` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 24.2/713.5 |
| `importlib-metadata` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 10.0/593.2 |
| `intel-cmplr-lib-rt` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 31.5/590.8 |
| `intel-cmplr-lib-ur` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 57.1/591.5 |
| `intel-cmplr-lic-rt` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 35.6/623.0 |
| `intel-opencl-rt` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 57.2/675.8 |
| `intel-openmp` | 200/200 | 3/3 | 0/0 | 0/0 | 3/0 | `sjtu_pytorch:3` | 29.1/593.0 |
| `intel-pti` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 54.5/592.1 |
| `intel-sycl-rt` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 50.8/709.5 |
| `iopath` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 14.6/579.4 |
| `jinja2` | 200/200 | 4/4 | 0/0 | 0/0 | 4/0 | `sjtu_pytorch:4` | 5.4/592.3 |
| `lightning-utilities` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 13.8/590.2 |
| `lit` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 44.3/584.4 |
| `markupsafe` | 200/200 | 141/141 | 0/0 | 0/0 | 141/0 | `sjtu_pytorch:141` | 7.8/602.0 |
| `mkl` | 200/200 | 102/102 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:102` | 40.9/605.0 |
| `mpmath` | 200/200 | 88/88 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:88` | 6.3/611.8 |
| `mypy-extensions` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 7.1/597.7 |
| `networkx` | 200/200 | 256/256 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:256` | 13.5/652.3 |
| `numpy` | 200/200 | 4438/4438 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:4438` | 46.2/1352.6 |
| `nvidia-cublas` | 200/200 | 76/76 | 0/0 | 0/0 | 0/0 | `nvidia_cn:76` | 28.7/1190.8 |
| `nvidia-cublas-cu12` | 200/200 | 64/64 | 0/0 | 0/0 | 0/0 | `nvidia_cn:64` | 27.1/996.3 |
| `nvidia-cuda-cccl` | 200/200 | 43/43 | 0/0 | 0/0 | 0/0 | `nvidia_cn:43` | 24.7/600.9 |
| `nvidia-cuda-cccl-cu12` | 200/200 | 54/54 | 0/0 | 0/0 | 0/0 | `nvidia_cn:54` | 43.5/607.2 |
| `nvidia-cuda-cupti` | 200/200 | 47/47 | 0/0 | 0/0 | 0/0 | `nvidia_cn:47` | 18.8/609.5 |
| `nvidia-cuda-cupti-cu12` | 200/200 | 55/55 | 0/0 | 0/0 | 0/0 | `nvidia_cn:55` | 41.1/596.5 |
| `nvidia-cuda-nvrtc` | 200/200 | 53/53 | 0/0 | 0/0 | 0/0 | `nvidia_cn:53` | 9.4/591.0 |
| `nvidia-cuda-nvrtc-cu12` | 200/200 | 58/58 | 0/0 | 0/0 | 0/0 | `nvidia_cn:58` | 7.7/595.7 |
| `nvidia-cuda-runtime` | 200/200 | 52/52 | 0/0 | 0/0 | 0/0 | `nvidia_cn:52` | 13.0/593.3 |
| `nvidia-cuda-runtime-cu12` | 200/200 | 55/55 | 0/0 | 0/0 | 0/0 | `nvidia_cn:55` | 38.5/609.9 |
| `nvidia-cudnn-cu11` | 200/200 | 2/2 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:2` | 25.9/604.2 |
| `nvidia-cudnn-cu12` | 200/200 | 195/195 | 0/0 | 0/0 | 0/0 | `nvidia_cn:194, sjtu_pytorch:1` | 12.4/596.5 |
| `nvidia-cudnn-cu13` | 200/200 | 117/117 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:117` | 44.1/595.1 |
| `nvidia-cufft` | 200/200 | 53/53 | 0/0 | 0/0 | 0/0 | `nvidia_cn:53` | 8.9/589.4 |
| `nvidia-cufft-cu12` | 200/200 | 55/55 | 0/0 | 0/0 | 0/0 | `nvidia_cn:55` | 30.6/593.8 |
| `nvidia-cufile` | 200/200 | 26/26 | 0/0 | 0/0 | 0/0 | `nvidia_cn:26` | 14.6/592.3 |
| `nvidia-cufile-cu12` | 200/200 | 10/10 | 0/0 | 0/0 | 0/0 | `nvidia_cn:10` | 40.7/590.1 |
| `nvidia-curand` | 200/200 | 50/50 | 0/0 | 0/0 | 0/0 | `nvidia_cn:50` | 9.8/600.1 |
| `nvidia-curand-cu12` | 200/200 | 54/54 | 0/0 | 0/0 | 0/0 | `nvidia_cn:54` | 34.6/600.2 |
| `nvidia-cusolver` | 200/200 | 60/60 | 0/0 | 0/0 | 0/0 | `nvidia_cn:60` | 8.1/600.7 |
| `nvidia-cusolver-cu12` | 200/200 | 55/55 | 0/0 | 0/0 | 0/0 | `nvidia_cn:55` | 36.5/592.5 |
| `nvidia-cusparse` | 200/200 | 57/57 | 0/0 | 0/0 | 0/0 | `nvidia_cn:57` | 11.7/598.6 |
| `nvidia-cusparse-cu12` | 200/200 | 55/55 | 0/0 | 0/0 | 0/0 | `nvidia_cn:55` | 33.9/587.6 |
| `nvidia-cusparselt-cu12` | 200/200 | 18/18 | 0/0 | 0/0 | 0/0 | `nvidia_cn:18` | 51.8/591.3 |
| `nvidia-cusparselt-cu13` | 200/200 | 18/18 | 0/0 | 0/0 | 0/0 | `nvidia_cn:18` | 10.8/582.8 |
| `nvidia-nccl-cu12` | 200/200 | 55/55 | 0/0 | 0/0 | 0/0 | `nvidia_cn:55` | 9.0/592.3 |
| `nvidia-nccl-cu13` | 200/200 | 30/30 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:30` | 9.6/590.4 |
| `nvidia-nvjitlink` | 200/200 | 44/44 | 0/0 | 0/0 | 0/0 | `nvidia_cn:44` | 10.0/766.6 |
| `nvidia-nvjitlink-cu12` | 200/200 | 56/56 | 0/0 | 0/0 | 0/0 | `nvidia_cn:56` | 20.0/598.7 |
| `nvidia-nvshmem-cu12` | 200/200 | 26/26 | 0/0 | 0/0 | 0/0 | `nvidia_cn:26` | 40.4/786.2 |
| `nvidia-nvshmem-cu13` | 200/200 | 24/24 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:24` | 8.9/608.0 |
| `nvidia-nvtx` | 200/200 | 48/48 | 0/0 | 0/0 | 0/0 | `nvidia_cn:48` | 12.0/592.6 |
| `nvidia-nvtx-cu12` | 200/200 | 55/55 | 0/0 | 0/0 | 0/0 | `nvidia_cn:55` | 35.1/593.6 |
| `oneccl` | 200/200 | 11/11 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:11` | 36.9/593.8 |
| `oneccl-devel` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 33.0/605.7 |
| `onemkl-sycl-blas` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 27.8/582.8 |
| `onemkl-sycl-dft` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 29.9/604.7 |
| `onemkl-sycl-lapack` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 30.1/585.2 |
| `onemkl-sycl-rng` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 23.2/585.0 |
| `onemkl-sycl-sparse` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 48.9/595.1 |
| `packaging` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 6.6/608.5 |
| `pillow` | 200/200 | 3910/3910 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:3910` | 27.6/776.4 |
| `portalocker` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 12.2/588.4 |
| `pyelftools` | 200/200 | 21/21 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:21` | 40.5/583.1 |
| `pyre-extensions` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 41.4/604.9 |
| `pytorch-triton` | 200/200 | 50/50 | 0/0 | 0/0 | 50/0 | `sjtu_pytorch:50` | 30.9/596.3 |
| `pytorch-triton-rocm` | 200/200 | 78/78 | 0/0 | 0/0 | 78/0 | `sjtu_pytorch:78` | 73.4/595.1 |
| `pytorch-triton-xpu` | 200/200 | 58/58 | 0/0 | 0/0 | 58/0 | `sjtu_pytorch:58` | 28.5/598.1 |
| `requests` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 9.1/595.3 |
| `setuptools` | 200/200 | 4/4 | 0/0 | 0/0 | 4/0 | `sjtu_pytorch:4` | 9.0/613.8 |
| `spmd-types` | 200/200 | 21/21 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:21` | 41.5/591.5 |
| `sympy` | 200/200 | 126/126 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:126` | 8.6/594.2 |
| `tbb` | 200/200 | 94/94 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:94` | 44.0/602.3 |
| `tcmlib` | 200/200 | 8/8 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:8` | 26.0/589.2 |
| `torch` | 200/200 | 1287/1287 | 0/0 | 0/0 | 1291/0 | `sjtu_pytorch:1291` | 7.4/630.9 |
| `torch-cuda80` | 200/200 | 4/4 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:4` | 42.1/583.7 |
| `torch-model-archiver` | 200/200 | 2/2 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:2` | 36.2/588.4 |
| `torch-tb-profiler` | 200/200 | 1/1 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:1` | 34.6/625.0 |
| `torchao` | 200/200 | 49/49 | 0/0 | 0/0 | 49/0 | `sjtu_pytorch:49` | 11.1/592.7 |
| `torchaudio` | 200/200 | 830/830 | 0/0 | 0/0 | 834/0 | `sjtu_pytorch:834` | 11.6/611.4 |
| `torchcodec` | 200/200 | 309/309 | 0/0 | 0/0 | 309/0 | `sjtu_pytorch:309` | 10.7/601.1 |
| `torchcsprng` | 200/200 | 69/69 | 0/0 | 0/0 | 69/0 | `sjtu_pytorch:69` | 39.2/586.5 |
| `torchdata` | 200/200 | 96/96 | 0/0 | 0/0 | 100/0 | `sjtu_pytorch:100` | 78.4/588.4 |
| `torchdistx` | 200/200 | 7/7 | 0/0 | 0/0 | 7/0 | `sjtu_pytorch:7` | 35.5/593.0 |
| `torchmetrics` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 17.8/599.9 |
| `torchrec` | 200/200 | 19/19 | 0/0 | 0/0 | 19/0 | `sjtu_pytorch:19` | 46.6/597.3 |
| `torchrec-cpu` | 200/200 | 6/6 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:6` | 29.8/594.1 |
| `torchserve` | 200/200 | 2/2 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:2` | 30.2/575.2 |
| `torchtext` | 200/200 | 427/427 | 0/0 | 0/0 | 439/0 | `sjtu_pytorch:439` | 33.8/592.3 |
| `torchtune` | 200/200 | 9/9 | 0/0 | 0/0 | 9/0 | `sjtu_pytorch:9` | 32.3/609.7 |
| `torchvision` | 200/200 | 1045/1045 | 0/0 | 0/0 | 1049/0 | `sjtu_pytorch:1049` | 7.3/612.2 |
| `tqdm` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 11.6/585.2 |
| `triton` | 200/200 | 188/188 | 0/0 | 0/0 | 188/0 | `sjtu_pytorch:188` | 8.0/600.5 |
| `triton-rocm` | 200/200 | 34/34 | 0/0 | 0/0 | 34/0 | `sjtu_pytorch:34` | 48.3/577.0 |
| `triton-xpu` | 200/200 | 94/94 | 0/0 | 0/0 | 94/0 | `sjtu_pytorch:94` | 45.8/591.3 |
| `typing-extensions` | 200/200 | 116/116 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:116` | 6.0/597.3 |
| `typing-inspect` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 4.6/587.8 |
| `umf` | 200/200 | 12/12 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:12` | 8.6/591.2 |
| `urllib3` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 4.4/588.6 |
| `xformers` | 200/200 | 12/12 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:12` | 36.3/594.7 |
| `zipp` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 6.7/576.9 |

</details>
