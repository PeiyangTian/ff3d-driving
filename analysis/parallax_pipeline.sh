#!/usr/bin/env bash
# CPU stages of experiment E8 (stream S12) for one model, after geometry/recon_frames.py has written its variants.
# Lifts every variant with the LiDAR scale and LiDAR-free metric-depth scales (oracle masks), scores the
# localization, collects the per-point and per-object quantities and writes the tables. The standard 8-frame run
# must exist as recon/<model>_n8 (a symlink to the standard cache on val: the wrappers reproduce it exactly).
# Usage (after activate_ff3d.sh and ff3d_set): bash analysis/parallax_pipeline.sh <model> <tag> [jobs] [ref ...]
#   ref: single-image depth caches for the reference lines (default dav2_metric unidepth_v2 when present)
set -euo pipefail
model=$1; tag=$2; jobs=${3:-12}; shift $(( $# < 3 ? $# : 3 ))
refs=("$@")
cd "$(dirname "$0")/.."
OUT=$(python -c 'import sys; sys.path.insert(0, "datasets"); from nuscenes_io import OUT; print(OUT)')
export FF3D_CLIPS=$OUT/s12/clips_common.json
unset FF3D_SHARDS FF3D_SHARD
variants=(n1 n2 n4 n8 s2 s4 shuf)
runs=(); for v in "${variants[@]}"; do runs+=("${model}_$v"); done
# a single-image cache counts only if it covers every clip: it is a reference line and a LiDAR-free scale source
complete() { python - "$FF3D_CLIPS" "$OUT/recon/$1" <<'PY'
import json, os, sys
clips = json.load(open(sys.argv[1]))
sys.exit(not all(os.path.exists(os.path.join(sys.argv[2], c["clip_id"] + ".npz")) for c in clips))
PY
}
if [ ${#refs[@]} -eq 0 ]; then for r in dav2_metric unidepth_v2; do complete "$r" && refs+=("$r"); done; fi
# LiDAR-free scales, fixed before any val result: focal-corrected Depth Anything V2 and UniDepth V2 (takes K)
scales=(lidar)
read -r -a center_keys <<< "${FF3D_S12_KEYS:-center_prior}"
center_keys_csv=${center_keys[*]}
center_keys_csv=${center_keys_csv// /,}
complete dav2_metric && scales+=(mono_depth_focal)
complete unidepth_v2 && scales+=(mono_depth.unidepth_v2)
echo "references: ${refs[*]}; scales: ${scales[*]}"
for r in "${runs[@]}" "${refs[@]}"; do test -d "$OUT/recon/$r" || { echo "missing recon/$r" >&2; exit 1; }; done

# lift: every run x scale x shard as its own process (lift.py skips finished clips)
shards=4
for r in "${runs[@]}"; do for s in "${scales[@]}"; do for i in $(seq 0 $((shards - 1))); do
  echo "$r $s $i"; done; done; done |
  xargs -P "$jobs" -L 1 bash -c 'FF3D_SHARDS='$shards' FF3D_SHARD=$2 python geometry/lift.py $0 $1 oracle_gt > /dev/null'
for s in "${scales[@]}"; do
  python eval/localization.py oracle_gt $(for r in "${runs[@]}"; do printf '%s/%s ' "$r" "$s"; done) \
    --name "s12_${tag}_$s" --unit scene --keys "$center_keys_csv" > /dev/null
  for key in "${center_keys[@]}"; do
    python analysis/parallax_frames.py localization "$tag" "s12_${tag}_$s" "$key" "${model}_n1/$s" \
      $(for r in "${runs[@]:1}"; do printf '%s/%s ' "$r" "$s"; done) > /dev/null
  done
done
python analysis/parallax_frames.py pose "$tag" $(for v in "${variants[@]:1}"; do printf '%s_%s=%s ' "$model" "$v" "$v"; done) > /dev/null

# per-point and per-object quantities, sharded
nclips=$(python -c 'import json,os; print(len(json.load(open(os.environ["FF3D_CLIPS"]))))')
nshards=$((jobs < nclips ? jobs : nclips))
test "$nshards" -gt 0 || { echo 'No paired clips' >&2; exit 1; }
seq 0 $((nshards - 1)) | xargs -P "$jobs" -I{} python analysis/parallax_collect.py "$tag" "${runs[@]}" "${refs[@]}" \
  --shards "$nshards" --shard {} > "$OUT/s12/collect_${tag}.log" 2>&1

python analysis/parallax_report.py "$tag" depth --runs "${runs[@]}" "${refs[@]}" --name "depth_${tag}" > /dev/null
for s in 1 2 4; do
  multi=${model}_n8; [ $s -eq 2 ] && multi=${model}_s2; [ $s -eq 4 ] && multi=${model}_s4
  python analysis/parallax_report.py "$tag" parallax --single "${model}_n1" --multi "$multi" --stride $s \
    --reference "${refs[@]}" > /dev/null
  python analysis/parallax_report.py "$tag" moving --runs "${model}_n1" "$multi" --stride $s > /dev/null
done
echo "tables in $OUT/s12/report/$tag"
