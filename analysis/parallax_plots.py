"""The three figures of experiment E8 (stream S12) from the JSON written by parallax_report.py / parallax_frames.py.

  frames    error against the number of frames, the stride and the frame order: background depth error (left) and
            median car / pedestrian BEV error (right) per model, with scene-bootstrap intervals
  parallax  per depth stratum: mean |log ratio| of the single-frame and multi-frame runs and the single-image
            models against available parallax (top), and the paired difference multi − single (bottom)
  moving    measured against predicted log ratio: one row per model, single/eight-frame panels and paired interval
Usage: python analysis/parallax_plots.py frames <out.png> <model>=<report dir> [...]   (dir holds depth_*.json and
                                                        localization_*.json from the same tag)
       python analysis/parallax_plots.py parallax <out.png> <parallax json> [...]
       python analysis/parallax_plots.py moving <out.png> <moving json> [...]"""
import glob
import json
import os
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parallax import DEPTH_BINS, PARALLAX_BINS, bin_label


def read_json(path):
    with open(path) as fh:
        return json.load(fh)

# categorical slots 1-3 of the validated default palette (dataviz skill), fixed order; grey for the extra reference
SLOTS = ["#257de0", "#f47230", "#00b894", "#6b6b6b"]
REFERENCE_COLORS = ["#9b59b6", "#8c6d31"]
INK, GRID = "#1f1f1f", "#e7e7e7"
VARIANTS = [("n1", "1"), ("n2", "2"), ("n4", "4"), ("n8", "8"), ("s2", "8, ×2 stride"), ("s4", "8, ×4 stride"),
            ("shuf", "8, shuffled")]


def style(ax):
    ax.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#c2c2c2")
    ax.tick_params(colors=INK, labelsize=8)


def errorline(ax, x, est, lo, hi, color, label, ls="-", marker="o"):
    est, lo, hi = (np.asarray(v, float) for v in (est, lo, hi))
    ax.plot(x, est, ls, color=color, lw=2, marker=marker, ms=5, label=label)
    ax.fill_between(x, lo, hi, color=color, alpha=0.15, lw=0)


def frames(out, specs):
    fig, axes = plt.subplots(1, 3, figsize=(13, 3.8))
    x = np.arange(len(VARIANTS))
    for slot, spec in enumerate(specs):
        model, folder = spec.split("=")
        depth = read_json(glob.glob(f"{folder}/depth_*.json")[0])
        loc = read_json(glob.glob(f"{folder}/localization_*lidar*_center_prior.json")[0])
        run = {v: next((k.split("/")[0] for k in depth if k.split("/")[0].endswith("_" + v)
                        or (v == "n8" and k.split("/")[0] == model)), None) for v, _ in VARIANTS}
        vals = [depth[f"{run[v]}/background"]["all"] if run[v] else [np.nan] * 3 for v, _ in VARIANTS]
        errorline(axes[0], x, *zip(*vals), SLOTS[slot], model)
        for ax, cls in ((axes[1], "car"), (axes[2], "pedestrian")):
            cells = []
            for v, _ in VARIANTS:
                key = next((k for k in loc if k.startswith(f"{cls}/all/") and run[v] and k.split("/")[2] == f"{run[v]}"), None)
                cells.append(loc[key]["err"] if key else [np.nan] * 3)
            errorline(ax, x, *zip(*cells), SLOTS[slot], model)
    titles = ("Background depth: mean |log(pred / LiDAR)|", "Cars: median BEV error (m)", "Pedestrians: median BEV error (m)")
    for ax, t in zip(axes, titles):
        style(ax)
        ax.set_title(t, fontsize=9, color=INK, loc="left")
        ax.set_xticks(x, [lab for _, lab in VARIANTS], rotation=30, ha="right", fontsize=8)
        ax.set_xlabel("input frames", fontsize=8, color=INK)
    axes[0].legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(out, dpi=160)


def parallax(out, paths):
    data = [read_json(p) for p in paths]
    n_d = len(DEPTH_BINS) - 1
    fig, axes = plt.subplots(2, n_d, figsize=(3.4 * n_d, 6.2), sharex=True, sharey="row")
    nbins = len(PARALLAX_BINS) - 1
    for j in range(n_d):
        top, bottom = axes[0, j], axes[1, j]
        for slot, d in enumerate(data):
            rows = {r["row"]: r for r in d["parallax"] if r["depth"] == j}
            xs = sorted(rows)
            if not xs:
                continue
            label = d["multi"].rsplit("_", 1)[0] if "_" in d["multi"] else d["multi"]
            if len(data) == 1:
                errorline(top, xs, *zip(*[rows[i]["single"] for i in xs]), SLOTS[1], d["single"])
                errorline(top, xs, *zip(*[rows[i]["multi"] for i in xs]), SLOTS[0], d["multi"])
            else:
                top.plot(xs, [rows[i]["single"][0] for i in xs], "--", color=SLOTS[slot], lw=1.5, marker="o", ms=4,
                         label=f"{d['single']}")
                top.plot(xs, [rows[i]["multi"][0] for i in xs], "-", color=SLOTS[slot], lw=2, marker="o", ms=5,
                         label=f"{d['multi']}")
            errorline(bottom, xs, *zip(*[rows[i]["diff"] for i in xs]), SLOTS[slot if len(data) > 1 else 0], label)
        for k, ref in enumerate(data[0]["refs"]):
            rows = {r["row"]: r for r in data[0]["parallax"] if r["depth"] == j and np.isfinite(r["refs"][ref][0])}
            xs = sorted(rows)
            top.plot(xs, [rows[i]["refs"][ref][0] for i in xs], ":", color=REFERENCE_COLORS[k], lw=2, marker="s", ms=4,
                     label=f"{ref} (single image)")
        bottom.axhline(0, color=INK, lw=0.8)
        top.set_title(f"depth {bin_label(DEPTH_BINS, j)} m", fontsize=9, color=INK, loc="left")
        for ax in (top, bottom):
            style(ax)
            ax.set_xticks(range(nbins), [bin_label(PARALLAX_BINS, i) for i in range(nbins)], rotation=45, ha="right", fontsize=7)
        bottom.set_xlabel("available parallax (px)", fontsize=8, color=INK)
    axes[0, 0].set_ylabel("mean |log(pred / LiDAR)|", fontsize=8, color=INK)
    axes[1, 0].set_ylabel("multi − single (< 0: frames help)", fontsize=8, color=INK)
    axes[0, 0].legend(frameon=False, fontsize=7)
    axes[1, 0].legend(frameon=False, fontsize=7)
    fig.tight_layout()
    fig.savefig(out, dpi=160)


def moving(out, paths):
    paths = [paths] if isinstance(paths, (str, Path)) else paths
    fig, axes = plt.subplots(len(paths), 2, figsize=(8, 4 * len(paths)), sharex=True, sharey=True, squeeze=False)
    for row, path in enumerate(paths):
        d = read_json(path)
        group = d["groups"].get("moving, all", {})
        runs = [r for r in d["runs"] if r in group]
        if not runs:
            axes[row, 0].text(0.5, 0.5, "Fewer than three usable moving objects; slope unavailable",
                              ha="center", va="center", wrap=True)
            for ax in axes[row]:
                ax.set_axis_off()
            continue
        assert len(runs) == 2, "the moving control compares single and eight frames"
        for col, (ax, run) in enumerate(zip(axes[row], runs)):
            g = group[run]
            x, y = np.array(g["x"]), np.array(g["y"])
            ax.scatter(x, y, s=10, color=SLOTS[0], alpha=0.5, edgecolors="none", label="moving object")
            lim = np.array([min(x.min(), -0.5), max(x.max(), 0.5)])
            ax.plot(lim, lim, ":", color=SLOTS[3], lw=1.5, label="static-scene triangulation (slope 1)")
            ax.axhline(0, color=INK, lw=0.8)
            ax.plot(lim, g["intercept"] + g["slope"][0] * lim, "-", color=SLOTS[1], lw=2,
                    label=f"OLS slope {g['slope'][0]:+.4f} [{g['slope'][1]:+.4f}, {g['slope'][2]:+.4f}]")
            paired = group.get(f"diff:{run}") if col == 1 else None
            if paired:
                s = paired["slope"]
                ax.plot([], [], color="none", label=f"Paired n8 − n1: {s[0]:+.4f} [{s[1]:+.4f}, {s[2]:+.4f}]")
            style(ax)
            ax.set_title(f"{run}, n = {g['n']}, {g['scenes']} scenes", fontsize=9, color=INK, loc="left")
            ax.set_xlabel("predicted log(depth ratio), static-scene assumption", fontsize=8, color=INK)
            ax.legend(frameon=False, fontsize=7, loc="upper left")
        axes[row, 0].set_ylabel("measured log(pred / LiDAR) on the object", fontsize=8, color=INK)
    fig.suptitle("Moving-object bias: LiDAR scale; ego-pose geometry is an odometry upper bound; 95% scene CIs",
                 fontsize=9, color=INK)
    fig.tight_layout()
    fig.savefig(out, dpi=160)


if __name__ == "__main__":
    kind, out = sys.argv[1:3]
    {"frames": lambda: frames(out, sys.argv[3:]), "parallax": lambda: parallax(out, sys.argv[3:]),
     "moving": lambda: moving(out, sys.argv[3:])}[kind]()
    print("wrote", out)
