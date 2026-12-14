"""Unattended CPU chain: zero-shot plus fine-tuned depth and below-mask strips."""
import argparse
import json
import pickle
import subprocess
import sys
import time
import traceback
from pathlib import Path

import cv2
import numpy as np

from lift_head_unidepth_ft import QuietWorkflow, read_rows
from lift_head_workflow import cpu_slot

P = Path("/mnt/workspace/users/tianjun/research/cs543")
W = P / "wt/s10"
R = P / "runs/s10/budget_5"
O = P / "root/outputs"
RUN = "unidepth_v2/native"
TABLE = W / "docs/results/s10/budget/D_zs_plus_ft.md"
SOURCES = (
    ("zs", "s10_p1_unidepth_v2", "unidepth_v2/native"),
    ("ud_ft", "s10_unidepth_ft", "unidepth_v2_ft/native"),
    ("vggt_ft", "s10_budget_metric", "vggt_ft_metric/native"),
)
VARIANTS = ("mixed", "ground_only")
STRIP_NAMES = ("ground_strip_median_depth", "ground_strip_log_anchor_ratio")
STAGE = "setup"


def put(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, indent=1) + "\n")
    temp.replace(path)


def save_arrays(path, arrays):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(".tmp.npz")
    np.savez_compressed(temp, **arrays)
    temp.replace(path)


def feature_data(split, source=0):
    from lift_head_features import load
    _, prefix, run = SOURCES[source]
    return load(run, out=str(O / f"{prefix}_{split}"))


def identities(data):
    return list(zip(data["clip"], data["ann_token"]))


def strip_worker(split, shard):
    from nuscenes_io import frame

    destination = R / f"strips_{split}_{shard}.npz"
    if destination.exists():
        return
    base = feature_data(split)
    all_data = [base] + [feature_data(split, source) for source in (1, 2)]
    maps = [{key: i for i, key in enumerate(identities(data))} for data in all_data]
    keys = identities(base)
    names = list(base["names"])
    clips = json.loads((P / f"runs/s1/lists/{split}.json").read_text())
    selected = clips[shard::4]
    values, row_indices = [], []
    for clip in selected:
        indices = np.flatnonzero(base["clip"] == clip["clip_id"])
        if not len(indices):
            continue
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        width, height = f["size"]
        K = f["K"]
        boxes = {}
        for i in indices:
            def boundary(name, focal, principal, adjustment):
                return int(np.rint(np.tan(base["X"][i, names.index(name)]) * focal + principal + adjustment))
            u0 = np.clip(boundary("ang_left", K[0, 0], K[0, 2], .5), 0, width - 1)
            u1 = np.clip(boundary("ang_right", K[0, 0], K[0, 2], -.5), u0, width - 1)
            v0 = np.clip(boundary("elev_top", K[1, 1], K[1, 2], .5), 0, height - 1)
            v1 = np.clip(boundary("elev_bottom", K[1, 1], K[1, 2], -.5), v0, height - 1)
            top = int(v1) + 1
            bottom = min(height, top + max(1, int(np.ceil(.1 * (v1 - v0 + 1)))))
            boxes[i] = (int(u0), int(u1) + 1, top, bottom)
        features = np.full((len(indices), len(SOURCES), 2), np.nan, np.float32)
        for source, (_, _, run) in enumerate(SOURCES):
            source_names = list(all_data[source]["names"])
            existing = all(name in source_names for name in STRIP_NAMES)
            if not existing:
                model = run.split("/")[0]
                with np.load(O / f"{split}/recon/{model}/{clip['clip_id']}.npz") as archive:
                    depth = cv2.resize(archive["depth"], (width, height), interpolation=cv2.INTER_NEAREST)
            for j, i in enumerate(indices):
                other = maps[source].get(keys[i])
                if existing and other is not None:
                    features[j, source] = all_data[source]["X"][other, [source_names.index(name) for name in STRIP_NAMES]]
                    continue
                if existing:
                    continue
                left, right, top, bottom = boxes[i]
                if top >= bottom:
                    continue
                z = depth[top:bottom, left:right]
                z = z[np.isfinite(z) & (z > 0)]
                if not len(z):
                    continue
                median = float(np.median(z))
                features[j, source, 0] = median
                if other is not None:
                    anchor_range = float(np.linalg.norm(all_data[source]["anchor"][other, [0, 2]]))
                    if np.isfinite(anchor_range) and anchor_range > 0:
                        features[j, source, 1] = np.log(median / anchor_range)
        values.append(features)
        row_indices.extend(indices.tolist())
    array = np.concatenate(values) if values else np.empty((0, 3, 2), np.float32)
    save_arrays(destination, {"indices": np.array(row_indices, int), "X": array})


def assemble(split, variant):
    from lift_head import columns

    base = feature_data(split)
    strip = np.full((len(base["X"]), 3, 2), np.nan, np.float32)
    for shard in range(4):
        with np.load(R / f"strips_{split}_{shard}.npz") as archive:
            strip[archive["indices"]] = archive["X"]
    chosen = range(3) if variant == "mixed" else (0,)
    parts, names = [], []
    canonical = identities(base)
    for source in chosen:
        data = base if source == 0 else feature_data(split, source)
        mapping = {key: i for i, key in enumerate(identities(data))}
        primary = columns("all", "lidar_free")
        indices = [list(data["names"]).index(name) for name in primary]
        values = np.full((len(canonical), len(primary)), np.nan, np.float32)
        for i, key in enumerate(canonical):
            if key in mapping:
                values[i] = data["X"][mapping[key], indices]
        parts.extend((values, strip[:, source]))
        prefix = SOURCES[source][0]
        names.extend([prefix + ":" + name for name in primary + list(STRIP_NAMES)])
    result = dict(base)
    result.update(X=np.concatenate(parts, axis=1), names=np.array(names))
    destination = O / f"s10_zs_ft_{variant}_{split}/features/oracle_gt/unidepth_v2__native/shard000of001.npz"
    save_arrays(destination, result)
    return result


def train_variant(variant):
    from lift_head import GBTHead
    from lift_head_train import cross_validate, folds_of, score
    from nuscenes.utils.splits import train

    training = assemble("traincal", variant)
    assemble("val", variant)
    traincal = {clip["scene"] for clip in json.loads((P / "runs/s1/lists/traincal.json").read_text())}
    keep = np.isfinite(training["target"]).all(1) & np.isin(training["scene"], list(traincal & set(train)))
    assert keep.any()
    parent = O / "s10_p1_unidepth_v2_traincal/heads/oracle_gt/unidepth_v2__native/heads.pkl"
    native = pickle.loads(parent.read_bytes())["heads"]["center_head"]
    cols = list(training["names"])
    X, y = training["X"][keep], training["target"][keep]
    folds = folds_of(training["scene"][keep], 5)

    def make():
        return GBTHead(cols, seed=543, **native.params)

    oof = cross_validate(make, X, y, folds)
    subset = {key: (value if key in ("names", "s2_keys") else value[keep]) for key, value in training.items()}
    errors, _ = score(oof, subset)
    model = make().fit(X, y)
    meta = {"run": RUN, "tier": "lidar_free", "split": "train", "variant": variant,
            "seed": 543, "scenes": sorted(set(training["scene"][keep])),
            "n_scenes": len(set(training["scene"][keep])), "n_clips": len(set(training["clip"][keep])),
            "n_objects": int(keep.sum()), "gbt": native.params,
            "commit": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()}
    out = O / f"s10_zs_ft_{variant}_traincal/heads/oracle_gt/unidepth_v2__native"
    out.mkdir(parents=True, exist_ok=True)
    (out / "heads.pkl").write_bytes(pickle.dumps({"heads": {"center_head": model}, "meta": meta}))
    put(out / "cv.json", {"meta": meta, "train_grouped_cv_median": float(np.median(errors))})
    save_arrays(out / "oof.npz", {"prediction": oof, "fold": folds})


def report():
    from s2_stats import SceneBootstrap, cell, interval, object_summary

    native_path = P / "runs/s10/priority/unidepth_v2/s4_rows/unidepth_v2_native__center_head__s10_s4.csv"
    rows = {"zero": read_rows(native_path)}
    keys = [(r["clip"], r["ann_token"], r["label"]) for r in rows["zero"]]
    assert len(keys) == 7910
    paths = {variant: R / f"{variant}/s4_rows/unidepth_v2_native__center_head__s10_s4.csv" for variant in VARIANTS}
    paths.update({model: O / f"val/eval/det3d/s4/{model}_native__center_prior.csv" for model in ("pgd", "fcos3d")})
    for name, path in paths.items():
        mapping = {(r["clip"], r["ann_token"], r["label"]): r for r in read_rows(path)}
        rows[name] = [mapping[key] for key in keys]
    clips = json.loads((P / "runs/s4/val-clips.json").read_text())
    bootstrap = SceneBootstrap(sorted({clip["scene"] for clip in clips}), 1000, seed=0)

    def pair(a, b):
        scenes = [row["scene"] for row in a]
        recall = interval(*bootstrap.samples(100 * np.array([x["hit@2"] - y["hit@2"] for x, y in zip(a, b)]), scenes, "mean"))
        common = [i for i, (x, y) in enumerate(zip(a, b)) if np.isfinite(x["err"]) and np.isfinite(y["err"])]
        error = None
        if common:
            sa = bootstrap.samples([a[i]["err"] for i in common], [scenes[i] for i in common])
            sb = bootstrap.samples([b[i]["err"] for i in common], [scenes[i] for i in common])
            error = interval(sa[0] - sb[0], sa[1] - sb[1])
        return recall, error, len(common)

    md = ["# Zero-shot plus fine-tuned depth: two fixed heads", "",
          ("Both variants use traincal only, primary LiDAR-free features and CAN speed, with the frozen "
           "zero-shot primary GBT settings and five scene-grouped training folds, then full refit. No val "
           "selection. `mixed` concatenates zero-shot UniDepth V2, native unidepth_v2_ft, and native "
           "vggt_ft_metric features; `ground_only` uses zero-shot features only. Each included source adds "
           "the median positive depth in a mask-width strip immediately below its mask bbox (height ceil(10% "
           "of mask height), clipped to the image) and log(median/source anchor camera-XZ range). Existing "
           "analytic ground-plane cues are retained; they are not measured strip depths. Empty strips are NaN."), "",
          ("Oracle masks are privileged. Fine-tuned depth used training LiDAR supervision; inference uses no "
           "LiDAR. S4 frozen detection matching on all 2,887 val clips/150 scenes; recall retains all 5,767 cars "
           "and 2,143 pedestrians. Medians condition on 4m matches. Paired median differences use common finite "
           "GT observations (N pairs), not subtraction of the displayed medians. 95% intervals: 1,000 paired "
           "val-scene draws, seed0. PGD/FCOS3D retain their original camera-detector outputs."), "",
          "| range m | class | variant | N GT | new R@2 [95%] | zero R@2 [95%] | delta recall pp [95%] | new median m [95%] | zero median m [95%] | N error pairs | delta median m [95%] | PGD R@2 / median m [95%] | FCOS3D R@2 / median m [95%] |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    method_notes = [md[2], md[4]]
    lead = ("mixed = zero-shot UniDepth + unidepth_v2_ft + vggt_ft_metric (native scales), each with measured "
            "below-mask strips; ground_only = zero-shot + strip. Frozen zero-shot GBT settings, traincal only, "
            "five scene folds; no val selection. Oracle masks; S4 matching, all GT denominators. Inference "
            "LiDAR-free, fine-tuning LiDAR-supervised. 95% paired intervals: 1,000 val-scene draws, seed0. "
            "Medians condition on4m matches; paired median differences use common finite GT observations.")
    md = [md[0], "", lead, "", md[6], md[7]]
    output = {"bootstrap_draws": 1000, "seed": 0, "rows": [], "mixed_minus_ground": []}
    incremental = []
    bins = [("all", 0, np.inf), ("0-10", 0, 10), ("10-20", 10, 20), ("20-30", 20, 30), ("30-40", 30, 40), ("40+", 40, np.inf)]
    for title, lo, hi in bins:
        for label in ("car", "pedestrian"):
            chosen = [i for i, row in enumerate(rows["zero"]) if row["label"] == label and lo <= row["range"] < hi]
            if not chosen:
                for variant in VARIANTS:
                    md.append("| " + " | ".join([title, label, variant, "0"] + ["--"] * 9) + " |")
                continue
            selected = {name: [values[i] for i in chosen] for name, values in rows.items()}
            stats = {name: object_summary(values, bootstrap) for name, values in selected.items()}
            for variant in VARIANTS:
                recall, error, count = pair(selected[variant], selected["zero"])
                output["rows"].append({"range": title, "class": label, "variant": variant, "n": len(chosen),
                                       "metrics": stats[variant], "zero": stats["zero"], "paired_R@2_points": recall,
                                       "paired_median_m": error, "n_error_pairs": count})
                values = [title, label, variant, str(len(chosen)), cell(stats[variant]["R@2"], True),
                          cell(stats["zero"]["R@2"], True), cell(recall, signed=True),
                          cell(stats[variant]["median_error"]), cell(stats["zero"]["median_error"]), str(count),
                          cell(error, signed=True) if error else "--"]
                values += [cell(stats[m]["R@2"], True) + " / " + cell(stats[m]["median_error"]) for m in ("pgd", "fcos3d")]
                md.append("| " + " | ".join(values) + " |")
            recall, error, count = pair(selected["mixed"], selected["ground_only"])
            output["mixed_minus_ground"].append({"range": title, "class": label, "n": len(chosen),
                                                  "paired_R@2_points": recall, "paired_median_m": error, "n_error_pairs": count})
            incremental.append(f"| {title} | {label} | {len(chosen)} | {cell(recall, signed=True)} | {count} | "
                               + (cell(error, signed=True) if error else "--") + " |")
    md += ["", "## Increment from the fine-tuned sources: mixed minus ground-only", "",
           "Both compared heads already include the zero-shot measured strip, isolating the additional fine-tuned inputs.", "",
           "| range m | class | N GT | delta recall pp [95%] | N error pairs | delta median m [95%] |",
           "|---|---|---|---|---|---|", *incremental, "", "## Fixed method", "", *method_notes, ""]
    TABLE.parent.mkdir(parents=True, exist_ok=True)
    TABLE.write_text("\n".join(md))
    put(TABLE.with_suffix(".json"), output)


def main():
    global STAGE
    flow = QuietWorkflow(P, "budget_5")
    for split in ("traincal", "val"):
        env = flow.env("s10_p1_unidepth_v2_" + split, P / f"runs/s1/lists/{split}.json")
        STAGE = split + "_strips"
        jobs = [([flow.python, "training/lift_head_zs_plus_ft.py", "--strip-worker", split, "--shard", str(i)],
                 dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(i))) for i in range(4)]
        flow.command(STAGE, [], env, parallel=jobs)
    for variant in VARIANTS:
        sets = {split: f"s10_zs_ft_{variant}_{split}" for split in ("traincal", "val")}
        flow.sync()
        for split, name in sets.items():
            out = O / name
            for sub in ("masks", "recon", "cache"):
                flow.link(O / split / sub, out / sub)
            flow.link(O / f"s10_p1_unidepth_v2_{split}/lifted/oracle_gt/unidepth_v2/native",
                      out / "lifted/oracle_gt/unidepth_v2/native")
        env = flow.env(sets["traincal"], P / "runs/s1/lists/traincal.json")
        STAGE = variant + "_train"
        flow.command(STAGE, [flow.python, "training/lift_head_zs_plus_ft.py", "--train", variant], env)
        env = flow.env(sets["val"], P / "runs/s1/lists/val.json")
        STAGE = variant + "_apply"
        flow.command(STAGE, [flow.python, "training/lift_head_apply.py", RUN, "--src", sets["val"], "--heads", sets["traincal"]], env)
        STAGE = variant + "_score"
        flow.command(STAGE, [flow.python, "training/lift_head_compare.py", RUN, "--project", str(P),
                            "--out", str(R / variant), "--keys", "center_head", "--detection-only"], env)
    STAGE = "table"
    flow.sync()
    with cpu_slot(P):
        report()
    with (W / "docs/results/s10/README.md").open("a") as stream:
        stream.write("\n[Zero-shot plus fine-tuned sources and measured ground strips](budget/D_zs_plus_ft.md).\n")
    with (P / "runs/s10/STATUS.md").open("a") as stream:
        stream.write(f"\n- {time.strftime('%Y-%m-%dT%H:%M:%S%z')} Finished both fixed zero-shot/FT/ground-strip variants; docs/results/s10/budget/D_zs_plus_ft.md. CPU-only.\n")
    previous = P / "runs/s10/FAILED_5"
    if previous.exists():
        previous.replace(P / "runs/s10/FAILED_5_RESOLVED")
    put(P / "gates/s10_done_5", {"table": str(TABLE), "finished": time.strftime('%Y-%m-%dT%H:%M:%S%z')})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--strip-worker", choices=("traincal", "val"))
    parser.add_argument("--shard", type=int)
    parser.add_argument("--train", choices=VARIANTS)
    args = parser.parse_args()
    sys.path[:0] = [str(W / part) for part in ("geometry", "datasets")]
    if args.strip_worker:
        strip_worker(args.strip_worker, args.shard)
    elif args.train:
        train_variant(args.train)
    else:
        try:
            main()
        except Exception as error:
            path = P / "runs/s10/budget_5_attempts.json"
            attempts = json.loads(path.read_text()) if path.exists() else {}
            attempts[STAGE] = attempts.get(STAGE, 0) + 1
            put(path, attempts)
            put(P / "runs/s10/FAILED_5", {"step": STAGE, "attempt": attempts[STAGE], "error": str(error),
                                         "traceback": traceback.format_exc()})
            raise
