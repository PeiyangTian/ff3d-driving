"""End-to-end check of the LiDAR-to-model pixel mapping on real KITTI clips, for any cached run, including
models whose adapters restore depth to the original image grid (UniDepth V2, MapAnything): sample the
cached depth at the mapped pixel shifted by dx or dy model pixels, scale per clip over static points, and
score the mean |log(pred / LiDAR)| (clipped at 1). A correct mapping scores best at shift 0; a mapping that
is off by k pixels scores best near -k. Loaders verified exactly by the marker test score best a little off 0
(with --edges: VGGT and CUT3R +1 model pixel in x and y, about +2.4 image pixels; DAv2 0 and +1, about +0.7):
the LiDAR sits above and behind the camera, so its returns near depth edges are not exactly where the image
edge is. The pass criterion is a best shift within 3 image pixels on both axes. Clips of both KITTI image sizes are used (1226x370 and 1241x376).
With --edges only LiDAR points at depth edges are scored (some LiDAR point within 6 px is 30% nearer or
farther), which removes the smooth ground-plane gradient that otherwise lets a vertical shift trade against
a model's range bias.
Usage: FF3D_OUTPUT_SET=kitti python tests/check_kitti_shift.py <run> [clips per image size, default 40] [--edges]"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "eval"), os.path.join(HERE, "..", "datasets")]
import kitti_io  # noqa: E402
from depth_kitti import lidar, model_pixels  # noqa: E402
from nuscenes_io import OUT, load_clips  # noqa: E402

SHIFTS = range(-3, 4)

args = [a for a in sys.argv[1:] if a != "--edges"]
edges = "--edges" in sys.argv
run = args[0]
per_size = int(args[1]) if len(args) > 1 else 40
clips = load_clips()
by_size = {}
for c in clips:
    by_size.setdefault(kitti_io.image_size(c["scene"]), []).append(c)
score = {(ax, s): [] for ax in "xy" for s in SHIFTS}
px = {}
for size, group in sorted(by_size.items()):
    for clip in group[:: max(1, len(group) // per_size)][:per_size]:
        path = f"{OUT}/recon/{run}/{clip['clip_id']}.npz"
        if not os.path.exists(path):
            continue
        depth = np.load(path)["depth"]
        uv, z, sem, _ = lidar(clip)
        static = np.isin(kitti_io.category(sem), ("background", "static_object")) & (z < 80)
        if edges:
            from scipy.spatial import cKDTree
            near = cKDTree(uv).query_ball_point(uv, 6.0)
            lo = np.array([z[n].min() for n in near])
            hi = np.array([z[n].max() for n in near])
            static &= hi / lo > 1.3
        uv, z = uv[static], z[static]
        xi, yi, ok, _ = model_pixels(run, depth.shape, size, uv)
        h, w = depth.shape
        px = {"x": size[0] / w, "y": size[1] / h}
        for ax in "xy":
            for s in SHIFTS:
                x, y = (xi + s, yi) if ax == "x" else (xi, yi + s)
                m = ok & (x >= 0) & (x < w) & (y >= 0) & (y < h)
                p = depth[np.clip(y, 0, h - 1), np.clip(x, 0, w - 1)]
                m &= np.isfinite(p) & (p > 0)
                if m.sum() < (20 if edges else 100):
                    continue
                r = np.log(p[m] / z[m])
                score[(ax, s)].append(np.mean(np.minimum(np.abs(r - np.median(r)), 1.0)))
out = []
for ax in "xy":
    vals = [np.mean(score[(ax, s)]) if score[(ax, s)] else np.nan for s in SHIFTS]
    best = list(SHIFTS)[int(np.nanargmin(vals))]
    out.append(best * px[ax])
    print(f"{run} shift {ax}: " + " ".join(f"{s:+d}:{v:.4f}" for s, v in zip(SHIFTS, vals))
          + f"  best {best:+d} model px = {best * px[ax]:+.1f} image px (n={len(score[(ax, 0)])} clips)")
sys.exit(0 if max(abs(b) for b in out) <= 3 else 1)
