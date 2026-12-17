"""Render a silent 1280x720 H.264 scene demonstration, including every camera keyframe.

python viz/video.py mini_tracks scene-0061 --method 'vggt/lidar:center_prior=Single frame' \
  --method 'vggt/lidar+kf:center_prior=S8 causal KF' --out /path/scene-0061.mp4 --smoke
Initial keyframes without causal context are displayed and explicitly marked unavailable. For final
val videos, first build the missing standard clips in your own output set; --require-complete enforces
that all context-eligible frames have masks and every requested method/key. No inference runs here.
"""
import argparse
import textwrap
from collections import defaultdict, deque

import imageio_ffmpeg
import matplotlib.pyplot as plt
import numpy as np
from common import (
    add_arguments,
    center_value,
    draw_bev,
    draw_image,
    json_write,
    legend,
    load_clip,
    load_predictions,
    provenance,
    setup,
)


def scene_clips(data, scene_name):
    n = data.nusc()
    scene = next(s for s in n.scene if s["name"] == scene_name)
    existing = {c["sample_data_tokens"][c["ref_index"]]: c for c in data.load_clips() if c["scene"] == scene_name}
    token, k, clips = scene["first_sample_token"], 0, []
    while token:
        sample = n.get("sample", token)
        camera = sample["data"]["CAM_FRONT"]
        tokens = [camera]
        for _ in range(7):
            previous = n.get("sample_data", tokens[0])["prev"]
            if not previous:
                break
            tokens.insert(0, previous)
        fallback = {"clip_id": f"{scene_name}_CAM_FRONT_{k:03d}", "scene": scene_name, "dataset": "nuscenes",
                        "camera": "CAM_FRONT", "sample_data_tokens": tokens, "ref_index": len(tokens) - 1}
        clips.append((existing.get(camera, fallback), len(tokens) == 8, camera in existing))
        token, k = sample["next"], k + 1
    return clips


def frame_array(fig):
    fig.canvas.draw()
    rgb = np.asarray(fig.canvas.buffer_rgba())[:, :, :3].copy()
    plt.close(fig)
    return rgb


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_arguments(ap)
    ap.add_argument("scene")
    ap.add_argument("--fps", type=int, default=2)
    ap.add_argument("--trail-seconds", type=float, default=2)
    ap.add_argument("--require-complete", action="store_true")
    args = ap.parse_args()
    if args.out.exists() and not args.overwrite:
        print("skip", args.out)
        return
    if args.fps < 2:
        ap.error("fps must be >=2")
    data, methods, _ = setup(args)
    clips = scene_clips(data, args.scene)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    temp = args.out.with_name(args.out.stem + ".partial.mp4")
    encoder = imageio_ffmpeg.write_frames(str(temp), (1280, 720), fps=args.fps, codec="libx264",
                                         pix_fmt_in="rgb24", pix_fmt_out="yuv420p", quality=None,
                                         output_params=["-crf", "23", "-preset", "medium", "-movflags", "+faststart",
                                                        "-threads", "2", "-maxrate", "6M", "-bufsize", "12M"])
    encoder.send(None)
    record, inputs = [], []
    history = defaultdict(lambda: deque(maxlen=20))
    title = plt.figure(figsize=(12.8, 7.2), dpi=100, facecolor="#f6f7f9")
    title.text(.06, .82, "3D object localization from front-camera video", fontsize=24, weight="bold")
    title.text(.06, .68, f"{args.scene} | {'nuScenes-mini SMOKE ONLY' if args.smoke else args.set}", fontsize=20)
    title.text(.06, .53, "\n".join(m.label + f" ({m.run}, {m.key})" for m in methods), fontsize=16, linespacing=1.6)
    if args.title_note:
        title.text(.06, .36, "\n".join(textwrap.wrap(args.title_note, 110)), fontsize=11)
    title.text(.06, .22, "Left: oracle mask outlines; predicted / true ego range in metres\n"
               "Right: GT box outlines and centres; method markers; 2-second causal trails\n"
               "BEV: x forward is up, y left is left. All keyframes, 2 Hz. No audio.", fontsize=16, linespacing=1.5)
    title.legend(handles=legend(methods), loc="lower center", ncol=2, fontsize=13, frameon=False)
    rgb = frame_array(title)
    title_preview = args.out.with_name(args.out.stem + "_title.png")
    from PIL import Image
    Image.fromarray(rgb).save(title_preview)
    for _ in range(2 * args.fps):
        encoder.send(rgb)
    try:
        with plt.rc_context({"font.size": 11, "axes.titlesize": 13, "axes.labelsize": 11,
                             "xtick.labelsize": 11, "ytick.labelsize": 11}):
            for ci, (clip, has_context, declared) in enumerate(clips):
                item = load_clip(data, clip, args.mask_source)
                f = item["f"]
                inputs += [f["path"], item["mask_path"]]
                trails = defaultdict(list)
                statuses, objects_by_method = [], []
                gt = {g["ann_token"]: g for g in item["gt"]}
                for mi, method in enumerate(methods):
                    objects, status = load_predictions(method, args.mask_source, clip["clip_id"])
                    statuses.append(status)
                    objects_by_method.append(objects)
                    inputs.append(method.path(args.mask_source, clip["clip_id"]))
                    for o in objects:
                        g = gt.get(o.get("gt_ann_token"))
                        track = o.get("track") or o.get("instance_token") or (g["instance_token"] if g else None)
                        if track is None:
                            continue  # per-clip integer mask IDs cannot identify a track across clips
                        point = np.r_[center_value(o, method.key), 1.] @ f["T_global_ego"].T
                        h = history[mi, track]
                        h.append((f["timestamp"], point))
                        while h and f["timestamp"] - h[0][0] > args.trail_seconds * 1e6:
                            h.popleft()
                        if len(h) > 1:
                            world = np.stack([p for _, p in h])
                            trails[mi].append((world @ np.linalg.inv(f["T_global_ego"]).T)[:, :3])
                complete = bool(item["masks"]) and all(s["status"] == "ok" and s["missing_key"] == 0 for s in statuses)
                if args.require_complete and has_context and not complete:
                    raise RuntimeError(f"Missing context-eligible video inputs: {clip['clip_id']}: {statuses}")
                fig = plt.figure(figsize=(12.8, 7.2), dpi=100)
                left = fig.add_axes([.015, .17, .65, .72])
                right = fig.add_axes([.71, .15, .27, .72])
                draw_image(left, item, objects_by_method[0], methods[0], fontsize=10)
                left.set_title(f"Front camera | {methods[0].label} distances")
                draw_bev(right, item, methods, args.mask_source, trails)
                right.set_title("Bird's-eye view (ego frame)")
                elapsed = (f["timestamp"] - data.frame(clips[0][0]["sample_data_tokens"][-1])["timestamp"]) / 1e6
                fig.suptitle(f"{'MINI SMOKE ONLY | ' if args.smoke else ''}{args.scene} | {ci + 1}/{len(clips)} | t={elapsed:.1f} s",
                             fontsize=16, y=.98)
                if not complete:
                    why = "No 8-frame causal context" if not has_context else "Requested mask/method/key unavailable"
                    fig.text(.04, .14, why + "; predictions are not filled in.", color="#B22222", fontsize=13)
                fig.legend(handles=legend(methods), loc="lower center", bbox_to_anchor=(.5, .02), ncol=2,
                           fontsize=12, frameon=False)
                rgb = frame_array(fig)
                repeats = round((ci + 1) * args.fps / 2) - round(ci * args.fps / 2)
                for _ in range(repeats):
                    encoder.send(rgb)
                if ci in (0, len(clips) // 2, len(clips) - 1):
                    Image.fromarray(rgb).save(args.out.with_name(args.out.stem + f"_frame_{ci:03d}.png"))
                record.append({"clip_id": clip["clip_id"], "camera_token": f["token"], "timestamp": f["timestamp"],
                                   "in_declared_clip_list": declared, "has_causal_context": has_context,
                                   "complete": complete, "methods": statuses})
                print(clip["clip_id"], "complete" if complete else "unavailable", flush=True)
    finally:
        encoder.close()
    if temp.stat().st_size >= 25_000_000:
        raise RuntimeError("Video exceeds 25 MB; reduce bitrate before delivery")
    temp.replace(args.out)
    json_write(args.out.with_suffix(".json"), {"scene": args.scene, "scene_rule": "explicit CLI scene; mini smoke selection in run record",
               "keyframes": len(record), "complete_keyframes": sum(r["complete"] for r in record), "frames": record,
               "title_seconds": 2, "fps": args.fps, "bytes": args.out.stat().st_size,
               "encoding": "H.264 libx264 yuv420p CRF23; maxrate 6M; no audio", "provenance": provenance(args, inputs)})
    print("saved", args.out, args.out.stat().st_size)


if __name__ == "__main__":
    main()
