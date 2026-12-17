"""Planner presentation revision; frozen scenes/methods/selections from final/.

python viz/presentation_v2.py --out /own/final_v2 [--smoke]
Only presentation and the requested per-frame counter/end card are new. No selection, fitting,
inference or performance audit runs here. Full-set headline numbers are read from producer tables.
"""

import argparse
import json
import math
import shutil
import textwrap
from dataclasses import replace
from pathlib import Path

import cv2
import final_render as old
import imageio_ffmpeg
import matplotlib.pyplot as plt
import numpy as np
from common import associations
from matplotlib.lines import Line2D
from PIL import Image, ImageOps

GREEN = "#175D2F"
RED = "#D32F2F"
BLUE = "#1769C2"
ORANGE = "#E68200"
PURPLE = "#713B92"
P = old.P


def scene_title(scene, condition):
    names = {"day_clear": "day", "night": "night", "rain": "rain"}
    return f"Scene {scene.split('-')[-1]}, {names.get(condition, condition)}"


def plain_config(choice):
    cfg = old.producer_config(choice)
    labels = {
        "free": "UniDepth V2 + geometric centre (camera only, no training)",
        "head": "UniDepth V2 + learned head (camera only; oracle masks)",
        "ceiling": "LiDAR + geometric centre (LiDAR)",
        "zero": "VGGT + surface centre (camera only)",
        "smoother": "Offline smoother over the track (uses future frames and dataset poses)",
        "detector": "UniDepth V2 + learned head (camera only)",
        "pgd": "PGD (trained camera detector)",
    }
    return {k: replace(v, label=labels[k]) for k, v in cfg.items()}


def head_matches(gt, objs):
    """Existing score-ordered, class-aware benchmark matching; strict 2m and class ranges."""
    from gt_filter import EVAL_RANGE
    from metrics import match

    eligible = [
        (i, o)
        for i, o in enumerate(objs)
        if o["label"] in EVAL_RANGE
        and np.linalg.norm(o["center_head"][:2]) <= EVAL_RANGE[o["label"]]
    ]
    case = {
        "preds": [
            {
                "xy": o["center_head"][:2],
                "label": o["label"],
                "score": o.get("score", 1.0),
            }
            for _, o in eligible
        ],
        "gts": [{"xy": g["center"][:2], "label": g["label"]} for g in gt],
    }
    found = match([case], 2.0)[0]["gt_to_pred"]
    return {gi: eligible[pi][0] for gi, pi in found.items()}


def lidar_clusters(item):
    """Reference-camera median mapped to reference ego, separately for each displayed mask."""
    uv = np.rint(item["uv"]).astype(int)
    clusters = []
    for mask, label, track in zip(
        item["masks"].get("masks", []),
        item["masks"].get("labels", []),
        item["masks"].get("track_ids", []),
    ):
        if str(label) not in ("car", "pedestrian"):
            continue
        valid = (
            (uv[:, 0] >= 0)
            & (uv[:, 0] < mask.shape[1])
            & (uv[:, 1] >= 0)
            & (uv[:, 1] < mask.shape[0])
        )
        idx = np.flatnonzero(valid)
        idx = idx[mask[uv[idx, 1], uv[idx, 0]]]
        if not len(idx):
            continue
        median = np.median(item["xyz"][idx], axis=0)
        transform = item["f"]["T_ego_sensor"]
        centre = median @ transform[:3, :3].T + transform[:3, 3]
        clusters.append((int(track), item["ego"][idx], centre))
    return clusters


def get_item(data, clip, source, inputs):
    item = old.get_item(data, clip, source, inputs)
    item["all_gt"] = old.read_gt(data, item["f"]["token"])
    inputs.add(Path(data.CACHE) / "gt" / (item["f"]["token"] + ".json"))
    inputs.add(Path(data.CACHE) / "lidar" / (item["f"]["token"] + "_1.npz"))
    return item


def print_handles(methods):
    result = [
        Line2D(
            [],
            [],
            color="black",
            lw=1.1,
            label="Scored ground truth: cars solid, pedestrians dashed",
        ),
        Line2D(
            [], [], color=".7", lw=1.1, label="Other annotated cars and pedestrians"
        ),
        Line2D(
            [],
            [],
            color=".5",
            marker=".",
            lw=0,
            label="LiDAR points in the mask (LiDAR)",
        ),
    ]
    for i, (method, _) in enumerate(methods):
        marker, color = old.STYLES[i]
        result.append(
            Line2D(
                [], [], color=color, marker=marker, lw=0, mfc="none", label=method.label
            )
        )
    return result


def boxes(ax, item, video=False):
    tokens = {g["ann_token"] for g in item["gt"]}
    for g in item["all_gt"]:
        if g["label"] not in ("car", "pedestrian"):
            continue
        is_scored = g["ann_token"] in tokens
        color = (GREEN if video else "black") if is_scored else ".78"
        ax.plot(
            *old.bev_xy(old.box_corners(g)).T,
            color=color,
            lw=1.8 if video else 1.1,
            ls="-" if g["label"] == "car" else "--",
            zorder=2,
        )


def axes_bev(ax, video=False):
    # Preserve metre aspect while filling the requested landscape panel with wider lateral context.
    size = ax.get_position()
    width = ax.figure.get_figwidth() * size.width
    height = ax.figure.get_figheight() * size.height
    lateral = 60 * width / height / 2
    ax.set(
        xlim=(-lateral, lateral),
        ylim=(0, 60),
        xlabel="Left / right (m)",
        ylabel="Forward (m)",
    )
    ax.set_aspect("equal", adjustable="box")
    ax.set_xticks([-30, 0, 30] if video else [-40, 0, 40])
    ax.set_yticks([0, 20, 40, 60])
    ax.tick_params(labelsize=14 if video else 7)
    if video:
        ax.tick_params(width=1.5, length=6)
        for spine in ax.spines.values():
            spine.set_linewidth(1.5)
    ax.xaxis.label.set_size(16 if video else 7)
    ax.yaxis.label.set_size(16 if video else 7)
    ax.grid(alpha=0.2, lw=1.5 if video else 0.5)
    ax.plot(0, 0.5, "k^", ms=10 if video else 4, clip_on=False)


def printed_bev(ax, item, methods, inputs):
    boxes(ax, item)
    for _, points, _ in lidar_clusters(item):
        ax.scatter(*old.bev_xy(points).T, c=".55", s=1.0, zorder=1)
    for i, (method, source) in enumerate(methods):
        objs, _ = old.objects(method, source, item["clip"]["clip_id"])
        inputs.add(method.path(source, item["clip"]["clip_id"]))
        marker, color = old.STYLES[i]
        links = associations(objs, item["gt"], item["masks"])
        for oi, obj in enumerate(objs):
            xy = old.bev_xy(old.center_value(obj, method.key))
            ax.plot(*xy, marker, color=color, ms=4.2, mfc="none", mew=1.0, zorder=4)
            if oi in links:
                q = old.bev_xy(links[oi]["center"])
                ax.plot([xy[0], q[0]], [xy[1], q[1]], color=".6", lw=0.5)
    axes_bev(ax)


def stage(data, clip, cfg, out, inputs, title):
    if (out / "stage_pipeline.pdf").exists():
        return
    item = get_item(data, clip, "oracle_gt", inputs)
    methods = [(cfg[k], "oracle_gt") for k in ("ceiling", "zero", "free", "head")]
    fig = plt.figure(figsize=(6.5, 3.2))
    height = 0.255 * 6.5 * 9 / 16 / 3.2
    image_ax = fig.add_axes([0.025, 0.47, 0.255, height])
    old.camera(image_ax, item | {"image": item["image"].convert("L").convert("RGB")})
    image_ax.set_title("Image + oracle SAM 2 masks", fontsize=7)
    depth_ax = fig.add_axes([0.32, 0.47, 0.255, height])
    depth, paths, error = old.depth_image(item, cfg["free"], "oracle_gt")
    inputs.update(paths)
    if depth is None:
        raise ValueError(error)
    im = depth_ax.imshow(np.ma.masked_invalid(depth), cmap="gray_r", vmin=2, vmax=60)
    depth_ax.axis("off")
    depth_ax.set_title("UniDepth V2 z-depth (m)", fontsize=7)
    cb = fig.add_axes([0.32, 0.405, 0.255, 0.022])
    fig.colorbar(
        im,
        cax=cb,
        orientation="horizontal",
        label="",
        ticks=[2, 30, 60],
    )
    bev_ax = fig.add_axes([0.64, 0.47, 0.33, height])
    printed_bev(bev_ax, item, methods, inputs)
    bev_ax.set_title("Lifted points + object centres", fontsize=7)
    fig.suptitle(title + " | forward up, left left", fontsize=8, y=0.96)
    fig.legend(
        handles=print_handles(methods),
        loc="lower center",
        ncol=1,
        frameon=False,
        fontsize=7,
    )
    old.save_figure(fig, out / "stage_pipeline")


def captions(plan):
    labels = {}
    for e in plan["gallery"]["entries"]:
        rule = e["rule"].replace("_", " ")
        rule = "Random sample, seed 543" if rule == "random" else rule.capitalize()
        if "error_status" in e:
            rule += (
                " (miss)" if e["error_status"] == "miss" else f" ({e['error_m']:.2f} m)"
            )
        labels.setdefault(e["clip_id"], []).append(rule)
    return {k: "; ".join(v) for k, v in labels.items()}


def gallery_page(
    data, ids, clips, cfg, out, stem, notes, inputs, conditions, detector=False
):
    if (out / (stem + ".pdf")).exists():
        return
    methods = (
        [(cfg["detector"], "gdino2_sam2"), (cfg["pgd"], "det3d")]
        if detector
        else [(cfg["free"], "oracle_gt"), (cfg["head"], "oracle_gt")]
    )
    fig_height = len(ids) * 2.25 + 1.2
    fig = plt.figure(figsize=(6.5, fig_height))
    panel_height = 0.44 * 6.5 * 9 / 16
    for i, cid in enumerate(ids):
        item = get_item(
            data, clips[cid], "gdino2_sam2" if detector else "oracle_gt", inputs
        )
        bottom = (fig_height - 0.58 - i * 2.25 - panel_height) / fig_height
        image_ax = fig.add_axes([0.025, bottom, 0.44, panel_height / fig_height])
        old.camera(
            image_ax, item | {"image": item["image"].convert("L").convert("RGB")}
        )
        heading = scene_title(clips[cid]["scene"], conditions[clips[cid]["scene"]])
        note = "Grounding DINO + SAM 2 masks" if detector else notes.get(cid, "")
        image_ax.set_title(
            heading + "\n" + textwrap.fill(note, 61), loc="left", fontsize=7
        )
        bev_ax = fig.add_axes([0.535, bottom, 0.45, panel_height / fig_height])
        printed_bev(bev_ax, item, methods, inputs)
        bev_ax.set_title("Bird's-eye view", fontsize=7)
    fig.legend(
        handles=print_handles(methods),
        loc="lower center",
        ncol=1,
        frameon=False,
        fontsize=7,
    )
    old.save_figure(fig, out / stem)


def video_handles(cfg):
    return [
        Line2D(
            [],
            [],
            color=GREEN,
            lw=2,
            label="Scored ground truth: cars solid, pedestrians dashed",
        ),
        Line2D([], [], color=".78", lw=2, label="Other annotated cars and pedestrians"),
        Line2D(
            [],
            [],
            color=RED,
            marker="o",
            mfc=RED,
            ms=10,
            lw=0,
            label=cfg["detector"].label,
        ),
        Line2D(
            [],
            [],
            color=BLUE,
            marker="X",
            ms=10,
            lw=0,
            label="LiDAR points in the mask and their centre (LiDAR)",
        ),
        Line2D(
            [],
            [],
            color=PURPLE,
            marker="D",
            mfc="none",
            ms=10,
            lw=0,
            label=cfg["free"].label,
        ),
        Line2D(
            [], [], color=ORANGE, marker="s", ms=10, lw=0, label=cfg["smoother"].label
        ),
    ]


def video_bev(ax, item, cfg, inputs):
    boxes(ax, item, video=True)
    cid = item["clip"]["clip_id"]
    head, _ = old.objects(cfg["detector"], "gdino2_sam2", cid)
    head_links = associations(head, item["gt"], item["masks"])
    found = head_matches(item["gt"], head)
    head_links.update({pi: item["gt"][gi] for gi, pi in found.items()})
    for track, points, centre in lidar_clusters(item):
        ax.scatter(
            *old.bev_xy(points).T, c=BLUE, s=81, alpha=0.25, linewidths=0, zorder=1
        )
        xy = old.bev_xy(centre)
        ax.plot(*xy, "X", color=BLUE, ms=11, mew=1.5, zorder=4)
        ax.annotate(
            str(track),
            xy,
            xytext=(5, -15),
            textcoords="offset points",
            color=BLUE,
            fontsize=13,
        )
    for key, source, marker, color in (
        ("free", "oracle_gt", "D", PURPLE),
        ("smoother", "oracle_gt", "s", ORANGE),
        ("detector", "gdino2_sam2", "o", RED),
    ):
        method = cfg[key]
        objs, _ = old.objects(method, source, cid)
        inputs.add(method.path(source, cid))
        for oi, obj in enumerate(objs):
            xy = old.bev_xy(old.center_value(obj, method.key))
            ax.plot(
                *xy,
                marker,
                color=color,
                mfc="none" if key == "free" else color,
                ms=10,
                mew=1.5,
                zorder=5,
            )
            # Camera mask numbers identify detector observations; oracle-mask tracks have other IDs.
            track = obj.get("track_id") if key == "detector" else None
            if track is not None:
                ax.annotate(
                    str(track),
                    xy,
                    xytext=(5, 5),
                    textcoords="offset points",
                    color=color,
                    fontsize=13,
                )
            if key == "detector" and oi in head_links:
                q = old.bev_xy(head_links[oi]["center"])
                ax.plot([xy[0], q[0]], [xy[1], q[1]], color=".6", lw=1.5, zorder=3)
    axes_bev(ax, video=True)
    ax.text(
        0.02,
        0.98,
        f"Within 2 m: {len(found)} of {len(item['gt'])} scored objects",
        transform=ax.transAxes,
        va="top",
        fontsize=17,
        bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.9},
    )
    return len(found), len(item["gt"])


def headline_data():
    primary_path = P / "wt/s10/docs/results/s10/primary_metrics.json"
    detector_path = (
        P
        / "wt/s10/docs/results/s10/detector_transfer/unidepth_v2/native_detector_s4_metrics.json"
    )
    primary = json.loads(primary_path.read_text())["sources"]["unidepth_v2"]["rows"]
    detector = json.loads(detector_path.read_text())["rows"]
    sources = [
        (
            "Camera-only head\nOracle masks",
            primary,
            "unidepth_v2/native/center_head:oracle identity",
        ),
        (
            "Camera-only head\nDetector masks",
            detector,
            "unidepth_v2/native/center_head:S4 detection",
        ),
        ("PGD trained detector", detector, "pgd:S4 detection"),
    ]
    table = []
    for label, rows, key in sources:
        table.append(
            {
                "label": label,
                "classes": {
                    c: {"n": rows[key][c]["n"], **rows[key][c]["metrics"]["R@2"]}
                    for c in ("car", "pedestrian")
                },
            }
        )
    return table, [primary_path, detector_path]


def title_card(cfg):
    fig = plt.figure(figsize=(19.2, 10.8), dpi=100, facecolor="white")
    fig.text(
        0.04,
        0.90,
        "Camera-based 3D localization in driving scenes",
        fontsize=29,
        weight="bold",
    )
    fig.text(
        0.04,
        0.78,
        "Can feed-forward 3D reconstruction replace LiDAR\nfor locating cars and pedestrians?",
        fontsize=26,
    )
    fig.text(0.04, 0.65, "CS543 final project, group 35", fontsize=24)
    fig.text(
        0.04,
        0.47,
        "Grounding DINO + SAM 2 masks\n"
        "Camera-only predictions: no LiDAR at inference. Blue LiDAR: diagnostic reference.\n"
        "Offline smoother: uses future frames and dataset poses (odometry upper bound).",
        fontsize=21,
        linespacing=1.5,
    )
    fig.text(
        0.04,
        0.29,
        "Geometric centre and smoother use oracle-mask observations.\n"
        "Available 1 Hz references held at half speed; 12 fps encoding. No audio.",
        fontsize=18,
    )
    fig.legend(
        handles=video_handles(cfg),
        loc="lower center",
        ncol=2,
        frameon=False,
        fontsize=14,
        bbox_to_anchor=(0.5, 0.025),
    )
    return old.rgb_frame(fig)


def end_card(table):
    fig = plt.figure(figsize=(19.2, 10.8), dpi=100, facecolor="white")
    fig.text(
        0.05,
        0.88,
        "Full validation set: localization within 2 metres",
        fontsize=28,
        weight="bold",
    )
    fig.text(
        0.05,
        0.79,
        "Recall at 2 m; 95% scene-bootstrap intervals; N is the number of scored objects",
        fontsize=21,
    )
    fig.text(0.53, 0.68, "Cars", fontsize=25, weight="bold")
    fig.text(0.78, 0.68, "Pedestrians", fontsize=25, weight="bold")
    for i, row in enumerate(table):
        y = 0.56 - 0.18 * i
        fig.text(0.05, y, row["label"], fontsize=23, va="center")
        for x, label in ((0.53, "car"), (0.78, "pedestrian")):
            c = row["classes"][label]
            fig.text(
                x,
                y,
                f"{100 * c['value']:.1f}%\n95% CI [{100 * c['low']:.1f}, {100 * c['high']:.1f}]\nN = {c['n']}",
                fontsize=20,
                va="center",
                linespacing=1.2,
            )
    fig.text(
        0.05,
        0.08,
        "150 validation scenes. Oracle masks use ground-truth object association;\n"
        "detector masks and PGD use the fixed detection-matching protocol. Values read from result tables.",
        fontsize=17,
    )
    return old.rgb_frame(fig)


def video(data, groups, cfg, out, inputs, smoke=False):
    if (out / "demo.mp4").exists():
        return
    table, paths = headline_data()
    inputs.update(paths)
    old.json_write(
        out / "end_card.json",
        {"rows": table, "sources": [old.identity(p) for p in paths]},
    )
    encoder = imageio_ffmpeg.write_frames(
        str(out / "demo.partial.mp4"),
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
    title = title_card(cfg)
    ending = end_card(table)
    Image.fromarray(title).save(out / "demo_title.png")
    Image.fromarray(ending).save(out / "demo_end.png")
    count = 0
    records = []
    previews = []
    try:
        for _ in range(12 if smoke else 48):
            encoder.send(title)
            count += 1
        for condition, scene, clips in groups:
            timestamps = [
                data.frame(c["sample_data_tokens"][c["ref_index"]])["timestamp"]
                for c in clips
            ]
            for i, (clip, repeats) in enumerate(
                zip(clips, old.playback_count(timestamps))
            ):
                item = get_item(data, clip, "gdino2_sam2", inputs)
                fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
                image_ax = fig.add_axes([0.015, 0.23, 0.445, 0.70])
                old.camera(image_ax, item, fontsize=14)
                image_ax.set_title("Grounding DINO + SAM 2 masks", fontsize=19)
                # Physical width is 47% of the 1920px frame, with equal metre scales.
                bev_ax = fig.add_axes([0.51, 0.23, 0.47, 0.72])
                k, n = video_bev(bev_ax, item, cfg, inputs)
                fig.suptitle(scene_title(scene, condition), fontsize=25, y=0.995)
                fig.text(
                    0.015,
                    0.19,
                    "Geometric centre and offline smoother: oracle-mask observations.\n"
                    "Smoother uses future frames and dataset poses; reference images play at half speed.",
                    fontsize=15,
                )
                fig.legend(
                    handles=video_handles(cfg),
                    loc="lower center",
                    ncol=2,
                    frameon=False,
                    fontsize=14,
                    bbox_to_anchor=(0.5, 0.015),
                )
                rgb = old.rgb_frame(fig)
                repeat = min(repeats, 12) if smoke else repeats
                for _ in range(repeat):
                    encoder.send(rgb)
                    count += 1
                if i in (0, len(clips) // 2, len(clips) - 1):
                    path = out / f"video_{condition}_{i:02d}.jpg"
                    Image.fromarray(rgb).save(path, quality=90)
                    previews.append(path)
                records.append(
                    {
                        "clip": clip["clip_id"],
                        "timestamp": item["f"]["timestamp"],
                        "encoded_repeats": repeat,
                        "within_2m": k,
                        "scored_objects": n,
                    }
                )
        for _ in range(12 if smoke else 144):
            encoder.send(ending)
            count += 1
    finally:
        encoder.close()
    (out / "demo.partial.mp4").replace(out / "demo.mp4")
    old.json_write(
        out / "video.json",
        {
            "width": 1920,
            "height": 1080,
            "fps": 12,
            "seconds": count / 12,
            "source_frames": records,
            "audio": False,
            "bev_width_fraction": 0.47,
            "line_width_px_min": 1.5 * 100 / 72,
            "prediction_marker_px_min": 10 * 100 / 72,
            "tick_label_px_min": 14 * 100 / 72,
            "axis_label_px_min": 16 * 100 / 72,
        },
    )
    thumbs = [
        ImageOps.contain(Image.open(p).convert("RGB"), (640, 360)) for p in previews
    ]
    sheet = Image.new("RGB", (1280, 360 * math.ceil(len(thumbs) / 2)), "white")
    for i, im in enumerate(thumbs):
        sheet.paste(im, (640 * (i % 2), 360 * (i // 2)))
    sheet.save(out / "demo_contact.jpg", quality=90)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    if (out / "manifest.json").exists():
        print("skip completed presentation", out)
        return
    cv2.setNumThreads(2)
    frozen = P / "root/outputs/s13_visuals/final"
    for name in ("selection.json", "pipeline_choice.json"):
        shutil.copy2(frozen / name, out / name)
    plan = json.loads((out / "selection.json").read_text())
    choice = json.loads((out / "pipeline_choice.json").read_text())
    cfg = plain_config(choice)
    data = old.activate("val")
    clips = {c["clip_id"]: c for c in data.load_clips()}
    conditions = {s["scene"]: s["condition"] for s in plan["selected"]}
    inputs = {
        frozen / "selection.json",
        frozen / "pipeline_choice.json",
        frozen / "manifest.json",
        Path(data.OUT) / "clips.json",
        P / "runs/s1/manifest.json",
    }
    stage_clip = clips[plan["stage_clip"]]
    stage(
        data,
        stage_clip,
        cfg,
        out,
        inputs,
        scene_title(stage_clip["scene"], conditions[stage_clip["scene"]]),
    )
    ids = plan["main_clips"][:1] if args.smoke else plan["main_clips"]
    notes = captions(plan)
    gallery_page(data, ids, clips, cfg, out, "gallery_main", notes, inputs, conditions)
    appendix = plan["appendix_clips"][:1] if args.smoke else plan["appendix_clips"]
    import pymupdf

    combined = pymupdf.open()
    for start in range(0, len(appendix), 2):
        stem = f"appendix_{start // 2 + 1:02d}"
        gallery_page(
            data,
            appendix[start : start + 2],
            clips,
            cfg,
            out,
            stem,
            notes,
            inputs,
            conditions,
        )
        with pymupdf.open(out / (stem + ".pdf")) as part:
            combined.insert_pdf(part)
    combined.save(out / "gallery_appendix.pdf")
    combined.close()
    gallery_page(
        data,
        ids,
        clips,
        cfg,
        out,
        "end_to_end",
        notes,
        inputs,
        conditions,
        detector=True,
    )
    groups = []
    for s in plan["selected"][:1] if args.smoke else plan["selected"]:
        group = sorted(
            [c for c in clips.values() if c["scene"] == s["scene"]],
            key=lambda c: c["clip_id"],
        )
        groups.append((s["condition"], s["scene"], group[:1] if args.smoke else group))
    video(data, groups, cfg, out, inputs, args.smoke)
    description = (
        "CS543 final project, group 35. Frozen rule-selected day, night and rain nuScenes validation scenes. "
        "Grounding DINO + SAM 2 masks accompany UniDepth V2 learned-head predictions, geometric centres, "
        "diagnostic LiDAR points/centres, scored and unscored annotations, and the offline track smoother. "
        "The geometric centre and smoother use oracle masks. The smoother uses future frames and dataset "
        "poses and is an odometry upper bound. Reference images are held at half speed in a silent "
        "1920x1080,12fps H.264 video. The end card reads full-validation recall and N from result tables.\n"
    )
    (out / "video_description.txt").write_text(description)
    (out / "README.md").write_text(
        "# S13 presentation revision 2\n\n"
        + description
        + "\nSelections/method keys unchanged. Print: grayscale, equal panel heights, 6.5in, >=7pt.\n"
    )
    manifest = {
        "revision": 2,
        "scenes": plan["selected"],
        "selection_frozen": old.identity(frozen / "selection.json"),
        "method_keys": {
            k: {"run": v.run, "key": v.key, "set": v.output_set} for k, v in cfg.items()
        },
        "inputs": [old.identity(p) for p in sorted(inputs)],
        "provenance": old.provenance(args),
        "files": [old.identity(p) for p in sorted(out.iterdir()) if p.is_file()],
        "visual_review": "pending on done_2 wake; no numeric audit performed",
    }
    old.json_write(out / "manifest.json", manifest)
    if not args.smoke:
        target = old.CODE / "docs/figures/final"
        target.mkdir(parents=True, exist_ok=True)
        for name in (
            "stage_pipeline.pdf",
            "gallery_main.pdf",
            "gallery_appendix.pdf",
            "end_to_end.pdf",
            "selection.json",
            "pipeline_choice.json",
            "manifest.json",
            "end_card.json",
        ):
            shutil.copy2(out / name, target / name)
    print("presentation rendered", out)


if __name__ == "__main__":
    main()
