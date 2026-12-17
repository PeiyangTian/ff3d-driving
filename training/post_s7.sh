#!/usr/bin/env bash
# One reporting phase after both final checkpoints are selected on train scenes. No val-based choices.
set -euo pipefail
source /mnt/workspace/users/tianjun/research/cs543/runs/s7/scripts/vars.sh
export PY=$W/.venv/bin/python
cd "$W"
exec 9>"$RUNS/post.lock"
flock -n 9 || exit 75
# Source integration is a control-plane operation. A docs conflict must never gate inference.
git rev-parse HEAD > "$RUNS/post_revision.txt"
exec "$PY" training/budget_s7.py
