"""Render the planner's fixed a-d slots, leaving unavailable methods explicit.

FF3D_NUSC_VERSION=v1.0-trainval python viz/planner_preview.py val --out /own/preview
Optional --pipeline-choice is an S13 traincal-only decision record with selection_set="traincal" and
selected={model,scale}. No method is selected from val errors. A fifth LiDAR-surface diagnostic and
LiDAR-fit depth remain separate from the fixed slots until all four requested methods exist.
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

from common import (
    activate,
    identity,
    is_free_scale,
    json_write,
    load_predictions,
    method_spec,
    provenance,
    read_gt,
)

CLASS_KEYS = "car>center_extent,pedestrian>center_q"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("set", choices=("val",))
    ap.add_argument("--pipeline-choice", type=Path)
    ap.add_argument("--mask-source", default="oracle_gt")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--overwrite", action="store_true")
    args = ap.parse_args()
    if (args.out / "preview_manifest.json").exists() and not args.overwrite:
        print("skip", args.out)
        return
    data = activate(args.set)
    project = Path(data.ROOT).parent
    source = Path(os.environ.get("FF3D_CLIPS", Path(data.OUT) / "clips.json"))
    clips = data.load_clips()
    args.out.mkdir(parents=True, exist_ok=True)
    snapshot = args.out / "clips_snapshot.json"
    json_write(snapshot, clips)
    os.environ["FF3D_CLIPS"] = str(snapshot.resolve())
    best_path = project / "runs/s2/best_free_traincal.txt"
    best = {}
    if best_path.exists():
        for line in best_path.read_text().splitlines():
            parts = line.split()
            if len(parts) == 2:
                best[parts[0]] = parts[1]
    pending = []
    if "vggt" in best and not is_free_scale(best["vggt"], "vggt"):
        raise ValueError("S2 VGGT choice is not LiDAR-free under the declared tier policy")
    if "vggt" not in best:
        pending.append("b: S2 traincal LiDAR-free scale choice")
    chosen = None
    if args.pipeline_choice and args.pipeline_choice.exists():
        decision = json.loads(args.pipeline_choice.read_text())
        if decision.get("selection_set") != "traincal" or not decision.get("traincal_evidence"):
            raise ValueError("Pipeline choice must record traincal evidence; val choices are forbidden")
        chosen = decision["selected"]
        if decision.get("vggt_zero_shot_scale"):
            best["vggt"] = decision["vggt_zero_shot_scale"]
        if chosen["model"] not in ("vggt", "cut3r", "pi3", "unidepth_v2"):
            raise ValueError("Pipeline model is outside the planner's fixed candidate list")
        if not is_free_scale(chosen["scale"], chosen["model"]):
            raise ValueError("Pipeline scale is not LiDAR-free")
    if chosen is None:
        pending.append("c/d: traincal car-R@2 pipeline decision and matching S10 head")
        chosen = {"model": "PENDING_TRAINCAL_MODEL", "scale": "PENDING_TRAINCAL_SCALE"}
    specs = [f"s2_val@lidar_oracle/native:{CLASS_KEYS}=a LiDAR ceiling",
             f"s2_val@vggt/{best.get('vggt', 'PENDING_TRAINCAL_SCALE')}:center=b Zero-shot LiDAR-free",
             f"s2_val@{chosen['model']}/{chosen['scale']}:{CLASS_KEYS}=c Training-free LiDAR-free",
             f"s10_val@{chosen['model']}/{chosen['scale']}+head:center_head=d Learned LiDAR-free",
             "val@lidar_oracle/native:center=Diagnostic LiDAR surface"]
    methods = [method_spec(s, "val") for s in specs]
    from gt_filter import scored
    selected = None
    for clip in sorted(clips, key=lambda c: c["clip_id"]):
        clip_id = clip["clip_id"]
        mask = Path(data.OUT) / "masks" / args.mask_source / f"{clip_id}.npz"
        depth = Path(data.OUT) / "recon/vggt" / f"{clip_id}.npz"
        lifted = Path(data.OUT) / "lifted" / args.mask_source / "vggt/lidar" / f"{clip_id}.json"
        if not (mask.is_file() and depth.is_file() and lifted.is_file()):
            continue
        try:
            scale = json.loads(lifted.read_text()).get("scale")
        except (OSError, json.JSONDecodeError):
            continue
        f = data.frame(clip["sample_data_tokens"][clip["ref_index"]])
        if scale is not None and Path(f["path"]).is_file() and scored(read_gt(data, f["token"])):
            selected = clip
            break
    if selected is None:
        json_write(args.out / "preview_manifest.json", {"status": "pending_inputs", "pending": pending,
                   "source_clips": len(clips), "source_scenes": len({c["scene"] for c in clips}),
                   "provenance": provenance(args, [snapshot, best_path])})
        print("pending inputs")
        return
    statuses = [load_predictions(m, args.mask_source, selected["clip_id"])[1] for m in methods]
    complete_slots = all(s["status"] == "ok" and not s.get("missing_key") for s in statuses[:4])
    if complete_slots:
        specs, methods, statuses = specs[:4], methods[:4], statuses[:4]
    if statuses[0]["status"] != "ok" or statuses[0].get("missing_key"):
        pending.append("a: S2 fitted LiDAR ceiling keys on val")
    pending += ["e/video: S8 fused output for chosen c", "end-to-end/video: S3 final detector masks or stated oracle fallback"]
    count = len({c["scene"] for c in clips})
    note = (f"Partial val input preview: source {len(clips)} clips/{count} scenes; mask source {args.mask_source}. "
            + ("Fixed slots a-d available; a is LiDAR, b-d LiDAR-free. Depth uses method c."
               if complete_slots else "Partial method coverage: slots 1-4 fixed, unavailable stay empty. Depth is diagnostic VGGT with LiDAR-fit scale."))
    depth_spec = specs[2] if complete_slots else "val@vggt/lidar:center=Diagnostic LiDAR-fit depth"
    cmd = [sys.executable, str(Path(__file__).with_name("stages.py")), "val", selected["clip_id"],
           "--out", str(args.out / "stages"), "--mask-source", args.mask_source,
           "--depth-method", depth_spec, "--title-note", note]
    if args.overwrite:
        cmd.append("--overwrite")
    for spec in specs:
        cmd += ["--method", spec]
    subprocess.run(cmd, check=True)
    inputs = [snapshot, best_path] + ([args.pipeline_choice] if args.pipeline_choice else [])
    json_write(args.out / "preview_manifest.json", {"status": "partial_preview", "source_clip_list": str(source),
               "source_clips": len(clips), "source_scenes": count, "selected_clip": selected["clip_id"],
               "rule": "lexicographically first clip with mask, diagnostic depth/scale and at least one scored GT; no error ranking",
               "method_specs": specs, "methods": statuses, "pending": pending, "scale_tiers": ["LiDAR", "LiDAR-free", "LiDAR-free", "LiDAR-free", "LiDAR"][:len(specs)],
               "choice_inputs": [identity(p) for p in inputs], "provenance": provenance(args, inputs),
               "note": "Availability preview only; not a median-selected final val gallery/video. No fitting or GPU work."})
    print("saved", args.out)


if __name__ == "__main__":
    main()
