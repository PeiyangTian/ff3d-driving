#!/bin/bash
# One CPU-only, resumable driver for the remaining frozen KITTI transfer. No automatic merge request.
set -Eeuo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
R=$P/runs/s6
N=${S6_HANDBACK_N:-3}
MODE=${1:-run}
LOG=${S6_DRIVER_LOG:-$R/logs/remaining_$N.log}
cd "$P/wt/s6"
source "$P/envs/activate_ff3d.sh"
export FF3D_OUTPUT_SET=kitti CUDA_VISIBLE_DEVICES=
unset FF3D_CLIPS FF3D_SHARD FF3D_SHARDS
if [ "$MODE" = --smoke ]; then
  R=$P/runs/s6/driver_smoke
  mkdir -p "$R"
  GATE=$R/DONE
else
  GATE=$P/gates/s6_done_$N
fi
export S6_DRIVER_RECORD="$R" S6_DRIVER_N="$N" S6_DRIVER_GATE="$GATE"
fail() {
  rc=$?
  if [ "$rc" -ne 0 ]; then
    { printf 'S6 driver failed: %s exit=%s\n' "$(date -Is)" "$rc"; tail -80 "$LOG" || true; } > "$R/FAILED_$N"
    printf '# S6 hand-back %s: driver failure\n\nSee %s/FAILED_%s and %s. No scientific success is claimed.\n' "$N" "$R" "$N" "$LOG" > "$R/HANDBACK_$N.md"
    printf '\n- %s Remaining driver failed; %s/FAILED_%s.\n' "$(date -Is)" "$R" "$N" >> "$P/runs/s6/STATUS.md"
  fi
}
trap fail EXIT
test ! -f "$GATE" || exit 0
if [ "$MODE" = --smoke ]; then
  .venv/bin/python - <<'PY'
import json,os
from pathlib import Path
r=Path(os.environ['S6_DRIVER_RECORD'])
clips=json.loads(Path('/mnt/workspace/users/tianjun/research/cs543/root/outputs/kitti/clips.json').read_text())
(r/'clip.json').write_text(json.dumps(clips[:1]))
PY
  .venv/bin/python eval/depth_kitti.py vggt --fits static --clips "$R/clip.json" --n-boot 10 --out "$R/eval"
  printf 'Synthetic/development orchestration smoke only: one cached KITTI clip; not a scientific result.\n' > "$R/headline.md"
  out=$R/eval
else
  # Finish any already-running child of the retired S6 watchers before reusing its versioned outputs.
  for file in "$R"/legacy_children_*.txt; do
    [ -f "$file" ] || continue
    for pid in $(cat "$file"); do
      while ps -p "$pid" -o args= | grep -Eq 'transfer_kitti.py|depth_kitti.py'; do sleep 60; done
    done
  done
  # S2's done marker avoids silently finishing on only the first staged parameter-file revision.
  deadline=$(( $(date +%s) + 172800 ))
  printf '%s Waiting for S2 done marker and stable official-train parameters; timeout in 48 hours.\n' "$(date -Is)"
  while :; do
    test "$(date +%s)" -lt "$deadline" || { echo 'Timed out waiting for the S2 input gates'; exit 1; }
    f=$(find "$P/runs/s2/params" -maxdepth 1 -name 'depth*traincal*.json' -type f | sort | tail -1)
    if [ -n "$f" ] && find "$P/gates" -maxdepth 1 -name 's2_done_*' -type f | grep -q .; then
      h1=$(sha256sum "$f" | cut -d' ' -f1)
      sleep 60
      h2=$(sha256sum "$f" | cut -d' ' -f1)
      [ "$h1" != "$h2" ] || break
    fi
    sleep 900
  done
  test "$(git branch --show-current)" = s/s6
  test -z "$(git status --porcelain)"
  git -c merge.stat=false pull -q --no-rebase --no-edit "$P/ff3d.git" final
  attempt=$R/logs/remaining_transfer_$N.log
  .venv/bin/python eval/transfer_kitti.py --params "$f" --record-dir "$R/params" > "$attempt" 2>&1 || { tail -80 "$attempt"; exit 1; }
  out=""
  read -r _ _ out < <(grep -E '^(transfer|already) complete ' "$attempt" | tail -1)
  test -f "$out/COMPLETE.json"
  docs=$R/unattended_docs_$N
  mkdir -p "$docs"
  cp docs/results/s6/README.md "$docs/README.md"
  .venv/bin/python eval/publish_kitti_transfer.py "$out" --docs "$docs"
  digest=$(basename "$out")
  cp "$docs/transfer/$digest/headline.md" "$R/headline_$N.md"
fi
export S6_DRIVER_OUT="$out" S6_DRIVER_MODE="$MODE"
.venv/bin/python - <<'PY'
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import os,subprocess
r=Path(os.environ['S6_DRIVER_RECORD']); n=os.environ['S6_DRIVER_N']
smoke=os.environ['S6_DRIVER_MODE']=='--smoke'
headline=(r/('headline.md' if smoke else f'headline_{n}.md')).read_text()
sha=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
now=datetime.now(ZoneInfo('Asia/Shanghai')).isoformat()
body=(f'# S6 hand-back {n}: '+('driver smoke' if smoke else 'frozen KITTI transfer ready for review')+
      f'\n\nTimestamp {now}; code {sha}; branch s/s6; GPU-hours 0.\n\n'+headline+
      f'\n\nOutputs: {os.environ["S6_DRIVER_OUT"]}. Configuration, dependency versions, seed, clean/dirty state and parameter hash are recorded in the evaluation manifest.\n'
      'Pending judgement: inspect measured domain-transfer results and their scene/scale limits, then write the summary and file MERGE_REQUEST only after the integrator wakes S6. '
      'No automatic result commit, GitHub push or merge request was made. Existing D1-D13 limits remain; no KITTI fitting/selection.\n')
(r/f'HANDBACK_{n}.md').write_text(body)
failed=r/f'FAILED_{n}'
if failed.exists():
    failed.rename(r/f'FAILED_{n}.recovered_{datetime.now().strftime("%Y%m%dT%H%M%S")}')
Path(os.environ['S6_DRIVER_GATE']).write_text(f'{now}\n{r}/HANDBACK_{n}.md\n{os.environ["S6_DRIVER_OUT"]}\nJudgement/review pending; wake S6.\n')
with Path('/mnt/workspace/users/tianjun/research/cs543/runs/s6/STATUS.md').open('a') as f:
    f.write(f'\n- {now} '+('Driver smoke passed' if smoke else f'Remaining driver done; gates/s6_done_{n} and HANDBACK_{n}.md written; review pending')+'\n')
PY
