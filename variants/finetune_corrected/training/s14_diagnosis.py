"""CPU-only S14 diagnosis from fixed existing val caches; --smoke checks one clip."""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

import cv2
import numpy as np

W = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(W / x) for x in ("datasets", "training")]
from nuscenes_io import cam_to_ego, frame, ground_truth, lidar_in_camera
from s14_train import sha256, write

P = Path("/mnt/workspace/users/tianjun/research/cs543")
R = P / "runs/s14/diagnosis"
O = P / "root/outputs/val"
MODELS = ("unidepth_v2", "unidepth_v2_ft")
BINS = [(0, 10, "0-10"), (10, 20, "10-20"), (20, 30, "20-30"), (30, 40, "30-40"), (40, np.inf, "40+")]


def strip(mask, union):
    yy, xx = np.nonzero(mask)
    out = np.zeros_like(mask)
    if not len(yy):
        return out
    height = min(30, max(5, round(0.1 * (yy.max() - yy.min() + 1))))
    out[yy.max() + 1:yy.max() + 1 + height, xx.min():xx.max() + 1] = True
    return out & ~union


def median(values):
    x = np.asarray(values, float)
    x = x[np.isfinite(x)]
    return float(np.median(x)) if len(x) else float("nan")


def table(header, rows):
    return "| " + " | ".join(header) + " |\n|" + "---|" * len(header) + "\n" + "\n".join(
        "| " + " | ".join(str(x) if not isinstance(x, float) else f"{x:.4f}" for x in r) + " |" for r in rows) + "\n"


def examples(items, dest):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image
    fig, axes = plt.subplots(len(items), 4, figsize=(20, 4 * len(items)), squeeze=False)
    for axes_row, (clip, token) in zip(axes, items):
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        gt = next(g for g in ground_truth(f["token"]) if g["ann_token"] == token)
        with np.load(O / "masks/oracle_gt" / f"{clip['clip_id']}.npz") as m:
            tokens = list(m["gt_ann_tokens"].astype(str))
            mask = (m["masks"][clip["ref_index"], tokens.index(token)] if token in tokens
                    else np.zeros(f["size"][::-1], bool))
        yy, xx = np.nonzero(mask)
        if not len(yy):
            x0, y0, x1, y1 = gt["box2d"]
            yy, xx = np.array([y0, y1]), np.array([x0, x1])
        y = int(np.median(yy))
        with Image.open(f["path"]) as im:
            axes_row[0].imshow(im.convert("RGB"))
        axes_row[0].axhline(y, color="red", lw=0.6)
        axes_row[0].set_title(clip["clip_id"] + " / first far-car annotation")
        for j, model in enumerate(MODELS):
            with np.load(O / "recon" / model / f"{clip['clip_id']}.npz") as d:
                depth = cv2.resize(d["depth"], f["size"], interpolation=cv2.INTER_NEAREST)
            axes_row[j + 1].imshow(depth, vmin=0, vmax=80, cmap="viridis")
            axes_row[j + 1].axhline(y, color="red", lw=0.6)
            axes_row[j + 1].set_title(model + " / z metres [0,80]")
            axes_row[3].plot(depth[y], label=model)
        axes_row[3].axhline(gt["center_cam"][2], ls="--", color="black", label="box centre z")
        axes_row[3].axvspan(xx.min(), xx.max(), alpha=0.1, color="red")
        axes_row[3].set(xlabel="original image x (px)", ylabel="z depth (m)", ylim=(0, 100))
        axes_row[3].legend(fontsize=7)
        for ax in axes_row[:3]:
            ax.axis("off")
    fig.tight_layout()
    fig.savefig(dest, dpi=150)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    R.mkdir(parents=True, exist_ok=True)
    write(R / ("smoke_manifest.json" if args.smoke else "manifest.json"), {
        "revision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=W, text=True).strip(),
        "dirty": subprocess.check_output(["git", "status", "--porcelain"], cwd=W, text=True),
        "seed": 543, "cpu_only": True, "command": sys.argv, "numpy": np.__version__, "cv2": cv2.__version__,
        "clips_sha256": sha256(O / "clips.json"), "models": list(MODELS),
        "fine_tuned_checkpoint": json.loads((P / "runs/s14/training/complete.json").read_text()),
        "example_rule": "first three clip IDs containing a scored car beyond30m; first annotation token within each",
    })
    begun = time.monotonic()
    clips = sorted(json.loads((O / "clips.json").read_text()), key=lambda c: c["clip_id"])
    if args.smoke:
        clips = clips[:1]
    radial = json.loads((P / "runs/s14/rows_center.json").read_text())
    radial = [{(r["clip"], r["ann_token"]): r for r in model} for model in radial]
    rows, picked = [], []
    for clip in clips:
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        gt = {g["ann_token"]: g for g in ground_truth(f["token"])}
        uv, xyz = lidar_in_camera(f["token"])
        u, v = np.round(uv).astype(int).T
        with np.load(O / "masks/oracle_gt" / f"{clip['clip_id']}.npz") as m:
            masks = m["masks"][clip["ref_index"]]
            tokens = m["gt_ann_tokens"].astype(str)
            union = masks.any(0)
        depths = []
        for model in MODELS:
            with np.load(O / "recon" / model / f"{clip['clip_id']}.npz") as d:
                depths.append(cv2.resize(d["depth"], f["size"], interpolation=cv2.INTER_NEAREST))
        far = sorted(t for t in gt if gt[t]["label"] == "car" and gt[t]["range"] > 30
                     and (clip["clip_id"], t) in radial[0])
        if far and len(picked) < 3:
            picked.append((clip, far[0]))
        for token, mask in zip(tokens, masks):
            key = (clip["clip_id"], token)
            if key not in radial[0] or key not in radial[1] or not mask.any():
                continue
            g = gt[token]
            if g["label"] not in ("car", "pedestrian"):
                continue
            hit = mask[v, u]
            n = int(hit.sum())
            below = strip(mask, union)
            yy, xx = np.nonzero(mask)
            rays = np.stack([(xx - f["K"][0, 2]) / f["K"][0, 0],
                             (yy - f["K"][1, 2]) / f["K"][1, 1], np.ones(len(xx))], 1)
            for i, depth in enumerate(depths):
                dm = depth[mask]
                on = depth[v[hit], u[hit]]
                centre_ego = cam_to_ego(f, np.median(rays * dm[:, None], axis=0))
                rows.append({"clip": clip["clip_id"], "ann": token, "label": g["label"], "range": g["range"],
                                 "model": MODELS[i], "returns": n, "group": "0" if n == 0 else "1-4" if n < 5 else "5+",
                                 "radial": radial[i][key]["radial"],
                                 "absrel_return": float(np.mean(np.abs(on / xyz[hit, 2] - 1))) if n else np.nan,
                                 "return_z_error": median(on) - g["center_cam"][2],
                                 "lidar_z_error": median(xyz[hit, 2]) - g["center_cam"][2],
                                 "mask_z_error": median(dm) - g["center_cam"][2],
                                 "mask_range_error": float(np.linalg.norm(centre_ego[:2]) - g["range"]),
                                 "mask_ground_ratio": median(dm) / median(depth[below])})
    write(R / ("smoke.json" if args.smoke else "objects.json"), rows)
    if args.smoke:
        print(f"CPU diagnosis smoke: {len(rows)} object/model rows")
        return
    dest = W / "docs/results/s14"
    md = ["# S14 depth failure diagnosis", "", ("Val: 2887 clips, 150 scenes; existing zero-shot and last-step caches only. "
          "All numbers below are medians over scored nonempty object masks, with no val fitting. Positive signed error means too far. "
          "Raw mask medians are separate from the eroded/robust lifted key center. "
          "Depth residuals compare camera z to box-centre camera z; range residuals unproject the raw mask median point to "
          "camera-timestamp ego BEV and compare with the true box-centre ground range. Surface-to-centre offsets remain."), ""]
    tab1, tab2, tab3 = [], [], []
    for label in ("car", "pedestrian"):
        for lo, hi, name in BINS:
            for model in MODELS:
                rr = [r for r in rows if r["label"] == label and lo <= r["range"] < hi and r["model"] == model]
                tab1.append([label, name, model, len(rr), median([r["radial"] for r in rr])])
                tab3.append([label, name, model, len(rr), median([r["mask_ground_ratio"] for r in rr])])
                for group in ("0", "1-4", "5+"):
                    ss = [r for r in rr if r["group"] == group]
                    tab2.append([label, name, model, group, len(ss)] + [median([r[k] for r in ss]) for k in
                                 ("absrel_return", "return_z_error", "lidar_z_error", "mask_z_error", "mask_range_error")])
    md += [table(["class", "range m", "model", "N", "center signed radial m"], tab1),
           table(["class", "range m", "model", "returns/mask", "N", "return AbsRel", "model-return z minus box z m",
                  "LiDAR z minus box z m", "all-mask z minus box z m", "all-mask range minus box range m"], tab2),
           ("Ground-strip proxy: mask bounding-box width, immediately below its lowest row, height "
           "min(30,max(5,round(0.1*mask height))) pixels; all other object masks excluded. "
           "This is an image strip, without semantic ground labels; empty strips give NA."), "",
           table(["class", "range m", "model", "N", "median object z / strip z"], tab3)]
    far = [r for r in rows if r["label"] == "car" and r["range"] >= 30]
    ft = [r for r in far if r["model"] == MODELS[1]]
    zero = [r for r in far if r["model"] == MODELS[0]]
    sparse = sum(r["returns"] < 5 for r in ft)
    lidar_bias = median([r["lidar_z_error"] for r in ft])
    ft_mask = median([r["mask_z_error"] for r in ft])
    zero_mask = median([r["mask_z_error"] for r in zero])
    ft_ratio = median([r["mask_ground_ratio"] for r in ft])
    zero_ratio = median([r["mask_ground_ratio"] for r in zero])
    explanation = ("Sparse supervision with depths biased behind objects is consistent with the regression, "
                   "but these tables cannot distinguish parallax from sweep timing or establish causality."
                   if lidar_bias > 1 and ft_mask > zero_mask else
                   "The tables alone do not isolate background/ground contamination as the cause; "
                   "the fixed follow-up variants test preservation and annotation-based supervision without val tuning.")
    md += [(f"Beyond 30 m, {sparse}/{len(ft)} scored car masks have fewer than five projected returns, "
           f"and median signed center radial error changes from {median([r['radial'] for r in zero]):.4f} to "
           f"{median([r['radial'] for r in ft]):.4f} m. "
           f"For those cars, median LiDAR z minus box-centre z is {lidar_bias:.4f}m, full-mask z residual changes "
           f"{zero_mask:.4f} to {ft_mask:.4f}m and object/strip z ratio changes {zero_ratio:.4f} to {ft_ratio:.4f}. "
           + explanation), "", "![First three far-car clips](diagnosis_examples.png)"]
    assert len(picked) == 3
    examples(picked, dest / "diagnosis_examples.png")
    (dest / "diagnosis.md").write_text("\n\n".join(md) + "\n")
    write(R / "summary.json", {"objects": len(rows)//2, "far_cars": len(ft), "sparse_far": sparse,
                                    "radial_zero": median([r["radial"] for r in zero]), "radial_ft": median([r["radial"] for r in ft]),
                                    "examples": [{"clip": c["clip_id"], "ann": t} for c, t in picked],
                                    "seconds": time.monotonic()-begun, "gpu_hours": 0})
    write(P / "gates/s14_done_2", {"table": "docs/results/s14/diagnosis.md", "cpu_only": True})


if __name__ == "__main__":
    try:
        main()
    except BaseException:
        import traceback
        (P / "runs/s14/FAILED_2").write_text(traceback.format_exc())
        raise
