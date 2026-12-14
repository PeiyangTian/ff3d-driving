#!/usr/bin/env bash
# Foreground body for one nohup/tmux S14 run. No environment updates.
set -euo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
mkdir -p "$P/runs/s14"
trap 'rc=$?; if (( rc != 0 )) && [[ ! -e "$P/runs/s14/FAILED_1" ]]; then printf "S14 launcher exit %s; see driver.log\n" "$rc" > "$P/runs/s14/FAILED_1"; fi' EXIT
source "$P/envs/activate_ff3d.sh"
cd "$P/wt/s14"
# The brief GPU smoke may still be finishing its metadata/model load. A kernel
# file lock waits for its exit without status checks or log reads.
flock -x "$P/runs/s14/driver.lock" "$P/envs/ff3d/bin/python" - "$P" <<'PY'
import json
import sys
from pathlib import Path
p = Path(sys.argv[1])
smoke = json.loads((p / "runs/s14/smoke/complete.json").read_text())
assert smoke["smoke_only"] and smoke["step"] == 1, "S14 GPU smoke prerequisite failed"
parity = json.loads((p / "runs/s14/smoke/official_parity.json").read_text())
assert parity["exact"], "Differentiable path must match official inference"
run = p / "runs/s14"
if not (run / "README.md").exists():
    (run / "README.md").write_text(
        "# S14 run record\n\nTraining/inference/tables are unattended; no scientific results yet.\n"
        "Configuration: config.json; exact inherited splits: splits.json; deviations: DEVIATIONS.md.\n"
        "Commands: COMMANDS.md; accounting: attempts.jsonl and gpu_hours.json.\n"
        "Terminal markers: gates/s14_done_1 or runs/s14/FAILED_1.\n")
PY
"$P/envs/ff3d/bin/python" -u training/s14_driver.py
