# 外部免费定时触发 GitHub Actions (`workflow_dispatch`) 配置指南

由于 GitHub Actions 自带的 `schedule` 存在新仓库注册延迟（1~24 小时）与高峰期丢调度问题，推荐使用**外部免费定时服务**调用 GitHub `workflow_dispatch` 实时 API，做到 **0 漏跑、秒级准时**。

---

## 第一步：创建最小权限 GitHub Token（Fine-grained PAT）

无论选哪种外部服务，都先创建一个**严格限定单仓库、最小权限**的 Token（即使泄露也不会影响其他仓库或代码）：

1. 打开 https://github.com/settings/personal-access-tokens/new
2. **Token name**：`pytorch-mirror-monitor-dispatch`
3. **Expiration**：按需选择（如 90 天或 1 年）
4. **Repository access**：选 **Only select repositories** → 只勾选 **`czydyy/pytorch-mirror-monitor`**
5. **Permissions → Repository permissions**：
   - **`Actions`**：选 **`Read and write`**（**仅需这 1 项权限**，其他全部保持 `No access`！）
6. 点击 **Generate token**，复制生成的 `github_pat_...` 字符串备用。

---

## 第二步：任选以下两种免费定时服务之一

### 方案 A：cron-job.org（最简单，纯网页点选，1 分钟配完）

1. 注册并登录免费账号：https://cron-job.org/en/
2. 点击 **CREATE CRONJOB**，新建 **任务 1（Step 1：每 15 分钟探测官方源 + 采集交大 `lug` 同步周期）**：
   - **Title**：`PyTorch Monitor - Step 1 (15m)`
   - **URL**：
     ```text
     https://api.github.com/repos/czydyy/pytorch-mirror-monitor/actions/workflows/watch-official.yml/dispatches
     ```
   - **Execution schedule**：选 **Every 15 minutes**（`*/15`）
   - 切到 **ADVANCED** 标签页：
     - **Request method**：`POST`
     - **Headers**（逐行添加以下 5 条）：
       - `Authorization` = `Bearer 你的github_pat_token`
       - `Accept` = `application/vnd.github+json`
       - `X-GitHub-Api-Version` = `2022-11-28`
       - `User-Agent` = `pytorch-mirror-monitor-cron`
       - `Content-Type` = `application/json`
     - **Request body**：
       ```json
       {"ref":"main"}
       ```
   - 点底部的 **TEST RUN**，看到返回 **`204 No Content`** 即代表成功触发！然后点 **CREATE** 保存。

3. 再新建 **任务 2（Step 2：每天北京时间 10:17 全量兜底归档）**：
   - **Title**：`PyTorch Monitor - Step 2 Daily Audit`
   - **URL**：
     ```text
     https://api.github.com/repos/czydyy/pytorch-mirror-monitor/actions/workflows/track-sjtu-sync.yml/dispatches
     ```
   - **Execution schedule**：每天 `10:17`（时区选 `Asia/Shanghai`）
   - **ADVANCED**：
     - **Request method**：`POST`
     - **Headers**：与任务 1 完全相同
     - **Request body**：
       ```json
       {"ref":"main","inputs":{"trigger_reason":"daily_full_audit","skip_full_diff":"false"}}
       ```
   - 点 **TEST RUN** 返回 `204 No Content`，保存即可。

---

### 方案 B：Cloudflare Workers Cron Trigger（免维护、免费额度极高）

仓库已经内置了现成代码：[`deploy/cloudflare-worker/`](../deploy/cloudflare-worker/)。

1. 在本地进入该目录并登录 Cloudflare：
   ```bash
   cd deploy/cloudflare-worker
   npx wrangler login
   ```
2. 写入第一步创建的最小权限 Token 到 Cloudflare Secret：
   ```bash
   npx wrangler secret put GITHUB_TOKEN
   ```
3. 一键部署：
   ```bash
   npx wrangler deploy
   ```
4. 部署完成后，Cloudflare 会自动按 `wrangler.toml` 中的两条 Cron 准时触发：
   - `*/15 * * * *` → 触发 `watch-official.yml`（Step 1）
   - `17 2 * * *` → 触发 `track-sjtu-sync.yml`（Step 2 每日 10:17 全量归档）

---

## 说明：是否需要删掉 workflow 里的 `schedule`？

**不需要删除**。两个 workflow 都配置了 `concurrency`（`cancel-in-progress: false`），就算之后 GitHub 自身的 `schedule` 某天苏醒并偶尔同时触发，也会被并发锁安全排队、绝不会冲突；如果你嫌重复触发，随时可以把 `.github/workflows/*.yml` 里的 `schedule:` 块注释掉。
