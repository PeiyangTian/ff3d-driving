#!/bin/zsh
set -e
source ~/miniconda3/etc/profile.d/conda.sh && conda activate ff3d
W="${FF3D_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}/weights"
mkdir -p $W && cd $W

[ -f sam2.1_hiera_large.pt ] || curl -L -o sam2.1_hiera_large.pt https://dl.fbaipublicfiles.com/segment_anything_2/092824/sam2.1_hiera_large.pt
HF_HUB_DISABLE_XET=1 HF_HUB_DOWNLOAD_TIMEOUT=60 python - <<'EOF'
import time
from huggingface_hub import snapshot_download

def fetch(repo, tries=8):
    for i in range(tries):
        try:
            return snapshot_download(repo)
        except Exception as e:
            print(f"retry {i + 1} for {repo}: {e}", flush=True)
            time.sleep(10)
    raise RuntimeError(f"failed: {repo}")

for repo in ["naver/MASt3R_ViTLarge_BaseDecoder_512_catmlpdpt_metric",
             "facebook/VGGT-1B",
             "Junyi42/MonST3R_PO-TA-S-W_ViTLarge_BaseDecoder_512_dpt",
             "IDEA-Research/grounding-dino-base",
             "depth-anything/Depth-Anything-V2-Metric-Outdoor-Large-hf"]:
    print(repo, fetch(repo), flush=True)
EOF
[ -f cut3r_512_dpt_4_64.pth ] || gdown --continue 1Asz-ZB3FfpzZYwunhQvNPZEUA8XUNAYD -O cut3r_512_dpt_4_64.pth
ls -lh $W
echo DONE
