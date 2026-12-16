# 最近一次全量动态比对明细

- **执行时间（UTC+8）**：`2026-12-16 23:21:15`
- **触发原因**：`official_changed:36_events`
- **总耗时**：`23.92s`
- **内容一致性**：⚠️ 发现差异

## 核心指标对比

| 维度 | 官方源 | 交大镜像源 | 差异 |
| :--- | ---: | ---: | ---: |
| 根索引包总数（动态） | 113 | 113 | 缺 0 / 多 0 |
| 文件链接总数 | 16410 | 16374 | -36 |
| 唯一文件总数 | 16377 | 16341 | -36 |
| `data-core-metadata` 数 | 10020 | 9984 | 异常 0 |
| `data-upload-time` 数 | 5316 | 0 | 缺失 59 个包 |
| 响应延迟 P50 / P95 (ms) | 20.2 / 67.4 | 347.3 / 791.0 | — |

## 下载路由分布（按链接条数）

- **官方源**：`{'pytorch_whl': 1264, 'pytorch_r2': 4082, 'pypi_official': 9513, 'nvidia_com': 1551}`
- **交大源**：`{'sjtu_pytorch': 5310, 'sjtu_pypi': 9513, 'nvidia_cn': 1551}`

## 文件集合差异明细

| 包名 | 官方唯一文件 | 交大唯一文件 | 交大缺失文件 | 交大多余文件 |
| :--- | ---: | ---: | :--- | :--- |
| `torch` | 1287 | 1251 | `torch-2.16.0+cpu-cp311-cp311-linux_s390x.whl`, `torch-2.16.0+cpu-cp311-cp311-manylinux_2_28_aarch64.whl`, `torch-2.16.0+cpu-cp311-cp311-manylinux_2_28_x86_64.whl`, `torch-2.16.0+cpu-cp311-cp311-win_amd64.whl`, `torch-2.16.0+cpu-cp311-cp311-win_arm64.whl`, `torch-2.16.0+cpu-cp312-cp312-linux_s390x.whl`, `torch-2.16.0+cpu-cp312-cp312-manylinux_2_28_aarch64.whl`, `torch-2.16.0+cpu-cp312-cp312-manylinux_2_28_x86_64.whl`, `torch-2.16.0+cpu-cp312-cp312-win_amd64.whl`, `torch-2.16.0+cpu-cp312-cp312-win_arm64.whl` 等共 36 个 | — |

## 全部 113 个包逐包比对归档

<details>
<summary>点击展开全部 113 个包逐包明细（文件数、差异数、路由与响应耗时）</summary>

| 包名 | 官方/交大状态 | 唯一文件 (官/交) | 缺/多文件 | SHA/Meta 差异 | `upload-time` (官/交) | 交大路由 | 耗时 ms (官/交) |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| `certifi` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 17.1/353.9 |
| `charset-normalizer` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 17.6/521.7 |
| `cmake` | 200/200 | 3/3 | 0/0 | 0/0 | 3/0 | `sjtu_pytorch:3` | 18.2/356.2 |
| `colorama` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 39.4/331.3 |
| `cuda-bindings` | 200/200 | 29/29 | 0/0 | 0/0 | 29/0 | `sjtu_pytorch:29` | 40.9/409.0 |
| `cuda-pathfinder` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 39.8/333.6 |
| `cuda-python` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 76.9/341.6 |
| `dpcpp-cpp-rt` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 53.2/353.5 |
| `executorch` | 200/200 | 210/210 | 0/0 | 0/0 | 210/0 | `sjtu_pytorch:210` | 47.9/929.8 |
| `fbgemm-gpu` | 200/200 | 199/199 | 0/0 | 0/0 | 204/0 | `sjtu_pytorch:204` | 48.2/1017.2 |
| `filelock` | 200/200 | 253/253 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:253` | 30.3/1018.4 |
| `fsspec` | 200/200 | 181/181 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:181` | 38.4/530.4 |
| `idna` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 30.8/336.8 |
| `impi-rt` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 73.0/342.3 |
| `importlib-metadata` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 29.6/340.8 |
| `intel-cmplr-lib-rt` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 62.2/336.6 |
| `intel-cmplr-lib-ur` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 56.1/348.2 |
| `intel-cmplr-lic-rt` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 57.9/506.4 |
| `intel-opencl-rt` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 57.6/351.9 |
| `intel-openmp` | 200/200 | 3/3 | 0/0 | 0/0 | 3/0 | `sjtu_pytorch:3` | 62.5/336.2 |
| `intel-pti` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 84.3/351.1 |
| `intel-sycl-rt` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 53.6/335.1 |
| `iopath` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 28.6/328.7 |
| `jinja2` | 200/200 | 4/4 | 0/0 | 0/0 | 4/0 | `sjtu_pytorch:4` | 27.7/504.1 |
| `lightning-utilities` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 35.3/330.3 |
| `lit` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 15.2/371.1 |
| `markupsafe` | 200/200 | 141/141 | 0/0 | 0/0 | 141/0 | `sjtu_pytorch:141` | 16.1/384.0 |
| `mkl` | 200/200 | 102/102 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:102` | 16.5/356.2 |
| `mpmath` | 200/200 | 86/86 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:86` | 15.5/369.7 |
| `mypy-extensions` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 12.0/320.7 |
| `networkx` | 200/200 | 256/256 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:256` | 13.1/354.5 |
| `numpy` | 200/200 | 4298/4298 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:4298` | 44.0/1238.6 |
| `nvidia-cublas` | 200/200 | 62/62 | 0/0 | 0/0 | 0/0 | `nvidia_cn:62` | 51.1/1045.0 |
| `nvidia-cublas-cu12` | 200/200 | 62/62 | 0/0 | 0/0 | 0/0 | `nvidia_cn:62` | 39.2/876.0 |
| `nvidia-cuda-cccl` | 200/200 | 39/39 | 0/0 | 0/0 | 0/0 | `nvidia_cn:39` | 75.8/339.7 |
| `nvidia-cuda-cccl-cu12` | 200/200 | 54/54 | 0/0 | 0/0 | 0/0 | `nvidia_cn:54` | 36.7/339.4 |
| `nvidia-cuda-cupti` | 200/200 | 39/39 | 0/0 | 0/0 | 0/0 | `nvidia_cn:39` | 53.2/319.7 |
| `nvidia-cuda-cupti-cu12` | 200/200 | 55/55 | 0/0 | 0/0 | 0/0 | `nvidia_cn:55` | 32.0/342.2 |
| `nvidia-cuda-nvrtc` | 200/200 | 45/45 | 0/0 | 0/0 | 0/0 | `nvidia_cn:45` | 63.8/343.3 |
| `nvidia-cuda-nvrtc-cu12` | 200/200 | 58/58 | 0/0 | 0/0 | 0/0 | `nvidia_cn:58` | 30.1/436.4 |
| `nvidia-cuda-runtime` | 200/200 | 44/44 | 0/0 | 0/0 | 0/0 | `nvidia_cn:44` | 64.7/351.5 |
| `nvidia-cuda-runtime-cu12` | 200/200 | 55/55 | 0/0 | 0/0 | 0/0 | `nvidia_cn:55` | 29.3/354.9 |
| `nvidia-cudnn-cu11` | 200/200 | 2/2 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:2` | 53.3/343.1 |
| `nvidia-cudnn-cu12` | 200/200 | 174/174 | 0/0 | 0/0 | 0/0 | `nvidia_cn:173, sjtu_pytorch:1` | 17.2/396.9 |
| `nvidia-cudnn-cu13` | 200/200 | 110/110 | 0/0 | 0/0 | 0/0 | `nvidia_cn:110` | 16.5/348.5 |
| `nvidia-cufft` | 200/200 | 45/45 | 0/0 | 0/0 | 0/0 | `nvidia_cn:45` | 14.4/344.8 |
| `nvidia-cufft-cu12` | 200/200 | 55/55 | 0/0 | 0/0 | 0/0 | `nvidia_cn:55` | 15.0/338.3 |
| `nvidia-cufile` | 200/200 | 22/22 | 0/0 | 0/0 | 0/0 | `nvidia_cn:22` | 22.4/552.9 |
| `nvidia-cufile-cu12` | 200/200 | 10/10 | 0/0 | 0/0 | 0/0 | `nvidia_cn:10` | 18.2/360.9 |
| `nvidia-curand` | 200/200 | 42/42 | 0/0 | 0/0 | 0/0 | `nvidia_cn:42` | 19.7/357.3 |
| `nvidia-curand-cu12` | 200/200 | 54/54 | 0/0 | 0/0 | 0/0 | `nvidia_cn:54` | 16.3/364.7 |
| `nvidia-cusolver` | 200/200 | 52/52 | 0/0 | 0/0 | 0/0 | `nvidia_cn:52` | 17.2/350.4 |
| `nvidia-cusolver-cu12` | 200/200 | 55/55 | 0/0 | 0/0 | 0/0 | `nvidia_cn:55` | 17.1/354.1 |
| `nvidia-cusparse` | 200/200 | 49/49 | 0/0 | 0/0 | 0/0 | `nvidia_cn:49` | 17.2/338.9 |
| `nvidia-cusparse-cu12` | 200/200 | 55/55 | 0/0 | 0/0 | 0/0 | `nvidia_cn:55` | 16.5/337.5 |
| `nvidia-cusparselt-cu12` | 200/200 | 18/18 | 0/0 | 0/0 | 0/0 | `nvidia_cn:18` | 13.5/347.2 |
| `nvidia-cusparselt-cu13` | 200/200 | 18/18 | 0/0 | 0/0 | 0/0 | `nvidia_cn:18` | 20.5/340.7 |
| `nvidia-nccl-cu12` | 200/200 | 51/51 | 0/0 | 0/0 | 0/0 | `nvidia_cn:51` | 20.2/348.1 |
| `nvidia-nccl-cu13` | 200/200 | 26/26 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:26` | 15.0/330.3 |
| `nvidia-nvjitlink` | 200/200 | 36/36 | 0/0 | 0/0 | 0/0 | `nvidia_cn:36` | 20.2/365.0 |
| `nvidia-nvjitlink-cu12` | 200/200 | 56/56 | 0/0 | 0/0 | 0/0 | `nvidia_cn:56` | 21.5/426.7 |
| `nvidia-nvshmem-cu12` | 200/200 | 24/24 | 0/0 | 0/0 | 0/0 | `nvidia_cn:24` | 15.5/398.7 |
| `nvidia-nvshmem-cu13` | 200/200 | 18/18 | 0/0 | 0/0 | 0/0 | `nvidia_cn:18` | 19.5/500.5 |
| `nvidia-nvtx` | 200/200 | 40/40 | 0/0 | 0/0 | 0/0 | `nvidia_cn:40` | 19.9/341.1 |
| `nvidia-nvtx-cu12` | 200/200 | 55/55 | 0/0 | 0/0 | 0/0 | `nvidia_cn:55` | 19.0/338.7 |
| `oneccl` | 200/200 | 11/11 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:11` | 16.7/327.7 |
| `oneccl-devel` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 59.2/338.5 |
| `onemkl-sycl-blas` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 63.8/340.3 |
| `onemkl-sycl-dft` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 52.1/330.6 |
| `onemkl-sycl-lapack` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 61.4/329.5 |
| `onemkl-sycl-rng` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 66.0/345.5 |
| `onemkl-sycl-sparse` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 62.6/351.0 |
| `packaging` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 15.0/352.0 |
| `pillow` | 200/200 | 3910/3910 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:3910` | 27.4/574.4 |
| `portalocker` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 23.1/386.9 |
| `pyelftools` | 200/200 | 21/21 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:21` | 29.0/349.6 |
| `pyre-extensions` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 23.0/374.5 |
| `pytorch-triton` | 200/200 | 50/50 | 0/0 | 0/0 | 50/0 | `sjtu_pytorch:50` | 23.3/356.5 |
| `pytorch-triton-rocm` | 200/200 | 78/78 | 0/0 | 0/0 | 78/0 | `sjtu_pytorch:78` | 15.4/335.8 |
| `pytorch-triton-xpu` | 200/200 | 58/58 | 0/0 | 0/0 | 58/0 | `sjtu_pytorch:58` | 15.3/337.0 |
| `requests` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 13.9/346.7 |
| `setuptools` | 200/200 | 4/4 | 0/0 | 0/0 | 4/0 | `sjtu_pytorch:4` | 13.7/345.8 |
| `spmd-types` | 200/200 | 19/19 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:19` | 15.8/335.5 |
| `sympy` | 200/200 | 120/120 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:120` | 12.8/346.5 |
| `tbb` | 200/200 | 94/94 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:94` | 14.9/734.3 |
| `tcmlib` | 200/200 | 8/8 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:8` | 15.4/552.1 |
| `torch` | 200/200 | 1287/1251 | 36/0 | 0/0 | 1291/0 | `sjtu_pytorch:1255` | 20.1/401.3 |
| `torch-cuda80` | 200/200 | 4/4 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:4` | 48.0/291.1 |
| `torch-model-archiver` | 200/200 | 2/2 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:2` | 59.0/308.7 |
| `torch-tb-profiler` | 200/200 | 1/1 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:1` | 122.6/317.5 |
| `torchao` | 200/200 | 49/49 | 0/0 | 0/0 | 49/0 | `sjtu_pytorch:49` | 17.3/311.0 |
| `torchaudio` | 200/200 | 830/830 | 0/0 | 0/0 | 834/0 | `sjtu_pytorch:834` | 20.0/371.3 |
| `torchcodec` | 200/200 | 309/309 | 0/0 | 0/0 | 309/0 | `sjtu_pytorch:309` | 18.9/344.0 |
| `torchcsprng` | 200/200 | 69/69 | 0/0 | 0/0 | 69/0 | `sjtu_pytorch:69` | 13.6/348.9 |
| `torchdata` | 200/200 | 96/96 | 0/0 | 0/0 | 100/0 | `sjtu_pytorch:100` | 14.5/350.8 |
| `torchdistx` | 200/200 | 7/7 | 0/0 | 0/0 | 7/0 | `sjtu_pytorch:7` | 20.3/334.4 |
| `torchmetrics` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 16.2/320.7 |
| `torchrec` | 200/200 | 19/19 | 0/0 | 0/0 | 19/0 | `sjtu_pytorch:19` | 14.0/501.1 |
| `torchrec-cpu` | 200/200 | 6/6 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:6` | 55.3/345.2 |
| `torchserve` | 200/200 | 2/2 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:2` | 69.5/312.0 |
| `torchtext` | 200/200 | 427/427 | 0/0 | 0/0 | 439/0 | `sjtu_pytorch:439` | 17.4/359.3 |
| `torchtune` | 200/200 | 9/9 | 0/0 | 0/0 | 9/0 | `sjtu_pytorch:9` | 17.5/328.8 |
| `torchvision` | 200/200 | 1045/1045 | 0/0 | 0/0 | 1049/0 | `sjtu_pytorch:1049` | 16.1/347.3 |
| `tqdm` | 200/200 | 2/2 | 0/0 | 0/0 | 2/0 | `sjtu_pytorch:2` | 12.6/331.9 |
| `triton` | 200/200 | 188/188 | 0/0 | 0/0 | 188/0 | `sjtu_pytorch:188` | 15.1/356.6 |
| `triton-rocm` | 200/200 | 34/34 | 0/0 | 0/0 | 34/0 | `sjtu_pytorch:34` | 14.4/332.6 |
| `triton-xpu` | 200/200 | 86/86 | 0/0 | 0/0 | 86/0 | `sjtu_pytorch:86` | 13.7/356.2 |
| `typing-extensions` | 200/200 | 116/116 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:116` | 14.5/330.4 |
| `typing-inspect` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 13.8/338.5 |
| `umf` | 200/200 | 12/12 | 0/0 | 0/0 | 0/0 | `sjtu_pypi:12` | 13.6/331.6 |
| `urllib3` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 12.5/340.5 |
| `xformers` | 200/200 | 12/12 | 0/0 | 0/0 | 0/0 | `sjtu_pytorch:12` | 47.9/387.5 |
| `zipp` | 200/200 | 1/1 | 0/0 | 0/0 | 1/0 | `sjtu_pytorch:1` | 28.0/328.7 |

</details>
