"""S2 audited train-only centre selection and validation tables (oracle masks, scene bootstrap).

Usage: python eval/s2_tables.py choose MODEL --clips TRAIN.json --choices choices.json
       python eval/s2_tables.py report MODEL --clips VAL.json --choices choices.json --free METHOD
           --methods lidar,native,... --out DIRECTORY [--boot 1000]

Centre selection maximizes R@1 on traincal at the per-clip LiDAR scale, ties by finite median
BEV error, then fixed key order. Scale selection is separately frozen by scale_fusion.py choose.
All statistics retain declared scenes, including scenes with zero objects in a reported subset.
"""
import argparse
import csv
import itertools
import json
import sys
from pathlib import Path

import numpy as np

CODE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CODE / d) for d in ("datasets", "geometry", "eval")]
from fit_center import git_commit  # noqa: E402
from localization import RANGE_BINS, context  # noqa: E402
from metrics import radial_lateral  # noqa: E402
from nuscenes_io import OUT, load_clips  # noqa: E402
from s2_stats import SceneBootstrap, cell, interval, object_difference, object_summary  # noqa: E402
from scale_fusion import read_json, tier  # noqa: E402

KEYS = ("center", "center_prior", "center_prior_fit", "center_bbox_ray", "center_extent", "center_lshape",
        "surface_q", "center_q", "surface_core", "center_core")
METRICS = ("R@0.5", "R@1", "R@2", "R@4", "median_error", "radial_bias", "abs_radial",
           "abs_tangential", "radial_squared_share")
LABELS = ("car", "pedestrian")


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(data, indent=1, allow_nan=True) + "\n")
    temp.replace(path)


def rows_for(run, keys, clips, contexts, out=None):
    """Oracle association; use the identical scored GT and camera origin as localization.evaluate."""
    rows = {k: [] for k in keys}
    for clip in clips:
        ctx = contexts[clip["clip_id"]]
        lifted = read_json(f"{OUT}/lifted/oracle_gt/{run}/{clip['clip_id']}.json")
        objects = {o.get("gt_ann_token"): o for o in lifted["objects"]}
        for gt in ctx["scored"]:
            obj = objects.get(gt["ann_token"], {})
            for key in keys:
                pred = obj.get(key)
                error, radial, tangent = np.inf, np.nan, np.nan
                if pred is not None:
                    error = float(np.linalg.norm(np.array(pred[:2]) - gt["center"][:2]))
                    radial, tangent = radial_lateral(pred[:2], gt["center"][:2], ctx["camera_xy"])
                rows[key].append(dict(clip=clip["clip_id"], scene=clip["scene"], ann_token=gt["ann_token"],
                                      label=gt["label"], range=gt["range"], visibility=gt["visibility"],
                                      err=error, radial=radial, lateral=tangent,
                                      **{f"hit@{t:g}": error < t for t in (0.5, 1, 2, 4)}))
    if out:
        out.mkdir(parents=True, exist_ok=True)
        for key, data in rows.items():
            if data:
                with (out / f"{run.replace('/', '__')}__{key}.csv").open("w", newline="") as f:
                    writer = csv.DictWriter(f, fieldnames=list(data[0]))
                    writer.writeheader()
                    writer.writerows(data)
    return rows


def subsets(rows, visibility=False):
    for label in LABELS:
        selected = [r for r in rows if r["label"] == label]
        yield label, selected
        for lo, hi in RANGE_BINS:
            yield f"{label} / {lo}-{hi} m", [r for r in selected if lo <= r["range"] < hi]
        if visibility:
            for value in (1, 2, 3, 4):
                yield f"{label} / visibility {value}", [r for r in selected if r["visibility"] == value]


def table_header(names):
    return ["| " + " | ".join(names) + " |", "|" + "---|" * len(names)]


def summary_line(name, rows, bootstrap, stats=None):
    stats = stats if stats is not None else object_summary(rows, bootstrap)
    return ("| " + name + f" | {len(rows)} | {sum(np.isfinite(r['err']) for r in rows)} | "
            + " | ".join(cell(stats[k], percent=k.startswith("R@") or k.endswith("share"),
                              signed=k == "radial_bias") for k in METRICS) + " |")


def paired_line(name, a, b, bootstrap):
    stats = object_difference(a, b, bootstrap)
    n_error = sum(np.isfinite(x["err"]) and np.isfinite(y["err"]) for x, y in zip(a, b))
    return ("| " + name + f" | {len(a)} GT; {n_error} finite | " + " | ".join(
        cell(stats[k], percent=k.startswith("R@") or k.endswith("share"), signed=True) for k in METRICS) + " |")


def select_centers(model, clips, contexts, choices_path):
    from nuscenes.utils.splits import train
    assert {c["scene"] for c in clips} <= set(train), "centre selection must use official train scenes"
    rows = rows_for(f"{model}/{'native' if model == 'lidar_oracle' else 'lidar'}", KEYS, clips, contexts)
    candidates, chosen = {}, {}
    for label in LABELS:
        candidates[label] = {}
        for key in KEYS:
            selected = [r for r in rows[key] if r["label"] == label]
            error = np.array([r["err"] for r in selected])
            finite = error[np.isfinite(error)]
            candidates[label][key] = dict(n=len(selected), lifted=len(finite),
                                         recall1=float(np.mean(error < 1)) if len(error) else -1,
                                         median_error=float(np.median(finite)) if len(finite) else float("inf"))
        chosen[label] = max(KEYS, key=lambda k: (candidates[label][k]["recall1"],
                                               -candidates[label][k]["median_error"]))
    data = read_json(choices_path) if Path(choices_path).exists() else {}
    data[model] = dict(keys=chosen, candidates=candidates, clips=clips, commit=git_commit(),
                       criterion="maximize R@1 at LiDAR scale; tie by median error then fixed key order",
                       n_clips=len(clips), scenes=len({c["scene"] for c in clips}), split="official train")
    write_json(choices_path, data)
    print(model, chosen, flush=True)


def scale_table(model, methods, clips, bootstrap, out, free):
    records = {}
    for method in dict.fromkeys(["lidar"] + methods):
        records[method] = {c["clip_id"]: read_json(f"{OUT}/lifted/oracle_gt/{model}/{method}/{c['clip_id']}.json")
                           for c in clips}
    scene = [c["scene"] for c in clips]
    md = [f"# {model}: scale sources by tier", "", "All intervals resample the declared scenes. Ratios and conditional "
          "shares use clips with valid scales; coverage and unconditional shares use every clip with a LiDAR reference. "
          "The chosen source is frozen on traincal: `" + free + "`.", ""]
    md += table_header(["method", "tier", "valid / reference clips", "coverage", "median scale / LiDAR", "within 5%",
                        "within 10%", "within 10%, all"])
    metrics = {}
    for method in records:
        ratio = np.array([(records[method][c["clip_id"]]["scale"] / records["lidar"][c["clip_id"]]["scale"])
                          if records[method][c["clip_id"]]["scale"] is not None and
                          records["lidar"][c["clip_id"]]["scale"] is not None else np.nan for c in clips])
        reference = np.array([records["lidar"][c["clip_id"]]["scale"] is not None for c in clips])
        valid = np.isfinite(ratio) & (ratio > 0)
        def conditional(tol, valid=valid, ratio=ratio):
            return np.where(valid, (np.abs(ratio - 1) <= tol).astype(float), np.nan)
        values = {"coverage": np.where(reference, valid.astype(float), np.nan), "ratio": ratio,
                  "within5": conditional(0.05), "within10": conditional(0.10),
                  "within10_all": np.where(reference, (np.abs(ratio - 1) <= 0.10).astype(float), np.nan)}
        metrics[method] = {k: interval(*bootstrap.samples(v, scene, "median" if k == "ratio" else "mean"))
                           for k, v in values.items()}
        stat = metrics[method]
        md.append(f"| {method} | {tier(method)} | {valid.sum()} / {reference.sum()} | " + " | ".join(
            cell(stat[k], percent=k != "ratio") for k in values) + " |")
    md += ["", "Paired scale differences against the chosen source on the same clips with both scales. "
           "Negative absolute-log-error difference is better.", ""]
    md += table_header(["method minus chosen", "paired clips", "delta median ratio", "delta within 10% (points)",
                        "delta median absolute log error"])
    def ratio_of(method):
        return np.array([r["scale"] if r["scale"] is not None else np.nan for r in records[method].values()])
    ref, selected = ratio_of("lidar"), ratio_of(free)
    for method in records:
        if method == free:
            continue
        other = ratio_of(method)
        both = np.isfinite(ref) & np.isfinite(selected) & np.isfinite(other) & (ref > 0) & (selected > 0) & (other > 0)
        r, s = other[both] / ref[both], selected[both] / ref[both]
        scenes = np.array(scene)[both]
        cells = []
        for a, b, kind, percent in ((r, s, "median", False), ((abs(r - 1) <= .1).astype(float),
             (abs(s - 1) <= .1).astype(float), "mean", True), (abs(np.log(r)), abs(np.log(s)), "median", False)):
            av, ab = bootstrap.samples(a, scenes, kind)
            bv, bb = bootstrap.samples(b, scenes, kind)
            cells.append(cell(interval(av - bv, ab - bb), percent=percent, signed=True))
        md.append(f"| {method} - {free} | {both.sum()} | " + " | ".join(cells) + " |")
    if "ego_motion" in records and "ego_motion_can" in records:
        a, b = ratio_of("ego_motion_can"), ratio_of("ego_motion")
        both = np.isfinite(ref) & np.isfinite(a) & np.isfinite(b) & (ref > 0) & (a > 0) & (b > 0)
        r, s, scenes = a[both] / ref[both], b[both] / ref[both], np.array(scene)[both]
        cells = []
        for av, bv, kind, percent in ((r, s, "median", False), ((abs(r - 1) <= .1).astype(float),
             (abs(s - 1) <= .1).astype(float), "mean", True), (abs(np.log(r)), abs(np.log(s)), "median", False)):
            ap, ab = bootstrap.samples(av, scenes, kind)
            bp, bb = bootstrap.samples(bv, scenes, kind)
            cells.append(cell(interval(ap - bp, ab - bb), percent=percent, signed=True))
        md += ["", "Wheel odometry minus dataset-pose odometry (same paired clips):", ""]
        md += table_header(["comparison / tiers", "paired clips", "delta median ratio", "delta within 10% (points)",
                            "delta median absolute log error"])
        md.append(f"| ego_motion_can (LiDAR-free) - ego_motion (odometry upper bound) | {both.sum()} | "
                  + " | ".join(cells) + " |")
    unavailable = {m: sorted({c["scene"] for c in clips if r[c["clip_id"]].get("can_available") is False})
                   for m, r in records.items() if m == "ego_motion_can"}
    md += ["", "Scenes explicitly lacking CAN data: `" + json.dumps(unavailable) + "`."]
    (out / "scale_sources.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    write_json(out / "scale_sources.json", metrics)


def depth_table(path, model, bootstrap, out):
    """Clip-weighted depth summaries; pair only the exact same clip/bin/region before and after."""
    with open(path) as f:
        records = [r for r in csv.DictReader(f) if r["binned_by"] == "lidar" and int(r["n"]) > 0]
    md = [f"# {model}: depth before and after range correction", "",
          "Range bins use LiDAR camera z-depth. AbsRel is the mean of per-clip mean absolute relative errors; "
          "ratio is the median of per-clip median predicted/LiDAR depth ratios. Clips have equal weight, "
          "unlike the older pixel-pooled depth table. Both are paired on clips with pixels in the bin. "
          "Intervals resample scenes, seed 0. The correction is fitted with train LiDAR only.", ""]
    md += table_header(["source / tier / region / range m", "clips / points / scenes", "AbsRel before", "after",
                        "paired delta AbsRel", "ratio before", "after", "paired delta ratio"])
    sources = sorted({r["source"][:-3] for r in records if r["source"].endswith("_rc")})
    for source in sources:
        before = {(r["clip"], r["region"], r["bin"]): r for r in records if r["source"] == source}
        after = {(r["clip"], r["region"], r["bin"]): r for r in records if r["source"] == source + "_rc"}
        for region in ("background", "objects"):
            for lo, hi in ((0, 80), (0, 10), (10, 20), (20, 30), (30, 50), (50, 80)):
                pairs = [(a, after[k]) for k, a in before.items() if k in after and k[1:] == (region, f"{lo}-{hi}")]
                scenes = [a["scene"] for a, b in pairs]
                cells = []
                for field, kind in (("abs_rel", "mean"), ("median_ratio", "median")):
                    av, ab = bootstrap.samples([float(a[field]) for a, b in pairs], scenes, kind)
                    bv, bb = bootstrap.samples([float(b[field]) for a, b in pairs], scenes, kind)
                    cells += [cell(interval(av, ab)), cell(interval(bv, bb)), cell(interval(bv - av, bb - ab), signed=True)]
                md.append(f"| {source} / {tier(source)} / {region} / {lo}-{hi} | "
                          f"{len(pairs)} / {sum(int(a['n']) for a, b in pairs)} / {len(set(scenes))} | "
                          + " | ".join(cells) + " |")
    (out / "depth_correction.md").write_text("\n".join(md) + "\n", encoding="utf-8")


def train_stability(path, choices, out, boot):
    """Descriptive training-only range/condition checks, with scene heterogeneity and intervals."""
    from nuscenes.utils.splits import train
    assert {c["scene"] for c in choices["clips"]} <= set(train), "training diagnostic received val scenes"
    allowed = {c["clip_id"] for c in choices["clips"]}
    with open(path) as f:
        rows = [r for r in csv.DictReader(f) if r["clip"] in allowed and int(r["n"]) >= 20]
    assert rows, "no valid depth cells in the declared training cohort"
    bootstrap = SceneBootstrap([c["scene"] for c in choices["clips"]], boot, 0)
    groups = [("all", lambda r: True),
              ("ego speed <0.5 m/s", lambda r: float(r["ego_speed"]) < .5),
              ("ego speed 0.5-5 m/s", lambda r: .5 <= float(r["ego_speed"]) < 5),
              ("ego speed >=5 m/s", lambda r: float(r["ego_speed"]) >= 5),
              ("night", lambda r: r["night"] == "True"), ("rain", lambda r: r["rain"] == "True"),
              ("day without rain", lambda r: r["night"] == "False" and r["rain"] == "False")]
    md = ["# Traincal depth shape and heterogeneity", "",
          "Training-only descriptive checks; no val data. Each row retains clip/bin cells with at least 20 "
          "LiDAR points. Ratio is the median of per-clip median predicted/LiDAR ratios; AbsRel is the mean "
          "of per-clip means. 95% scene bootstrap intervals, seed 0. Scene IQR summarizes the distribution "
          "of each scene's median clip ratio. Ego speed uses dataset poses for analysis stratification; "
          "it is not an input to the LiDAR-free predictors. Night/rain can overlap.", "",
          f"Declared training cohort: {len(choices['clips'])} clips, {len(bootstrap.scenes)} scenes.", ""]
    md += table_header(["source / tier / region / grouping / bin axis / range m", "clips / points / scenes",
                        "median ratio", "scene ratio IQR", "mean AbsRel"])
    for source in sorted({r["source"] for r in rows}):
        for region in ("background", "objects"):
            for group, keep in groups if source == "lidar" else groups[:1]:
                for axis in (("lidar", "pred") if source == "lidar" and group == "all" else ("lidar",)):
                    for lo, hi in ((0, 80), (0, 10), (10, 20), (20, 30), (30, 50), (50, 80)):
                        selected = [r for r in rows if r["source"] == source and r["region"] == region and
                                    r["binned_by"] == axis and r["bin"] == f"{lo}-{hi}" and keep(r)]
                        scenes = [r["scene"] for r in selected]
                        ratios = [float(r["median_ratio"]) for r in selected]
                        per_scene = [np.median([v for v, scene in zip(ratios, scenes) if scene == s]) for s in set(scenes)]
                        iqr = "NA" if not per_scene else " - ".join(f"{v:.3f}" for v in np.percentile(per_scene, [25, 75]))
                        ratio = interval(*bootstrap.samples(ratios, scenes))
                        error = interval(*bootstrap.samples([float(r["abs_rel"]) for r in selected], scenes, "mean"))
                        md.append(f"| {source} / {tier(source)} / {region} / {group} / {axis} / {lo}-{hi} | "
                                  f"{len(selected)} / {sum(int(r['n']) for r in selected)} / {len(set(scenes))} | "
                                  f"{cell(ratio)} | {iqr} | {cell(error)} |")
    (out / "traincal_range_stability.md").write_text("\n".join(md) + "\n", encoding="utf-8")


def report(args, clips, contexts):
    from nuscenes.utils.splits import val
    assert {c["scene"] for c in clips} <= set(val), "reporting cohort must use official val scenes"
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    bootstrap = SceneBootstrap([c["scene"] for c in clips], args.boot, 0)
    chosen = read_json(args.choices)[args.model]["keys"]
    methods = list(dict.fromkeys(args.methods.split(",")))
    assert args.free in methods and "constant" in methods and "lidar_rc" in methods
    memo = {}

    def load(run, keys):
        if run not in memo:
            memo[run] = rows_for(run, keys, clips, contexts, out / "rows")
        else:
            missing = [k for k in keys if k not in memo[run]]
            if missing:
                memo[run].update(rows_for(run, missing, clips, contexts, out / "rows"))
        return memo[run]

    metadata = dict(model=args.model, clips=clips, n_clips=len(clips), n_scenes=len(bootstrap.scenes),
                    code=git_commit(), seed=0, boot=args.boot, unit="scene", choices=read_json(args.choices)[args.model],
                    free=args.free, methods={m: tier(m) for m in methods}, argv=sys.argv)
    write_json(out / "manifest.json", metadata)
    header = ["subset / run / key / tier", "N GT", "N lifted"] + list(METRICS)
    description = [f"{len(clips)} official val clips; {len(bootstrap.scenes)} scenes; {args.boot} scene bootstrap "
                   "resamples, seed 0, 95% percentile intervals. Recalls include missing estimates as misses; "
                   "error medians exclude missing estimates. Radial < 0 means too near. Units: metres. "
                   "Squared radial share is sum(radial²) / sum(BEV error²). Fits and choices stay fixed "
                   "while reporting scenes are resampled. Paired recalls use all common GT objects; "
                   "paired error statistics use only objects finite in both runs. GT range limits are "
                   "50 m for cars and 40 m for pedestrians, with a positive LiDAR/radar return count "
                   "and box centre inside the reference image. Oracle association uses annotation tokens; "
                   "no 3D rematching is performed.", ""]
    md = [f"# {args.model}: centre estimators", ""] + description + table_header(header)
    differences = []
    for run in dict.fromkeys(["lidar_oracle/native", f"{args.model}/lidar", f"{args.model}/{args.free}"]):
        by_key = load(run, KEYS)
        for key in KEYS:
            for subset, data in subsets(by_key[key], visibility=True):
                md.append(summary_line(f"{subset} / {run} / {key} / {tier('lidar' if run.startswith('lidar_oracle') else run.split('/')[1])}",
                                       data, bootstrap))
            reference = dict(subsets(by_key["center_prior"], visibility=True))
            if key != "center_prior":
                for subset, data in subsets(by_key[key], visibility=True):
                    differences.append(paired_line(f"{subset} / {run} / {key} - center_prior", data,
                                                    reference[subset], bootstrap))
    md += ["", "Paired estimator differences (variant minus center_prior; recall differences in percentage points).", ""]
    md += table_header(["subset / comparison", "N paired"] + ["delta " + k for k in METRICS]) + differences
    (out / "centre_estimators.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    keys = list(dict.fromkeys(chosen.values()))
    md = [f"# {args.model}: E1 x E2 at traincal-selected centre keys", "", f"Frozen keys: `{chosen}`.", ""] + description
    md += table_header(["subset / scale / key", "N", "radial before", "radial after", "paired delta radial",
                        "paired delta R@1 (points)", "paired delta R@2 (points)", "paired delta median error"])
    for method in ("lidar", args.free):
        if method + "_rc" not in methods:
            continue
        a, b = load(f"{args.model}/{method}", keys), load(f"{args.model}/{method}_rc", keys)
        for label, key in chosen.items():
            for subset, before in subsets(a[key]):
                if not subset.startswith(label):
                    continue
                after = dict(subsets(b[key]))[subset]
                sa, sb = object_summary(before, bootstrap), object_summary(after, bootstrap)
                delta = object_difference(after, before, bootstrap)
                md.append(f"| {subset} / {method} / {key} / {tier(method)} | {len(before)} | " + " | ".join([
                    cell(sa["radial_bias"], signed=True), cell(sb["radial_bias"], signed=True),
                    cell(delta["radial_bias"], signed=True), cell(delta["R@1"], percent=True, signed=True),
                    cell(delta["R@2"], percent=True, signed=True), cell(delta["median_error"], signed=True)]) + " |")
    (out / "E1xE2.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    md = [f"# {args.model}: radial and tangential decomposition", "", f"Frozen keys: `{chosen}`.", ""] + description
    md += table_header(header)
    for method in methods:
        data = load(f"{args.model}/{method}", keys)
        for label, key in chosen.items():
            for subset, rows in subsets(data[key]):
                if subset.startswith(label):
                    md.append(summary_line(f"{subset} / {method} / {key} / {tier(method)}", rows, bootstrap))
    md += ["", "Paired localization differences against the traincal-chosen source, on all scored objects "
           "(missing estimates count as misses).", ""]
    md += table_header(["subset / comparison / tier", "N paired"] + ["delta " + k for k in METRICS])
    for method in methods:
        if method == args.free:
            continue
        for label, key in chosen.items():
            reference = dict(subsets(load(f"{args.model}/{args.free}", keys)[key]))
            for subset, rows in subsets(load(f"{args.model}/{method}", keys)[key]):
                if subset.startswith(label):
                    md.append(paired_line(f"{subset} / {method} - {args.free} / {tier(method)}", rows,
                                          reference[subset], bootstrap))
    if "ego_motion" in methods and "ego_motion_can" in methods:
        md += ["", "Wheel minus dataset-pose odometry, paired on objects with both estimates (LiDAR-free vs odometry upper bound).", ""]
        md += table_header(["subset / comparison / tiers", "N paired"] + ["delta " + k for k in METRICS])
        for label, key in chosen.items():
            a, b = (load(f"{args.model}/{m}", keys)[key] for m in ("ego_motion_can", "ego_motion"))
            keep = [np.isfinite(r["err"]) and np.isfinite(q["err"]) for r, q in zip(a, b)]
            sa, sb = (dict(subsets([r for r, yes in zip(data, keep) if yes])) for data in (a, b))
            for subset, data in sa.items():
                if subset.startswith(label):
                    md.append(paired_line(f"{subset} / ego_motion_can (LiDAR-free) - ego_motion (odometry upper bound)",
                                          data, sb[subset], bootstrap))
    (out / "error_decomposition.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    md = [f"# {args.model}: paired three-way scale comparison", "", f"Chosen LiDAR-free source: `{args.free}`; keys `{chosen}`.", ""]
    md += description + ["For each class the same objects have finite predictions in all three runs. "
                        "Objects excluded by this intersection are reported below; this is conditional performance.", ""]
    lines, notes = [], []
    runs = ["lidar", args.free, "constant"]
    common = {}
    for label, key in chosen.items():
        sets = {m: [r for r in load(f"{args.model}/{m}", keys)[key] if r["label"] == label] for m in runs}
        keep = np.array([all(np.isfinite(sets[m][i]["err"]) for m in runs) for i in range(len(sets["lidar"]))], bool)
        notes.append(f"{label}: {keep.sum()} of {len(keep)} scored objects retained; {len(keep) - keep.sum()} excluded.")
        for method in runs:
            common[label, method] = [r for r, yes in zip(sets[method], keep) if yes]
            lines.append(summary_line(f"{label} / {method} / {key} / {tier(method)}", common[label, method], bootstrap))
    md += notes + [""] + table_header(header) + lines
    md += ["", "All three paired differences on this same intersection (first minus second).", ""]
    md += table_header(["class / comparison", "N paired"] + ["delta " + k for k in METRICS])
    for label in LABELS:
        for a, b in itertools.combinations(runs, 2):
            md.append(paired_line(f"{label} / {a} - {b}", common[label, a], common[label, b], bootstrap))
    (out / "three_scale_comparison.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    scale_table(args.model, methods, clips, bootstrap, out, args.free)
    if args.depth_csv:
        depth_table(args.depth_csv, args.model, bootstrap, out)
    if args.train_depth_csv:
        train_stability(args.train_depth_csv, read_json(args.choices)[args.model], out, args.boot)
    headline, measured = [f"# {args.model}: current measured results", ""] + description + table_header(header), {}
    for method in ("lidar", args.free, "constant", "lidar_oracle/native"):
        run = method if method.startswith("lidar_oracle") else f"{args.model}/{method}"
        selection = read_json(args.choices)["lidar_oracle"]["keys"] if method.startswith("lidar_oracle") else chosen
        data = load(run, list(dict.fromkeys(selection.values())))
        for label, key in selection.items():
            rows = [r for r in data[key] if r["label"] == label]
            stat = object_summary(rows, bootstrap)
            measured[f"{run}/{label}"] = dict(key=key, n=len(rows), lifted=int(sum(np.isfinite(r['err']) for r in rows)),
                                               metrics=stat)
            headline.append(summary_line(f"{label} / {run} / {key} / {tier('lidar' if method.startswith('lidar_oracle') else method)}",
                                         rows, bootstrap, stat))
    (out / "headline.md").write_text("\n".join(headline) + "\n", encoding="utf-8")
    write_json(out / "headline.json", measured)
    exposed = {"scene-0103", "scene-0553", "scene-0916"}
    clean = [c for c in clips if c["scene"] not in exposed]
    if clean:
        clean_bootstrap = SceneBootstrap([c["scene"] for c in clean], args.boot, 0)
        md = [f"# {args.model}: development-scene exclusion sensitivity", "",
              "Exclude scene-0103, scene-0553 and scene-0916 (the mini scenes in official val). "
              "The previous implementation developed estimator rules using mini_train, which includes official "
              "val scene-0553, and inspected mini_val for smoke reporting. Traincal fits and choices are unchanged; "
              "these are additional reporting-only results, with no reselection.", "",
              f"{len(clean)} clips; {len(clean_bootstrap.scenes)} scenes; {args.boot} scene resamples, seed 0.", ""]
        md += table_header(header)
        for method in ("lidar", args.free, "constant"):
            data = load(f"{args.model}/{method}", keys)
            for label, key in chosen.items():
                rows = [r for r in data[key] if r["label"] == label and r["scene"] not in exposed]
                md.append(summary_line(f"{label} / {method} / {key} / {tier(method)}", rows, clean_bootstrap))
        (out / "development_exclusion.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"{args.model}: wrote {out}; {len(clips)} clips, {len(bootstrap.scenes)} scenes", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("action", choices=("choose", "report"))
    parser.add_argument("model")
    parser.add_argument("--clips", required=True)
    parser.add_argument("--choices", required=True)
    parser.add_argument("--free")
    parser.add_argument("--methods")
    parser.add_argument("--out")
    parser.add_argument("--boot", type=int, default=1000)
    parser.add_argument("--depth-csv")
    parser.add_argument("--train-depth-csv")
    args = parser.parse_args()
    clips = load_clips(args.clips)
    assert clips, "empty cohort"
    contexts = {c["clip_id"]: context(c) for c in clips}
    if args.action == "choose":
        select_centers(args.model, clips, contexts, args.choices)
    else:
        report(args, clips, contexts)
