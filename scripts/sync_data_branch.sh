#!/usr/bin/env bash
set -euo pipefail

# Helper to checkout / push the dedicated orphan 'data' branch inside a subdir (default: monitor_data).
# Usage:
#   bash scripts/sync_data_branch.sh pull <dir>
#   bash scripts/sync_data_branch.sh push <dir> "<commit message>"

ACTION="${1:-}"
DATA_DIR="${2:-monitor_data}"
COMMIT_MSG="${3:-chore(data): update monitor state}"
BRANCH="data"

if [[ -z "${ACTION}" ]]; then
  echo "Usage: $0 <pull|push> [data_dir] [commit_message]" >&2
  exit 2
fi

if [[ -n "${GITHUB_TOKEN:-}" && -n "${GITHUB_REPOSITORY:-}" ]]; then
  REPO_URL="https://x-access-token:${GITHUB_TOKEN}@github.com/${GITHUB_REPOSITORY}.git"
else
  REPO_URL="$(git config --get remote.origin.url)"
fi

if [[ "${ACTION}" == "pull" ]]; then
  rm -rf "${DATA_DIR}"
  if git ls-remote --exit-code --heads "${REPO_URL}" "${BRANCH}" >/dev/null 2>&1; then
    git clone --branch "${BRANCH}" --single-branch --depth 20 "${REPO_URL}" "${DATA_DIR}"
  else
    mkdir -p "${DATA_DIR}"
    git -C "${DATA_DIR}" init -b "${BRANCH}"
    git -C "${DATA_DIR}" remote add origin "${REPO_URL}"
    mkdir -p "${DATA_DIR}/state" "${DATA_DIR}/inbox" "${DATA_DIR}/data" "${DATA_DIR}/reports"
    cat > "${DATA_DIR}/README.md" <<'EOF'
# Monitor Data Branch

This orphan branch stores runtime snapshots, sync-lag event logs, and auto-generated Markdown reports:

- `reports/summary.md` — Dynamic sync & replaceability assessment report
- `reports/latest_diff.md` — Most recent full dynamic comparison details
- `state/official_snapshot.json` — Official index baseline (owned by Step 1)
- `state/pending_sync.json` — Active high-frequency tracking queue (owned by Step 2)
- `inbox/` — Step 1 -> Step 2 handoff queue
- `data/*.jsonl` — Append-only historical logs
EOF
  fi
  git -C "${DATA_DIR}" config user.name "github-actions[bot]"
  git -C "${DATA_DIR}" config user.email "41898282+github-actions[bot]@users.noreply.github.com"
  exit 0
fi

if [[ "${ACTION}" == "push" ]]; then
  git -C "${DATA_DIR}" add -A
  if git -C "${DATA_DIR}" diff --cached --quiet; then
    echo "No data changes to commit."
    exit 0
  fi
  git -C "${DATA_DIR}" commit -m "${COMMIT_MSG}"

  for attempt in 1 2 3 4 5; do
    if git -C "${DATA_DIR}" push -u origin "${BRANCH}"; then
      echo "Pushed ${BRANCH} branch successfully on attempt ${attempt}."
      exit 0
    fi
    echo "Push failed on attempt ${attempt}; fetching and rebasing onto origin/${BRANCH}..."
    git -C "${DATA_DIR}" fetch origin "${BRANCH}"
    git -C "${DATA_DIR}" rebase "origin/${BRANCH}"
    sleep $((attempt * 2))
  done

  echo "Failed to push ${BRANCH} branch after 5 attempts." >&2
  exit 1
fi

echo "Unknown action: ${ACTION}" >&2
exit 2
