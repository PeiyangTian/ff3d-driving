#!/usr/bin/env bash
# Run one model's 2-clip smoke gate, then the complete 47-clip mini smoke set.
# Usage: bash setup/s5_mini_model.sh MODEL (pi3, vggt_omega, mapanything[_k|_kp], unidepth_v2, da3_metric)
set -euo pipefail
source /mnt/workspace/users/tianjun/research/repro/env.sh
P=$RESEARCH/cs543
cd "$P/wt/s5"
export FF3D_ROOT=$P/runs/s5/mini_root
export FF3D_NUSC_VERSION=v1.0-mini FF3D_DATAROOT=$RESEARCH/shared/data/nuscenes/mini
unset FF3D_OUTPUT_SET FF3D_CLIPS FF3D_SHARDS FF3D_SHARD
export CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=1 OMP_NUM_THREADS=4
export WANDB_MODE=disabled HF_HUB_DISABLE_TELEMETRY=1 DO_NOT_TRACK=1
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
export TORCH_HOME=$P/runs/s5/torch_cache
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
model=$1
model_python=.venv/bin/python
case "$model" in
  pi3)
    script=geometry/recon_pi3.py; source_repo=yyfz/Pi3
    repo=$P/root/repos/s5_pi3; sha=a65e87ee9fb84ee4fd7a15ff8d8a26d16119da99
    weights=/mnt/workspace/shared/pretrained_models/Pi3/model.safetensors; extra=();;
  vggt_omega)
    script=geometry/recon_vggt_omega.py; source_repo=facebookresearch/vggt-omega
    repo=$P/root/repos/s5_vggt_omega; sha=48b23c8ce72c9a8fcf987f0d7f43d8e4870759f6
    weights=$P/root/weights/s5_omega_reproduce/vggt_omega_1b_416_reproduce.pt; extra=();;
  mapanything|mapanything_k|mapanything_kp)
    model_python=.venv-mapanything/bin/python
    script=geometry/recon_mapanything.py; source_repo=facebookresearch/map-anything
    repo=$P/root/repos/s5_mapanything; sha=3d10cf7a3016fc0f9bb13a071ee66c47b10be0d9
    weights=$P/root/weights/s5_mapanything_apache
    regime=images; test "$model" != mapanything_k || regime=k
    test "$model" != mapanything_kp || regime=kp
    extra=(--regime "$regime");;
  unidepth_v2)
    model_python=.venv-unidepth/bin/python
    script=geometry/recon_unidepth_v2.py; source_repo=lpiccinelli-eth/UniDepth
    repo=$P/root/repos/s5_unidepth; sha=8d8cfe4c7ee15297099983607febf0d4f32eb3d6
    weights=$P/root/weights/s5_unidepth_v2; extra=();;
  da3_metric)
    script=geometry/recon_da3_metric.py; source_repo=ByteDance-Seed/Depth-Anything-3
    repo=$P/root/repos/s5_da3; sha=3d835ec1a5802d64a8b8b15f817a1ab54809bfe4
    weights=$P/root/weights/s5_da3_metric; extra=();;
  *) echo "unknown model $model" >&2; exit 2;;
esac
test -f "$repo/PINNED_COMMIT.txt"
test -e "$weights"
nvidia-smi --query-gpu=index,uuid,name,memory.total,memory.used --format=csv
printf 'GPU1; S5 %s mini inference; <=30 decimal GB total; allocator cap 27 GB; started %s; timeout 30 min per process.\n' "$model" "$(date -Is)" > "$P/gpu/s5.txt"
trap 'printf "GPU1; S5 idle/released; last model %s ended %s.\n" "$model" "$(date -Is)" > "$P/gpu/s5.txt"' EXIT
for subset in two all; do
  clips=$P/runs/s5/mini_two.json
  test "$subset" != all || clips=$FF3D_ROOT/outputs/clips.json
  timeout 1800 "$model_python" setup/s5_record.py --record-dir "$P/runs/s5/records" --tag "${model}_mini_${subset}" \
    --clips "$clips" --weights "$weights" --source-repo "$source_repo" --source-sha "$sha" -- \
    "$model_python" "$script" "$clips" --weights "$weights" --repo "$repo" "${extra[@]}"
  .venv/bin/python geometry/lift.py "$model" lidar oracle_gt "$clips"
  .venv/bin/python eval/s5_check_depth.py "$model" "$clips" --out "$P/runs/s5/${model}_depth_${subset}.json"
  # A large discrepancy is a diagnostic gate, never a parameter-selection rule.
  .venv/bin/python - "$P/runs/s5/${model}_depth_${subset}.json" <<'PY'
import json,sys
d=json.load(open(sys.argv[1])); e=d['background']['abs_rel']
assert e < 0.20, f'Preprocessing/depth diagnostic gate failed: AbsRel={e}; investigate before scaling up'
PY
done
methods=(ground_plane native)
if [[ "$model" != unidepth_v2 && "$model" != da3_metric ]]; then methods+=(ego_motion ego_or_ground); fi
for method in "${methods[@]}"; do
  .venv/bin/python geometry/lift.py "$model" "$method" oracle_gt
done
.venv/bin/python eval/localization.py oracle_gt "$model/lidar" "$model/native" "$model/ground_plane" \
  --unit scene --boot 1000 --pairs scale --name "s5_${model}_mini_scales"
if [[ "$model" != unidepth_v2 && "$model" != da3_metric ]]; then
  .venv/bin/python eval/localization.py oracle_gt "$model/ego_motion" "$model/ego_or_ground" \
    "$model/lidar" "$model/ground_plane" --unit scene --boot 1000 --pairs scale --name "s5_${model}_mini_motion_scales"
fi
.venv/bin/python eval/localization.py oracle_gt "$model/lidar" vggt/lidar cut3r/lidar --unit scene --boot 1000 --name "s5_${model}_mini_paired"
.venv/bin/python eval/depth.py oracle_gt "$model/lidar" "$model/native"
cp "$FF3D_ROOT/outputs/eval/oracle_gt/depth.md" "$P/runs/s5/${model}_mini_depth.md"
cp "$FF3D_ROOT/outputs/eval/oracle_gt/depth.json" "$P/runs/s5/${model}_mini_depth.json"
.venv/bin/python eval/pose.py "$model"
cp "$FF3D_ROOT/outputs/eval/pose.md" "$P/runs/s5/${model}_mini_pose.md"
.venv/bin/python eval/s5_scale_runtime.py "$model" --out "$P/runs/s5/${model}_mini_scale_runtime.md"
printf '\n- %s: %s completed 47-clip mini smoke reconstruction, depth, paired localization, scale and pose tables.\n' "$(date -Is)" "$model" >> "$P/runs/s5/STATUS.md"
