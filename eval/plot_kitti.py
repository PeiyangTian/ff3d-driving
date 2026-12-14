"""Figures for the KITTI depth evaluation, from the JSON files of eval/depth_kitti.py.
  gap.png             range-matched gap (moving - static) in per-instance absolute relative depth error, per
                      model, for cars, people and all groups, with 95% block-bootstrap intervals
  ratio_by_range.png  median predicted / LiDAR depth by range over all points, per model (far-range compression);
                      the models of the first round and the newer S5 models in two panels on one scale
  vggt_frames.png     the same gap for VGGT (and Pi3, second panel, when present) with 1, 2, 4 and 8 input frames
All figures are saved as vector PDF and PNG at exactly 6.5 inches wide, with fonts >=7 pt.
Usage: FF3D_OUTPUT_SET=kitti python eval/plot_kitti.py [--fit static] [--in DIR] [--out DIR]"""
import argparse
import json
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.text import Text  # noqa: E402

sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datasets")]
from nuscenes_io import OUT  # noqa: E402

FIRST = ["vggt", "cut3r", "mast3r", "monst3r", "dav2_metric"]
NEWER = ["pi3", "unidepth_v2", "mapanything"]
MODELS = FIRST + NEWER
# fixed categorical order of the reference palette (dataviz skill), one hue per model, never cycled
COLORS = {"vggt": "#257de0", "cut3r": "#f47230", "mast3r": "#00b894", "monst3r": "#f2a600", "dav2_metric": "#ee7fac",
          "pi3": "#008a17", "unidepth_v2": "#6a4ce2", "mapanything": "#ec4647"}
MARKERS = {"vggt": "o", "cut3r": "s", "mast3r": "^", "monst3r": "D", "dav2_metric": "v", "pi3": "P",
           "unidepth_v2": "X", "mapanything": "h"}
BINS = ["0-10", "10-20", "20-30", "30-50", "50-80"]
INK, MUTED = "#1f1f1f", "#8a8a8a"
LABELS = {"vggt": "VGGT", "cut3r": "CUT3R", "mast3r": "MASt3R", "monst3r": "MonST3R",
          "dav2_metric": "DAv2 Metric", "pi3": "Pi3", "unidepth_v2": "UniDepth V2", "mapanything": "MapAnything"}
plt.rcParams.update({"font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8,
                     "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7,
                     "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.bbox": None})


def save_figure(fig, out, name):
    """Keep the PDF media box at text width; tight cropping changes its physical scale."""
    fig.canvas.draw()
    assert abs(fig.get_figwidth() - 6.5) < 1e-9
    assert all(t.get_fontsize() >= 7 for t in fig.findobj(Text) if t.get_text())
    for extension in ("pdf", "png"):
        fig.savefig(f"{out}/{name}.{extension}", dpi=240)
    plt.close(fig)


def style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(MUTED)
    ax.tick_params(colors=INK, labelsize=7)
    ax.grid(axis="x", color="#e6e6e6", linewidth=0.8)
    ax.set_axisbelow(True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fit", default="static")
    ap.add_argument("--in", dest="src", default=f"{OUT}/eval/depth_kitti")
    ap.add_argument("--out", default=f"{OUT}/eval/depth_kitti")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    res = {m: json.load(open(f"{args.src}/{m}.json")) for m in MODELS + [f"{b}_n{k}" for b in ("vggt", "pi3") for k in (1, 2, 4)]
           if os.path.exists(f"{args.src}/{m}.json")}
    models = [m for m in MODELS if m in res]

    assert models, f"no result JSON in {args.src}"
    tier = "LiDAR" if args.fit in ("static", "all", "background") else (
        "odometry upper bound" if args.fit == "ego_motion" else "LiDAR-free")
    fig, axes = plt.subplots(1, 3, figsize=(6.5, 0.95 + 0.29 * len(models)), sharey=True, layout="constrained")
    for ax, group in zip(axes, ("car", "person", "all")):
        for y, m in enumerate(models):
            g = res[m]["gaps"].get(f"{args.fit}/{group}/abs_err")
            if not g or g["value"] is None or g["value"] != g["value"]:
                continue
            ax.plot([100 * g["ci"][0], 100 * g["ci"][1]], [y, y], color=COLORS[m], linewidth=2, solid_capstyle="round")
            ax.plot(100 * g["value"], y, MARKERS[m], color=COLORS[m], markersize=5, markeredgecolor="white", markeredgewidth=0.6)
        ax.axvline(0, color=MUTED, linewidth=1)
        ax.set_title({"car": "Cars", "person": "People", "all": "All class groups"}[group], color=INK)
        ax.set_xlabel("Moving − static (pp)", color=INK)
        style(ax)
    axes[0].set_yticks(range(len(models)), [LABELS[m] for m in models])
    axes[0].invert_yaxis()
    fig.suptitle(f"Range-matched instance error gap · {args.fit} scale ({tier}) · 95% block CI", fontsize=9, color=INK)
    save_figure(fig, args.out, "gap")

    panels = [p for p in ([m for m in FIRST if m in res], [m for m in NEWER if m in res]) if p]
    fig, axes = plt.subplots(1, len(panels), figsize=(6.5, 2.8), sharey=True, squeeze=False, layout="constrained")
    for ax, group in zip(axes[0], panels):
        for m in group:
            ys = [res[m]["points"].get(f"{args.fit}/all_points/{b}", {}) for b in BINS]
            xs = [i for i, s in enumerate(ys) if s.get("n")]
            ax.fill_between(xs, [ys[i]["median_ratio_ci"][0] for i in xs], [ys[i]["median_ratio_ci"][1] for i in xs],
                            color=COLORS[m], alpha=0.15, linewidth=0)
            ax.plot(xs, [ys[i]["median_ratio"] for i in xs], color=COLORS[m], linewidth=1.3, marker=MARKERS[m], markersize=4,
                    markeredgecolor="white", markeredgewidth=0.5, label=LABELS[m])
        ax.axhline(1, color=MUTED, linewidth=1)
        ax.set_xticks(range(len(BINS)), BINS)
        ax.set_xlabel("LiDAR z-depth (m)")
        ax.legend(frameon=False, loc="lower left")
        style(ax)
        ax.grid(axis="y", color="#e6e6e6", linewidth=0.8)
        ax.set_xlim(-0.3, len(BINS) - 0.1)
    axes[0][0].set_ylabel("Median predicted / LiDAR", color=INK)
    fig.suptitle(f"All-point depth ratio · {args.fit} scale ({tier}) · 95% block CI", fontsize=9, color=INK)
    save_figure(fig, args.out, "ratio_by_range")

    series = [(base, [r for r in (f"{base}_n1", f"{base}_n2", f"{base}_n4", base) if r in res]) for base in ("vggt", "pi3")]
    series = [(base, runs) for base, runs in series if len(runs) > 1]
    if series:
        fig, axes = plt.subplots(1, len(series), figsize=(6.5, 2.65), sharey=True, squeeze=False, layout="constrained")
        for ax, (base, runs) in zip(axes[0], series):
            frames = [int(r.split("_n")[1]) if "_n" in r else 8 for r in runs]
            for group, ls, mk in (("all", "-", "o"), ("car", "--", "s"), ("person", ":", "^")):
                gs = [res[r]["gaps"].get(f"{args.fit}/{group}/abs_err") for r in runs]
                pts = [(f, g) for f, g in zip(frames, gs) if g and g["value"] == g["value"]]
                if not pts:
                    continue
                x = [f for f, _ in pts]
                ax.fill_between(x, [100 * g["ci"][0] for _, g in pts], [100 * g["ci"][1] for _, g in pts],
                                color=COLORS[base], alpha=0.1, linewidth=0)
                ax.plot(x, [100 * g["value"] for _, g in pts], ls, marker=mk, color=COLORS[base], linewidth=1.3, markersize=4,
                        markeredgecolor="white", markeredgewidth=0.5, label=group)
            ax.axhline(0, color=MUTED, linewidth=1)
            ax.set_xscale("log", base=2)
            ax.set_xticks([1, 2, 4, 8], ["1", "2", "4", "8"])
            ax.set_xlabel("Input frames", color=INK)
            ax.set_title(LABELS[base], color=INK)
            ax.legend(frameon=False)
            style(ax)
            ax.grid(axis="y", color="#e6e6e6", linewidth=0.8)
        axes[0][0].set_ylabel("Moving − static error (pp)", color=INK)
        fig.suptitle(f"Frame count and instance error gap · {args.fit} scale ({tier}) · 95% block CI", fontsize=9, color=INK)
        save_figure(fig, args.out, "vggt_frames")
    print("figures in", args.out)


if __name__ == "__main__":
    main()
