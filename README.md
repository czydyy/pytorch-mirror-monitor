# PyTorch Official CPU vs SJTU Mirror Dynamic Monitor

持续跟踪 **PyTorch 官方 CPU 源**（https://download.pytorch.org/whl/cpu/ ）与 **上海交通大学镜像源**（https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/ ）的**动态变化、同步延迟、同步周期与文件可下载性**，用长期实测数据验证交大镜像源能否 100% 安全替代官方源。

> 📊 **实时评估报告**（运行后自动生成在 `data` 分支）：
> - [综合评估与同步周期报告 (`data/reports/summary.md`)](https://github.com/czydyy/pytorch-mirror-monitor/blob/data/reports/summary.md)
> - [交大索引同步频次实测 (`data/reports/sjtu_sync_cycles.md`)](https://github.com/czydyy/pytorch-mirror-monitor/blob/data/reports/sjtu_sync_cycles.md)
> - [最近一次全量比对明细 (`data/reports/latest_diff.md`)](https://github.com/czydyy/pytorch-mirror-monitor/blob/data/reports/latest_diff.md)
> - ⏱️ **免漏跑外部定时触发指南**：见 [`docs/external-cron-setup.md`](docs/external-cron-setup.md)（支持 cron-job.org / Cloudflare Workers）

---

## 核心设计（两步式 + 动态全量）

### Step 1：官方源 30 秒高频轻探（`.github/workflows/watch-official.yml`）
- **频率**：每 **15 分钟**定时接力（`*/15 * * * *`），每次 Job 内保持 HTTP/2 长连接，以 **每 30 秒一次** 的频率持续探测 14.5 分钟（约 29 轮，单轮 304 复测仅 ~1~2 秒），仅探测官方源、**零负载不打扰交大源**。
- **动态包发现**：绝不写死包数量，每次实时拉取官方根索引作为唯一基准，自动识别官方**新增包 / 删除包**。
- **语义指纹防假触发**：官方页面尾部带有 `<!--TIMESTAMP ...-->`，每次 S3 重建都会刷新 `ETag`；程序先用 `If-None-Match` 跳过未变页面，对变更页面按 `(filename, sha256, core_metadata, requires_python, yanked)` 计算语义指纹，彻底过滤无实质变动的重建。
- **秒级触发交接**：一旦某次 30 秒探测发现真实变更（新包、删包、新文件、删文件、SHA256 / 元数据 / `yanked` 变动），**立刻提前退出循环**、写入 `inbox/*.json` 并秒级触发 Step 2；无变化时跑满 14.5 分钟只写 1 次心跳记录，不刷屏 `data` 分支。

### Step 2：立即全量核对 + 60 秒高频追踪（`.github/workflows/track-sjtu-sync.yml`）
- **动态全量比对**：触发后立刻对 `官方根索引 ∪ 交大根索引` 做一次完整逐文件比对，排除静默漂移并确认除本次变更外其余包是否 0 差异。
- **60 秒高频定向追踪**：仅轮询变更涉及的包（对交大限并发 `3` + 间隔防限流），每 **60 秒**记录 4 个核心时间戳与风险指标：
  - **`T0`（官方发布时间）**：官方 `data-upload-time`（无该字段时取 HTTP `Last-Modified`）
  - **`T1`（本程序检出时间）**：Step 1 首次发现变更的时间
  - **`T2`（交大索引同步时间）**：新包/新文件（且 SHA256 匹配）首次出现在交大索引的时间 → **索引同步延迟 `T2 - T0`**
  - **`T3`（交大文件落盘时间）**：对新 `.whl` 做 `HEAD` 重定向追踪，区分：
    - `cached_sjtu_s3`：`301 → s3.jcloud.sjtu.edu.cn (200)`（真正落盘国内对象存储）
    - `cached_sjtu_local`：`mirror.sjtu.edu.cn (200)`（如 `/pypi-packages`）
    - `external_nvidia_cn`：`pypi.nvidia.cn (200)`（NVIDIA 中国区）
    - `fallback_upstream`：`302` 回源官方（可用但未落盘国内）
    - `broken_404`：**危险断链窗口**（索引已有、文件 404，精确记录持续时长）
- **跨 Job 无缝接力**：单个 Job 最长追踪 3 小时；若遇超长同步周期，未完成队列存盘至 `data` 分支 `state/pending_sync.json`，10 分钟后由 Step 1 自动续跑。
- **每日兜底巡检**：每天 `02:17 UTC`（北京时间 `10:17`）自动跑一次全量比对，防止漏掉交大侧单方面降级或掉包。

---

## 数据分支架构（零冲突设计）

所有运行状态与历史数据保存在独立的孤立分支 `data`，不污染 `main` 代码历史，且两个 Workflow 严格按文件所有权隔离，避免并发 `git push` 冲突：

| 文件路径（`data` 分支） | 写入方 | 用途 |
| :--- | :--- | :--- |
| `state/official_snapshot.json` | Step 1 | 官方全量包基线快照（含 `ETag` 与语义哈希） |
| `state/sjtu_lug_state.json` | Step 1 | 交大 `lug` 同步 Worker 最近状态快照 |
| `inbox/*.json` | Step 1 写 / Step 2 消费 | 变更交接队列 |
| `data/watch_runs.jsonl` | Step 1 | 每轮轻探耗时、304 命中率与变更日志 |
| `data/sjtu_sync_cycles.jsonl` | Step 1 | 交大 `pytorch-wheels` / `pypi-packages` 每次同步完成时间与间隔流水 |
| `reports/sjtu_sync_cycles.md` | Step 1 | 交大索引真实同步频次与失败统计报告（实时更新） |
| `state/pending_sync.json` | Step 2 | 当前正在 60s 追踪中的变更队列 |
| `data/events.jsonl` | Step 2 | 已闭环变更的完整 `T0/T1/T2/T3` 延迟流水 |
| `data/full_diffs.jsonl` | Step 2 | 历次全量双源比对汇总流水（精简索引） |
| `data/daily/YYYY-MM-DD.json` | Step 2 | **每日兜底全量巡检永久归档**（含全部包逐包文件数、差异、路由与耗时明细） |
| `data/history/*.json` | Step 2 | 变更触发 / 手动触发的全量比对完整 JSON 归档 |
| `data/availability.jsonl` | Step 2 | 交大高频轮询健康与响应耗时日志 |
| `reports/summary.md` | Step 2 | 自动更新的同步周期与可替换性评估报告（含历史归档直达链接） |
| `reports/latest_diff.md` | Step 2 | 最近一次全量动态比对明细（含全部包逐包明细折叠表） |
| `reports/daily/YYYY-MM-DD.md` | Step 2 | **每日兜底全量巡检永久 Markdown 日报**（永不覆盖） |
| `reports/history/*.md` | Step 2 | 变更触发 / 手动触发的全量比对 Markdown 归档 |

---

## 本地安装与运行

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Linux / macOS:
# source .venv/bin/activate

pip install -e ".[dev]"

# 运行单元测试
pytest -v

# Step 1：动态探测官方源变化（首次运行建立基线快照）
mirror-monitor --data-dir monitor_data watch

# 单独运行一次全量动态比对并生成报告
mirror-monitor --data-dir monitor_data full-diff

# Step 2：运行全量比对 + 60 秒高频追踪（本地调试可调小 --max-duration）
mirror-monitor --data-dir monitor_data track --poll-interval 60 --max-duration 300

# 仅根据已有数据重新渲染 Markdown 报告
mirror-monitor --data-dir monitor_data report
```

### 可选环境变量

| 变量名 | 默认值 | 说明 |
| :--- | :--- | :--- |
| `MONITOR_OFFICIAL_URL` | `https://download.pytorch.org/whl/cpu/` | 官方源地址 |
| `MONITOR_SJTU_URL` | `https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/` | 交大镜像源地址 |
| `MONITOR_OFFICIAL_CONCURRENCY` | `12` | 官方源并发数 |
| `MONITOR_SJTU_CONCURRENCY` | `3` | 交大源并发数（防触发限流） |
| `MONITOR_SJTU_MIN_INTERVAL` | `0.15` | 交大源最小请求间隔（秒） |
| `MONITOR_POLL_INTERVAL_SEC` | `60` | Step 2 高频追踪轮询间隔（秒） |
| `MONITOR_MAX_TRACK_DURATION_SEC` | `10800` | Step 2 单次最长追踪时长（秒，默认 3 小时） |
