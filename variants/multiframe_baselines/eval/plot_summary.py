"""Summary figures from the eval outputs for oracle_gt masks. Run localization.py and depth.py first.
  recall.png  recall against the distance threshold, per class and per scale method
  depth.png   predicted / LiDAR depth by range, with and without alignment; VGGT error by number of frames
  scale_choice.png  recall at 2 m for each way of getting scale, with bootstrap intervals
Writes outputs/eval/oracle_gt/figures/.
Usage: python eval/plot_summary.py"""
import csv
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datasets"))
from metrics import cluster_bootstrap  # noqa: E402
from nuscenes_io import OUT, OUTPUT_SET, load_clips  # noqa: E402

# Colour follows the model in every panel. The four hues are validated in this order for neighbouring
# series (colour-blind safe on white); orange and yellow are too close to sit next to each other, so keep
# the order. Three have low contrast on white, so every series also gets its own marker and a label.
MODELS = {"vggt": ("VGGT", "#257de0", "o"), "mast3r": ("MASt3R (pairs)", "#f47230", "s"),
          "cut3r": ("CUT3R", "#00b894", "^"), "monst3r": ("MonST3R (pairs)", "#f2a600", "v")}
CEILING = ("LiDAR in the mask (upper bound)", "#8a8a8a", "D")
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
THRESHOLDS = (0.5, 1.0, 2.0, 4.0)
RANGE_BINS = ((0, 10), (10, 20), (20, 30), (30, 50))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": INK, "axes.labelcolor": MUTED,
                     "axes.edgecolor": GRID, "xtick.color": MUTED, "ytick.color": MUTED, "axes.titlesize": 10.5,
                     "axes.titleweight": "bold", "axes.titlelocation": "left"})
EVAL = f"{OUT}/eval/oracle_gt"
FIGURES = os.environ.get("FF3D_FIGURE_DIR", f"{EVAL}/figures")
UNIT = os.environ.get("FF3D_BOOTSTRAP_UNIT", "clip")
SET_LABEL = "nuScenes-" + (OUTPUT_SET or "mini")
CLIPS = load_clips()
N_CLIPS = len(CLIPS)
N_SCENES = len({c["scene"] for c in CLIPS})


def rows(run, key="center_prior", name=None):
    """Per-object rows of one run from the evaluation called `name` (each evaluation has its own clip set)."""
    name = name or os.environ.get("FF3D_EVAL_NAME", "localization")
    path = f"{EVAL}/rows/{name}/{run.replace('/', '_')}__{key}.csv"
    return list(csv.DictReader(open(path))) if os.path.exists(path) else None


def style(ax):
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(length=0)


def line(ax, x, y, spec, label_end=True):
    name, color, marker = spec
    ax.plot(x, y, color=color, lw=2, marker=marker, ms=8, mec="white", mew=1.5, label=name,
            solid_capstyle="round", solid_joinstyle="round", clip_on=False)
    return (y[-1], name) if label_end else None


def end_labels(ax, x_end, ends, min_gap):
    """Name each line at its right end, but only where the ends are far enough apart to stay readable.
    The legend carries the rest."""
    ends = sorted(e for e in ends if e)
    for i, (y, name) in enumerate(ends):
        clear = all(abs(y - o) >= min_gap for j, (o, _) in enumerate(ends) if j != i)
        if clear:
            ax.annotate(name, (x_end, y), xytext=(8, 0), textcoords="offset points", va="center", fontsize=8.5, color=INK)


os.makedirs(FIGURES, exist_ok=True)

# ---- recall against the threshold --------------------------------------------------------------------
columns = (("lidar", "Scale fitted to LiDAR (upper bound)"),
           ("ego_or_ground", "Scale from ego motion, ground plane when still"),
           ("ground_plane", "Scale from the ground plane"), ("native", "Model's own metric output"))
fig, axes = plt.subplots(2, len(columns), figsize=(20.5, 7.4), sharey=True)
ceiling = rows("lidar_oracle/native")
for r, label in enumerate(("car", "pedestrian")):
    for c, (scale, title) in enumerate(columns):
        ax, ends, x = axes[r, c], [], np.arange(len(THRESHOLDS))
        def recall(rs):
            return [100 * np.mean([q[f"hit@{t:g}"] == "True" for q in rs if q["label"] == label]) for t in THRESHOLDS]
        ends.append(line(ax, x, recall(ceiling), CEILING))
        for model, spec in MODELS.items():
            rs = rows(f"{model}/{scale}")
            if rs:
                ends.append(line(ax, x, recall(rs), spec))
        end_labels(ax, x[-1], ends, min_gap=5)
        n = sum(q["label"] == label for q in ceiling)
        if r == 0:
            ax.set_title(title)
        if c == 0:
            ax.set_ylabel(f"Recall, {label}s (n = {n})")
        ax.set_xticks(x, [f"{t:g} m" for t in THRESHOLDS])
        ax.set_xlim(-0.3, len(THRESHOLDS) - 1 + 1.6)
        ax.set_ylim(0, 100)
        ax.set_yticks(range(0, 101, 25), [f"{v}%" for v in range(0, 101, 25)])
        style(ax)
        if r == 1:
            ax.set_xlabel("BEV centre distance threshold")
axes[0, 0].legend(loc="upper left", frameon=False, fontsize=8.5)
fig.suptitle(f"Recall of lifted 3D centres on {SET_LABEL} ({N_CLIPS} clips, {N_SCENES} scenes), "
             "CAM_FRONT, oracle masks, class-prior offset applied",
             x=0.01, ha="left", fontsize=12, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.96))
fig.savefig(f"{FIGURES}/recall.png", dpi=110, facecolor="white")

# ---- depth by range, and VGGT by number of frames ------------------------------------------------------
fig, axes = plt.subplots(1, 3, figsize=(15.5, 4.3))
x = np.arange(len(RANGE_BINS))
with open(f"{EVAL}/{os.environ.get('FF3D_DEPTH_NAME', 'depth')}.json") as fh:
    depth = json.load(fh)
for ax, scale, title in ((axes[0], "lidar", "After one LiDAR-fitted scale per clip"), (axes[1], "native", "Model's own metric output, no alignment")):
    ends, values = [], []
    for model, spec in MODELS.items():
        if f"{model}/{scale}" in depth:
            y = [depth[f"{model}/{scale}"][f"background/{lo}-{hi}"]["median_ratio"] for lo, hi in RANGE_BINS]
            ends.append(line(ax, x, y, spec))
            values.extend(v for v in y if np.isfinite(v))
    ax.axhline(1, color=MUTED, lw=1)
    ax.annotate("exact", (x[-1] + 1.3, 1), va="bottom", ha="right", fontsize=8.5, color=MUTED)
    upper = max(1.1, 1.05 * max(values, default=1.0))
    end_labels(ax, x[-1], ends, min_gap=0.05 * upper)
    ax.set_title(title)
    ax.set_xticks(x, [f"{lo}–{hi} m" for lo, hi in RANGE_BINS])
    ax.set_xlim(-0.4, len(RANGE_BINS) - 1 + 1.35)
    ax.set_ylim(0, upper)
    ax.set_xlabel("LiDAR range")
    ax.set_ylabel("Median predicted / LiDAR depth, background")
    style(ax)

ax, frames, ends = axes[2], (1, 2, 4, 8), []
runs = {1: "vggt_n1/lidar", 2: "vggt_n2/lidar", 4: "vggt_n4/lidar", 8: "vggt/lidar"}
if all(rows(v, "center", "localization_frames") for v in runs.values()):
    for label, marker in (("car", "o"), ("pedestrian", "s")):
        y = []
        for n in frames:
            err = np.array([float(q["err"]) for q in rows(runs[n], "center", "localization_frames") if q["label"] == label])
            y.append(np.median(err[np.isfinite(err)]))
        ends.append(line(ax, np.arange(len(frames)), y, (f"VGGT, {label}s", MODELS["vggt"][1], marker)))
    end_labels(ax, len(frames) - 1, ends, min_gap=0.3)
    ax.set_xticks(range(len(frames)), [str(n) for n in frames])
    ax.set_xlim(-0.3, len(frames) - 1 + 1.5)
    ax.set_ylim(0, 4)
    ax.set_xlabel("Input frames (12 Hz, ending at the reference frame)")
    ax.set_ylabel("Median BEV centre error (m)")
    ax.set_title("VGGT, LiDAR-fitted scale, by number of frames")
    style(ax)
    ax.legend(loc="lower left", frameon=False, fontsize=8.5)
if not ends:
    ax.set_axis_off()
    ax.text(0.5, 0.5, "Frame-count experiment not run for this set", ha="center", transform=ax.transAxes)
fig.suptitle(f"Depth against LiDAR by range ({SET_LABEL}, {N_CLIPS} clips, {N_SCENES} scenes)",
             x=0.01, ha="left", fontsize=12, fontweight="bold")
handles, labels = axes[0].get_legend_handles_labels()
fig.legend(handles, labels, loc="lower center", ncol=len(MODELS), frameon=False, fontsize=9)
fig.tight_layout(rect=(0, 0.08, 1, 0.94))
fig.savefig(f"{FIGURES}/depth.png", dpi=110, facecolor="white")
# ---- recall at 2 m by choice of scale, with intervals ------------------------------------------------------
scales = (("lidar", "LiDAR fit"), ("ego_or_ground", "Ego motion"), ("mono_depth_focal", "Metric depth"),
          ("ground_plane", "Ground plane"), ("native", "None"))
# the single-image baseline is not one of the reconstruction models: neutral dark grey, last in the group
series = dict(MODELS, dav2_metric=("Single-image metric depth", "#4d4d4d", "X"))
fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.4), sharey=True)
for ax, label in zip(axes, ("car", "pedestrian")):
    top = 100 * np.mean([q["hit@2"] == "True" for q in ceiling if q["label"] == label])
    ax.axhline(top, color=CEILING[1], lw=2)
    ax.annotate("LiDAR depth in the same masks (upper bound)", (len(scales) - 0.5, top), xytext=(0, 4),
                textcoords="offset points", ha="right", fontsize=8.5, color=INK)
    for k, (model, (name, color, marker)) in enumerate(series.items()):
        xs, ys, err = [], [], []
        for j, (scale, _) in enumerate(scales):
            rs = rows(f"{model}/{scale}")
            if not rs:
                continue
            clips = {c["scene"]: [] for c in CLIPS} if UNIT == "scene" else {}
            for q in rs:
                if q["label"] == label:
                    clips.setdefault(q[UNIT], []).append(q["hit@2"] == "True")
            groups = [np.array(v, float) for v in clips.values()]
            y = 100 * np.concatenate(groups).mean()
            lo, hi = cluster_bootstrap(groups, np.mean, 1000)
            xs.append(j + 0.15 * (k - (len(series) - 1) / 2))
            ys.append(y)
            err.append((y - 100 * lo, 100 * hi - y))
        ax.errorbar(xs, ys, yerr=np.array(err).T, fmt=marker, color=color, ms=7.5, mec="white", mew=1.2,
                    elinewidth=1.4, label=name if label == "car" else None)
    ax.set_xticks(range(len(scales)), [n for _, n in scales])
    ax.set_xlim(-0.5, len(scales) - 0.5)
    ax.set_ylim(0, 100)
    ax.set_yticks(range(0, 101, 25), [f"{v}%" for v in range(0, 101, 25)])
    ax.set_title(f"{label.capitalize()}s (n = {sum(q['label'] == label for q in ceiling)})")
    ax.set_xlabel("Scale from")
    style(ax)
axes[0].set_ylabel("Within 2 m of the box center")
fig.legend(loc="lower center", ncol=len(series), frameon=False, fontsize=9)
fig.suptitle(f"Scale choice on {SET_LABEL}: {N_CLIPS} clips, {N_SCENES} scenes; oracle masks, center_prior",
             x=0.01, ha="left", fontsize=11, fontweight="bold")
fig.tight_layout(rect=(0, 0.07, 1, 0.91))
fig.savefig(f"{FIGURES}/scale_choice.png", dpi=160, facecolor="white")
print("saved", FIGURES)
