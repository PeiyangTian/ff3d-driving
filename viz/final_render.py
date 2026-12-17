"""Final S13 media from frozen producers, CPU only; no fitting or inference.

python viz/final_render.py --out "$FF3D_ROOT/outputs/s13_visuals/final" [--smoke]
The smoke renders one reference from one scene and a short encoded video. The final run freezes
the traincal-only method decision, lower-median scenes, seeded gallery rules, figures and video.
Existing completed outputs are skipped. Missing measurements remain explicit, never interpolated.
"""

import argparse
import functools
import json
import math
import os
import shutil
import textwrap
from pathlib import Path

import cv2
import imageio_ffmpeg
import matplotlib.pyplot as plt
import numpy as np
from common import (
    CODE,
    Method,
    activate,
    bev_xy,
    box_corners,
    center_value,
    depth_image,
    identity,
    json_write,
    load_clip,
    load_predictions,
    project_ego,
    provenance,
    read_gt,
    save_figure,
)
from gallery import read_rows, select
from matplotlib.lines import Line2D
from PIL import Image, ImageOps
from scene_plan import median_scenes

P = Path(os.environ.get("FF3D_ROOT", CODE)).parent
KEYS = "car>center_extent,pedestrian>center_q"
STYLES = [("o", "0.25"), ("x", "0.1"), ("s", "0.05"), ("^", "0.4"), ("D", "0.2")]


def playback_count(timestamps, fps=12, slowdown=2):
    """Hold available reference images; never claim that repeats are new camera measurements."""
    if not timestamps:
        return []
    gaps = np.diff(timestamps) / 1e6
    last = float(np.median(gaps)) if len(gaps) else 1.0
    durations = [*gaps, last]
    boundaries = np.rint(np.cumsum(durations) * slowdown * fps).astype(int)
    return np.diff(np.r_[0, boundaries]).tolist()


def composite_rows(cars, pedestrians):
    return sorted(
        [r for r in cars if r["label"] == "car"]
        + [r for r in pedestrians if r["label"] == "pedestrian"],
        key=lambda r: (r["clip"], r["ann_token"]),
    )


def choose_pipeline(data, out):
    """Use S2's traincal-chosen free scale for each of the four predeclared models."""
    dest = out / "pipeline_choice.json"
    if dest.exists():
        return json.loads(dest.read_text())
    import localization as loc
    from metrics import cluster_bootstrap

    clips = data.load_clips(P / "runs/s1/lists/traincal.json")
    from nuscenes.utils.splits import create_splits_scenes

    assert len({c["scene"] for c in clips}) == 150
    assert {c["scene"] for c in clips} <= set(create_splits_scenes()["train"])
    best_path = P / "runs/s2/best_free_traincal.txt"
    best = dict(
        line.split() for line in best_path.read_text().splitlines() if line.strip()
    )
    loc.ground_truth = lambda t: read_gt(data, t)
    ctx = {c["clip_id"]: loc.context(c) for c in clips}
    old_out = loc.OUT
    table = []
    try:
        loc.OUT = str(P / "root/outputs/s2_traincal")
        scenes = sorted({c["scene"] for c in clips})
        for model in ("vggt", "cut3r", "pi3", "unidepth_v2"):
            scale = best[model]
            rows, _ = loc.evaluate(
                f"{model}/{scale}", "center_extent", "oracle_gt", clips, ctx
            )
            cars = [r for r in rows if r["label"] == "car"]
            groups = [
                np.array([float(r["hit@2"]) for r in cars if r["scene"] == s])
                for s in scenes
            ]
            ci = cluster_bootstrap(groups, np.mean, 1000, seed=543)
            table.append(
                {
                    "model": model,
                    "scale": scale,
                    "n": len(cars),
                    "clips": len(clips),
                    "scenes": len(scenes),
                    "recall_at_2": float(np.mean([r["hit@2"] for r in cars])),
                    "interval95": list(ci),
                }
            )
    finally:
        loc.OUT = old_out
    chosen = min(table, key=lambda r: (-r["recall_at_2"], r["model"], r["scale"]))
    record = {
        "selection_set": "traincal",
        "criterion": "highest car R@2, center_extent; model/scale lexical ties",
        "candidate_policy": "S2 traincal-chosen free scale for each ANSWER_1 candidate; no val input",
        "selected": chosen,
        "candidates": table,
        "vggt_scale": best["vggt"],
        "inputs": [identity(best_path)],
    }
    json_write(dest, record)
    return record


def producer_config(choice):
    c = choice["selected"]
    free = Method(
        f"{c['model']}/{c['scale']}",
        KEYS,
        "Training-free (LiDAR-free; oracle)",
        "s2_val",
    )
    head = Method(
        "unidepth_v2/native+head",
        "center_head",
        "UniDepth head (LiDAR-free; oracle)",
        "s10_p1_unidepth_v2_val",
    )
    ceiling = Method("lidar_oracle/native", KEYS, "Fitted ceiling (LiDAR)", "s2_val")
    zero = Method(
        f"vggt/{choice['vggt_scale']}",
        "center",
        "VGGT surface (LiDAR-free; oracle)",
        "s2_val",
    )
    # S8 FINAL2 identifies this frozen RTS batch. Its association masks are oracle, not S3 detections.
    smoother = Method(
        "unidepth_v2/native+head+kfs",
        "center_head",
        "RTS oracle (pose upper bound)",
        "s8_s10_val_5dc3893bc7bd0965",
    )
    detector = Method(
        "unidepth_v2/native+head_detector",
        "center_head",
        "S3 + UniDepth head (LiDAR-free)",
        "s10_s3_unidepth_v2_val",
    )
    pgd = Method("pgd/native", "center", "PGD (LiDAR-free)", "val")
    return {
        "free": free,
        "head": head,
        "ceiling": ceiling,
        "zero": zero,
        "smoother": smoother,
        "detector": detector,
        "pgd": pgd,
    }


def ranking_rows(choice):
    state = json.loads((P / "gates/s2_done_17").read_text())["state"]
    c = choice["selected"]
    directory = Path(state[c["model"]]["folder"]) / "tables" / c["model"] / "rows"
    stem = f"{c['model']}__{c['scale']}"
    car = directory / f"{stem}__center_extent.csv"
    ped = directory / f"{stem}__center_q.csv"
    return composite_rows(read_rows(car), read_rows(ped)), [car, ped]


def with_conditions(rows, scene_records):
    """S2 compact CSVs omit weather; recover it from unchanged scene metadata."""
    from nuscenes_io import scene_conditions

    descriptions = {s["name"]: s["description"] for s in scene_records}
    return [r | scene_conditions(descriptions[r["scene"]]) for r in rows]


def make_plan(data, out, choice):
    path = out / "selection.json"
    if path.exists():
        return json.loads(path.read_text())
    rows, inputs = ranking_rows(choice)
    rows = with_conditions(rows, data.nusc().scene)
    selection = median_scenes(rows)
    if selection["unavailable"]:
        raise ValueError(f"Missing required condition: {selection['unavailable']}")
    scenes = {s["scene"] for s in selection["selected"]}
    pool = [r for r in rows if r["scene"] in scenes]
    clips = {c["clip_id"]: c for c in data.load_clips()}
    from gt_filter import scored

    contexts = {}
    for cid in sorted({r["clip"] for r in pool}):
        clip = clips[cid]
        f = data.frame(clip["sample_data_tokens"][clip["ref_index"]])
        contexts[cid] = {
            "size": f["size"],
            "gt": {g["ann_token"]: g for g in scored(read_gt(data, f["token"]))},
        }
    # Compact S2 rows omit motion too; use the original GT speed for the declared moving rule.
    for row in pool:
        gt = contexts[row["clip"]]["gt"].get(row["ann_token"])
        speed = gt.get("speed") if gt else None
        row["speed"] = float(speed) if speed is not None else float("nan")
    gallery = select(pool, contexts, seed=543)
    main = [e["clip_id"] for e in gallery["entries"] if e["rule"] == "random"]
    appendix = list(dict.fromkeys(e["clip_id"] for e in gallery["entries"]))
    selection.update(
        gallery=gallery,
        main_clips=main,
        appendix_clips=appendix,
        stage_clip=main[0],
        scope="Gallery rules applied within the three lower-median scenes; not selected by eye",
        ranking_clips=len({r["clip"] for r in rows}),
        ranking_scenes=len({r["scene"] for r in rows}),
        ranking_objects=len(rows),
        inputs=[identity(p) for p in inputs],
    )
    json_write(path, selection)
    return selection


@functools.cache
def source_identity(path):
    return identity(path)


def objects(method, source, cid):
    result, status = load_predictions(method, source, cid)
    return [o for o in result if o["label"] in ("car", "pedestrian")], status


def mask_points(item):
    selected = [
        m
        for m, label in zip(
            item["masks"].get("masks", []), item["masks"].get("labels", [])
        )
        if str(label) in ("car", "pedestrian")
    ]
    if not selected:
        return np.empty((0, 3))
    union = np.logical_or.reduce(selected)
    uv = np.rint(item["uv"]).astype(int)
    uv[:, 0] = uv[:, 0].clip(0, union.shape[1] - 1)
    uv[:, 1] = uv[:, 1].clip(0, union.shape[0] - 1)
    return item["ego"][union[uv[:, 1], uv[:, 0]]]


def camera(ax, item, pgd=None, fontsize=7):
    ax.imshow(item["image"])
    if pgd is None:
        masks = item["masks"]
        for i, mask in enumerate(masks.get("masks", [])):
            label = str(masks["labels"][i])
            if label not in ("car", "pedestrian") or not mask.any():
                continue
            contours, _ = cv2.findContours(
                mask.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
            )
            for contour in contours:
                xy = contour[:, 0]
                ax.plot(*xy.T, color="white", lw=1.5)
                ax.plot(
                    *xy.T, color="black", lw=0.6, ls="-" if label == "car" else "--"
                )
            y, x = np.nonzero(mask)
            ax.text(
                float(np.median(x)),
                max(30, int(y.min())),
                str(int(masks["track_ids"][i])),
                fontsize=fontsize,
                color="black",
                ha="center",
                va="bottom",
                bbox={
                    "facecolor": "white",
                    "edgecolor": "black",
                    "linewidth": 0.3,
                    "pad": 0.5,
                },
            )
    else:
        for i, obj in enumerate(pgd):
            uv, xyz = project_ego(np.array([obj["center"]]), item["f"])
            if xyz[0, 2] <= 0:
                continue
            u, v = uv[0]
            if 0 <= u < item["f"]["size"][0] and 0 <= v < item["f"]["size"][1]:
                ax.plot(u, v, "+", ms=5, color="white", mew=1.5)
    ax.set(xlim=(0, item["f"]["size"][0]), ylim=(item["f"]["size"][1], 0))
    ax.axis("off")


def handles(methods, lidar=True):
    h = [
        Line2D(
            [], [], color="black", lw=0.8, label="GT car (solid), pedestrian (dashed)"
        )
    ]
    if lidar:
        h.append(
            Line2D(
                [],
                [],
                color=".5",
                marker=".",
                lw=0,
                label="LiDAR returns in displayed masks (LiDAR)",
            )
        )
    for i, (m, _) in enumerate(methods):
        marker, color = STYLES[i]
        h.append(
            Line2D([], [], color=color, marker=marker, mfc="none", lw=0, label=m.label)
        )
    return h


def topview(ax, item, methods, inputs, fontsize=7, style_offset=0):
    points = mask_points(item)
    if len(points):
        ax.scatter(*bev_xy(points).T, c=".6", s=0.7, zorder=1)
    for g in item["gt"]:
        ax.plot(
            *bev_xy(box_corners(g)).T,
            color="black",
            lw=0.65,
            ls="-" if g["label"] == "car" else "--",
            zorder=2,
        )
    missing = []
    by_token = {g["ann_token"]: g for g in item["gt"]}
    for i, (method, source) in enumerate(methods):
        objs, status = objects(method, source, item["clip"]["clip_id"])
        inputs.add(method.path(source, item["clip"]["clip_id"]))
        marker, color = STYLES[i + style_offset]
        if status["status"] != "ok":
            missing.append(method.label)
        for o in objs:
            xy = bev_xy(center_value(o, method.key))
            ax.plot(*xy, marker, color=color, ms=3.5, mfc="none", mew=0.8, zorder=4)
            gt = by_token.get(o.get("gt_ann_token"))
            if gt is not None:
                q = bev_xy(gt["center"])
                ax.plot([xy[0], q[0]], [xy[1], q[1]], color=color, lw=0.4, alpha=0.6)
    if missing:
        ax.text(
            0.02,
            0.98,
            "Unavailable:\n" + "\n".join(missing),
            transform=ax.transAxes,
            va="top",
            fontsize=fontsize,
        )
    ax.set(xlim=(-22, 22), ylim=(0, 60), xlabel="-y (m); left", ylabel="x forward (m)")
    ax.set_aspect("equal")
    ax.set_xticks([-20, 0, 20])
    ax.set_yticks([0, 20, 40, 60])
    ax.tick_params(labelsize=fontsize)
    ax.grid(alpha=0.2, linewidth=0.4)
    ax.plot(0, 0, "k^", ms=4)


def get_item(data, clip, source, inputs):
    item = load_clip(data, clip, source)
    inputs.update([Path(item["f"]["path"]), item["mask_path"]])
    return item


def stage(data, clip, cfg, out, inputs):
    if (out / "stage_pipeline.pdf").exists():
        return
    item = get_item(data, clip, "oracle_gt", inputs)
    methods = [(cfg[k], "oracle_gt") for k in ("ceiling", "zero", "free", "head")]
    fig = plt.figure(figsize=(6.5, 3.4))
    gs = fig.add_gridspec(
        1,
        3,
        left=0.02,
        right=0.98,
        top=0.85,
        bottom=0.34,
        width_ratios=[1.25, 1.25, 1],
        wspace=0.3,
    )
    ax = fig.add_subplot(gs[0, 0])
    camera(ax, item)
    ax.set_title("(a) Image + oracle masks")
    ax = fig.add_subplot(gs[0, 1])
    depth_method = Method(cfg["free"].run, KEYS, "Chosen model", "s2_val")
    depth, paths, error = depth_image(item, depth_method, "oracle_gt")
    inputs.update(paths)
    if depth is None:
        ax.text(0.5, 0.5, str(error), ha="center", transform=ax.transAxes)
    else:
        im = ax.imshow(np.ma.masked_invalid(depth), cmap="gray_r", vmin=2, vmax=60)
        fig.colorbar(
            im,
            ax=ax,
            orientation="horizontal",
            fraction=0.08,
            pad=0.06,
            label="Camera z-depth (m)",
            ticks=[2, 30, 60],
        )
    ax.axis("off")
    ax.set_title("(b) Metric depth")
    ax = fig.add_subplot(gs[0, 2])
    topview(ax, item, methods, inputs)
    ax.set_title("(c) Lift + BEV centres")
    fig.suptitle(clip["clip_id"] + " | forward up, left left", fontsize=8, y=0.98)
    fig.legend(
        handles=handles(methods), loc="lower center", ncol=2, frameon=False, fontsize=7
    )
    save_figure(fig, out / "stage_pipeline")


def gallery_page(data, ids, clips, cfg, out, stem, captions, inputs):
    if (out / f"{stem}.pdf").exists():
        return
    methods = [(cfg["free"], "oracle_gt"), (cfg["head"], "oracle_gt")]
    fig = plt.figure(figsize=(6.5, 2.45 * len(ids) + 0.9))
    gs = fig.add_gridspec(
        len(ids),
        2,
        left=0.025,
        right=0.98,
        top=1 - 0.65 / fig.get_figheight(),
        bottom=0.9 / fig.get_figheight(),
        width_ratios=[1.6, 1],
        hspace=0.55,
        wspace=0.2,
    )
    for row, cid in enumerate(ids):
        item = get_item(data, clips[cid], "oracle_gt", inputs)
        ax = fig.add_subplot(gs[row, 0])
        camera(ax, item)
        ax.set_title(
            cid + "\n" + textwrap.fill(captions.get(cid, ""), width=60),
            loc="left",
            fontsize=7,
        )
        ax = fig.add_subplot(gs[row, 1])
        topview(ax, item, methods, inputs)
    fig.legend(
        handles=handles(methods), loc="lower center", ncol=1, frameon=False, fontsize=7
    )
    save_figure(fig, out / stem)


def end_to_end(data, ids, clips, cfg, out, inputs):
    if (out / "end_to_end.pdf").exists():
        return
    methods = [(cfg["detector"], "gdino2_sam2")]
    fig = plt.figure(figsize=(6.5, 2.3 * len(ids) + 0.8))
    gs = fig.add_gridspec(
        len(ids),
        4,
        left=0.015,
        right=0.985,
        top=0.95,
        bottom=0.12,
        width_ratios=[1.7, 1, 1.7, 1],
        wspace=0.45,
        hspace=0.45,
    )
    for i, cid in enumerate(ids):
        item = get_item(data, clips[cid], "gdino2_sam2", inputs)
        ax = fig.add_subplot(gs[i, 0])
        camera(ax, item)
        ax.set_title("S3 final masks\n" + cid, fontsize=7)
        ax = fig.add_subplot(gs[i, 1])
        topview(ax, item, methods, inputs)
        ax.set_title("UniDepth head", fontsize=7)
        pred, _ = objects(cfg["pgd"], "det3d", cid)
        ax = fig.add_subplot(gs[i, 2])
        camera(ax, item, pred)
        ax.set_title("PGD projected centres", fontsize=7)
        ax = fig.add_subplot(gs[i, 3])
        topview(ax, item, [(cfg["pgd"], "det3d")], inputs, style_offset=1)
        ax.set_title("PGD centres", fontsize=7)
    fig.suptitle(
        "Same frames | target classes car / pedestrian | no display score threshold",
        fontsize=7,
    )
    fig.legend(
        handles=handles(methods + [(cfg["pgd"], "det3d")]),
        loc="lower center",
        ncol=1,
        frameon=False,
        fontsize=7,
    )
    save_figure(fig, out / "end_to_end")


def rgb_frame(fig):
    fig.canvas.draw()
    image = np.asarray(fig.canvas.buffer_rgba())[:, :, :3].copy()
    plt.close(fig)
    return image


def render_video(data, scene_clips, cfg, out, inputs, smoke=False):
    dest = out / "demo.mp4"
    if dest.exists():
        return
    temp = out / "demo.partial.mp4"
    encoder = imageio_ffmpeg.write_frames(
        str(temp),
        (1920, 1080),
        fps=12,
        macro_block_size=1,
        codec="libx264",
        pix_fmt_in="rgb24",
        pix_fmt_out="yuv420p",
        quality=None,
        output_params=[
            "-crf",
            "24",
            "-preset",
            "medium",
            "-threads",
            "2",
            "-movflags",
            "+faststart",
            "-maxrate",
            "5M",
            "-bufsize",
            "10M",
        ],
    )
    encoder.send(None)
    methods = [
        (cfg["free"], "oracle_gt"),
        (cfg["detector"], "gdino2_sam2"),
        (cfg["smoother"], "oracle_gt"),
    ]
    title = plt.figure(figsize=(19.2, 10.8), dpi=100, facecolor="white")
    title.text(
        0.05,
        0.83,
        "Camera-based 3D localization in driving scenes",
        fontsize=30,
        weight="bold",
    )
    title.text(
        0.05,
        0.64,
        "Three rule-selected nuScenes validation scenes: day, night, rain\n"
        "LiDAR returns: diagnostic LiDAR tier\nTraining-free + UniDepth head: LiDAR-free scale\n"
        "Offline RTS smoother: dataset poses, odometry upper bound",
        fontsize=24,
        linespacing=1.5,
    )
    title.text(
        0.05,
        0.30,
        "Camera: S3 final detector masks. Training-free / RTS: oracle-mask observations.\n"
        "Available reference keyframes held at half speed; encoded at 12 fps.\n"
        "Forward is up; left is left. No audio. No temporal interpolation.",
        fontsize=21,
        linespacing=1.5,
    )
    title.legend(
        handles=handles(methods), loc="lower center", frameon=False, ncol=2, fontsize=15
    )
    title_rgb = rgb_frame(title)
    Image.fromarray(title_rgb).save(out / "demo_title.png")
    frames = 0
    records = []
    previews = []
    try:
        for _ in range(12 if smoke else 48):
            encoder.send(title_rgb)
            frames += 1
        for condition, scene, clips in scene_clips:
            timestamps = [
                data.frame(c["sample_data_tokens"][c["ref_index"]])["timestamp"]
                for c in clips
            ]
            repeats = playback_count(timestamps)
            for i, (clip, repeat) in enumerate(zip(clips, repeats)):
                item = get_item(data, clip, "gdino2_sam2", inputs)
                # S3 has no final detector tracking/smoother batch; frozen RTS uses oracle observations.
                fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
                ax = fig.add_axes([0.02, 0.18, 0.64, 0.70])
                camera(ax, item, fontsize=16)
                ax.set_title("Front camera + S3 detector masks", fontsize=20)
                ax = fig.add_axes([0.71, 0.17, 0.27, 0.70])
                topview(ax, item, methods, inputs, fontsize=15)
                ax.set_title("GT boxes / predictions", fontsize=20)
                fig.suptitle(
                    f"{condition} | {scene} | reference {i + 1}/{len(clips)} | {clip['clip_id']}",
                    fontsize=23,
                )
                fig.text(
                    0.03,
                    0.135,
                    "1 Hz reference keyframes, 0.5x playback, 12 fps encoding | RTS: oracle masks + dataset poses",
                    fontsize=15,
                )
                fig.legend(
                    handles=handles(methods),
                    loc="lower center",
                    frameon=False,
                    ncol=2,
                    fontsize=15,
                )
                rgb = rgb_frame(fig)
                for _ in range(min(repeat, 12) if smoke else repeat):
                    encoder.send(rgb)
                    frames += 1
                if i in (0, len(clips) // 2, len(clips) - 1):
                    preview = out / f"video_{condition}_{i:02d}.jpg"
                    Image.fromarray(rgb).save(preview, quality=90)
                    previews.append(preview)
                records.append(
                    {
                        "clip": clip["clip_id"],
                        "timestamp": item["f"]["timestamp"],
                        "repeated_frames": repeat,
                        "mask_source": "gdino2_sam2",
                        "smoother_source": "oracle_gt",
                    }
                )
    finally:
        encoder.close()
    if not smoke and not 90 <= frames / 12 <= 180:
        raise ValueError(f"Video duration {frames / 12} outside 90-180 seconds")
    temp.replace(dest)
    json_write(
        out / "video.json",
        {
            "codec": "H.264",
            "width": 1920,
            "height": 1080,
            "fps": 12,
            "encoded_frames": frames,
            "seconds": frames / 12,
            "source_frames": records,
            "audio": False,
            "playback": "available 1Hz reference keyframes held at half speed; repeats are not new measurements",
        },
    )
    thumbnails = [
        ImageOps.contain(Image.open(p).convert("RGB"), (640, 360)) for p in previews
    ]
    sheet = Image.new("RGB", (1280, 360 * math.ceil(len(thumbnails) / 2)), "white")
    for i, im in enumerate(thumbnails):
        sheet.paste(im, ((i % 2) * 640, (i // 2) * 360))
    sheet.save(out / "demo_contact.jpg", quality=90)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument(
        "--refresh-layout",
        action="store_true",
        help="Regenerate gallery/end-to-end layout only",
    )
    args = ap.parse_args()
    cv2.setNumThreads(2)
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    if args.refresh_layout:
        own_root = (P / "root/outputs/s13_visuals").resolve()
        if own_root not in out.resolve().parents:
            raise ValueError("Layout refresh must stay inside S13 outputs")
        names = [
            "gallery_main.pdf",
            "gallery_main.png",
            "end_to_end.pdf",
            "end_to_end.png",
            "gallery_appendix.pdf",
        ]
        names += [f.name for f in out.glob("appendix_*.pdf")] + [
            f.name for f in out.glob("appendix_*.png")
        ]
        if (out / "manifest.json").exists():
            shutil.copy2(
                out / "manifest.json", P / "runs/s13/manifest_before_layout.json"
            )
            names.append("manifest.json")
        for name in names:
            (out / name).unlink(missing_ok=True)
    if (out / "manifest.json").exists():
        print("skip completed", out)
        return
    data = activate("val")
    clips = {c["clip_id"]: c for c in data.load_clips()}
    if args.smoke:
        cid = min(clips)
        choice = {
            "selected": {"model": "unidepth_v2", "scale": "native"},
            "vggt_scale": "fused_weighted_can.unidepth_v2",
        }
        plan = {
            "stage_clip": cid,
            "main_clips": [cid],
            "appendix_clips": [cid],
            "selected": [{"scene": clips[cid]["scene"], "condition": "smoke"}],
            "gallery": {"entries": []},
        }
    else:
        choice = choose_pipeline(data, out)
        plan = make_plan(data, out, choice)
    cfg = producer_config(choice)
    inputs = {
        P / "runs/s13/ANSWER_1.md",
        P / "gates/s2_done_17",
        P / "gates/s3_det_masks_ready",
        P / "runs/s1/manifest.json",
        P / "wt/s8/docs/results/s8/final2.json",
        P / "wt/s10/docs/results/s10/primary_metrics.json",
        Path(data.OUT) / "clips.json",
    }
    inputs.add(
        P
        / "root/outputs/s2_val/recon"
        / cfg["free"].run.split("/")[0]
        / (plan["stage_clip"] + ".npz")
    )
    stage(data, clips[plan["stage_clip"]], cfg, out, inputs)
    captions = {}
    for e in plan["gallery"]["entries"]:
        label = e["rule"]
        if "error_status" in e:
            label += (
                " (miss)" if e["error_status"] == "miss" else f" ({e['error_m']:.2f} m)"
            )
        captions[e["clip_id"]] = captions.get(e["clip_id"], "") + label + "; "
    gallery_page(
        data, plan["main_clips"], clips, cfg, out, "gallery_main", captions, inputs
    )
    appendix_files = []
    import pymupdf

    for start in range(0, len(plan["appendix_clips"]), 2):
        stem = f"appendix_{start // 2 + 1:02d}"
        gallery_page(
            data,
            plan["appendix_clips"][start : start + 2],
            clips,
            cfg,
            out,
            stem,
            captions,
            inputs,
        )
        appendix_files.append(out / f"{stem}.pdf")
    combined = pymupdf.open()
    for f in appendix_files:
        with pymupdf.open(f) as part:
            combined.insert_pdf(part)
    combined.save(out / "gallery_appendix.pdf")
    combined.close()
    end_to_end(data, plan["main_clips"], clips, cfg, out, inputs)
    scenes = []
    for s in plan["selected"]:
        group = sorted(
            (c for c in clips.values() if c["scene"] == s["scene"]),
            key=lambda c: c["clip_id"],
        )
        scenes.append((s["condition"], s["scene"], group[:1] if args.smoke else group))
    render_video(data, scenes, cfg, out, inputs, args.smoke)
    description = (
        "Rule-selected day, night and rain nuScenes validation scenes. S3 detector masks accompany "
        "a bird's-eye view of GT boxes, diagnostic LiDAR in the masks, the training-free pipeline, "
        "the UniDepth V2 native head, and the frozen offline RTS smoother where available. "
        "Training-free and RTS observations use oracle masks; RTS uses dataset ego poses and is "
        "an odometry upper bound. Available reference keyframes play at half speed in a silent "
        "1920x1080, 12fps H.264 file. No personal names or external uploads.\n"
    )
    (out / "video_description.txt").write_text(description)
    (out / "README.md").write_text(
        "# S13 final media\n\n"
        + description
        + "\nSelection and source identities: selection.json, pipeline_choice.json, manifest.json.\n"
        "All PDFs use 6.5in width, at least 7pt fonts, vector plot primitives and JPEG90 images.\n"
        "Visual review is required after the done marker; no performance audit is run by this renderer.\n"
    )
    if not args.smoke:
        target = CODE / "docs/figures/final"
        target.mkdir(parents=True, exist_ok=True)
        for name in (
            "stage_pipeline.pdf",
            "gallery_main.pdf",
            "gallery_appendix.pdf",
            "end_to_end.pdf",
        ):
            shutil.copy2(out / name, target / name)
        shutil.copy2(out / "selection.json", target / "selection.json")
        shutil.copy2(out / "pipeline_choice.json", target / "pipeline_choice.json")
    # Enumerate all consumed prediction/image inputs even when a completed figure was skipped.
    for _, _, group in scenes:
        for clip in group:
            inputs.add(
                Path(data.frame(clip["sample_data_tokens"][clip["ref_index"]])["path"])
            )
            for source in ("oracle_gt", "gdino2_sam2"):
                inputs.add(
                    Path(data.OUT) / "masks" / source / (clip["clip_id"] + ".npz")
                )
            for key, source in (
                ("free", "oracle_gt"),
                ("head", "oracle_gt"),
                ("smoother", "oracle_gt"),
                ("detector", "gdino2_sam2"),
                ("pgd", "det3d"),
                ("ceiling", "oracle_gt"),
                ("zero", "oracle_gt"),
            ):
                inputs.add(cfg[key].path(source, clip["clip_id"]))
    files = [
        identity(f)
        for f in sorted(out.iterdir())
        if f.is_file() and f.suffix not in (".partial",)
    ]
    manifest = {
        "scene_list": plan["selected"],
        "clip_list": [c["clip_id"] for _, _, group in scenes for c in group],
        "methods": {
            k: {
                "run": v.run,
                "key": v.key,
                "output_set": v.output_set,
                "label": v.label,
            }
            for k, v in cfg.items()
        },
        "inputs": [source_identity(str(f)) for f in sorted(inputs)],
        "files": files,
        "provenance": provenance(args),
        "visual_review": "pending; wake S13 on done marker",
        "scientific_scope": "rendering only; no new val tuning",
        "known_scope": "S3 has reference masks, not final tracks; RTS uses oracle masks and dataset poses",
    }
    json_write(out / "manifest.json", manifest)
    if not args.smoke:
        shutil.copy2(out / "manifest.json", CODE / "docs/figures/final/manifest.json")
        (P / "runs/s13/RENDERED_1.md").write_text(
            "Final media rendered; visual review and local delivery remain.\n"
            + str(out)
            + "\n"
        )
    print("rendered smoke" if args.smoke else "rendered final", out)


if __name__ == "__main__":
    main()
