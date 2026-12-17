#!/bin/bash
# CPU-only S6 continuation. Enable publication after the takeover's other work is committed/merged.
set -uo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
trap 'rc=$?; if [ "$rc" -ne 0 ]; then printf "\nTransfer watcher stopped with exit %s at %s; inspect logs/watch_kitti_transfer.log and the latest transfer_attempt log.\n" "$rc" "$(date -Is)" >> "$P/runs/s6/BLOCKED.md"; fi' EXIT
cd "$P/wt/s6" || exit 1
source "$P/envs/activate_ff3d.sh"
export FF3D_OUTPUT_SET=kitti CUDA_VISIBLE_DEVICES=
unset FF3D_CLIPS FF3D_SHARD FF3D_SHARDS
for i in $(seq 1 192); do
  f=$(find "$P/runs/s2/params" -maxdepth 1 -name 'depth*traincal*.json' -type f | sort | tail -1)
  if [ -z "$f" ] || [ ! -f "$P/runs/s6/ALLOW_TRANSFER_PUBLISH" ] || [ -f "$P/runs/s6/MERGE_REQUEST" ]; then
    sleep 900; continue
  fi
  h1=$(sha256sum "$f" | cut -d' ' -f1)
  if [ -f "$P/runs/s6/PUBLISHED_$h1.json" ]; then sleep 900; continue; fi
  if [ "$(git branch --show-current)" != s/s6 ] || [ -n "$(git status --porcelain)" ]; then
    printf '\n- %s Transfer publication deferred: S6 checkout is not clean/on s/s6.\n' "$(date -Is)" >> "$P/runs/s6/STATUS.md"
    sleep 900; continue
  fi
  sleep 60
  h2=$(sha256sum "$f" | cut -d' ' -f1)
  if [ "$h1" != "$h2" ]; then sleep 900; continue; fi
  # Same local bare repository as Windows' yscdsw remote; never contact GitHub/origin.
  if ! git -c merge.stat=false pull -q --no-rebase --no-edit "$P/ff3d.git" final; then
    printf 'Transfer blocked: final could not merge cleanly at %s; inspect S6 checkout and watcher log.\n' "$(date -Is)" > "$P/runs/s6/BLOCKED.md"
    exit 1
  fi
  attempt="$P/runs/s6/logs/transfer_attempt_$(date +%Y%m%dT%H%M%S).log"
  start=$(date +%s)
  if ! .venv/bin/python eval/transfer_kitti.py --params "$f" --record-dir "$P/runs/s6/params" > "$attempt" 2>&1; then
    printf '\n- %s Transfer validation/evaluation failed; retained %s; retry after 15 minutes.\n' "$(date -Is)" "$attempt" >> "$P/runs/s6/STATUS.md"
    sleep 900; continue
  fi
  out=""
  read -r _ _ out < <(grep -E '^(transfer|already) complete ' "$attempt" | tail -1)
  if [ ! -f "$out/COMPLETE.json" ] || ! .venv/bin/python eval/publish_kitti_transfer.py "$out" >> "$attempt" 2>&1; then
    printf '\n- %s Transfer artifacts not published; inspect %s.\n' "$(date -Is)" "$attempt" >> "$P/runs/s6/STATUS.md"
    exit 1
  fi
  git add -- docs/results/s6/README.md docs/results/s6/transfer
  if ! git diff --cached --quiet; then git commit -m 'Report frozen traincal range correction transferred to KITTI' >> "$attempt" 2>&1 || exit 1; fi
  git push -q "$P/ff3d.git" HEAD:s/s6 || exit 1
  export S6_TRANSFER_OUT="$out" S6_TRANSFER_START="$start"
  .venv/bin/python - <<'PY'
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import json,os,subprocess,time
p=Path('/mnt/workspace/users/tianjun/research/cs543')
r=p/'runs/s6'
out=Path(os.environ['S6_TRANSFER_OUT'])
record=json.loads((out/'COMPLETE.json').read_text())
sha=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
now=datetime.now(ZoneInfo('Asia/Shanghai')).isoformat()
headline=Path('docs/results/s6/transfer',record['sha256'],'headline.md').read_text()
n=max([int(f.stem.split('_')[-1]) for f in r.glob('HANDBACK_*.md') if f.stem.split('_')[-1].isdigit()]+[0])+1
text=(f'# S6 hand-back {n}: frozen traincal transfer\n\nTimestamp: {now}. Branch s/s6, commit {sha}.\n\n'
      'Done: verified official-train provenance, froze exact S2 parameter bytes by SHA256, and applied unchanged to KITTI. '
      'No KITTI fitting/selection and no new GPU inference. Earlier KITTI baseline/follow-up outputs are preserved.\n\n'
      +headline+'\n\n'
      f'Outputs: {out}. Run record: {r}. Code/configuration/dependencies are in the versioned evaluation manifest. '
      f'CPU continuation wall time: {int(time.time())-int(os.environ["S6_TRANSFER_START"])} seconds; GPU-hours 0. '
      'GPU share remains released. Existing D1-D13 limits remain; this may be a staged S2 traincal fit, '
      'with exact training scene/clip/point counts above. No missing model curve is inferred. '
      'The three follow-up figures remain the uncorrected comparison.\n')
(r/f'HANDBACK_{n}.md').write_text(text)
(r/'README.md').write_text(Path('docs/results/s6/README.md').read_text())
(r/'MERGE_REQUEST').write_text(sha+'\nS6-only scientific transfer tables/provenance: frozen official-train S2 curves applied unchanged to 903 KITTI clips with paired block intervals; exact train counts are recorded.\nNo new shared-code or adapter changes relative to merged final; updates docs/results/s6/README.md and versioned docs/results/s6/transfer artifacts only.\n')
(r/f'PUBLISHED_{record["sha256"]}.json').write_text(json.dumps(dict(record,commit=sha,handback=n),indent=2))
(r/'BLOCKED.md').write_text(f'Resolved {now}: traincal transfer completed and published on s/s6 at {sha}; HANDBACK_{n}.md and MERGE_REQUEST written.\n')
with (r/'STATUS.md').open('a') as f:f.write(f'\n- {now} Frozen transfer published at {sha}; HANDBACK_{n}.md and MERGE_REQUEST written, parameter SHA256 {record["sha256"]}; CPU only.\n')
PY
  sleep 900
done
printf '\n- %s Transfer watcher reached its 48-hour polling limit; see published versions/BLOCKED.md.\n' "$(date -Is)" >> "$P/runs/s6/STATUS.md"
