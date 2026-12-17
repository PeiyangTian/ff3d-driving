#!/usr/bin/env bash
# Reproduce the first S13 handback using existing, read-only mini caches. No GPU work.
set -euo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
source "$P/envs/activate_ff3d.sh"
ff3d_set mini
export PYTHONPATH="$P/envs/ff3d/lib/python3.11/site-packages${PYTHONPATH:+:$PYTHONPATH}"
export FF3D_SEED=543 PYTHONHASHSEED=543
PY="$P/envs/s13/bin/python"
export S13_VIS_OUT="${S13_VIS_OUT:-$FF3D_ROOT/outputs/s13_visuals/mini_v2}"
V="$S13_VIS_OUT"
cd "$P/wt/s13"
mkdir -p "$P/runs/s13" "$V"
printf '%s CPU-only mini smoke rendering started; caches read-only, no GPU allocated.\n' "$(date -Iseconds)" >> "$P/runs/s13/STATUS.md"
"$UV" pip freeze --python "$PY" > "$P/runs/s13/s13.freeze.txt"
"$P/envs/ff3d/bin/ruff" check viz
"$PY" viz/test_geometry.py
python tests/test_eval.py
python tests/test_lift.py
"$PY" viz/gallery.py mini --smoke --out "$V/gallery" \
  --rows "$FF3D_ROOT/outputs/eval/oracle_gt/rows/g0_regression/vggt_lidar__center_prior.csv" \
  --method 'lidar_oracle/native:center=LiDAR surface' \
  --method 'vggt/lidar:center=VGGT surface' --method 'vggt/lidar:center_prior=VGGT prior'
"$PY" - <<'PY'
import json,os,subprocess,sys
from pathlib import Path
v=Path(os.environ['S13_VIS_OUT'])
s=json.loads((v/'gallery/selection.json').read_text())
ids=list(dict.fromkeys(e['clip_id'] for e in s['entries']))[:3]
methods=['--method','lidar_oracle/native:center=LiDAR surface','--method','vggt/lidar:center=VGGT surface',
         '--method','vggt/lidar:center_prior=VGGT prior']
for i,clip in enumerate(ids,1):
 subprocess.run([sys.executable,'viz/stages.py','mini',clip,'--smoke','--out',str(v/f'stages/stage_{i:02d}'),*methods],check=True)
subprocess.run([sys.executable,'viz/check_coordinates.py','mini',*ids,'--smoke','--audit-all','--out',str(v/'coordinates')],check=True)
(v/'stage_selection.json').write_text(json.dumps(dict(rule='first three distinct clips in deterministic gallery rule order',
 gallery='gallery/selection.json',clip_ids=ids),indent=2)+'\n')
PY
# Metadata-only rule for mini: lexicographically first scene in the dense mini_tracks cache (scene-0061).
"$PY" viz/video.py mini_tracks scene-0061 --smoke --require-complete --out "$V/scene-0061.mp4" \
  --method 'vggt/lidar:center_prior=Single frame' --method 'vggt/lidar+kf:center_prior=S8 causal KF'
printf '%s Rendered mini gallery, three stages, coordinate audit and scene video; awaiting visual inspection.\n' "$(date -Iseconds)" >> "$P/runs/s13/STATUS.md"
