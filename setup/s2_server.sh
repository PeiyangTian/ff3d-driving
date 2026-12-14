#!/bin/bash
# Stream S2 server pipeline. Usage: [MODELS="vggt ..."] bash s2_server.sh <phase> [...]
# Everything is written under this stream's own output sets outputs/s2_<set>/ (clips.json, masks, recon, cache are
# read-only symlinks to S1's outputs/<set>/), never into S1's outputs/<set>/lifted, which hold the runs without
# fitted parameters. Phases (each over the models in $MODELS, one after the other):
#   link        make outputs/s2_<FIT_SET> and outputs/s2_<EVAL_SET>
#   lists_fit, lists_eval  per model, the clips of the set's lidar_oracle list (written by center / val_oracle:
#               clips with oracle masks) that have its and dav2_metric's reconstruction: $RUN/clips/<set>_<model>.json

#   center      [FIT_SET] class dims from train annotations, lidar_oracle lift, push offsets and fallbacks
#   quantiles   [FIT_SET] <model>/lidar, then the depth quantile per class (center_q, center_core)
#   sources     [FIT_SET] the base scale methods
#   fits        [FIT_SET] depth curve (E2) and fusion parameters (E3)
#   variants    [FIT_SET] constant and fused runs used for train-only source selection
#   choose      [FIT_SET] checks, LiDAR-free comparison and the best LiDAR-free scale -> $RUN/best_free_$FIT_SET.txt
#   val_oracle  [EVAL_SET] lidar_oracle/native
#   val_lifts   [EVAL_SET] every run of the model
#   val_evals   [EVAL_SET] checks, then the E1 / E2 / E3 tables of the model
# FIT_SET (traincal), FIT_SPLIT (train) and EVAL_SET (val) select the sets; FIT_SET=mini FIT_SPLIT=mini_train
# EVAL_SET=mini is the server smoke test on the legacy mini outputs.
# Each lift is sharded over NPROC processes and skips existing JSON. Training lifts whose centre parameters
# change during fitting are invalidated explicitly; frozen variants and validation phases resume existing files.
set -euo pipefail
P=${S2_PROJECT:-/mnt/workspace/users/tianjun/research/cs543}
source $P/envs/activate_ff3d.sh
W=${S2_CODE:-$P/wt/s2}
export PATH=$P/wt/s2/.venv/bin:$PATH
RUN=${S2_RUN:-$P/runs/s2}
PR=$RUN/params
mkdir -p $RUN/logs $RUN/clips $PR
FIT_SET=${FIT_SET:-traincal}
FIT_SPLIT=${FIT_SPLIT:-train}
EVAL_SET=${EVAL_SET:-val}
export FF3D_CENTER_PARAMS=$PR/center_$FIT_SET.json
export FF3D_DEPTH_PARAMS=$PR/depth_$FIT_SET.json
export FF3D_FUSION_PARAMS=$PR/scale_fusion_$FIT_SET.json
export FF3D_CAN_ROOT=/mnt/workspace/users/tianjun/research/shared/data/nuscenes/full
export FF3D_SEED=543 PYTHONHASHSEED=543
NPROC=${NPROC:-4}
MODELS=${MODELS:-"dav2_metric vggt cut3r mast3r monst3r"}
KEYS=center_prior,center_extent,center_q,surface_q,center_core
cd $W

use_set() { ff3d_set "$1"; export FF3D_OUTPUT_SET=s2_$1${S2_TAG:+_$S2_TAG}; }
log() { echo "$(date '+%F %H:%M:%S') $*" | tee -a $RUN/logs/pipeline.log; }
fail() { log "FAILED: $*"; exit 1; }
# MONO (optional): a natively metric depth cache of stream S5 that takes the intrinsics (UniDepth V2), used as the
# scale source mono_depth.$MONO and as the mono member of the fused_*.$MONO variants of the pose models
MONO=${MONO:-}
POSE_MODELS="vggt cut3r mast3r monst3r pi3"
kind_of() { case " $POSE_MODELS " in *" $1 "*) echo pose;; *) [ $1 = dav2_metric ] && echo dav2 || echo extra;; esac; }
# UniDepth V2 has native metric depth. Pi3 has arbitrary scale and uses the full source/fusion protocol.
sources_of() {
  case $(kind_of $1) in
    dav2) echo lidar mono_depth_focal ground_plane class_size;;
    extra) echo lidar native;;
    pose) echo lidar ego_motion ego_motion_can mono_depth_focal ground_plane class_size ego_or_ground \
            ${MONO:+mono_depth.$MONO};;
  esac
}
variants_of() {
  local raw="constant"
  if [ "$(kind_of "$1")" = pose ]; then
    raw="$raw fused_median fused_weighted fused_median_can fused_weighted_can"
    if [ -n "$MONO" ]; then
      raw="$raw fused_median.$MONO fused_weighted.$MONO fused_median_can.$MONO fused_weighted_can.$MONO"
    fi
  fi
  echo "$raw"
  for method in $(sources_of "$1") $raw; do echo "${method}_rc"; done
}
training_variants_of() { variants_of "$1" | tr ' ' '\n' | grep -v '_rc$'; }
needs_of() {  # reconstructions a model's runs read besides its own
  case $(kind_of $1) in dav2) echo dav2_metric;; extra) echo "";; pose) echo dav2_metric $MONO;; esac
}
clips_of() { echo $RUN/clips/${FF3D_OUTPUT_SET}_$1.json; }
uniq_words() { printf '%s\n' "$@" | awk '!seen[$0]++' | tr '\n' ' '; }

link_set() {
  local S=$FF3D_ROOT/outputs/$1 D=$FF3D_ROOT/outputs/s2_$1${S2_TAG:+_$S2_TAG}
  if [ "$1" = mini ]; then S=$FF3D_ROOT/outputs; fi  # the legacy mini layout
  mkdir -p $D
  for x in masks recon cache; do
    if [ -e "$S/$x" ]; then ln -sfn "$S/$x" "$D/$x"; fi
  done
  if [ -n "${S2_COHORT_DIR:-}" ]; then
    ln -sfn "$S2_COHORT_DIR/$1.json" "$D/clips.json"
  else
    ln -sfn "$S/clips.json" "$D/clips.json"
  fi
  ls -la $D
}

make_lists() {  # make_lists <model> [...]; lidar_oracle: the clips with oracle masks. A model's list is the part of
  # the lidar_oracle list (written first, when lidar_oracle is lifted) that has its reconstruction and the ones its
  # runs read (dav2_metric, $MONO)
  local args=()
  for m in "$@"; do args+=("$m:$(needs_of $m | tr ' ' ',')"); done
  python - "$RUN/clips/$FF3D_OUTPUT_SET" "${args[@]}" <<'PY' || fail "lists $FF3D_OUTPUT_SET $*"
import json, os, sys
sys.path.insert(0, "datasets")
from nuscenes_io import OUT  # noqa: E402
prefix, specs = sys.argv[1], sys.argv[2:]
clips = json.load(open(f"{OUT}/clips.json"))
masked = [c for c in clips if os.path.exists(f"{OUT}/masks/oracle_gt/{c['clip_id']}.npz")]
has = lambda m, c: os.path.exists(f"{OUT}/recon/{m}/{c['clip_id']}.npz")
for spec in specs:
    m, needs = spec.split(":")
    if m == "lidar_oracle":
        sel = masked
    else:
        need = [m] + [n for n in needs.split(",") if n]
        sel = [c for c in json.load(open(f"{prefix}_lidar_oracle.json")) if all(has(n, c) for n in need)]
    json.dump(sel, open(f"{prefix}_{m}.json", "w"))
    print(f"{os.path.basename(prefix)} {m}: {len(sel)} of {len(clips)} clips, {len({c['scene'] for c in sel})} scenes")
PY
}

lift_many() {  # lift_many <model> <scale> [...]: each scale method sharded over NPROC processes, on the model's clips
  local model=$1; shift
  local pids=() bad=0
  for i in $(seq 0 $((NPROC - 1))); do
    FF3D_CLIPS=$(clips_of $model) FF3D_SHARDS=$NPROC FF3D_SHARD=$i python geometry/s2_lift_batch.py "$model" oracle_gt "$@" \
      --log-prefix "$RUN/logs/lift_${FF3D_OUTPUT_SET}_${model}_" &
    pids+=("$!")
  done
  for pid in "${pids[@]}"; do wait "$pid" || bad=1; done
  [ "$bad" = 0 ] || fail "lift batch $FF3D_OUTPUT_SET $model: $*"
  for s in "$@"; do
    log "lifted $FF3D_OUTPUT_SET $model/$s: $(ls $FF3D_ROOT/outputs/$FF3D_OUTPUT_SET/lifted/oracle_gt/$model/$s | wc -l) clips"
  done
}

forget() {  # forget <model> <scale> [...]: delete this stream's own lifted outputs (only under outputs/s2_*)
  local model=$1; shift
  for s in "$@"; do
    case "$FF3D_OUTPUT_SET" in s2_*) rm -rf "$FF3D_ROOT/outputs/$FF3D_OUTPUT_SET/lifted/oracle_gt/$model/$s";; esac
  done
}

check_lifted() {  # check_lifted <model> <scale> [...]: every clip lifted with the fitted parameters, or fail
  local model=$1; shift
  python - "$(clips_of $model)" "center_$FIT_SET" "$model" "$@" <<'PY' || fail "check $FF3D_OUTPUT_SET $model"
import json, os, sys
sys.path.insert(0, "datasets")
from nuscenes_io import OUT  # noqa: E402
clips, name, model, runs = json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3], sys.argv[4:]
assert OUT.split("/")[-1].startswith("s2_"), f"not an S2 output set: {OUT}"
bad = []
for run in runs:
    for c in clips:
        p = f"{OUT}/lifted/oracle_gt/{model}/{run}/{c['clip_id']}.json"
        if not os.path.exists(p):
            bad.append(f"{p}: missing"); continue
        j = json.load(open(p))
        if j.get("center_params") != name:
            bad.append(f"{p}: center_params {j.get('center_params')} != {name}")
        if any("center_extent" not in o or "center_q" not in o for o in j["objects"]):
            bad.append(f"{p}: objects without center_extent / center_q")
        if run.endswith("_rc") and j["scale"] is not None and not j.get("depth_correction"):
            bad.append(f"{p}: no depth_correction")
print(f"checked {OUT} {model} {' '.join(runs)} on {len(clips)} clips: {len(bad)} problems")
for b in bad[:20]:
    print("  ", b)
sys.exit(1 if bad else 0)
PY
}

for phase in "$@"; do
  case $phase in
    link) link_set $FIT_SET; link_set $EVAL_SET;;
    lists_fit) use_set $FIT_SET; make_lists $MODELS;;
    lists_eval) use_set $EVAL_SET; make_lists $MODELS;;
    center)
      use_set $FIT_SET
      python geometry/fit_center.py $FF3D_CENTER_PARAMS --split $FIT_SPLIT --dims-only > $RUN/logs/fit_center_dims.log \
        || fail "fit_center dims"
      make_lists lidar_oracle; forget lidar_oracle native; lift_many lidar_oracle native
      python geometry/fit_center.py $FF3D_CENTER_PARAMS --split $FIT_SPLIT --run lidar_oracle/native \
        --clips $(clips_of lidar_oracle) > $RUN/logs/fit_center.log || fail "fit_center"
      forget lidar_oracle native; lift_many lidar_oracle native
      log "centre constants fitted";;
    quantiles)
      use_set $FIT_SET
      for m in $MODELS; do
        forget $m lidar; lift_many $m lidar
        python geometry/fit_center.py $FF3D_CENTER_PARAMS --split $FIT_SPLIT --quantiles $m --clips $(clips_of $m) \
          > $RUN/logs/fit_center_quantiles_$m.log || fail "quantiles $m"
        log "depth quantiles fitted for $m"
      done;;
    sources)
      use_set $FIT_SET
      for m in $MODELS; do forget $m $(sources_of $m); lift_many $m $(sources_of $m); done
      log "traincal sources done: $MODELS";;
    fits)
      use_set $FIT_SET
      for m in $MODELS; do
        python geometry/depth_calib.py measure $m --clips $(clips_of $m) --sources $(sources_of $m | tr ' ' ',') \
          > $RUN/logs/depth_measure_$m.log 2>&1 || fail "depth measure $m"
        python geometry/depth_calib.py fit $m --clips $(clips_of $m) --split $FIT_SPLIT --params $FF3D_DEPTH_PARAMS \
          > $RUN/logs/depth_fit_$m.log 2>&1 || fail "depth fit $m"
        FF3D_CLIPS=$(clips_of $m) python geometry/depth_calib.py summary $m > /dev/null
        # fusion weights and gates (pose models), and for every model the constant scale (train median)
        extra_args="--constant-only"; [ $(kind_of $m) = pose ] && extra_args="${MONO:+--mono $MONO}"
        python geometry/scale_fusion.py fit $m --clips $(clips_of $m) --split $FIT_SPLIT --params $FF3D_FUSION_PARAMS \
          $extra_args > $RUN/logs/fusion_fit_$m.log 2>&1 || fail "fusion fit $m"
        log "traincal fits done for $m"
      done;;
    variants)
      use_set $FIT_SET
      # Corrected train lifts are unused: centre keys and scale sources are chosen on raw train outputs,
      # and the range curve is selected by held-out training-scene depth samples in the preceding fit.
      for m in $MODELS; do lift_many $m $(training_variants_of $m); done
      log "traincal variants done: $MODELS";;
    choose)
      use_set $FIT_SET
      touch $RUN/best_free_$FIT_SET.txt
      for m in $MODELS; do
        check_lifted $m $(sources_of $m) $(training_variants_of $m)
        case $(kind_of $m) in
          dav2)
            best=$(python geometry/scale_fusion.py choose $m --clips $(clips_of $m) --split $FIT_SPLIT \
              --methods mono_depth_focal,ground_plane,class_size 2> $RUN/logs/choose_free_$m.log) || fail "choose $m";;
          extra)
            best=$(python geometry/scale_fusion.py choose $m --clips $(clips_of $m) --split $FIT_SPLIT \
              --methods native 2> $RUN/logs/choose_free_$m.log) || fail "choose $m";;
          pose)
            # odometry upper bound (dataset poses: ego_or_ground, fused_weighted) and LiDAR-free runs side by side
            # the choice is among the LiDAR-free methods only (scale_fusion.py refuses others)
            best=$(python geometry/scale_fusion.py choose $m --clips $(clips_of $m) --split $FIT_SPLIT \
              ${MONO:+--mono $MONO} 2> $RUN/logs/choose_free_$m.log) || fail "choose $m";;
        esac
        grep -v "^$m " $RUN/best_free_$FIT_SET.txt > $RUN/best_free.tmp || true
        echo "$best" >> $RUN/best_free.tmp
        mv $RUN/best_free.tmp $RUN/best_free_$FIT_SET.txt
        log "best LiDAR-free scale on $FIT_SET: $best"
        if [ "$FIT_SPLIT" = train ]; then
          python eval/s2_tables.py choose lidar_oracle --clips "$(clips_of lidar_oracle)" --choices "$PR/best_centers.json" \
            > "$RUN/logs/choose_center_lidar_oracle.log" 2>&1 || fail "choose centre lidar_oracle"
          python eval/s2_tables.py choose "$m" --clips "$(clips_of $m)" --choices "$PR/best_centers.json" \
            > "$RUN/logs/choose_center_$m.log" 2>&1 || fail "choose centre $m"
        fi
      done;;
    val_oracle)
      use_set $EVAL_SET
      make_lists lidar_oracle; lift_many lidar_oracle native;;
    val_lifts)  # immutable generation parameters; existing clips can be resumed
      use_set $EVAL_SET
      for m in $MODELS; do lift_many $m $(sources_of $m) $(variants_of $m); done
      log "val lifts done: $MODELS";;
    val_evals)
      use_set $EVAL_SET
      for m in $MODELS; do
        check_lifted lidar_oracle native
        check_lifted $m $(sources_of $m) $(variants_of $m)
        free=$(awk -v m=$m '$1 == m {print $2}' $RUN/best_free_$FIT_SET.txt)
        [ -n "$free" ] || fail "no LiDAR-free scale chosen for $m"
        C=$(clips_of $m)
        methods=$(uniq_words $(sources_of $m) $(variants_of $m) | xargs | tr ' ' ',')
        python geometry/depth_calib.py measure "$m" --clips "$C" --sources "lidar,lidar_rc,$free,${free}_rc" \
          --out "$RUN/depth_val/oracle_gt" > "$RUN/logs/depth_val_$m.log" 2>&1 || fail "val depth measure $m"
        python eval/s2_tables.py report "$m" --clips "$C" --choices "$PR/best_centers.json" \
          --free "$free" --methods "$methods" --out "$RUN/tables/$m" \
          --depth-csv "$RUN/depth_val/oracle_gt/$m.csv" \
          --train-depth-csv "$FF3D_ROOT/outputs/s2_${FIT_SET}${S2_TAG:+_$S2_TAG}/depth_calib/oracle_gt/$m.csv" \
          > "$RUN/logs/tables_$m.log" 2>&1 || fail "tables $m"
        log "val evals done for $m (LiDAR-free: $free)"
      done;;
    *) echo "unknown phase $phase"; exit 1;;
  esac
done
