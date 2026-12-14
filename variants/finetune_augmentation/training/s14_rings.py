"""Fixed 37-pixel crop depth check, gravity-horizon stripe index and fixed-frame figure."""
import argparse
import json
import sys
from pathlib import Path

import cv2
import numpy as np

W = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(W / x) for x in ("training", "geometry", "datasets", "eval")]
from nuscenes_io import frame, ground_truth, lidar_in_camera
from s2_stats import SceneBootstrap, cell, interval
from s14_geometric import below_horizon
from s14_train import write
from s14_variants import O, P, R, model_name

R4 = P / "runs/s14/augmentation"
MODELS = ("zero", "original", "v1", "v2", "v3", "v4", "v5")
BINS = [(0, 80, "overall"), (0, 10, "0-10"), (10, 20, "10-20"), (20, 30, "20-30"),
        (30, 40, "30-40"), (40, 80, "40-80")]


def cache_name(model):
    return "unidepth_v2" if model == "zero" else "unidepth_v2_ft" if model == "original" else model_name(model)


def infer(model, gpu, limit=0):
    import torch
    from PIL import Image
    from recon_s5_utils import elapsed, save_cache, start_timer
    from s14_model import apply_checkpoint
    c = json.loads((P / "runs/s14/config.json").read_text())
    sys.path.insert(0, c["repo"])
    sys.path.append(c["dependency_fallback"])
    from unidepth.models import UniDepthV2
    torch.manual_seed(543)
    torch.cuda.set_per_process_memory_fraction(27e9 / torch.cuda.get_device_properties(0).total_memory)
    net = UniDepthV2.from_pretrained(c["weights"], strict=True).eval().cuda()
    checkpoint = None
    if model != "zero":
        checkpoint = c["checkpoint"] if model == "original" else json.loads((R / model / "config.json").read_text())["checkpoint"]
        apply_checkpoint(net, checkpoint)
    net.eval()
    net.resolution_level = 9
    clips = json.loads((O / ("traincal" if limit else "val") / "clips.json").read_text())
    if limit:
        clips = clips[:limit]
    out = (R4 / "smoke_shift" if limit else O / "s14_shift37_val/recon" / cache_name(model))
    out.mkdir(parents=True, exist_ok=True)
    for clip in clips:
        path = out / f"{clip['clip_id']}.npz"
        if path.exists():
            continue
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        with Image.open(f["path"]) as image:
            rgb = np.array(image.convert("RGB"))[37:]
        K = f["K"].copy()
        K[1, 2] -= 37
        rgb = torch.from_numpy(rgb).permute(2, 0, 1).cuda()
        t0 = start_timer()
        with torch.inference_mode():
            depth = net.infer(rgb, torch.tensor(K, dtype=torch.float32, device="cuda"))["depth"].squeeze()
        assert tuple(depth.shape) == (f["size"][1]-37, f["size"][0])
        save_cache(path, depth=depth, seconds=elapsed(t0), metadata={
            "model": model, "seed": 543, "depth_type": "z", "units": "metres, native scale",
            "crop_top": 37, "original_to_saved": [[1, 0, 0], [0, 1, -37], [0, 0, 1]],
            "input_intrinsics": K.tolist(), "checkpoint": checkpoint, "gpu": gpu,
            "smoke_only": bool(limit),
            "preprocessing": "official infer on RGB[37:]; cy-=37; resolution9; restored cropped output"})


def table(header, rows):
    return "| " + " | ".join(header) + " |\n|" + "---|"*len(header) + "\n" + "\n".join(
        "| " + " | ".join(map(str, row)) + " |" for row in rows) + "\n"


def report():
    clips = json.loads((O / "val/clips.json").read_text())
    scenes = sorted({c["scene"] for c in clips})
    lookup = {s: i for i, s in enumerate(scenes)}
    bootstrap = SceneBootstrap(scenes, 1000, seed=0)
    sums = np.zeros((len(scenes), len(BINS), len(MODELS), 3), np.float64)
    stripes = np.zeros((len(scenes), len(MODELS), 2), np.float64)
    for clip in clips:
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        uv, xyz = lidar_in_camera(f["token"])
        u, v = np.round(uv).astype(int).T
        keep = v >= 37
        u, v, z = u[keep], v[keep], xyz[keep, 2]
        mask = below_horizon(f)
        sid = lookup[clip["scene"]]
        for mi, model in enumerate(MODELS):
            with np.load(O / "val/recon" / cache_name(model) / f"{clip['clip_id']}.npz") as d:
                depth = cv2.resize(d["depth"], f["size"], interpolation=cv2.INTER_NEAREST)
            with np.load(O / "s14_shift37_val/recon" / cache_name(model) / f"{clip['clip_id']}.npz") as d:
                shifted = d["depth"]
            assert depth.shape == (mask.shape[0]+1, mask.shape[1])
            assert shifted.shape == (depth.shape[0]-37, depth.shape[1])
            assert np.isfinite(depth).all() and (depth > 0).all() and np.isfinite(shifted).all() and (shifted > 0).all()
            a, b = np.abs(depth[v, u]/z-1), np.abs(shifted[v-37, u]/z-1)
            for bi, (lo, hi, _) in enumerate(BINS):
                take = (z >= lo) & (z < hi)
                sums[sid, bi, mi] += [take.sum(), a[take].sum(), b[take].sum()]
            gradient = np.abs(np.diff(np.log(depth.astype(np.float64)), axis=0))
            stripes[sid, mi] += [mask.sum(), gradient[mask].sum()]
    rows, records = [], []
    for bi, (_, _, name) in enumerate(BINS):
        for mi, model in enumerate(MODELS):
            n, a, b = sums[:, bi, mi].T
            den = bootstrap.weights @ n
            with np.errstate(divide="ignore", invalid="ignore"):
                av, bv = a.sum()/n.sum(), b.sum()/n.sum()
                ab, bb = (bootstrap.weights @ a)/den, (bootstrap.weights @ b)/den
            stats = {"unshifted": interval(av, ab), "shifted37": interval(bv, bb), "delta": interval(bv-av, bb-ab)}
            rows.append([model, name, int(n.sum()), cell(stats["unshifted"]), cell(stats["shifted37"]), cell(stats["delta"])])
            records.append(dict(model=model, range=name, n=int(n.sum()), **stats))
    stripe_rows, stripe_records = [], []
    for mi, model in enumerate(MODELS):
        n, g = stripes[:, mi].T
        base = stripes[:, 0, 1]
        den = bootstrap.weights @ n
        with np.errstate(divide="ignore", invalid="ignore"):
            raw = interval(g.sum()/n.sum(), (bootstrap.weights @ g)/den)
            ratio = interval(g.sum()/base.sum(), (bootstrap.weights @ g)/(bootstrap.weights @ base))
        stripe_rows.append([model, int(n.sum()), cell(raw), cell(ratio)])
        stripe_records.append({"model": model, "n": int(n.sum()), "raw": raw, "relative_to_zero": ratio})
    write(R4 / "ring_tables.json", {"depth": records, "stripes": stripe_records})
    md = ["## Fixed input-shift and stripe checks (including first fine-tune)", "",
          ("Full val, 2887 clips/150 scenes. Crop exactly37 original pixels from the top, set cy'=cy-37, "
          "run official inference at native scale, and score the same original LiDAR returns with y>=37. "
          "Range bins are camera z [0,80)m; no new alignment or fitted correction. Paired1000 scene draws, seed0."),
          table(["model", "z range m", "N LiDAR", "unshifted AbsRel", "crop37 AbsRel", "crop37 minus unshifted"], rows),
          ("Stripe index is mean |vertical difference of log z| over adjacent original-image pixels both below "
          "the calibrated camera-to-global gravity horizon, divided by the zero-shot mean on exactly the same pixels. "
          "This statistic is a vertical roughness proxy, not a semantic detector of scan rings."),
          table(["model", "N pixel pairs", "mean absolute vertical log gradient", "relative stripe index"], stripe_rows),
          "![Same three frames, all depth variants](diagnosis_examples_all_variants.png)"]
    (W / "docs/results/s14/ring_checks.md").write_text("\n\n".join(md)+"\n")
    return "\n\n".join(md)


def figure():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image
    selected = json.loads((P / "runs/s14/diagnosis/summary.json").read_text())["examples"]
    by_id = {c["clip_id"]: c for c in json.loads((O / "val/clips.json").read_text())}
    fig, axes = plt.subplots(len(MODELS)+1, 3, figsize=(18, 3.6*(len(MODELS)+1)), squeeze=False)
    for col, chosen in enumerate(selected):
        clip = by_id[chosen["clip"]]
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        gt = next(g for g in ground_truth(f["token"]) if g["ann_token"] == chosen["ann"])
        with np.load(O / "val/masks/oracle_gt" / f"{clip['clip_id']}.npz") as m:
            index = list(m["gt_ann_tokens"].astype(str)).index(chosen["ann"])
            yy, xx = np.nonzero(m["masks"][clip["ref_index"], index])
        y = int(np.median(yy)) if len(yy) else int((gt["box2d"][1]+gt["box2d"][3])/2)
        with Image.open(f["path"]) as image:
            axes[0, col].imshow(image.convert("RGB"))
        axes[0, col].set_title(clip["clip_id"])
        axes[0, col].axhline(y, color="red", lw=.5)
        axes[0, col].axis("off")
        for row, model in enumerate(MODELS, 1):
            with np.load(O / "val/recon" / cache_name(model) / f"{clip['clip_id']}.npz") as d:
                depth = cv2.resize(d["depth"], f["size"], interpolation=cv2.INTER_NEAREST)
            ax = axes[row, col]
            ax.imshow(depth, vmin=0, vmax=80, cmap="viridis")
            ax.axhline(y, color="red", lw=.5)
            ax.set_title(model + " / z metres [0,80]")
            ax.axis("off")
            profile = ax.inset_axes([.04, .04, .92, .28])
            profile.plot(depth[y], lw=.6)
            profile.axhline(gt["center_cam"][2], color="black", ls="--", lw=.7)
            if len(xx):
                profile.axvspan(xx.min(), xx.max(), color="red", alpha=.15)
            profile.set_ylim(0, 100)
            profile.tick_params(labelsize=5)
    fig.tight_layout()
    fig.savefig(W / "docs/results/s14/diagnosis_examples_all_variants.png", dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--infer", choices=MODELS)
    ap.add_argument("--gpu", type=int, default=0)
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()
    if args.infer:
        infer(args.infer, args.gpu, args.limit)
    else:
        report()
        figure()
