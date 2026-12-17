"""Render existing E5 diagnostic JSON; no new metrics, fits or model selection.

Usage: .venv/bin/python eval/s8_diagnostic_plot.py docs/results/s8/diagnosis/real/diagnostics.json
"""
import argparse
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402


def points(ax, items, offset, label, color, scale=1):
    for j, item in enumerate(items):
        if item["value"] is None or any(x is None for x in item["ci"]):
            continue
        value, lo, hi = np.array([item["value"], *item["ci"]]) * scale
        ax.errorbar(j + offset, value, yerr=[[max(0, value - lo)], [max(0, hi - value)]],
                    fmt="o", color=color, capsize=3, label=label if j == 0 else None)


def row(source, label, group):
    return next(r for r in source["val_motion"] if r["label"] == label and r["group"] == group)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", type=Path)
    args = ap.parse_args()
    raw = args.input.read_bytes()
    data = json.loads(raw)
    assert not data["provenance"]["configuration"]["smoke"], "scientific figures must not use the smoke"
    sources = list(data["sources"].values())
    names = list(data["sources"])
    ticks = [n.replace("lidar_oracle/native", "LiDAR points").replace("dav2_metric/mono_depth_focal", "DAV2 / focal")
             .replace("mono_depth_focal", "focal").replace("/lidar", " / LiDAR")
             + "\n(" + ("LiDAR" if s["tier"] == "LiDAR" else "free input") + ")"
             for n, s in zip(names, sources)]
    coverage = data["provenance"]["coverage"]["val"]
    title = f"Frozen real val: {coverage['clips']} references / {coverage['scenes']} scenes; 95% scene intervals"
    fig, axes = plt.subplots(2, 2, figsize=(15, 8))
    for i, label in enumerate(("car", "pedestrian")):
        rows = [next(r for r in s["val_profile"] if r["label"] == label and r["scope"] == "source_support")
                for s in sources]
        ax = axes[i, 0]
        points(ax, [r["radial"]["between_fraction"] for r in rows], 0, "between track means", "#3949ab", 100)
        ax.set_ylabel("observed radial variance between tracks (%)")
        ax.set_ylim(0, 100)
        ax.set_title(f"{label}: variance split, tracks with >=3 scored observations")
        ax = axes[i, 1]
        points(ax, [r["autocorrelation"]["raw"]["rho"] for r in rows], -.08, "raw residual", "#d55e00")
        points(ax, [r["autocorrelation"]["demeaned"]["rho"] for r in rows], .08, "track mean removed", "#0072b2")
        ax.axhline(0, color="gray", lw=.8)
        ax.set_ylim(-1, 1)
        ax.set_ylabel("lag-one Pearson correlation")
        ax.set_title(f"{label}: adjacent references, gap <=1.5 s")
        ax.legend(fontsize=8)
    for ax in axes.flat:
        ax.set_xticks(range(len(ticks)), ticks, fontsize=8, rotation=12)
        ax.grid(axis="y", alpha=.25)
    fig.suptitle(title + "\nDescriptive variance split; within-track drift need not be independent noise", fontsize=12)
    fig.tight_layout(rect=[0, 0, 1, .92])
    fig.savefig(args.input.parent / "persistence.png", dpi=150, bbox_inches="tight", pad_inches=.15)
    plt.close(fig)
    fig, axes = plt.subplots(2, 2, figsize=(15, 8))
    for i, label in enumerate(("car", "pedestrian")):
        moving = [row(s, label, "moving") for s in sources]
        ax = axes[i, 0]
        points(ax, [r["methods"]["kf"]["delta_lag_m"] for r in moving], -.08, "causal KF", "#0072b2")
        points(ax, [r["methods"]["kfs"]["delta_lag_m"] for r in moving], .08, "offline RTS", "#009e73")
        ax.axhline(0, color="gray", lw=.8)
        ax.set_title(f"{label}, moving: paired signed lag change")
        ax.set_ylabel("paired median signed lag change (m)")
        ax.legend(fontsize=8)
        ax = axes[i, 1]
        for group, offset, color in (("static", -.08, "#6a3d9a"), ("moving", .08, "#e69f00")):
            points(ax, [row(s, label, group)["consistency"]["exceed_95_percent"] for s in sources],
                   offset, group, color)
        ax.axhline(5, color="black", ls="--", lw=1, label="Gaussian correct-model reference: 5%")
        ax.set_title(f"{label}: pre-gate NIS consistency")
        ax.set_ylabel("updates above nominal NIS95 (%)")
        ax.set_ylim(bottom=0)
        ax.legend(fontsize=8)
    for ax in axes.flat:
        ax.set_xticks(range(len(ticks)), ticks, fontsize=8, rotation=12)
        ax.grid(axis="y", alpha=.25)
    fig.suptitle(title + "\nFusion uses dataset ego poses: free inputs become an odometry upper bound", fontsize=12)
    fig.tight_layout(rect=[0, 0, 1, .92])
    fig.savefig(args.input.parent / "lag_consistency.png", dpi=150, bbox_inches="tight", pad_inches=.15)
    plt.close(fig)
    record = {"input_sha256": hashlib.sha256(raw).hexdigest(),
              "plot_source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "matplotlib": matplotlib.__version__, "figures": ["persistence.png", "lag_consistency.png"]}
    (args.input.parent / "figures.json").write_text(json.dumps(record, indent=1) + "\n")


if __name__ == "__main__":
    main()
