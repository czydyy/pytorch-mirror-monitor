/**
 * Cloudflare Worker Cron Trigger for czydyy/pytorch-mirror-monitor.
 *
 * Reliably dispatches GitHub Actions `workflow_dispatch` events, bypassing
 * GitHub Actions' best-effort `schedule` queue jitter and new-repo registration lag.
 *
 * Required Worker Secret:
 *   wrangler secret put GITHUB_TOKEN
 * (Fine-grained PAT scoped ONLY to czydyy/pytorch-mirror-monitor with Actions: Read and write)
 */

const GITHUB_API = "https://api.github.com";

async function dispatchWorkflow(env, workflowFile, inputs = {}) {
  const owner = env.GITHUB_OWNER || "czydyy";
  const repo = env.GITHUB_REPO || "pytorch-mirror-monitor";
  const ref = env.GITHUB_REF || "main";
  const url = `${GITHUB_API}/repos/${owner}/${repo}/actions/workflows/${workflowFile}/dispatches`;

  const body = Object.keys(inputs).length > 0 ? { ref, inputs } : { ref };

  const resp = await fetch(url, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${env.GITHUB_TOKEN}`,
      Accept: "application/vnd.github+json",
      "X-GitHub-Api-Version": "2022-11-28",
      "User-Agent": "pytorch-mirror-monitor-cf-cron/1.0",
      "Content-Type": "application/json",
    },
    body: JSON.stringify(body),
  });

  if (!resp.ok) {
    const text = await resp.text();
    throw new Error(`Dispatch ${workflowFile} failed (${resp.status}): ${text}`);
  }
  console.log(`Dispatched ${workflowFile} on ${owner}/${repo}@${ref} (status ${resp.status})`);
}

export default {
  async fetch() {
    return new Response("pytorch-mirror-monitor-cron: ok\n", {
      status: 200,
      headers: { "content-type": "text/plain; charset=utf-8" },
    });
  },

  async scheduled(event, env, ctx) {
    if (!env.GITHUB_TOKEN) {
      throw new Error("Missing GITHUB_TOKEN secret in Cloudflare Worker");
    }

    if (event.cron === "17 2 * * *") {
      // Daily safety-net full comparison at 02:17 UTC (10:17 UTC+8)
      ctx.waitUntil(
        dispatchWorkflow(env, "track-sjtu-sync.yml", {
          trigger_reason: "daily_full_audit",
          skip_full_diff: "false",
        })
      );
      return;
    }

    // Default (*/15 * * * *): Step 1 continuous 30s official watch + SJTU lug cycle collector
    ctx.waitUntil(dispatchWorkflow(env, "watch-official.yml"));
  },
};
