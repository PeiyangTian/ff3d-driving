#!/usr/bin/env bash
# Fetch the exact v1.4.0 model-zoo baselines and their evaluation logs.
set -euo pipefail
source /mnt/workspace/users/tianjun/research/repro/env.sh
P=$RESEARCH/cs543
RUN=$P/runs/s4
DEST=$P/root/weights/mono3d
mkdir -p "$DEST" "$RUN/sources"
FCOS=https://download.openmmlab.com/mmdetection3d/v0.1.0_models/fcos3d/fcos3d_r101_caffe_fpn_gn-head_dcn_2x8_1x_nus-mono3d_finetune/fcos3d_r101_caffe_fpn_gn-head_dcn_2x8_1x_nus-mono3d_finetune_20210717_095645
PGD=https://download.openmmlab.com/mmdetection3d/v1.0.0_models/pgd/pgd_r101_caffe_fpn_gn-head_2x16_2x_nus-mono3d_finetune/pgd_r101_caffe_fpn_gn-head_2x16_2x_nus-mono3d_finetune_20211114_162135
for entry in "fcos3d $FCOS 8d806dc2" "pgd $PGD 5ec7c1cd"; do
    read -r model url hash <<< "$entry"
    if [ ! -f "$DEST/$model.pth" ]; then
        curl -fL --retry 3 --connect-timeout 30 --max-time 1800 "$url-$hash.pth" -o "$DEST/$model.pth.part"
        mv "$DEST/$model.pth.part" "$DEST/$model.pth"
    fi
    curl -fsSL --retry 3 "$url.log.json" -o "$RUN/sources/$model.log.json"
    curl -fsSL --retry 3 --retry-all-errors --max-time 60 "https://cdn.jsdelivr.net/gh/open-mmlab/mmdetection3d@v1.4.0/configs/$model/README.md" -o "$RUN/sources/$model-README.md" || true
done
sha256sum "$DEST/fcos3d.pth" "$DEST/pgd.pth" > "$RUN/weights.sha256"
date -Is
