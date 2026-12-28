#!/usr/bin/env bash
# Serialize heavy jobs across Git worktrees on the same host.
set -euo pipefail
cd "$(dirname "$0")/.."
lock=$(git rev-parse --git-common-dir)/math-compute.lock
case "${1:-}" in
  lean) task=(scripts/verify_lean.sh) ;;
  cache) task=(python3 scripts/cache_lean.py) ;;
  erdos) task=(scripts/check_erdos.sh) ;;
  *) echo 'Usage: scripts/compute.sh cache|lean|erdos' >&2; exit 2 ;;
esac
exec flock "$lock" nice -n 19 ionice -c3 "${task[@]}"
