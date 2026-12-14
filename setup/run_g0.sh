#!/usr/bin/env bash
# Detached mini regression plus one-clip inference checks for all shared backends.
# Usage: nohup bash setup/run_g0.sh > $P/runs/s1/g0.log 2>&1 < /dev/null &
set -euo pipefail
source /mnt/workspace/users/tianjun/research/cs543/envs/activate_ff3d.sh
ff3d_set mini
export CUDA_VISIBLE_DEVICES=0 FF3D_SEED=543 PYTHONHASHSEED=543
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 VRAM_FRACTION=0.3
CODE="$(cd "$(dirname "$0")/.." && pwd)"
P="$(dirname "$FF3D_ROOT")"
RUN="$P/runs/s1"
cd "$CODE"
run() {
  printf '\n```bash\n'; printf '%q ' "$@"; printf '\n```\n'
  "$@"
}
stage() { run python setup/run_seeded.py "$@"; }
stamp() { printf '\n- %s %s\n' "$(date --iso-8601=seconds)" "$*" >> "$RUN/STATUS.md"; }
trap 'stamp "G0 exited with status $?; inspect g0.log"' EXIT
nvidia-smi --query-gpu=index,name,memory.used,memory.total --format=csv
stamp 'Started G0 mini smoke, GPU0; these are regression checks, not scientific validation results.'
run python tests/test_eval.py
run python tests/test_lift.py
run python tests/test_lists.py
run python datasets/make_clips.py
python - "$FF3D_ROOT/outputs/clips.json" "$RUN/g0_one_clip.json" <<'PY'
import json,sys
clips=json.load(open(sys.argv[1]))
assert len(clips)==47, len(clips)
json.dump(clips[:1],open(sys.argv[2],'w'),indent=1)
PY
stage setup/audit_s1.py control
run python eval/localization.py oracle_gt gt_control/native --name g0_control --unit scene

# Small inference checks precede any complete mini pass. All processes remain on GPU0.
stage perception/export_masks.py oracle_gt "$RUN/g0_one_clip.json" > "$RUN/g0_one_masks.log" 2>&1 & p1=$!
stage geometry/recon_vggt.py "$RUN/g0_one_clip.json" > "$RUN/g0_one_vggt.log" 2>&1 & p2=$!
stage geometry/recon_cut3r.py "$RUN/g0_one_clip.json" > "$RUN/g0_one_cut3r.log" 2>&1 & p3=$!
for pid in "$p1" "$p2" "$p3"; do wait "$pid"; done
stamp 'G0 first-clip oracle masks, VGGT and CUT3R completed.'
stage perception/export_masks.py oracle_gt > "$RUN/g0_masks.log" 2>&1 & p1=$!
stage geometry/recon_vggt.py > "$RUN/g0_vggt.log" 2>&1 & p2=$!
stage geometry/recon_cut3r.py > "$RUN/g0_cut3r.log" 2>&1 & p3=$!
for pid in "$p1" "$p2" "$p3"; do wait "$pid"; done
stamp 'G0 complete mini oracle masks, VGGT and CUT3R caches completed.'
stage geometry/lift.py lidar_oracle native oracle_gt > "$RUN/g0_lidar_lift.log" 2>&1 & p1=$!
stage geometry/lift.py vggt lidar oracle_gt > "$RUN/g0_vggt_lift.log" 2>&1 & p2=$!
stage geometry/lift.py cut3r lidar oracle_gt > "$RUN/g0_cut3r_lift.log" 2>&1 & p3=$!
for pid in "$p1" "$p2" "$p3"; do wait "$pid"; done
run python eval/localization.py oracle_gt lidar_oracle/native vggt/lidar cut3r/lidar --name g0_regression
run python setup/audit_s1.py regression

stage geometry/recon_pairs.py mast3r "$RUN/g0_one_clip.json" > "$RUN/g0_one_mast3r.log" 2>&1 & p1=$!
stage geometry/recon_pairs.py monst3r "$RUN/g0_one_clip.json" > "$RUN/g0_one_monst3r.log" 2>&1 & p2=$!
stage geometry/recon_monodepth.py "$RUN/g0_one_clip.json" > "$RUN/g0_one_dav2.log" 2>&1 & p3=$!
stage perception/export_masks.py gdino_sam2 "$RUN/g0_one_clip.json" > "$RUN/g0_one_detector.log" 2>&1 & p4=$!
for pid in "$p1" "$p2" "$p3" "$p4"; do wait "$pid"; done
python - <<'PY'
import json,os,numpy as np
root=os.environ['FF3D_ROOT']
c=json.load(open(root+'/outputs/clips.json'))[0]['clip_id']
for model in ('vggt','cut3r','mast3r','monst3r','dav2_metric'):
    with np.load(f'{root}/outputs/recon/{model}/{c}.npz') as r:
        depth=r['depth']
        assert depth.ndim==2 and np.isfinite(depth).all() and (depth>0).all(), model
        if 'cam_to_world' in r:
            assert r['cam_to_world'].shape==(8,4,4), model
        print('cache audit',model,depth.shape,float(depth.min()),float(depth.max()))
PY
date --iso-8601=seconds > "$RUN/g0_smoke_passed"
stamp 'G0 regression and all one-clip inference checks passed; awaiting final manifest/freeze review before public gate.'
