#!/bin/zsh
# Clone the third-party model repos at the commits we tested, then install the ones that are packages.
set -e
ROOT="${FF3D_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}"
mkdir -p $ROOT/repos && cd $ROOT/repos

clone() {  # name url commit
  [ -d $1 ] || git clone --recursive $2 $1
  git -C $1 checkout -q $3 && git -C $1 submodule update -q --init --recursive
}
clone vggt    https://github.com/facebookresearch/vggt.git a288dd0f14786c93483e45524328726ab7b1b4ce
clone mast3r  https://github.com/naver/mast3r.git         f5209afc300cec36239a7ac992263f36847bbba0
clone CUT3R   https://github.com/CUT3R/CUT3R.git          8bc15dc92a6d7fd92920b4ec81540d3dec7d3ecf
clone monst3r https://github.com/Junyi42/monst3r.git      574cc77ad278bad582f470e5382624e01f8769a7
clone sam2    https://github.com/facebookresearch/sam2.git 2b90b9f5ceec907a1c18123530e92e794ad901a4

# Without the compiled curope extension, CUT3R falls back to a PyTorch RoPE that can't take its -1
# pose-token positions. That is the case on CPU/MPS and also on CUDA machines without nvcc, where the
# unpatched code dies with a device-side assert.
if [ -z "$(find CUT3R/src/croco/models/curope -name '*.so' 2>/dev/null)" ]; then
  git -C CUT3R apply --check $ROOT/setup/patches/cut3r_rope_negative_positions.patch 2>/dev/null \
    && git -C CUT3R apply $ROOT/setup/patches/cut3r_rope_negative_positions.patch
fi

SAM2_BUILD_CUDA=${SAM2_BUILD_CUDA:-0} python -m pip install -q -e sam2
python -m pip install -q -e vggt --no-deps
