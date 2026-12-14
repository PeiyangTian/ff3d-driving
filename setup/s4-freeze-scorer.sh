#!/usr/bin/env bash
# Snapshot committed scoring code into S4's private run record.
# Usage: bash setup/s4-freeze-scorer.sh <commit> [source-checkout, default wt/s1]
set -euo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
SCORER_SOURCE=${2:-$P/wt/s1}
SHA=$(git -C "$SCORER_SOURCE" rev-parse "$1^{commit}")
DEST=$P/runs/s4/scorer-$SHA
mkdir -p "$DEST/datasets" "$DEST/eval"
for path in datasets/nuscenes_io.py eval/localization.py eval/metrics.py eval/gt_filter.py; do
    git -C "$SCORER_SOURCE" show "$SHA:$path" > "$DEST/$path"
done
printf '%s\n' "$SHA" > "$DEST/REVISION"
sha256sum "$DEST/datasets/nuscenes_io.py" "$DEST/eval/"*.py > "$DEST/SHA256SUMS"
printf '%s\n' "$DEST"
