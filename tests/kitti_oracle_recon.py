"""Positive control for eval/depth_kitti.py: fake reconstructions made from the LiDAR itself, at the full image
resolution, so the evaluation must return known numbers.
  lidar_oracle        LiDAR depth at every LiDAR pixel (z-buffer: the nearest return wins), 0 elsewhere:
                      AbsRel ~0 for every category, ratio 1, gap 0 (pixels hit by two returns add a little)
  lidar_oracle_mov20  the same times 0.5 everywhere and times 1.2 on moving-object pixels: the static-point fit
                      must undo the 0.5, moving objects must come out 20% too far, the moving - static gap +20%
Writes $FF3D_ROOT/outputs/<FF3D_OUTPUT_SET>/recon/<name>/<clip_id>.npz.
Usage: FF3D_OUTPUT_SET=kitti python tests/kitti_oracle_recon.py [clips.json]"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "datasets"), os.path.join(HERE, "..", "eval")]
import kitti_io  # noqa: E402
from depth_kitti import lidar  # noqa: E402
from nuscenes_io import OUT, load_clips  # noqa: E402

for clip in load_clips(sys.argv[1] if len(sys.argv) > 1 else None):
    paths = {n: f"{OUT}/recon/{n}/{clip['clip_id']}.npz" for n in ("lidar_oracle", "lidar_oracle_mov20")}
    if all(os.path.exists(p) for p in paths.values()):
        continue
    W, H = kitti_io.frame(clip["sample_data_tokens"][clip["ref_index"]])["size"]
    uv, z, sem, _ = lidar(clip)
    u, v = np.round(uv).astype(int).T
    order = np.argsort(-z)  # far first, so the nearest return is written last
    depth = np.zeros((H, W), np.float32)
    depth[v[order], u[order]] = z[order]
    moving = np.zeros((H, W), bool)
    moving[v[order], u[order]] = (sem >= 252)[order]
    for name, d in (("lidar_oracle", depth), ("lidar_oracle_mov20", depth * 0.5 * np.where(moving, 1.2, 1.0))):
        os.makedirs(os.path.dirname(paths[name]), exist_ok=True)
        np.savez_compressed(paths[name], depth=d.astype(np.float32))
print("saved to", f"{OUT}/recon/lidar_oracle*")
