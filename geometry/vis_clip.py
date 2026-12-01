"""Draw one clip: masks on the image, scaled depth with its error at the LiDAR pixels, and a bird's-eye view
of ground truth against the lifted centres. Saves outputs/vis/<mask_source>/<clip_id>__<model>_<scale>.png
Usage: python geometry/vis_clip.py <clip_id> <model>/<scale_method> <mask_source>"""
import json
import os
import sys

import cv2
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{CODE}/datasets", f"{CODE}/eval"]
from gt_filter import scored  # noqa: E402
from metrics import depth_errors  # noqa: E402
from nuscenes_io import OUT, cam_to_ego, frame, ground_truth, lidar_in_camera, load_clips  # noqa: E402

COLORS = {"car": "#1f77b4", "pedestrian": "#ff7f0e"}

clip_id, run, mask_source = sys.argv[1:4]
model = run.split("/")[0]
clip = next(c for c in load_clips() if c["clip_id"] == clip_id)
ref = clip["ref_index"]
f = frame(clip["sample_data_tokens"][ref])
W, H = f["size"]
img = np.asarray(Image.open(f["path"]).convert("RGB"))
m = np.load(f"{OUT}/masks/{mask_source}/{clip_id}.npz")
with open(f"{OUT}/lifted/{mask_source}/{run}/{clip_id}.json") as fh:
    lifted = json.load(fh)
with open(f"{OUT}/lifted/{mask_source}/lidar_oracle/native/{clip_id}.json") as fh:
    oracle = json.load(fh)
gt = scored(ground_truth(f["token"]))
uv, xyz = lidar_in_camera(f["token"])

fig = plt.figure(figsize=(21, 13))
ax = fig.add_subplot(2, 2, 1)
canvas = img.astype(float) / 255
for k, mk in enumerate(m["masks"][ref]):
    canvas[mk] = 0.5 * canvas[mk] + 0.5 * np.array(matplotlib.colors.to_rgb(COLORS[str(m["labels"][k])]))
ax.imshow(canvas)
for k, (x0, y0, x1, y1) in enumerate(m["boxes"]):
    ax.text(x0, y0 - 4, str(int(m["track_ids"][k])), color="white", fontsize=8,
            bbox=dict(facecolor=COLORS[str(m["labels"][k])], edgecolor="none", pad=1))
ax.set_title(f"{clip_id}: {mask_source} masks (numbers are track ids)")
ax.axis("off")

ax = fig.add_subplot(2, 2, 2)
if model != "lidar_oracle":
    r = np.load(f"{OUT}/recon/{model}/{clip_id}.npz")
    depth = cv2.resize(r["depth"], (W, H), interpolation=cv2.INTER_NEAREST) * lifted["scale"]
    im = ax.imshow(depth, cmap="turbo", vmin=2, vmax=60)
    fig.colorbar(im, ax=ax, fraction=0.03, pad=0.01, label="scaled depth (m)", location="left")
    lu, lv = np.round(uv[:, 0]).astype(int), np.round(uv[:, 1]).astype(int)
    rel = depth[lv, lu] / xyz[:, 2] - 1
    sc = ax.scatter(uv[:, 0], uv[:, 1], c=rel, s=5, cmap="coolwarm", vmin=-0.5, vmax=0.5, edgecolors="k", linewidths=0.1)
    fig.colorbar(sc, ax=ax, fraction=0.03, pad=0.01, label="pred / LiDAR - 1 at the LiDAR pixels")
    ax.set_title(f"{run}: depth, scale {lifted['scale']:.2f}, AbsRel at the LiDAR pixels "
                 f"{depth_errors(depth[lv, lu], xyz[:, 2])['abs_rel']:.3f}")
ax.axis("off")

ax = fig.add_subplot(2, 1, 2)
pts = cam_to_ego(f, xyz)
keep = pts[:, 2] > 0.3  # drop ground returns so that objects stand out
ax.scatter(pts[keep, 0], pts[keep, 1], s=1, c="0.75", label="LiDAR above 0.3 m")
for g in gt:
    c, (w, l, _) = np.array(g["center"][:2]), g["wlh"]
    R = np.array([[np.cos(g["yaw"]), -np.sin(g["yaw"])], [np.sin(g["yaw"]), np.cos(g["yaw"])]])
    corners = c + np.array([[l, w], [l, -w], [-l, -w], [-l, w], [l, w]]) / 2 @ R.T
    ax.plot(corners[:, 0], corners[:, 1], color=COLORS[g["label"]], lw=1.2)
    ax.plot(*c, "+", color=COLORS[g["label"]], ms=7)
for res, marker, name in ((oracle, "s", "lidar_oracle"), (lifted, "o", run)):
    xy = np.array([o["center"][:2] for o in res["objects"]]).reshape(-1, 2)
    ax.scatter(xy[:, 0], xy[:, 1], marker=marker, s=38, facecolors="none" if marker == "s" else "red",
               edgecolors="k" if marker == "s" else "darkred", linewidths=1, label=name, zorder=3)
    if marker == "o":
        for o in res["objects"]:
            ax.text(o["center"][0] + 0.4, o["center"][1], str(o["track_id"]), fontsize=7, color="darkred")
ax.plot(0, 0, "k^", ms=10)
ax.set_xlim(-2, 55)
ax.set_ylim(-22, 22)
ax.set_aspect("equal")
ax.set_xlabel("ego x, forward (m)")
ax.set_ylabel("ego y, left (m)")
ax.grid(alpha=0.3)
ax.legend(loc="upper right")
ax.set_title("Bird's-eye view: boxes and + are ground truth (blue car, orange pedestrian); squares LiDAR ceiling; red dots lifted centres")
os.makedirs(f"{OUT}/vis/{mask_source}", exist_ok=True)
path = f"{OUT}/vis/{mask_source}/{clip_id}__{run.replace('/', '_')}.png"
fig.tight_layout()
fig.savefig(path, dpi=70)
print("saved", path)
