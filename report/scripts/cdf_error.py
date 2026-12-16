"""Cumulative localization-error curves for cars and pedestrians (Task 2).

Usage: python cdf_error.py [errors_per_object.csv] [README_data.txt] [out_dir]
Writes cdf_error.pdf and cdf_error.png, and checks every curve at t = 2 m against README_data.txt.
"""
import os
import re
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "errors_per_object.csv")
README = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "..", "README_data.txt")
OUT = sys.argv[3] if len(sys.argv) > 3 else HERE

BLUE, LIGHT_BLUE = "#1f5fbf", "#7fb2e5"
DARK_GREY, LIGHT_GREY = "#404040", "#a6a6a6"
GREEN, ORANGE = "#2e8b3d", "#e07b1a"

# (CSV label, legend label, style), in legend order
METHODS = [
    ("Metric3D v2 + lifting head (150 scenes)", "Metric3D v2 + lifting head", dict(color=BLUE, lw=2.0, ls="-")),
    ("UniDepth V2 + lifting head (150 scenes)", "UniDepth V2 + lifting head", dict(color=BLUE, lw=1.2, ls="--")),
    ("UniDepth V2 (class offset)", "UniDepth V2 (class offset)", dict(color=LIGHT_BLUE, lw=1.2, ls=":")),
    ("PGD (one estimate per object, rule R1)", "PGD", dict(color=DARK_GREY, lw=1.2, ls="-")),
    ("FCOS3D (R1)", "FCOS3D", dict(color=LIGHT_GREY, lw=1.2, ls="-")),
    ("LiDAR in mask (class offset)", "LiDAR in mask", dict(color=GREEN, lw=1.2, ls="-")),
    ("Pi3 (LiDAR-fitted scale, class offset)", "Pi3", dict(color=ORANGE, lw=1.2, ls="--")),
    ("VGGT (LiDAR-fitted scale, class offset)", "VGGT", dict(color=ORANGE, lw=1.2, ls="-")),
]
CLASSES = [("car", "Cars"), ("pedestrian", "Pedestrians")]
EXPECTED_N = {"car": 5767, "pedestrian": 2143}
T = np.round(np.arange(0, 5.0 + 1e-9, 0.05), 2)


def located_percent(errors, t):
    """Share of all objects (misses included) whose error is strictly below each threshold."""
    err = errors.to_numpy(dtype=float)
    err = np.where(np.isnan(err), np.inf, err)
    return 100.0 * (err[None, :] < t[:, None]).sum(axis=1) / len(err)


def expected_at_2m(path):
    """README lines look like: 'Label: car 4676/5767 = 81.08%; pedestrian 1715/2143 = 80.03%.'"""
    out = {}
    for line in open(path, encoding="utf-8"):
        m = re.match(r"^(.*?): car (\d+)/(\d+) = [\d.]+%; pedestrian (\d+)/(\d+) = [\d.]+%", line.strip())
        if m:
            out[m.group(1)] = {"car": (int(m.group(2)), int(m.group(3))),
                               "pedestrian": (int(m.group(4)), int(m.group(5)))}
    return out


def main():
    df = pd.read_csv(CSV)
    expected = expected_at_2m(README)
    i2 = int(np.where(T == 2.0)[0][0])

    curves, problems = {}, []
    for label, _, _ in METHODS:
        for cls, _ in CLASSES:
            errors = df.loc[(df["method"] == label) & (df["class"] == cls), "bev_error_m"]
            if len(errors) != EXPECTED_N[cls]:
                problems.append(f"{label} {cls}: {len(errors)} rows, expected {EXPECTED_N[cls]}")
            y = located_percent(errors, T)
            curves[label, cls] = y
            hits = int((errors.to_numpy(dtype=float) < 2.0).sum())
            want_hits, want_n = expected[label][cls]
            if hits != want_hits or len(errors) != want_n or abs(y[i2] - 100.0 * want_hits / want_n) > 1e-9:
                problems.append(f"{label} {cls}: {hits}/{len(errors)} at 2 m, expected {want_hits}/{want_n}")
            print(f"{label:45s} {cls:10s} {y[i2]:7.3f}%  ({hits}/{len(errors)})")
    if problems:
        sys.exit("Self-check FAILED:\n" + "\n".join(problems))
    print("Self-check passed: all 16 curves match README_data.txt at t = 2 m.")

    cm = 1 / 2.54
    plt.rcParams.update({"font.size": 7, "axes.labelsize": 7, "axes.titlesize": 8, "xtick.labelsize": 7,
                         "ytick.labelsize": 7, "legend.fontsize": 7, "pdf.fonttype": 42, "ps.fonttype": 42})
    fig, axes = plt.subplots(1, 2, figsize=(16.5 * cm, 5.5 * cm), sharey=True)
    for ax, (cls, title) in zip(axes, CLASSES):
        for label, short, style in METHODS:
            ax.plot(T, curves[label, cls], label=short, **style)
        ax.axvline(2.0, color="black", lw=0.6, ls=(0, (3, 3)), zorder=0)
        ax.set_title(f"{title} (n = {EXPECTED_N[cls]})")
        ax.set_xlim(0, 5)
        ax.set_ylim(0, 100)
        ax.set_xlabel("Distance tolerance (m)")
        ax.grid(True, lw=0.3, alpha=0.5)
    axes[0].set_ylabel("Objects located (%)")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=4, frameon=False, handlelength=2.6, columnspacing=1.4)
    fig.tight_layout(rect=(0, 0.2, 1, 1), w_pad=1.0)
    fig.savefig(os.path.join(OUT, "cdf_error.pdf"))
    fig.savefig(os.path.join(OUT, "cdf_error.png"), dpi=300)
    print("Saved", os.path.join(OUT, "cdf_error.pdf"), "and .png")


if __name__ == "__main__":
    main()
