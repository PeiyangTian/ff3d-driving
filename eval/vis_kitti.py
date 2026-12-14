"""One KITTI clip as a column of panels: the reference image with the labelled scan (red moving, blue static
objects, grey background), then each model's depth after the per-clip static-point scale, with the LiDAR depth
drawn as dots on the same colour scale so that disagreements show as dots that differ from the map behind them.
Usage: FF3D_OUTPUT_SET=kitti python eval/vis_kitti.py <clip_id> <out.png> [model ...]"""
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "datasets")]
import kitti_io  # noqa: E402
from depth_kitti import lidar, model_pixels  # noqa: E402
from nuscenes_io import OUT, load_clips  # noqa: E402

MAX_DEPTH = 50.0


def colorize(d):
    v = (255 * (1 - np.clip(d / MAX_DEPTH, 0, 1))).astype(np.uint8)
    out = cv2.applyColorMap(v, cv2.COLORMAP_TURBO)
    out[~(d > 0)] = 0
    return out


def main():
    clip_id, out_path, models = sys.argv[1], sys.argv[2], sys.argv[3:] or ["vggt", "cut3r", "mast3r", "monst3r", "dav2_metric"]
    clip = next(c for c in load_clips() if c["clip_id"] == clip_id)
    f = kitti_io.frame(clip["sample_data_tokens"][clip["ref_index"]])
    W, H = f["size"]
    img = cv2.imread(f["path"])
    uv, z, sem, _ = lidar(clip)
    cat = kitti_io.category(sem)
    u, v = np.round(uv).astype(int).T
    top = img.copy()
    for k, col in (("background", (170, 170, 170)), ("static_object", (224, 125, 37)), ("moving", (71, 70, 236))):
        for a, b in zip(u[cat == k], v[cat == k]):
            cv2.circle(top, (a, b), 1, col, -1)
    cv2.putText(top, f"{clip_id}: red moving, blue static objects, grey background", (8, 20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 2)
    panels = [top]
    for m in models:
        path = f"{OUT}/recon/{m}/{clip_id}.npz"
        if not os.path.exists(path):
            continue
        depth = np.load(path)["depth"].astype(float)
        xi, yi, ok, (sx, sy, x0, y0) = model_pixels(m, depth.shape, (W, H), uv)
        pred = depth[yi, xi]
        fit = ok & (pred > 0) & np.isin(cat, ["background", "static_object"]) & (z < 80)
        s = float(np.median(z[fit] / pred[fit]))
        # back to the full image: every image pixel takes the model pixel it maps to (crop margins stay black)
        gx, gy = np.meshgrid(np.arange(W), np.arange(H))
        mx = np.round((gx + 0.5) * sx - 0.5 - x0).astype(int)
        my = np.round((gy + 0.5) * sy - 0.5 - y0).astype(int)
        inside = (mx >= 0) & (mx < depth.shape[1]) & (my >= 0) & (my < depth.shape[0])
        full = np.zeros((H, W))
        full[inside] = depth[my[inside], mx[inside]] * s
        panel = colorize(full)
        colors = colorize(z[None, :])[0]
        for a, b, c in zip(u, v, colors):
            cv2.circle(panel, (a, b), 2, (0, 0, 0), -1)
            cv2.circle(panel, (a, b), 1, tuple(int(x) for x in c), -1)
        cv2.putText(panel, f"{m} x {s:.3g} (static-point fit); dots: LiDAR; 0-{MAX_DEPTH:.0f} m", (8, 20),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 2)
        panels.append(panel)
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    cv2.imwrite(out_path, np.concatenate(panels, 0))
    print("wrote", out_path)


if __name__ == "__main__":
    main()
