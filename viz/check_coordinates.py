"""Audit projection, mask-centre containment and LiDAR/GT BEV overlap, with diagnostic plots.

python viz/check_coordinates.py mini scene-0061_CAM_FRONT_004 ... --out /path/check --smoke
This is an audit, not an assumption that every SAM mask contains the projected 3D box centre. The
JSON lists every failure and every box without a visible projected LiDAR point in its footprint.
"""
import argparse

import matplotlib.pyplot as plt
import numpy as np
from common import (
    activate,
    bev_xy,
    box_corners,
    draw_image,
    in_footprint,
    json_write,
    load_clip,
    project_ego,
    provenance,
    save_figure,
)


def audit(item):
    masks, f = item["masks"], item["f"]
    tokens = {str(t): i for i, t in enumerate(masks.get("gt_ann_tokens", []))}
    per_object = []
    uv, cam = project_ego(item["ego"], f)
    roundtrip = float(np.max(np.abs(uv - item["uv"]))) if len(uv) else 0.
    cam_error = float(np.max(np.abs(cam - item["xyz"]))) if len(cam) else 0.
    for g in item["gt"]:
        xy, camera = project_ego(g["center"], f)
        k = tokens.get(g["ann_token"])
        u, v = np.rint(xy).astype(int)
        width, height = f["size"]
        inside = bool(masks["masks"][k, v, u]) if k is not None and 0 <= u < width and 0 <= v < height else None
        hit = in_footprint(item["ego"], g)
        above = hit & (item["ego"][:, 2] > .3)
        per_object.append({"ann_token": g["ann_token"], "label": g["label"], "visibility": g["visibility"],
                               "projected_center_px": xy.tolist(), "center_inside_own_mask": inside,
                               "center_camera_roundtrip_m": float(np.max(np.abs(camera - g["center_cam"]))),
                               "lidar_points_in_bev_footprint": int(hit.sum()), "above_ground_points": int(above.sum())})
    return {"clip_id": item["clip"]["clip_id"], "objects": per_object, "pixel_roundtrip_max": roundtrip,
                "lidar_camera_roundtrip_max_m": cam_error,
                "centers_inside": sum(o["center_inside_own_mask"] is True for o in per_object),
                "centers_tested": sum(o["center_inside_own_mask"] is not None for o in per_object),
                "boxes_with_lidar": sum(o["lidar_points_in_bev_footprint"] > 0 for o in per_object),
                "boxes_with_displayed_lidar": sum(o["above_ground_points"] > 0 for o in per_object),
                "n_boxes": len(per_object)}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("set")
    ap.add_argument("clips", nargs="+")
    ap.add_argument("--mask-source", default="oracle_gt")
    ap.add_argument("--out", type=__import__("pathlib").Path, required=True)
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--overwrite", action="store_true")
    ap.add_argument("--audit-all", action="store_true", help="add JSON-only audits for the rest of the declared clip list")
    args = ap.parse_args()
    if args.out.with_suffix(".json").exists() and not args.overwrite:
        print("skip", args.out)
        return
    data = activate(args.set)
    clips = {c["clip_id"]: c for c in data.load_clips()}
    fig, axes = plt.subplots(len(args.clips), 2, figsize=(6.5, 2.25 * len(args.clips) + .4), squeeze=False)
    records, inputs = [], []
    for ri, clip_id in enumerate(args.clips):
        item = load_clip(data, clips[clip_id], args.mask_source)
        record = audit(item)
        records.append(record)
        inputs.extend([item["mask_path"], item["f"]["path"]])
        draw_image(axes[ri, 0], item)
        for o in record["objects"]:
            color = "#009988" if o["center_inside_own_mask"] else "#CC3311"
            axes[ri, 0].plot(*o["projected_center_px"], "+", color=color, ms=5, mew=1)
        axes[ri, 0].set_title(f"{clip_id}\nGT centre in mask: {record['centers_inside']}/{record['centers_tested']}")
        pts = item["ego"]
        keep = pts[:, 2] > .3
        all_hit = np.zeros(len(pts), bool)
        for g in item["gt"]:
            p = bev_xy(box_corners(g))
            axes[ri, 1].plot(*p.T, color="0.3", lw=.7)
            all_hit |= in_footprint(pts, g)
        for subset, color in ((keep & ~all_hit, ".8"), (keep & all_hit, "#009988")):
            p = bev_xy(pts[subset])
            axes[ri, 1].scatter(*p.T, s=1, color=color)
        axes[ri, 1].set(xlim=(-22, 22), ylim=(-2, 60), xlabel="-y (m); left is left", ylabel="x forward (m)")
        axes[ri, 1].set_aspect("equal")
        axes[ri, 1].set_title(f"Shown LiDAR in box footprint: {record['boxes_with_displayed_lidar']}/{record['n_boxes']}\n"
                             f"All projected returns: {record['boxes_with_lidar']}/{record['n_boxes']}")
        axes[ri, 1].grid(alpha=.2)
    if args.audit_all:
        for clip_id in sorted(clips.keys() - set(args.clips)):
            item = load_clip(data, clips[clip_id], args.mask_source)
            records.append(audit(item))
            inputs.extend([item["mask_path"], item["f"]["path"]])
    fig.suptitle(f"{'MINI SMOKE ONLY | ' if args.smoke else ''}Coordinate audit: green = inside, red = outside mask", fontsize=8)
    fig.tight_layout(rect=(0, 0, 1, .96))
    save_figure(fig, args.out)
    json_write(str(args.out) + ".json", {"checks": records, "provenance": provenance(args, inputs),
               "interpretation": "Mask-centre failures may be SAM/occlusion failures; footprint-empty boxes may lack visible LiDAR. "
               "Neither is silently repaired. Roundtrip checks test coordinate transforms independently."})
    print([(r["clip_id"], r["centers_inside"], r["centers_tested"], r["boxes_with_lidar"], r["n_boxes"]) for r in records])


if __name__ == "__main__":
    main()
