"""Choose qualitative examples from localization CSV rows by predeclared numerical rules.

python viz/gallery.py mini --rows /path/vggt_lidar__center_prior.csv \
  --method 'vggt/lidar:center_prior=VGGT prior' --out /path/gallery --smoke
Writes selection.json (including empty strata) and a paginated
gallery PDF/PNG (three rows per page by default). Repeated clips are rendered once with all rules listed.
Selection is descriptive; these examples must never be used for fitting or model selection on val.
"""
import argparse
import csv
import math
import textwrap
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from common import (
    add_arguments,
    draw_row,
    identity,
    json_write,
    legend,
    load_clip,
    provenance,
    read_gt,
    save_figure,
    setup,
)


def truth(value):
    return str(value).lower() in ("true", "1")


def read_rows(path):
    with Path(path).open(newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for key in ("err", "range", "speed", "visibility"):
            try:
                r[key] = float(r.get(key, ""))
            except (TypeError, ValueError):
                r[key] = float("nan")
    if len({(r["clip"], r["ann_token"]) for r in rows}) != len(rows):
        raise ValueError("Expected one row per clip/annotation; do not concatenate different methods")
    return rows


def select(rows, contexts, seed=543, random_per_condition=1):
    """Fixed rules: random clips, worst object in category, best finite object beyond 30 m.

    Misses (inf) rank ahead of finite errors for worst cases; NaN is excluded. Ties: clip then token.
    Grouped pedestrian: another scored pedestrian within 3 m in BEV. Border: clipped GT box <=2 px
    from an image edge. These diagnostics use GT, not the prediction, and do not alter the pipeline.
    """
    rng = np.random.default_rng(seed)
    entries, unavailable = [], []
    rows = [r for r in rows if not np.isnan(r["err"])]

    def summary(r):
        err = float(r["err"])
        return {"clip_id": r["clip"], "ann_token": r["ann_token"], "label": r["label"],
                    "error_m": err if np.isfinite(err) else None, "error_status": "finite" if np.isfinite(err) else "miss",
                    "range_m": float(r["range"]), "visibility": int(r["visibility"]),
                    "condition": r.get("condition") or ("night" if truth(r.get("night")) else
                                                     "rain" if truth(r.get("rain")) else "day_clear")}

    for condition in ("day_clear", "night", "rain"):
        pool = sorted({r["clip"] for r in rows if summary(r)["condition"] == condition})
        if not pool:
            unavailable.append({"rule": "random", "condition": condition, "reason": "no eligible scored clips"})
            continue
        chosen = rng.choice(pool, min(random_per_condition, len(pool)), replace=False)
        for clip_id in chosen:
            selected_rows = [r for r in rows if r["clip"] == clip_id]
            entries.append({"rule": "random", "condition": condition, "clip_id": str(clip_id),
                                "eligible_clips": len(pool), "objects": [summary(r) for r in selected_rows]})

    def border(r):
        ctx = contexts[r["clip"]]
        g = ctx["gt"].get(r["ann_token"])
        if g is None:
            return False
        x0, y0, x1, y1 = g["box2d"]
        width, height = ctx["size"]
        return min(x0, y0) <= 2 or x1 >= width - 3 or y1 >= height - 3

    def grouped(r):
        gt = contexts[r["clip"]]["gt"]
        g = gt.get(r["ann_token"])
        return r["label"] == "pedestrian" and g is not None and any(
            q["label"] == "pedestrian" and q["ann_token"] != g["ann_token"] and
            np.linalg.norm(np.asarray(q["center"][:2]) - g["center"][:2]) <= 3 for q in gt.values())

    rules = {"far": lambda r: r["range"] > 30, "truncated": border,
                 "occluded": lambda r: r["visibility"] in (1, 2), "night": lambda r: truth(r.get("night")),
                 "rain": lambda r: truth(r.get("rain")), "moving": lambda r: r["speed"] > .5,
                 "pedestrian_group": grouped}
    for name, predicate in rules.items():
        pool = [r for r in rows if predicate(r)]
        if pool:
            r = min(pool, key=lambda r: (-r["err"], r["clip"], r["ann_token"]))
            entries.append(dict(rule="worst_" + name, eligible_objects=len(pool), **summary(r)))
        else:
            unavailable.append({"rule": "worst_" + name, "reason": "no eligible scored objects"})
    pool = [r for r in rows if r["range"] > 30 and np.isfinite(r["err"])]
    if pool:
        r = min(pool, key=lambda r: (r["err"], r["clip"], r["ann_token"]))
        entries.append(dict(rule="best_long_range", eligible_objects=len(pool), **summary(r)))
    else:
        unavailable.append({"rule": "best_long_range", "reason": "no finite scored objects beyond 30 m"})
    return {"seed": seed, "entries": entries, "unavailable": unavailable,
                "rules": {"random": "uniform over sorted distinct clips in each exclusive condition; NumPy default_rng",
                           "worst": "maximum object BEV error; inf/misses first; ties by clip then ann_token",
                           "best": "minimum finite object BEV error beyond 30 m; ties by clip then ann_token",
                           "truncated": "clipped GT projected box within 2 pixels of image border (proxy)",
                           "occluded": "nuScenes visibility 1 or 2, panorama-level visibility proxy",
                           "moving": "GT speed >0.5 m/s", "pedestrian_group": "another scored pedestrian within 3 m BEV",
                           "weather": "night and rain independent for worst rules; random uses exclusive condition",
                           "duplicates": "render each clip once, retaining every selection rule"}}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_arguments(ap)
    ap.add_argument("--rows", required=True, type=Path, help="one standard eval/localization.py per-object CSV")
    ap.add_argument("--seed", type=int, default=543)
    ap.add_argument("--random-per-condition", type=int, default=1)
    ap.add_argument("--rows-per-page", type=int, default=3)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    if (args.out / "selection.json").exists() and not args.overwrite:
        print("skip", args.out)
        return
    if min(args.rows_per_page, args.random_per_condition) < 1:
        ap.error("counts must be positive")
    data, methods, depth = setup(args)
    from gt_filter import scored
    clips = {c["clip_id"]: c for c in data.load_clips()}
    rows = read_rows(args.rows)
    unknown = {r["clip"] for r in rows} - clips.keys()
    if unknown:
        raise ValueError(f"Rows refer to clips outside declared list: {sorted(unknown)[:3]}")
    contexts = {}
    for clip_id in sorted({r["clip"] for r in rows}):
        c = clips[clip_id]
        f = data.frame(c["sample_data_tokens"][c["ref_index"]])
        contexts[clip_id] = {"size": f["size"], "gt": {g["ann_token"]: g for g in scored(read_gt(data, f["token"]))}}
    selection = select(rows, contexts, args.seed, args.random_per_condition)
    selection["rows_file"] = identity(args.rows)
    selection["row_count"] = len(rows)
    selection["provenance"] = provenance(args, [args.rows])
    grouped = {}
    for entry in selection["entries"]:
        grouped.setdefault(entry["clip_id"], []).append(entry["rule"] + (
            ":" + entry["condition"] if entry["rule"] == "random" else ""))
    records = []
    selected = list(grouped)
    for page, start in enumerate(range(0, len(selected), args.rows_per_page), 1):
        ids = selected[start:start + args.rows_per_page]
        extra = max(0, math.ceil((len(methods) + 2) / 2) - 3)
        height = 2.5 * len(ids) + 1.2 + .25 * extra + (.4 if args.title_note else 0)
        fig = plt.figure(figsize=(6.5, height))
        outer = fig.add_gridspec(len(ids), 4, left=.015, right=.975, top=1 - (1.12 if args.title_note else .72) / height,
                                bottom=(1.05 + .25 * extra) / height,
                                width_ratios=[1, 1, 1, .85], hspace=.65, wspace=.3)
        for ri, clip_id in enumerate(ids):
            item = load_clip(data, clips[clip_id], args.mask_source)
            record, inputs = draw_row(fig, [outer[ri, i] for i in range(4)], item, methods, depth, args)
            record.update(rules=grouped[clip_id], inputs=[identity(p) for p in dict.fromkeys(map(str, inputs))])
            records.append(record)
            top = outer[ri, 0].get_position(fig).y1
            mask_tokens = {str(t): int(item["masks"]["track_ids"][k])
                           for k, t in enumerate(item["masks"].get("gt_ann_tokens", []))}
            captions = []
            for entry in selection["entries"]:
                if entry["clip_id"] != clip_id:
                    continue
                if entry["rule"] == "random":
                    captions.append("random:" + entry["condition"])
                else:
                    entry["mask_track_id"] = mask_tokens.get(entry["ann_token"])
                    target = f"ID{entry['mask_track_id']}" if entry["mask_track_id"] is not None else entry["label"]
                    error = f"{entry['error_m']:.2f} m" if entry["error_m"] is not None else "miss"
                    captions.append(f"{entry['rule']} ({target}, {error})")
            text = "\n".join(textwrap.wrap(f"{clip_id} | {'; '.join(captions)}", width=100))
            fig.text(.02, top + .3 / height, text, fontsize=7)
        fig.suptitle(f"{'MINI SMOKE ONLY | ' if args.smoke else ''}Rule-selected gallery | page {page}", fontsize=8)
        if args.title_note:
            fig.text(.02, 1 - .3 / height, "\n".join(textwrap.wrap(args.title_note, 110)), va="top", fontsize=7)
        fig.legend(handles=legend(methods), loc="lower center", bbox_to_anchor=(.5, .015), ncol=2, frameon=False)
        save_figure(fig, args.out / f"gallery_{page:02d}")
    selection["rendered"] = records
    # The selection doubles as a manifest for reproducing the three first-handback stage examples.
    json_write(args.out / "selection.json", selection)
    print(f"saved {len(selected)} distinct clips, {len(selection['entries'])} rules -> {args.out}")


if __name__ == "__main__":
    main()
