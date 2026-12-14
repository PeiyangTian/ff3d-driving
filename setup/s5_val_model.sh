#!/usr/bin/env bash
# Run one checked S5 model on the frozen currently available S1 val list.
# Usage: bash setup/s5_val_model.sh MODEL [all|recon|eval]
set -euo pipefail
source /mnt/workspace/users/tianjun/research/repro/env.sh
P=$RESEARCH/cs543
cd "$P/wt/s5"
stage=${2:-all}
[[ "$stage" = all || "$stage" = recon || "$stage" = eval ]] || exit 2
test -f "$P/gates/s1_env_ready" || { echo "BLOCKED: missing $P/gates/s1_env_ready" >&2; exit 78; }
test -f "$P/ENV.md"
source "$P/envs/activate_ff3d.sh"
ff3d_set val
public=$P/root/outputs/val
export FF3D_ROOT=$P/runs/s5/val_root
export FF3D_NUSC_VERSION=v1.0-trainval FF3D_DATAROOT=$RESEARCH/shared/data/nuscenes/full
unset FF3D_OUTPUT_SET FF3D_CLIPS FF3D_SHARDS FF3D_SHARD
unset FF3D_CENTER_PARAMS FF3D_DEPTH_PARAMS FF3D_FUSION_PARAMS
export CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=1 OMP_NUM_THREADS=4 PYTHONHASHSEED=0
export WANDB_MODE=disabled HF_HUB_DISABLE_TELEMETRY=1 DO_NOT_TRACK=1
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TORCH_HOME=$P/runs/s5/torch_cache
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
model=$1
model_python=.venv/bin/python
case "$model" in
  pi3)
    script=geometry/recon_pi3.py; source_repo=yyfz/Pi3
    repo=$P/root/repos/s5_pi3; sha=a65e87ee9fb84ee4fd7a15ff8d8a26d16119da99
    weight_sha=33580e4702ac671558aedeab1148fd08118f7ce45bdbeb99f3e3cf340062875d
    weights=/mnt/workspace/shared/pretrained_models/Pi3/model.safetensors; extra=();;
  vggt_omega)
    script=geometry/recon_vggt_omega.py; source_repo=facebookresearch/vggt-omega
    repo=$P/root/repos/s5_vggt_omega; sha=48b23c8ce72c9a8fcf987f0d7f43d8e4870759f6
    weight_sha=e900833330eb0e570e10543e6108d0dd704fa7c8dbc32738a645987875298896
    weights=$P/root/weights/s5_omega_reproduce/vggt_omega_1b_416_reproduce.pt; extra=();;
  mapanything|mapanything_k|mapanything_kp)
    model_python=.venv-mapanything/bin/python
    script=geometry/recon_mapanything.py; source_repo=facebookresearch/map-anything
    repo=$P/root/repos/s5_mapanything; sha=3d10cf7a3016fc0f9bb13a071ee66c47b10be0d9
    weight_sha=fa06c0fdccefc5048e072c85935d5789b1e36b307f3859033c17f9dcb9fd5201
    weights=$P/root/weights/s5_mapanything_apache
    regime=images; test "$model" != mapanything_k || regime=k
    test "$model" != mapanything_kp || regime=kp
    extra=(--regime "$regime");;
  unidepth_v2)
    model_python=.venv-unidepth/bin/python
    script=geometry/recon_unidepth_v2.py; source_repo=lpiccinelli-eth/UniDepth
    repo=$P/root/repos/s5_unidepth; sha=8d8cfe4c7ee15297099983607febf0d4f32eb3d6
    weight_sha=ba73d3de735302ccc64a50f1e557122050c4b1893e6060b28dba05d6af3e67c6
    weights=$P/root/weights/s5_unidepth_v2; extra=();;
  da3_metric)
    script=geometry/recon_da3_metric.py; source_repo=ByteDance-Seed/Depth-Anything-3
    repo=$P/root/repos/s5_da3; sha=3d835ec1a5802d64a8b8b15f817a1ab54809bfe4
    weight_sha=bbea5b0b3ee389849cffa7ddae89de064a90abd2b055fc5aa99aac68db324776
    weights=$P/root/weights/s5_da3_metric; extra=();;
  *) echo "unknown model $model" >&2; exit 2;;
esac
test -f "$P/runs/s5/${model}_depth_all.json"
test -f "$repo/PINNED_COMMIT.txt"
mkdir -p "$FF3D_ROOT/outputs/recon" "$FF3D_ROOT/outputs/lifted/oracle_gt" "$public/recon/$model"
link() { test -L "$2" || test -e "$2" || ln -s "$1" "$2"; }
link "$P/root/repos" "$FF3D_ROOT/repos"
link "$P/root/weights" "$FF3D_ROOT/weights"
link "$public/masks" "$FF3D_ROOT/outputs/masks"
link "$public/recon/$model" "$FF3D_ROOT/outputs/recon/$model"
for baseline in vggt cut3r; do link "$public/recon/$baseline" "$FF3D_ROOT/outputs/recon/$baseline"; done
stamp=$(date +%Y%m%dT%H%M%S)
clips=$P/runs/s5/val_clips_$stamp.json
list_source=${S5_VAL_CLIPS:-$public/clips.json}
test -f "$list_source" || { echo "BLOCKED: missing val clip list $list_source" >&2; exit 78; }
cp "$list_source" "$clips"
cp "$clips" "$FF3D_ROOT/outputs/clips.json"
export FF3D_CLIPS=$clips
.venv/bin/python - "$clips" <<'PY'
import json,sys
from nuscenes.utils.splits import val
clips=json.load(open(sys.argv[1]))
if not clips:
 print('BLOCKED: available official val clip list is empty (0 clips)',file=sys.stderr)
 raise SystemExit(78)
assert len({c['clip_id'] for c in clips}) == len(clips)
assert all(c['scene'] in set(val) and c['camera']=='CAM_FRONT' and len(c['sample_data_tokens'])==8
           and c['ref_index']==7 for c in clips)
print('Official val split/list gate passed:',len(clips),'clips;',len({c['scene'] for c in clips}),'scenes')
PY
.venv/bin/python - "$P/runs/s5/${model}_depth_all.json" <<'PY'
import json,sys
d=json.load(open(sys.argv[1]))
assert d['n_clips']==47 and d['background']['abs_rel']<0.20, 'Mini diagnostic gate has not passed'
PY
if [[ "$stage" != eval ]]; then
  nvidia-smi --query-gpu=index,uuid,name,memory.total,memory.used --format=csv
  printf 'GPU1; S5 %s val inference; <=30 GB total; 27 GB allocator; started %s; timeout 6h.\n' "$model" "$(date -Is)" > "$P/gpu/s5.txt"
  trap 'printf "GPU1; S5 idle/released; last val model %s ended %s.\n" "$model" "$(date -Is)" > "$P/gpu/s5.txt"' EXIT
  timeout 21600 "$model_python" setup/s5_record.py --record-dir "$P/runs/s5/records" --tag "${model}_val_$stamp" \
    --clips "$clips" --weights "$weights" --expected-weight-sha256 "$weight_sha" \
    --source-repo "$source_repo" --source-sha "$sha" -- \
    "$model_python" "$script" "$clips" --weights "$weights" --repo "$repo" "${extra[@]}"
  printf 'GPU1; S5 idle/released; %s reconstruction finished, CPU evaluation pending; %s.\n' "$model" "$(date -Is)" > "$P/gpu/s5.txt"
fi
if [[ "$stage" = recon ]]; then exit 0; fi
test -f "$P/gates/s1_val_recon_ready" || { echo "BLOCKED: missing masks/baseline gate $P/gates/s1_val_recon_ready; completed recon caches are preserved" >&2; exit 78; }
.venv/bin/python eval/s5_positive_control.py
runs=()
for method in lidar ground_plane; do
  .venv/bin/python geometry/lift.py "$model" "$method" oracle_gt
  runs+=("$model/$method")
done
if [[ "$model" != unidepth_v2 && "$model" != da3_metric ]]; then
  for method in ego_motion ego_or_ground; do
    .venv/bin/python geometry/lift.py "$model" "$method" oracle_gt
    runs+=("$model/$method")
  done
fi
if [[ "$model" = mapanything* || "$model" = unidepth_v2 || "$model" = da3_metric ]]; then
  .venv/bin/python geometry/lift.py "$model" native oracle_gt
  runs+=("$model/native")
fi
.venv/bin/python eval/localization.py oracle_gt "${runs[@]}" --unit scene --boot 1000 --pairs scale --name "s5_${model}_val_scales"
# Baseline caches are read-only links; these fresh lifting outputs stay in S5's private root.
for baseline in vggt cut3r; do .venv/bin/python geometry/lift.py "$baseline" lidar oracle_gt; done
.venv/bin/python eval/localization.py oracle_gt "$model/lidar" vggt/lidar cut3r/lidar --unit scene --boot 1000 --name "s5_${model}_val_paired"
depth_runs=("$model/lidar")
if [[ "$model" = mapanything* || "$model" = unidepth_v2 || "$model" = da3_metric ]]; then depth_runs+=("$model/native"); fi
.venv/bin/python eval/depth.py oracle_gt "${depth_runs[@]}"
cp "$FF3D_ROOT/outputs/eval/oracle_gt/depth.md" "$P/runs/s5/${model}_val_depth.md"
cp "$FF3D_ROOT/outputs/eval/oracle_gt/depth.json" "$P/runs/s5/${model}_val_depth.json"
.venv/bin/python eval/pose.py "$model"
cp "$FF3D_ROOT/outputs/eval/pose.md" "$P/runs/s5/${model}_val_pose.md"
.venv/bin/python eval/s5_scale_runtime.py "$model" --out "$P/runs/s5/${model}_val_scale_runtime.md"
printf '\n- %s: %s completed available-val snapshot %s; no validation tuning performed.\n' "$(date -Is)" "$model" "$clips" >> "$P/runs/s5/STATUS.md"
