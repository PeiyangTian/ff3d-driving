"""Render the report's vector figures from pull_numbers.py's frozen table inputs.

Usage from report/: .venv/Scripts/python scripts/plot_results.py
No fitting, evaluation or model selection occurs here.
"""
import json
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.text import Text

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
DATA = json.loads((ROOT / "data/plot_data.json").read_text())
plt.rcParams.update({"font.size": 8, "axes.titlesize": 9, "axes.labelsize": 8,
                     "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7,
                     "pdf.fonttype": 42, "savefig.bbox": None})
MARKERS = ["o", "s", "^", "D", "v", "P", "X", "h", "*"]
COLORS = ["#151515", "#707070", "#225588", "#887733", "#558866", "#775588", "#883333"]


def values(s):
    return np.array([float(x) for x in re.findall(r"[+-]?\d+(?:\.\d+)?", s)])


def style(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="x", color="0.88", linewidth=0.6)
    ax.set_axisbelow(True)


def save(fig, name):
    fig.canvas.draw()
    assert fig.get_figwidth() == 6.5
    assert all(t.get_fontsize() >= 7 for t in fig.findobj(Text) if t.get_text())
    fig.savefig(OUT / (name + ".pdf"))
    plt.close(fig)


def budget():
    fig, axes = plt.subplots(1, 2, figsize=(6.5, 3.8), sharey=True)
    rows = DATA["budget"]
    for c, ax in enumerate(axes):
        for j, row in enumerate(rows):
            for metric, offset, marker, fill in (("R@1", 0.12, "s", "white"), ("R@2", -0.12, "o", "0.15")):
                v = values(row["classes"][c][metric])
                y = len(rows) - 1 - j + offset
                ax.errorbar(v[0], y, xerr=[[v[0] - v[1]], [v[2] - v[0]]], fmt=marker,
                            color="0.15", markerfacecolor=fill, markersize=4, linewidth=0.8, capsize=2)
        ax.set(xlim=(0, 100), xlabel="Recall (%)", title=("Cars" if c == 0 else "Pedestrians"))
        ax.set_yticks(range(len(rows)), [r["label"] for r in rows][::-1])
        ax.tick_params(axis="y", length=0)
        style(ax)
    axes[0].plot([], [], "s", mfc="white", color="0.15", label="within 1 m")
    axes[0].plot([], [], "o", color="0.15", label="within 2 m")
    fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center", ncol=2,
               bbox_to_anchor=(0.66, 0.005), frameon=False)
    fig.subplots_adjust(left=0.34, right=0.98, bottom=0.17, top=0.92, wspace=0.14)
    save(fig, "error_budget")


def depth():
    fig, axes = plt.subplots(1, 2, figsize=(6.5, 2.5), sharey=True)
    for i, row in enumerate(DATA["depth"]):
        ax = axes[0 if i < 5 else 1]
        ax.plot([5, 15, 25, 40], row["ratios"], marker=MARKERS[i], linestyle=["-", "--", "-.", ":"][i % 4],
                color=COLORS[i], markersize=4, linewidth=1, label=row["model"])
    for ax, title in zip(axes, ("Original models and Depth Anything V2", "Pi3 and metric monocular depth")):
        ax.axhline(1, color="0.6", linewidth=0.7)
        ax.set(xlabel="LiDAR depth bin (m)", title=title, ylim=(0.65, 1.12), xticks=[5, 15, 25, 40], xticklabels=["0â€“10", "10â€“20", "20â€“30", "30â€“50"])
        ax.legend(frameon=False, loc="lower left")
        style(ax)
    axes[0].set_ylabel("Median predicted / LiDAR depth")
    fig.subplots_adjust(left=0.09, right=0.98, bottom=0.19, top=0.88, wspace=0.1)
    save(fig, "depth_ratio")


def recall():
    fig, axes = plt.subplots(1, 2, figsize=(6.5, 3.0), sharey=True)
    for ax, cls in zip(axes, ("car", "pedestrian")):
        for i, row in enumerate(r for r in DATA["recall_by_class"] if r["class"] == cls):
            vv = np.array([values(r["R@2"]) for r in row["rows"]])
            x = np.array([5, 15, 25, 40]) + (i - 1.5) * 0.35
            ax.errorbar(x, vv[:, 0], yerr=[vv[:, 0]-vv[:, 1], vv[:, 2]-vv[:, 0]], marker=MARKERS[i],
                        linestyle=["-", "--", "-.", ":"][i], color=COLORS[i], markersize=3.5, linewidth=0.8, capsize=1.5, label=row["model"])
        ax.set(xlabel="LiDAR range bin (m)", title=cls.title(), ylim=(0, 103),
               xticks=[5, 15, 25, 40], xticklabels=["0â€“10", "10â€“20", "20â€“30", "30â€“50"])
        style(ax)
    axes[0].set_ylabel("Recall within 2 m (%)")
    fig.legend(*axes[0].get_legend_handles_labels(), frameon=False, ncol=2, loc="lower center")
    fig.subplots_adjust(left=0.09, right=0.98, bottom=0.29, top=0.89, wspace=0.1)
    save(fig, "recall_range")


def learning():
    fig, axes = plt.subplots(1, 2, figsize=(6.5, 2.7), sharey=True)
    for ax, cls in zip(axes, ("car", "pedestrian")):
        for i, (key, label) in enumerate((("center_head", "Lifting head"), ("center_head_mlp", "Neural regressor"), ("center_head_shuffled", "Shuffled targets"))):
            rows = [r for r in DATA["learning"] if r["class"] == cls and r["head"] == key]
            x = [int(r["selected train scenes"]) for r in rows]
            v = np.array([values(r["R@2 [95%]"]) for r in rows])
            ax.plot(x, v[:, 0], marker=MARKERS[i], linestyle=["-", "--", ":"][i], color=COLORS[i], markersize=3.5, label=label)
            ax.fill_between(x, v[:, 1], v[:, 2], color=COLORS[i], alpha=0.09)
        ax.set(xscale="log", xticks=x, xticklabels=x, xlabel="Selected training scenes (log scale)", title=cls.title(), ylim=(45, 90))
        style(ax)
    axes[0].set_ylabel("Recall within 2 m (%)")
    axes[0].legend(frameon=False, loc="lower right")
    fig.subplots_adjust(left=0.09, right=0.98, bottom=0.2, top=0.89, wspace=0.1)
    save(fig, "head_learning")


def kitti():
    fig, axes = plt.subplots(1, 2, figsize=(6.5, 3.3), sharey=True)
    models = ["vggt", "vggt_n1", "cut3r", "mast3r", "monst3r", "dav2_metric", "pi3", "unidepth_v2", "mapanything"]
    names = ["VGGT", "VGGT (one image)", "CUT3R", "MASt3R", "MonST3R", "Depth Anything V2", "Pi3", "UniDepth V2", "MapAnything"]
    for ax, key, title in zip(axes, ("car abs", "person abs"), ("Cars", "People")):
        for j, m in enumerate(models):
            v = values(DATA["kitti"][m]["gap"][key])
            ax.errorbar(v[0], len(models)-1-j, xerr=[[v[0]-v[1]], [v[2]-v[0]]], fmt=MARKERS[j], color=COLORS[j%len(COLORS)], markersize=4, capsize=2)
        ax.axvline(0, color="0.6", linewidth=0.8)
        ax.set(yticks=range(len(models)), yticklabels=names[::-1], xlabel="Moving âˆ’ static AbsRel (pp)", title=title)
        style(ax)
    fig.subplots_adjust(left=0.23, right=0.98, bottom=0.18, top=0.9, wspace=0.1)
    save(fig, "kitti_gap")
    fig, ax = plt.subplots(figsize=(6.5, 2.5))
    rows = DATA["kitti_frames"]
    for key, label, marker in (("car gap", "Cars", "o"), ("gap (all groups)", "All groups", "s")):
        vv = np.array([values(r[key]) for r in rows])
        x = [int(r["frames"]) for r in rows]
        ax.errorbar(x, vv[:, 0], yerr=[vv[:, 0]-vv[:, 1], vv[:, 2]-vv[:, 0]], marker=marker,
                    color="0.15" if label == "Cars" else "0.5", linestyle="-" if label == "Cars" else "--", capsize=2, label=label)
    ax.set(xscale="log",xticks=x,xticklabels=x,xlabel="VGGT input frames (log spacing)", ylabel="Moving âˆ’ static AbsRel (pp)")
    ax.legend(frameon=False)
    style(ax)
    fig.subplots_adjust(left=0.1, right=0.98, bottom=0.19, top=0.96)
    save(fig, "kitti_frames")


if __name__ == "__main__":
    budget()
    depth()
    recall()
    learning()
    kitti()
    if "clarity" in DATA:
        import plot_clarity
        plot_clarity.render(DATA["clarity"],ROOT,style,save,values)
    if "settled_comparison" in DATA:
        import plot_pass5
        plot_pass5.render(DATA["settled_comparison"],ROOT,style,save)
    if "completion" in DATA:
        import plot_pass6
        plot_pass6.render(DATA["completion"],ROOT,style,save)
    if "backbones" in DATA:
        import plot_pass8
        plot_pass8.render(DATA["backbones"],ROOT,style,save,values)
    if "complete_recipe" in DATA:
        import plot_pass9
        plot_pass9.render(DATA["complete_recipe"],ROOT,style,save)
    if "final_recipe" in DATA:
        import plot_pass10
        plot_pass10.render(DATA["final_recipe"],ROOT,style,save)
    if "pass_two" in DATA:
        from plot_pass2 import render
        render(DATA["pass_two"], style, save, values)
