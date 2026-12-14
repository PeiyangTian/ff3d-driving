"""S14 all-variant val tables, paired against the frozen zero-shot S10 head."""
import csv
import json
import sys
from pathlib import Path

import cv2
import numpy as np

W = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(W / x) for x in ("training", "geometry", "datasets", "eval")]
from nuscenes_io import frame, ground_truth, lidar_in_camera
from s2_stats import SceneBootstrap, cell, interval
from s14_train import write
from s14_variants import VARIANTS, O, R, model_name

MODELS = ("zero",) + VARIANTS
BINS = [(0, np.inf, "overall"), (0, 10, "0-10"), (10, 20, "10-20"), (20, 30, "20-30"),
        (30, 40, "30-40"), (40, np.inf, "40+")]


def table(header, rows):
    return "| " + " | ".join(header) + " |\n|" + "---|" * len(header) + "\n" + "\n".join(
        "| " + " | ".join(map(str, r)) + " |" for r in rows) + "\n"


def load_rows(path):
    with open(path) as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for k in ("range", "err"):
            r[k] = float(r[k])
        for k in ("hit@1", "hit@2"):
            r[k] = float(r[k] in ("True", "1", "1.0"))
    return rows


def identity(rows):
    return [(r["clip"], r["ann_token"], r["label"]) for r in rows]


def local_stats(rows, base, bootstrap):
    assert identity(rows) == identity(base)
    result, delta = {}, {}
    for field, kind in (("hit@1", "mean"), ("hit@2", "mean"), ("err", "median")):
        value = np.asarray([r[field] for r in rows])
        zero = np.asarray([r[field] for r in base])
        scene = np.asarray([r["scene"] for r in rows])
        result[field] = interval(*bootstrap.samples(value, scene, kind))
        common = np.isfinite(value) & np.isfinite(zero) if kind == "median" else np.ones(len(value), bool)
        a, ab = bootstrap.samples(value[common], scene[common], kind)
        b, bb = bootstrap.samples(zero[common], scene[common], kind)
        delta[field] = interval(a-b, ab-bb)
    return result, delta


def depth_tables(clips, scenes, bootstrap):
    # Store per-scene sums/counts: exactly reproduce pooled-pixel means under the
    # scene draws without retaining millions of pixels in each bootstrap sample.
    summaries = {(label, name): np.zeros((len(scenes), len(MODELS)+1))
                 for label in ("car", "pedestrian", "all_pixels") for _, _, name in BINS}
    lookup = {s: i for i, s in enumerate(scenes)}
    for clip in clips:
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        uv, xyz = lidar_in_camera(f["token"])
        u, v = np.round(uv).astype(int).T
        z = xyz[:, 2]
        errors = []
        for model in MODELS:
            name = "unidepth_v2" if model == "zero" else model_name(model)
            with np.load(O / "val/recon" / name / f"{clip['clip_id']}.npz") as d:
                depth = cv2.resize(d["depth"], f["size"], interpolation=cv2.INTER_NEAREST)
            assert np.isfinite(depth).all() and (depth > 0).all()
            errors.append(np.abs(depth[v, u] / z - 1))
        errors = np.stack(errors, -1)
        sid = lookup[clip["scene"]]
        # Global depth bins use camera z; object bins use true ego-ground box range.
        for lo, hi, name in BINS:
            keep = (z >= max(0, lo)) & (z < min(80, hi))
            summaries["all_pixels", name][sid] += np.r_[keep.sum(), errors[keep].sum(0)]
        gt = {g["ann_token"]: g for g in ground_truth(f["token"])}
        with np.load(O / "val/masks/oracle_gt" / f"{clip['clip_id']}.npz") as m:
            for token, mask in zip(m["gt_ann_tokens"].astype(str), m["masks"][clip["ref_index"]]):
                g = gt.get(token)
                if g is None or g["label"] not in ("car", "pedestrian"):
                    continue
                keep = mask[v, u]
                for lo, hi, name in BINS:
                    if lo <= g["range"] < hi:
                        summaries[g["label"], name][sid] += np.r_[keep.sum(), errors[keep].sum(0)]
    rows, records = [], {}
    for (label, name), array in summaries.items():
        count = array[:, 0]
        den = bootstrap.weights @ count
        for i, model in enumerate(MODELS):
            with np.errstate(divide="ignore", invalid="ignore"):
                value = array[:, i+1].sum() / count.sum()
                samples = (bootstrap.weights @ array[:, i+1]) / den
                difference = (array[:, i+1].sum()-array[:, 1].sum()) / count.sum()
                ds = (bootstrap.weights @ (array[:, i+1]-array[:, 1])) / den
            stat, delta = interval(value, samples), interval(difference, ds)
            rows.append([label, name, model, int(count.sum()), cell(stat), cell(delta)])
            records[f"{label}/{name}/{model}"] = {"n": int(count.sum()), "absrel": stat, "paired": delta}
    write(R / "depth_tables.json", records)
    return table(["pixels/class", "range", "model", "N points", "AbsRel [95%]", "delta vs zero-shot"], rows)


def main():
    clips = json.loads((O / "val/clips.json").read_text())
    scenes = sorted({c["scene"] for c in clips})
    bootstrap = SceneBootstrap(scenes, 1000, seed=0)
    selection = json.loads((R / "selection.json").read_text())
    md = ["# S14 structure-preserving and box-supervised fine-tuning variants", "",
          ("LiDAR-free at inference; depth trained with nuScenes train LiDAR (V3 also with train boxes). "
          "All variants: 20000 steps, last checkpoint, seed543, original split/learning rates/batch unchanged. "
          "V1: encoder LoRA only; V2: LoRA+decoder+frozen-teacher multi-scale log gradients; V3: V2 plus "
          "nearest rendered box-surface targets and +/-1m ray/box filtering of projected LiDAR. "
          "Oracle masks are privileged inputs, not end-to-end detections."), "",
          f"Predeclared selection: {selection['rule']} Chosen: {selection['chosen']}; scores: {selection['scores']}.", "",
          ("Step-0 normalization: the identical initial student/teacher matching residual is zero. "
          "The structure term uses step-0 raw LiDAR loss divided by teacher log-gradient amplitude as its "
          "fixed multiplier, relative weight1.0; a nonzero matching-loss normalization at identity is undefined.")]
    for variant in ("v2", "v3"):
        rec = json.loads((R / variant / "training/normalization.json").read_text())
        md.append(f"{variant}: LiDAR={rec['lidar_raw']!r}; teacher gradient amplitude={rec['teacher_gradient_amplitude']!r}; "
                  f"matching residual={rec['matching_residual_raw']!r}; multiplier={rec['structure_multiplier']!r}.")
    md += ["", "## Depth", "", ("All-pixel depth range bins are camera-z [0,80)m. Car/pedestrian rows use "
           "mask-contained LiDAR pixels and true box ego-ground range; overlapping masks can duplicate a return. "
           "AbsRel is point pooled; zero-shot differences reuse identical points and 1000 scene draws, seed0."),
           depth_tables(clips, scenes, bootstrap)]
    records = []
    for source, title in (("s10_s4", "S4 detection protocol (primary, comparable to PGD/FCOS3D)"),
                          ("oracle_gt", "Fixed oracle identity (diagnostic)")):
        data = {(model, key): load_rows(R / "scoring" / model / "s4_rows" /
                                       f"unidepth_v2_native__{key}__{source}.csv")
                for model in MODELS for key in ("center", "center_prior", "center_head")}
        baseline = data["zero", "center_head"]
        all_methods = [(model, key, data[model, key]) for model in MODELS for key in ("center_prior", "center_head")]
        if source == "s10_s4":
            all_methods += [(model, "center_prior", load_rows(O / "val/eval/det3d/s4" / f"{model}_native__center_prior.csv"))
                            for model in ("pgd", "fcos3d")]
        rows = []
        for model, key, rr in all_methods:
            assert identity(rr) == identity(baseline)
            for label in ("car", "pedestrian"):
                for lo, hi, name in BINS:
                    take = [i for i, r in enumerate(rr) if r["label"] == label and lo <= r["range"] < hi]
                    a, b = [rr[i] for i in take], [baseline[i] for i in take]
                    stats, delta = local_stats(a, b, bootstrap)
                    rows.append([model, key, label, name, len(a)] + [cell(stats[f], percent=f != "err") for f in ("hit@1", "hit@2", "err")]
                                + [cell(delta[f], percent=f != "err") for f in ("hit@1", "hit@2", "err")])
                    records.append({"protocol": source, "model": model, "key": key, "label": label, "range": name,
                                        "n": len(a), "metrics": stats, "delta_vs_zero_head": delta})
        md += ["", f"## {title}", "", ("All GT remain recall denominators; 1000 paired scene draws seed0. "
               "S4 medians condition on 4m matches; identity medians use finite lifted errors. "
               "Median differences use the common finite cohort; differences in every row are against the zero-shot head."),
               table(["model", "key", "class", "range m", "N", "R@1", "R@2", "median m", "delta R@1", "delta R@2", "delta median m"], rows)]
    write(R / "localization_tables.json", records)
    # Keep center rows for the requested keys even though the main comparison table
    # presents center_prior and head; all keys are scored by the unchanged S10 path.
    write(R / "center_row_paths.json", {v: str(R / f"scoring/{v}/s4_rows/unidepth_v2_native__center__oracle_gt.csv") for v in MODELS})
    md += ["", ("V1/V2/V3 use the same 527 train scenes and inherited 30 monitor scenes as S14; "
           "all150 traincal scenes are excluded from depth training. Seven monitor scenes overlap traincal "
           "but do not select checkpoints; only traincal CV selects the reported winner. "
           "S10's already-frozen traincal centre constants and primary GBT settings are reused as in S15. "
           "No val or traincal annotations enter the V3 depth objective. Exact configs, checkpoints, "
           "These planner-specified follow-ups were motivated by the original S14 val regression; "
           "the new winner is selected only by traincal CV. "
           "normalizers, head provenance, selection and GPU accounting: `$P/runs/s14/variants/`.")]
    (W / "docs/results/s14/variants.md").write_text("\n\n".join(md) + "\n")
    print("S14 all-variant paired val tables written")


if __name__ == "__main__":
    main()
