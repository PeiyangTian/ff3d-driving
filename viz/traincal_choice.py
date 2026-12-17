"""Choose planner method c on complete traincal only; return pending until producers finish.

source envs/activate_ff3d.sh; ff3d_set traincal
python viz/traincal_choice.py --out /own/traincal_choice
Uses the existing localization scorer, car center_extent, scene-bootstrap intervals and a GT positive
control. No val rows are read. A completed decision is immutable unless --overwrite is explicit.
"""
import argparse
import csv
import json
import os
import re
from pathlib import Path

import numpy as np
from common import (
    activate,
    identity,
    is_free_scale,
    json_write,
    provenance,
    read_gt,
    scale_policy,
)

MODELS = ("vggt", "cut3r", "pi3", "unidepth_v2")


def winner(table):
    return min(table, key=lambda r: (-r["car_recall_at_2_m"], r["model"], r["scale"]))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--boot", type=int, default=1000)
    ap.add_argument("--seed", type=int, default=543)
    ap.add_argument("--overwrite", action="store_true")
    args = ap.parse_args()
    project = Path(os.environ["FF3D_ROOT"]).parent
    decision_path = args.out / "PIPELINE_CHOICE.json"
    if decision_path.exists() and not args.overwrite:
        print("frozen decision", decision_path)
        return
    args.out.mkdir(parents=True, exist_ok=True)
    s1_gate = project / "gates/s1_traincal_recon_ready"
    s2_gate = project / "gates/s2_traincal_fitted"
    best_path = project / "runs/s2/best_free_traincal.txt"
    expected_path = project / "runs/s1/lists/traincal.json"
    missing = [str(p) for p in (s1_gate, s2_gate, expected_path, best_path) if not p.exists()]
    if not missing:
        gate = json.loads(s1_gate.read_text())
        if gate.get("partial", True):
            missing.append("S1 traincal reconstruction gate is partial")
        text = s2_gate.read_text()
        missing += [f"S2 fitted gate lacks {m}" for m in MODELS if not re.search(r"\b" + re.escape(m) + r"\b", text)]
    if missing:
        json_write(args.out / "pending.json", {"selection_set": "traincal", "status": "pending", "dependencies": missing,
                   "fixed_rule": "max car R@2 across planner candidates, center_extent; ties model then scale",
                   "inputs": [identity(p) for p in (s1_gate, s2_gate, expected_path, best_path)]})
        print("pending complete traincal inputs")
        return
    if os.environ.get("FF3D_NUSC_VERSION") != "v1.0-trainval":
        raise ValueError("Use ff3d_set traincal; mini is not allowed for the final decision")
    if not args.out.resolve().is_relative_to((Path(os.environ["FF3D_ROOT"]) / "outputs").resolve()):
        raise ValueError("Scientific row vectors/control outputs must stay under FF3D_ROOT/outputs")
    data = activate("s2_traincal")
    import localization as loc
    from metrics import cluster_bootstrap
    from nuscenes.utils.splits import create_splits_scenes
    clips = json.loads(expected_path.read_text())
    allowed = set(create_splits_scenes()["train"])
    if not clips or any(c["scene"] not in allowed for c in clips) or len({c["scene"] for c in clips}) != 150:
        raise ValueError("Expected the fixed 150-scene official-train traincal list")
    snapshot = args.out / "traincal_clips_snapshot.json"
    json_write(snapshot, clips)
    os.environ["FF3D_CLIPS"] = str(snapshot)
    candidates, excluded = [], []
    for model in MODELS:
        root = Path(data.OUT) / "lifted/oracle_gt" / model
        for folder in sorted(root.glob("*")):
            scale = folder.name
            if (model == "unidepth_v2" and scale != "native") or not is_free_scale(scale, model):
                continue
            absent = [c["clip_id"] for c in clips if not (folder / f"{c['clip_id']}.json").is_file()]
            if absent:
                excluded.append({"model": model, "scale": scale, "missing_clips": len(absent)})
                continue
            first = json.loads((folder / f"{clips[0]['clip_id']}.json").read_text())
            if first.get("center_params") != "center_traincal":
                raise ValueError(f"Not fitted with traincal constants: {folder}")
            candidates.append((model, scale))
    lacking = set(MODELS) - {m for m, _ in candidates}
    if lacking or excluded:
        json_write(args.out / "pending.json", {"selection_set": "traincal", "status": "pending",
                   "dependencies": [f"No complete fitted LiDAR-free candidate for {m}" for m in sorted(lacking)]
                       + (["Eligible scale matrix is incomplete; no final choice from a subset"] if excluded else []), "excluded": excluded})
        print("pending complete fitted candidates")
        return
    producer_files = [s1_gate, s2_gate, best_path, project / "runs/s2/params/center_traincal.json",
                      project / "runs/s2/params/depth_traincal.json", project / "runs/s2/params/scale_fusion_traincal.json"]
    producer_before = [identity(p) for p in producer_files]
    policy = scale_policy()[1]
    # Keep standard scorer semantics, but avoid populating another stream's GT cache.
    loc.ground_truth = lambda token: read_gt(data, token)
    contexts = {c["clip_id"]: loc.context(c) for c in clips}
    smoke_clips = [c for c in clips if any(g["label"] == "car" for g in contexts[c["clip_id"]]["scored"])][:2]
    if not smoke_clips:
        raise ValueError("No car-bearing traincal clips for the required scoring smoke")
    control_clip = smoke_clips[0]
    gt = contexts[control_clip["clip_id"]]["scored"]
    control_root = args.out / "positive_control"
    control_file = control_root / "lifted/oracle_gt/s13_gt/native" / f"{control_clip['clip_id']}.json"
    json_write(control_file, {"scale": 1., "objects": [{"track_id": i, "label": g["label"], "gt_ann_token": g["ann_token"],
               "center_extent": g["center"], "center_q": g["center"]} for i, g in enumerate(gt)]})
    original_out = loc.OUT
    try:
        loc.OUT = str(control_root)
        control, _ = loc.evaluate("s13_gt/native", "center_extent", "oracle_gt", [control_clip], contexts)
    finally:
        loc.OUT = original_out
    assert control and all(r["err"] < 1e-9 and r["hit@0.5"] for r in control)
    scenes = sorted({c["scene"] for c in clips})
    table, cached = [], {}
    for model, scale in candidates:
        smoke, _ = loc.evaluate(f"{model}/{scale}", "center_extent", "oracle_gt", smoke_clips, contexts)
        if any(np.isnan(r["err"]) for r in smoke):
            raise ValueError(f"Candidate failed two-clip scoring smoke: {model}/{scale}")
        rows, _ = loc.evaluate(f"{model}/{scale}", "center_extent", "oracle_gt", clips, contexts)
        cars = [r for r in rows if r["label"] == "car"]
        if not cars:
            raise ValueError("No traincal cars to rank")
        groups = [np.array([float(r["hit@2"]) for r in cars if r["scene"] == scene]) for scene in scenes]
        interval = cluster_bootstrap(groups, np.mean, args.boot, seed=args.seed)
        vectors = args.out / f"{model}__{scale}__car_rows.npz"
        np.savez_compressed(vectors, clip=np.array([r["clip"] for r in cars]), scene=np.array([r["scene"] for r in cars]),
                            ann_token=np.array([r["ann_token"] for r in cars]), err=np.array([r["err"] for r in cars]),
                            hit_at_2=np.array([r["hit@2"] for r in cars], bool))
        record = {"model": model, "scale": scale, "tier": "LiDAR-free", "n": len(cars), "clips": len(clips), "scenes": len(scenes),
                      "car_recall_at_2_m": float(np.mean([r["hit@2"] for r in cars])), "interval_95": list(interval),
                      "source_run": str(Path(data.OUT) / "lifted/oracle_gt" / model / scale), "car_rows": identity(vectors)}
        record["scoring_smoke"] = {"clips": len(smoke_clips), "rows": len(smoke), "nan_errors": 0}
        table.append(record)
        cached[model, scale] = rows
    chosen = winner(table)
    best = {p[0]: p[1] for line in best_path.read_text().splitlines() if len(p := line.split()) == 2}
    if "vggt" not in best or not is_free_scale(best["vggt"], "vggt"):
        raise ValueError("Missing/invalid S2 traincal VGGT scale choice")
    run = f"{chosen['model']}/{chosen['scale']}"
    ped_rows, _ = loc.evaluate(run, "center_q", "oracle_gt", clips, contexts)
    rows = [r for r in cached[chosen["model"], chosen["scale"]] if r["label"] == "car"]
    rows += [r for r in ped_rows if r["label"] == "pedestrian"]
    rows.sort(key=lambda r: (r["clip"], r["ann_token"]))
    path = args.out / "chosen_traincal_oracle_rows.csv"
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    if producer_before != [identity(p) for p in producer_files]:
        raise RuntimeError("Producer gates/parameters changed during scoring; no decision frozen, retry after completion")
    if policy != identity(policy["path"]):
        raise RuntimeError("Producer scale-tier policy changed during scoring; no decision frozen")
    json_write(decision_path, {"selection_set": "traincal", "partial": False, "scale_tier": "LiDAR-free",
               "criterion": "maximum car R@2 using center_extent; ties model then scale, fixed by ANSWER_1",
               "selected": {k: chosen[k] for k in ("model", "scale")}, "traincal_evidence": table, "excluded": excluded,
               "vggt_zero_shot_scale": best["vggt"],
               "scale_tier_policy": policy,
               "positive_control": {"n": len(control), "max_error_m": max(r["err"] for r in control)},
               "class_keys": {"car": "center_extent", "pedestrian": "center_q"},
               "provenance": provenance(args, [snapshot, s1_gate, s2_gate, best_path, path, project / "runs/s13/ANSWER_1.md",
                         project / "runs/s1/manifest.json", Path(__file__).resolve().parents[1] / "docs/results/s5/WEIGHTS.md",
                         project / "runs/s2/params/center_traincal.json", project / "runs/s2/params/depth_traincal.json",
                         project / "runs/s2/params/scale_fusion_traincal.json"]),
               "note": "No val rows read; decision freezes before final val ranking. All figures still require visual review."})
    print("froze traincal choice", chosen["model"], chosen["scale"])


if __name__ == "__main__":
    main()
