#!/bin/bash
# Stream S10 server pipeline for the learned lifting head (E6). Usage: bash training/lift_head_server.sh <phase> [...]
#   link       outputs/s10_<set> for FIT_SET and EVAL_SET: clips, masks, recon, cache as symlinks to S1's outputs/<set>
#   lift_fit, lift_eval
#              geometry/lift.py for every run in RUNS (and the scale sources fused runs need) into s10_<set>, with
#              stream S2's centre, depth and fusion constants fitted on FIT_SET (CENTER_PARAMS, DEPTH_PARAMS,
#              FUSION_PARAMS), so that the training-free keys are in the objects. Lifts skip existing clips
#   features_fit, features_eval
#              training/lift_head_features.py for RUNS, sharded over NPROC processes
#   train      training/lift_head_train.py per run on FIT_SET (split FIT_SPLIT), runs in parallel
#   apply      training/lift_head_apply.py per run on EVAL_SET, with the other runs' heads as --cross
#   eval       eval/centers.py on every <run>+head of EVAL_SET (split EVAL_SPLIT)
#   report     training/lift_head_report.py: tables and figures into REPORT_DIR (default $RUN/report_<EVAL_SET>)
# FIT_SET=mini FIT_SPLIT=mini_train EVAL_SET=mini EVAL_SPLIT=mini_val is the smoke test on the legacy mini outputs;
# there `mini_params` first fits S2's depth quantiles on mini_train into this stream's own copy of the constants.
set -euo pipefail
P=/mnt/workspace/users/tianjun/research/cs543
source $P/envs/activate_ff3d.sh > /dev/null
W=$P/wt/s10
source $W/.venv/bin/activate
RUN=$P/runs/s10
mkdir -p $RUN/logs $RUN/params
FIT_SET=${FIT_SET:-traincal}
FIT_SPLIT=${FIT_SPLIT:-train}
EVAL_SET=${EVAL_SET:-val}
EVAL_SPLIT=${EVAL_SPLIT:-val}
S2P=$P/runs/s2/params
export FF3D_CENTER_PARAMS=${CENTER_PARAMS:-$S2P/center_$FIT_SET.json}
export FF3D_DEPTH_PARAMS=${DEPTH_PARAMS:-$S2P/depth_$FIT_SET.json}
export FF3D_FUSION_PARAMS=${FUSION_PARAMS:-$S2P/scale_fusion_$FIT_SET.json}
export FF3D_CAN_ROOT=/mnt/workspace/users/tianjun/research/shared/data/nuscenes/full
export FF3D_SEED=543 PYTHONHASHSEED=543
NPROC=${NPROC:-4}
TRAIN_JOBS=${TRAIN_JOBS:-1}
FIT_OUT=${FIT_OUTPUT_SET:-s10_$FIT_SET}
EVAL_OUT=${EVAL_OUTPUT_SET:-s10_$EVAL_SET}
LOGDIR=$RUN/logs/${FIT_OUT}__${EVAL_OUT}
mkdir -p "$LOGDIR"
RUNS=${RUNS:-"lidar_oracle/native vggt/lidar cut3r/lidar vggt/fused_weighted cut3r/fused_weighted"}
KEYS=${KEYS:-center,center_prior,center_prior_fit,center_bbox_ray,center_extent,center_q,center_core,center_head,center_head_mlp,center_head_no_ground,center_head_median_only,center_head_no_ring,center_head_no_s2,center_head_no_scale,center_head_no_depth_shape,center_head_class_only,center_head_shuffled}
cd $W

use_set() {
  ff3d_set "$1" > /dev/null
  if [ "$1" = "$FIT_SET" ]; then
    export FF3D_OUTPUT_SET=$FIT_OUT
    if [ -n "${FIT_CLIPS:-}" ]; then export FF3D_CLIPS=$FIT_CLIPS; fi
  else
    export FF3D_OUTPUT_SET=$EVAL_OUT
    if [ -n "${EVAL_CLIPS:-}" ]; then export FF3D_CLIPS=$EVAL_CLIPS; fi
  fi
}
log() { echo "$(date '+%F %H:%M:%S') $*" | tee -a $RUN/logs/pipeline.log; }
wait_all() {  # wait for every background job; stop the pipeline if one failed (its log says why)
  local failed=0
  for pid in $(jobs -p); do wait $pid || failed=$((failed + 1)); done
  if [ $failed -gt 0 ]; then log "FAILED: $failed jobs of $*"; exit 1; fi
}

link_set() {
  local S=$FF3D_ROOT/outputs/$1 D=$FF3D_ROOT/outputs/$2
  if [ "$1" = mini ]; then S=$FF3D_ROOT/outputs; fi  # the legacy mini layout
  mkdir -p $D
  for x in masks recon cache; do
    if [ -e "$S/$x" ]; then ln -sfn "$S/$x" "$D/$x"; fi
  done
  if [ -n "$3" ]; then cp "$3" "$D/clips.json"; else ln -sfn "$S/clips.json" "$D/clips.json"; fi
}

prerequisites() {  # the scale runs a run needs first (fused runs read the source runs of the same model)
  local model=${1%/*} scale=${1#*/} base rule mono
  base=${scale%_rc}; rule=${base%%.*}; mono=mono_depth_focal
  if [[ "$base" = *.* ]]; then mono=mono_depth.${base#*.}; fi
  case $rule in
    fused_*_can) echo "$model/ego_motion_can $model/$mono $model/ground_plane $model/class_size";;
    fused_*) echo "$model/ego_motion $model/$mono $model/ground_plane $model/class_size";;
  esac
  if [ "$base" != "$scale" ]; then echo "$model/$base"; fi
}

lift_runs() {  # lift_runs <run> [...]: each sharded over NPROC processes
  for r in "$@"; do
    for i in $(seq 0 $((NPROC - 1))); do
      FF3D_SHARDS=$NPROC FF3D_SHARD=$i python geometry/lift.py ${r%/*} ${r#*/} oracle_gt \
        > $LOGDIR/lift_${FF3D_OUTPUT_SET}_${r/\//_}_$i.log 2>&1 &
    done
    wait_all lift $r
    log "lifted $FF3D_OUTPUT_SET $r: $(ls $FF3D_ROOT/outputs/$FF3D_OUTPUT_SET/lifted/oracle_gt/$r | wc -l) clips"
  done
}

lift_set() {
  use_set $1
  local pre=""
  for r in $RUNS; do pre="$pre $(prerequisites $r)"; done
  lift_runs $(echo $pre | tr ' ' '\n' | awk 'NF && !seen[$0]++')
  lift_runs $RUNS
}

features_set() {
  use_set $1
  for i in $(seq 0 $((NPROC - 1))); do
    FF3D_SHARDS=$NPROC FF3D_SHARD=$i python training/lift_head_features.py $RUNS --src $FF3D_OUTPUT_SET \
      > $LOGDIR/features_${FF3D_OUTPUT_SET}_$i.log 2>&1 &
  done
  wait_all features
  log "features $FF3D_OUTPUT_SET: $(grep -h 'objects,' $LOGDIR/features_${FF3D_OUTPUT_SET}_*.log | awk '{n[$1]+=$2} END {for (r in n) printf "%s %d; ", r, n[r]}')"
}

for phase in "$@"; do
  case $phase in
    link) link_set $FIT_SET $FIT_OUT "${FIT_CLIPS:-}"; link_set $EVAL_SET $EVAL_OUT "${EVAL_CLIPS:-}"; log "linked $FIT_OUT $EVAL_OUT";;
    mini_params)  # smoke only: S2's mini constants plus depth quantiles fitted on mini_train, in this stream's copy
      use_set mini
      cp $S2P/center_mini.json $RUN/params/center_mini.json
      export FF3D_CENTER_PARAMS=$RUN/params/center_mini.json
      lift_runs lidar_oracle/native vggt/lidar cut3r/lidar
      python geometry/fit_center.py $FF3D_CENTER_PARAMS --split mini_train --quantiles vggt cut3r \
        > $LOGDIR/fit_center_quantiles_mini.log 2>&1
      rm -rf $FF3D_ROOT/outputs/s10_mini/lifted  # lifted before the quantiles existed: lift again
      log "mini params: $(python -c "import json; print(json.load(open('$FF3D_CENTER_PARAMS')).get('depth_quantile'))")";;
    lift_fit) lift_set $FIT_SET;;
    lift_eval) lift_set $EVAL_SET;;
    features_fit) features_set $FIT_SET;;
    features_eval) features_set $EVAL_SET;;
    train)
      use_set $FIT_SET
      active=0
      for r in $RUNS; do
        OMP_NUM_THREADS=4 python training/lift_head_train.py $r --split $FIT_SPLIT \
          > $LOGDIR/train_${FF3D_OUTPUT_SET}_${r/\//_}.log 2>&1 &
        active=$((active + 1))
        if [ "$active" -ge "$TRAIN_JOBS" ]; then wait_all train; active=0; fi
      done
      wait_all train
      log "trained on $FF3D_OUTPUT_SET: $RUNS";;
    apply)
      use_set $EVAL_SET
      for r in $RUNS; do
        python training/lift_head_apply.py $r --src $EVAL_OUT --heads $FIT_OUT --positive-control \
          --cross $(for o in $RUNS; do [ "$o" != "$r" ] && echo $o; done) >> $LOGDIR/apply.log 2>&1           || { log "FAILED: apply $r"; exit 1; }
      done
      log "applied on $FF3D_OUTPUT_SET";;
    eval)
      use_set $EVAL_SET
      active=0
      for r in $RUNS; do
        cross=$(for o in $RUNS; do if [ "$o" != "$r" ]; then
          for k in center_head center_head_no_scale center_head_no_depth_shape; do
            printf ",%s_x_%s" $k ${o/\//_}; done; fi; done)
        python training/lift_head_score.py oracle_gt $r+head --keys $KEYS$cross,control_truth --split $EVAL_SPLIT \
          --name head_${r/\//_} > $LOGDIR/eval_${r/\//_}.log 2>&1 &
        active=$((active + 1))
        if [ "$active" -ge "$NPROC" ]; then wait_all eval; active=0; fi
      done
      wait_all eval
      log "evaluated on $FF3D_OUTPUT_SET";;
    report)
      use_set $EVAL_SET
      python training/lift_head_report.py $RUNS --heads $FIT_OUT --out ${REPORT_DIR:-$RUN/report_$EVAL_SET}         --label "${LABEL:-}" > $LOGDIR/report_$EVAL_SET.log 2>&1 || { log "FAILED: report"; exit 1; }
      log "report written to ${REPORT_DIR:-$RUN/report_$EVAL_SET}";;
    *) echo "unknown phase $phase"; exit 1;;
  esac
done
