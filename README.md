# Monitor Data Branch

This orphan branch stores runtime snapshots, sync-lag event logs, and auto-generated Markdown reports:

- `reports/summary.md` — Dynamic sync & replaceability assessment report
- `reports/latest_diff.md` — Most recent full dynamic comparison details
- `state/official_snapshot.json` — Official index baseline (owned by Step 1)
- `state/pending_sync.json` — Active high-frequency tracking queue (owned by Step 2)
- `inbox/` — Step 1 -> Step 2 handoff queue
- `data/*.jsonl` — Append-only historical logs
