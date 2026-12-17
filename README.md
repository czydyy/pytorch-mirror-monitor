# PyTorch Official CPU vs SJTU Mirror Dynamic Monitor

持续跟踪 **PyTorch 官方 CPU 源**（https://download.pytorch.org/whl/cpu/ ）与 **上海交通大学镜像源**（https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/ ）的**动态变化、同步延迟、交大真实同步周期、全天候 SLA 与文件落盘情况**，用长期实测数据验证交大镜像源能否 100% 安全替代官方源。

> 📊 **实时在线报告（`data` 分支自动更新）**：
> - [总决策看板：综合评估与同步延迟 (`reports/summary.md`)](https://github.com/czydyy/pytorch-mirror-monitor/blob/data/reports/summary.md)
> - [官方变更与交大同步完整台账 (`reports/changes.md`)](https://github.com/czydyy/pytorch-mirror-monitor/blob/data/reports/changes.md)
> - [交大索引同步频次与全天候 SLA (`reports/sjtu_sync_cycles.md`)](https://github.com/czydyy/pytorch-mirror-monitor/blob/data/reports/sjtu_sync_cycles.md)
> - [最近一次全量动态比对明细 (`reports/latest_diff.md`)](https://github.com/czydyy/pytorch-mirror-monitor/blob/data/reports/latest_diff.md)
> - [每日全量兜底永久归档目录 (`reports/daily/`)](https://github.com/czydyy/pytorch-mirror-monitor/tree/data/reports/daily)
> - ⏱️ **纯云端外部定时触发指南**：[`docs/external-cron-setup.md`](docs/external-cron-setup.md)（支持 cron-job.org / Cloudflare Workers）

---

## 一、系统全景架构

```text
┌────────────────────────────────────────────────────────────────────────────┐
│  ① 调度触发层（本机 Windows 任务计划 · 静默无黑框 · 复用本机 gh 凭证）        │
│   • PyTorchMirrorMonitor-Step1-15m      每 15 分钟 + 开机登录               │
│   • PyTorchMirrorMonitor-Step2-DailyAudit 每天 10:17 + 错过开机自动补跑      │
└───────────────┬───────────────────────────────────────────┬────────────────┘
                │ gh workflow run                           │ gh workflow run
                ▼ (watch-official.yml)                      ▼ (track-sjtu-sync.yml)
┌───────────────────────────────────────┐   ┌───────────────────────────────────────────┐
│  ② Step 1：常态哨兵 (每轮 840s = 14m)  │   │  ② Step 2：全量核对 + 60s 高频追踪         │
│  复用 HTTP/2 长连接，同时干 3 件事：    │   │                                           │
│  ├─ 每 30s：动态扫官方全包 (0.2~0.4s)  │   │  阶段 A：动态全量双源比对 (约 25~30s)       │
│  │   └─ 304 跳过 + 语义指纹过滤假变    │   │    • 官方根索引 ∪ 交大根索引 (绝不写死包数) │
│  ├─ 每 60s：采交大 lug 同步状态接口    │   │    • 逐文件核对缺失/多余/SHA256/Meta/Yanked│
│  │   └─ 测 pytorch-wheels 真实周期     │   │    • 交大限并发 3 + 间隔防限流             │
│  └─ 每 5m ：交大 /cpu/ 轻量 SLA 探活  │   │    • 永久归档 daily/ 或 history/           │
│      └─ 测全天候可用率与 P50/P95 延迟  │   │                                           │
│                                       │   │  阶段 B：变更包 60s 定向追踪 (单轮最长 3h)  │
│  ★ 一旦检出官方真实变更：               │──▶│    • 记录 T0→T1→T2→T3 与 404 断链窗口时长  │
│    立刻退出循环 → 写 inbox/ → 秒拉 Step2│   │    • 超 3h 存 pending_sync.json 自动续跑   │
└──────────────────┬────────────────────┘   └─────────────────────┬─────────────────────┘
                   │ Step 1 专属文件                               │ Step 2 专属文件
                   ▼ (零冲突)                                      ▼ (消费旧 inbox/)
┌────────────────────────────────────────────────────────────────────────────┐
│  ③ 数据存储层（GitHub 孤立 data 分支 · 与 main 代码分支完全隔离）             │
└────────────────────────────────────────────────────────────────────────────┘
```

---

## 二、核心采集频率总览

| 采集项 | 频率 | 说明 |
| :--- | :--- | :--- |
| **官方源全包变更探测** | **每 30 秒** | 动态拉取官方根索引 + `If-None-Match` 304；语义指纹自动屏蔽官方每 ~15 分钟 40 个包的 `<!--TIMESTAMP-->` 假刷新 |
| **交大 `lug` 同步频次采集** | **每 1 分钟** | 轮询交大公开状态接口 https://mirror.sjtu.edu.cn/lug/v1/manager/summary ，记录 `pytorch-wheels`、`pypi-packages` 的同步周期与单次运行耗时 |
| **交大 `/pytorch-wheels/cpu/` 常态探活** | **每 5 分钟** | 每天约 288 样本，统计全天候可用率（SLA）与响应延迟波动 |
| **Step 1 轮转接力** | **每 15 分钟** | 单轮循环 `840s`（14 分钟），留约 35s 缓冲，去重兼容 `queued`/`pending`/`waiting` |
| **Step 2 变更后定向高频追踪** | **每 60 秒** | 仅轮询发生变化的包 + 对新 `.whl` / `.whl.metadata` 做 `HEAD` 重定向追踪，直至落盘闭环 |
| **Step 2 每日兜底全量巡检** | **每天 `10:17`** | 即使官方无发版也每日全量核对并永久按日归档（防交大单方面掉包或降级） |

---

## 三、报告阅读与指标说明

### 1. 平时看哪几份报告？
- **[`reports/summary.md`](https://github.com/czydyy/pytorch-mirror-monitor/blob/data/reports/summary.md)**（Step 2 每次运行/每日 10:17 更新）：总决策看板，看**综合替换判定、官方发版同步延迟分布、历史变更闭环明细、历次全量巡检链接**。
- **[`reports/sjtu_sync_cycles.md`](https://github.com/czydyy/pytorch-mirror-monitor/blob/data/reports/sjtu_sync_cycles.md)**（Step 1 每 15 分钟实时更新）：看**交大 5 分钟全天候可用率（SLA）、`pytorch-wheels` 实测同步周期、后台 `ConsecutiveFailures` 连续失败次数**。
- **[`reports/daily/YYYY-MM-DD.md`](https://github.com/czydyy/pytorch-mirror-monitor/tree/data/reports/daily)**：按北京时间日期永久留存的每日全量比对报告（内含全部包逐包明细折叠表，永不覆盖）。

### 2. 关键指标含义
- **P50（中位数）**：所有样本从小到大排序后 50% 位置的值，代表**平时常态水平**。
- **P95（95 分位）**：排序后 95% 位置的值，代表**绝大多数时候（95%）的最坏上限**，用于观察长尾卡顿与抖动。
- **最大（Max）**：极端最坏值，用于评估兜底风险上限。
- **4 个核心时间戳**：
  - **`T0`**：官方发布时间（取官方 `data-upload-time`，无该字段时取 HTTP `Last-Modified`）
  - **`T1`**：Step 1 首次检出官方变更的时间（误差 ≤ 30 秒）
  - **`T2`**：变更在交大索引生效且 SHA256 匹配的时间 → **索引同步延迟 = `T2 - T0`**
  - **`T3`**：交大 `.whl` 实际通过 `HEAD` 落盘国内存储的时间 → **落盘延迟 = `T3 - T2`**
- **文件落盘分类（`HEAD` 重定向链）**：
  - `cached_sjtu_s3`：`301 → s3.jcloud.sjtu.edu.cn (200)`（真正落盘交大云对象存储）
  - `cached_sjtu_local`：`mirror.sjtu.edu.cn (200)`
  - `external_nvidia_cn`：`pypi.nvidia.cn (200)`（31 个 NVIDIA 包走中国区域名）
  - `fallback_upstream`：`302` 回源官方（可用但未落盘国内）
  - `broken_404`：**危险断链窗口**（索引已有、文件 404，精确统计持续时长）

> **测点说明**：GitHub Actions 位于美国机房，因此报告中交大源的响应耗时为**跨洋测点**（约 `0.3~1.2s` 属正常），重点看**趋势是否平稳**而非与国内直连绝对值比较。

### 3. 跑满 1~2 周后如何下“可替换”结论？
重点核对 4 条硬指标：
1. **全天候 SLA 可用率** ≥ 99.5% 且无长时间中断；
2. **交大 `pytorch-wheels` 连续失败次数** 保持 `0`、实测同步周期稳定（首测约 ~4 小时）且在业务可接受窗口内；
3. **SHA256 异常次数** = `0`；
4. **404 断链窗口** = `0`（或持续极短且可接受）。

---

## 四、`data` 分支文件地图（零冲突设计）

两个 Workflow 严格按文件所有权隔离写入，通过 `inbox/` 单向交接，避免并发 `git push` 冲突：

| 文件路径（`data` 分支） | 写入方 | 用途 |
| :--- | :--- | :--- |
| `state/official_snapshot.json` | Step 1 | 官方全量包基线快照（含 `ETag` 与语义哈希 `semantic_hash`） |
| `state/sjtu_lug_state.json` | Step 1 | 交大 `lug` 同步 Worker 最近状态快照 |
| `inbox/*.json` | Step 1 写 / Step 2 消费 | 变更交接队列 |
| `data/watch_runs.jsonl` | Step 1 | 每轮轻探耗时、304 命中率与变更日志 |
| `data/sjtu_sync_cycles.jsonl` | Step 1 | 交大 `pytorch-wheels` / `pypi-packages` 同步完成时间与间隔流水 |
| `data/sjtu_health.jsonl` | Step 1 | 交大 `/pytorch-wheels/cpu/` 每 5 分钟 SLA 探活原始日志 |
| `reports/sjtu_sync_cycles.md` | Step 1 | 交大同步频次与全天候 SLA 实时报告（每 15 分钟更新） |
| `state/pending_sync.json` | Step 2 | 当前正在 60s 追踪中的变更队列 |
| `data/events.jsonl` | Step 2 | 已闭环变更的完整 `T0/T1/T2/T3` 延迟流水 |
| `data/full_diffs.jsonl` | Step 2 | 历次全量双源比对精简汇总流水 |
| `data/daily/YYYY-MM-DD.json` | Step 2 | **每日兜底全量巡检永久 JSON 归档**（含全部包逐包明细） |
| `data/history/*.json` | Step 2 | 变更触发 / 手动触发的全量比对完整 JSON 归档 |
| `data/availability.jsonl` | Step 2 | 变更高频追踪期间的交大可用性日志 |
| `reports/summary.md` | Step 2 | 综合评估与按批次/包聚合的同步总看板（含归档直达链接） |
| `reports/changes.md` | Step 2 | **官方变更与交大同步完整台账**（按批次分节 + 版本号摘要 + 可折叠逐文件明细） |
| `reports/latest_diff.md` | Step 2 | 最近一次全量动态比对明细（含全部包逐包折叠表） |
| `reports/daily/YYYY-MM-DD.md` | Step 2 | **每日兜底全量巡检永久 Markdown 日报**（永不覆盖） |
| `reports/history/*.md` | Step 2 | 变更触发 / 手动触发的全量比对 Markdown 归档 |

---

## 五、本机 Windows 定时任务运维（推荐默认触发方式）

由于 GitHub Actions 新建仓库的 `schedule` 存在较长延迟或丢调度，本项目配套了静默 Windows 计划任务脚本（`scripts/trigger_github_action.ps1` + `scripts/run_hidden.vbs`），复用本机已登录的 `gh`（无明文 Token、无黑框弹窗）。

```powershell
# 查看两条任务状态与下次执行时间
Get-ScheduledTask -TaskName 'PyTorchMirrorMonitor-*' | Format-Table TaskName, State
Get-ScheduledTaskInfo -TaskName 'PyTorchMirrorMonitor-Step1-15m'
Get-ScheduledTaskInfo -TaskName 'PyTorchMirrorMonitor-Step2-DailyAudit'

# 查看本地触发日志
Get-Content C:\project\pytorch-mirror-monitor\logs\scheduler.log -Tail 20

# 暂停 / 恢复 / 彻底删除本机计划任务
Disable-ScheduledTask -TaskName 'PyTorchMirrorMonitor-Step1-15m','PyTorchMirrorMonitor-Step2-DailyAudit'
Enable-ScheduledTask  -TaskName 'PyTorchMirrorMonitor-Step1-15m','PyTorchMirrorMonitor-Step2-DailyAudit'
Unregister-ScheduledTask -TaskName 'PyTorchMirrorMonitor-Step1-15m','PyTorchMirrorMonitor-Step2-DailyAudit' -Confirm:$false
```

*(如需改为 7×24 纯云端不依赖本机开机，按 [`docs/external-cron-setup.md`](docs/external-cron-setup.md) 配置 cron-job.org 或 Cloudflare Workers，或将 `curl` 挂到任意常驻 Linux 服务器 `crontab` 即可。)*

---

## 六、本地开发、测试与 CLI 命令

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Linux / macOS:
# source .venv/bin/activate

pip install -e ".[dev]"

# 运行单元测试（11 个用例）
pytest -v

# Step 1：单次探测官方源（或加 --loop-interval 30 --loop-duration 840 跑连续循环）
mirror-monitor --data-dir monitor_data watch
mirror-monitor --data-dir monitor_data watch --loop-interval 30 --loop-duration 840

# 单独执行一次全量动态比对并生成报告与归档
mirror-monitor --data-dir monitor_data full-diff --trigger-reason daily_full_audit

# Step 2：全量比对 + 60 秒高频追踪
mirror-monitor --data-dir monitor_data track --poll-interval 60 --max-duration 300

# 仅根据已有数据重新渲染 Markdown 报告
mirror-monitor --data-dir monitor_data report
```

### 可选环境变量

| 变量名 | 默认值 | 说明 |
| :--- | :--- | :--- |
| `MONITOR_OFFICIAL_URL` | `https://download.pytorch.org/whl/cpu/` | 官方源地址 |
| `MONITOR_SJTU_URL` | `https://mirror.sjtu.edu.cn/pytorch-wheels/cpu/` | 交大镜像源地址 |
| `MONITOR_SJTU_LUG_URL` | `https://mirror.sjtu.edu.cn/lug/v1/manager/summary` | 交大 `lug` 同步状态接口 |
| `MONITOR_OFFICIAL_CONCURRENCY` | `12` | 官方源并发数 |
| `MONITOR_SJTU_CONCURRENCY` | `3` | 交大源并发数（防触发限流） |
| `MONITOR_SJTU_MIN_INTERVAL` | `0.15` | 交大源最小请求间隔（秒） |
| `MONITOR_SJTU_LUG_POLL_INTERVAL_SEC` | `60` | 交大 `lug` 状态采样间隔（秒） |
| `MONITOR_SJTU_HEALTH_POLL_INTERVAL_SEC` | `300` | 交大 `/cpu/` 常态 SLA 探活间隔（秒） |
| `MONITOR_POLL_INTERVAL_SEC` | `60` | Step 2 高频追踪轮询间隔（秒） |
| `MONITOR_MAX_TRACK_DURATION_SEC` | `10800` | Step 2 单次最长追踪时长（秒，默认 3 小时） |
