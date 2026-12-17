#!/usr/bin/env bash
# One-shot, resumable final rendering. No dependency polling, GPU execution or model fitting.
set -euo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
RUN="$P/runs/s13"
LOG="$RUN/final_driver.log"
exec 9> "$RUN/final_driver.lock"
flock -n 9 || exit 0
trap 'rc=$?; { date -Iseconds; printf "S13 final driver failed, exit=%s\n" "$rc"; tail -30 "$LOG"; } > "$RUN/FAILED_1.tmp"; mv "$RUN/FAILED_1.tmp" "$RUN/FAILED_1"; exit "$rc"' ERR
source "$P/envs/activate_ff3d.sh"
ff3d_set val
export PYTHONPATH="$P/envs/ff3d/lib/python3.11/site-packages${PYTHONPATH:+:$PYTHONPATH}"
export FF3D_SEED=543 PYTHONHASHSEED=543 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
cd "$P/wt/s13"
# Join an already-started one-scene smoke by its process-exit event, without polling.
"$P/envs/s13/bin/python" - <<'EVENT'
from pathlib import Path
import os, select
cwd = Path('/mnt/workspace/users/tianjun/research/cs543/wt/s13')
for proc in Path('/proc').iterdir():
    if not proc.name.isdigit():
        continue
    try:
        argv = (proc / 'cmdline').read_bytes().split(b'\0')
        if b'viz/final_render.py' not in argv or b'--smoke' not in argv or (proc / 'cwd').resolve() != cwd:
            continue
        fd = os.pidfd_open(int(proc.name))
        ready, _, _ = select.select([fd], [], [], 600)
        os.close(fd)
        if not ready:
            raise TimeoutError('One-scene smoke did not exit within ten minutes')
    except (FileNotFoundError, ProcessLookupError):
        pass
EVENT
"$P/envs/s13/bin/python" viz/final_render.py --smoke --out "$FF3D_ROOT/outputs/s13_visuals/final_smoke_1" > "$RUN/final_smoke.log" 2>&1
"$P/envs/s13/bin/python" viz/final_render.py --out "$FF3D_ROOT/outputs/s13_visuals/final" "$@"
printf '%s Rendered final media; awaiting S13 visual review/local delivery.\n' "$(date -Iseconds)" >> "$RUN/STATUS.md"
printf '%s\n' "$FF3D_ROOT/outputs/s13_visuals/final/manifest.json" > "$P/gates/s13_done_1.tmp"
mv "$P/gates/s13_done_1.tmp" "$P/gates/s13_done_1"
