"""E4 oracle masks from devkit-interpolated boxes on ALL clip frames; no SAM reimplementation.

Usage: python perception/oracle_moving.py [--clips clips.json] [--preview-dir /run/previews]
Writes masks/s9_oracle_moving_v1/<clip>.npz. Axis-aligned projected box rectangles are deliberate
oracle overcoverage. Velocity is the devkit's global xy velocity at the returned annotation token;
unknown velocities stay unknown and do not count as moving. Uses each camera's own timestamp/pose.
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

CODE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CODE / "datasets"), str(CODE / "geometry")]
import itertools

from nuscenes_io import OUT, frame, load_clips, nusc
from s9_utils import metadata, save_npz

# nuScenes Box.corners order: front 0..3, rear 4..7, matching corresponding corners.
EDGES = [(i, (i // 4) * 4 + (i + 1) % 4) for i in range(8)] + [(i, i + 4) for i in range(4)]


def projected_rectangle(corners, K, size, near=.1):
    """Clip cuboid edges against the camera near plane before perspective division."""
    points = [p for p in corners.T if p[2] >= near]
    for i, j in EDGES:
        a, b = corners[:, i], corners[:, j]
        if (a[2] < near) != (b[2] < near):
            points.append(a + (b - a) * (near - a[2]) / (b[2] - a[2]))
    if not points:
        return None
    p = np.asarray(points) @ K.T
    uv = p[:, :2] / p[:, 2:3]
    W, H = size
    low, high = np.floor(uv.min(0)).astype(int), np.ceil(uv.max(0)).astype(int)
    if high[0] < 0 or high[1] < 0 or low[0] >= W or low[1] >= H:
        return None
    return np.array([max(low[0], 0), max(low[1], 0), min(high[0], W-1), min(high[1], H-1)])


def build(clip):
    n = nusc()
    frames = [frame(t) for t in clip["sample_data_tokens"]]
    W, H = frames[0]["size"]
    moving = np.zeros((len(frames), H, W), bool)
    annotated = np.zeros_like(moving)
    rows = []
    for t, f in enumerate(frames):
        # get_boxes interpolates center and quaternion at non-keyframe timestamps. Transform the
        # corners using the camera sample_data pose, not the sample/LiDAR timestamp.
        global_to_camera = np.linalg.inv(f["T_global_ego"] @ f["T_ego_sensor"])
        for box in n.get_boxes(f["token"]):
            ann = n.get("sample_annotation", box.token)
            if not (ann["category_name"].startswith("vehicle.") or
                    ann["category_name"].startswith("human.") or
                    ann["category_name"].startswith("animal")):
                continue
            corners = global_to_camera[:3, :3] @ box.corners() + global_to_camera[:3, 3:4]
            rect = projected_rectangle(corners, f["K"], f["size"])
            if rect is None:
                continue
            velocity = n.box_velocity(box.token)[:2]
            speed = float(np.linalg.norm(velocity)) if np.isfinite(velocity).all() else None
            x0, y0, x1, y1 = rect
            annotated[t, y0:y1+1, x0:x1+1] = True
            if speed is not None and speed > .5:
                moving[t, y0:y1+1, x0:x1+1] = True
            rows.append({"frame": t, "ann_token": box.token, "instance_token": ann["instance_token"],
                             "category": ann["category_name"], "box2d": rect.tolist(), "speed": speed,
                             "is_key_frame": n.get("sample_data", f["token"])["is_key_frame"]})
    return moving, annotated, rows


def preview(clip, union, rows, folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    thumbs = []
    for i, token in enumerate(clip["sample_data_tokens"]):
        im = Image.open(frame(token)["path"]).convert("RGB")
        rgb = np.asarray(im).copy()
        rgb[union[i]] = (.5 * rgb[union[i]] + .5 * np.array([255, 40, 40])).astype(np.uint8)
        im = Image.fromarray(rgb)
        draw = ImageDraw.Draw(im)
        for row in rows:
            if row["frame"] == i and row["speed"] is not None and row["speed"] > .5:
                draw.rectangle(row["box2d"], outline="yellow", width=3)
        im.thumbnail((640, 360))
        ImageDraw.Draw(im).text((8, 8), f"frame {i}; key={nusc().get('sample_data', token)['is_key_frame']}", fill="yellow")
        thumbs.append(im)
    sheet = Image.new("RGB", (1280, 360 * ((len(thumbs)+1)//2)))
    for i, im in enumerate(thumbs):
        sheet.paste(im, ((i % 2)*640, (i//2)*360))
    sheet.save(folder / (clip["clip_id"] + ".jpg"))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--clips")
    ap.add_argument("--preview-dir")
    args = ap.parse_args()
    config = {"threshold_mps": .5, "near_m": .1, "mask": "projected_axis_aligned_box", "velocity": "devkit_xy_at_annotation"}
    meta = metadata(config)
    for clip in load_clips(args.clips):
        tokens = clip["sample_data_tokens"]
        frames = [frame(t) for t in tokens]
        timestamps = [f["timestamp"] for f in frames]
        if not all(a < b for a, b in itertools.pairwise(timestamps)):
            raise ValueError(f"Noncausal timestamps: {clip['clip_id']}")
        if not all(nusc().get("sample_data", a)["next"] == b for a, b in itertools.pairwise(tokens)):
            raise ValueError(f"Nonadjacent context frames: {clip['clip_id']}")
        if not nusc().get("sample_data", tokens[clip["ref_index"]])["is_key_frame"]:
            raise ValueError(f"Reference is not a keyframe: {clip['clip_id']}")
        for f in frames:
            sample = nusc().get("sample", f["sample_token"])
            if nusc().get("scene", sample["scene_token"])["name"] != clip["scene"]:
                raise ValueError(f"Frame/scene mismatch: {clip['clip_id']}")
            if not Path(f["path"]).is_file():
                raise FileNotFoundError(f["path"])
        path = Path(OUT) / "masks/s9_oracle_moving_v1" / (clip["clip_id"] + ".npz")
        if path.exists():
            with np.load(path) as data:
                if data["frame_tokens"].tolist() != tokens:
                    raise ValueError(f"Cached oracle frame order mismatch: {path}")
                union, rows = data["movable_union"], json.loads(str(data["boxes_json"]))
        else:
            union, annotated, rows = build(clip)
            save_npz(path, movable_union=union, annotated_union=annotated, boxes_json=json.dumps(rows),
                     frame_tokens=np.asarray(clip["sample_data_tokens"]), metadata=json.dumps(meta))
        if args.preview_dir:
            preview(clip, union, rows, args.preview_dir)
        print(clip["clip_id"], "moving_share", union.mean((1, 2)).tolist(), flush=True)


if __name__ == "__main__":
    main()
