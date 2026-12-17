"""Spacing/PGD-display revision only, using frozen final_v3 frames, methods and numbers.

python viz/figures_v4.py --out "$FF3D_ROOT/outputs/s13_visuals/final_v4" [--smoke]
Stage PNG/PDF and the video identity are copied unchanged. No scoring or inference is performed.
"""

import argparse
import json
import shutil
import textwrap
from pathlib import Path

import cv2
import figures_v3 as v3
import matplotlib.pyplot as plt
import numpy as np
import pymupdf
from common import associations

old = v3.old
v2 = v3.v2
FONT = v3.FONT
PGD_THRESHOLD = 0.01
PGD_ALPHA_FLOOR = 0.12
PGD_SIZE = 2.4
HEADER = 0.75
BEV_HEIGHT = 2.10
ROW_GAP = 1.15
LABEL_BAND = 0.55
LEGEND_BAND = 1.25
ID_NOTE = "Mask IDs refer to the image only; BEV symbols identify methods, not image-mask IDs. Object IDs are omitted in the overlapping BEV predictions to avoid clutter."


def pgd_opacity(score):
    score = float(score)
    if not np.isfinite(score) or score <= PGD_THRESHOLD:
        return None
    return max(PGD_ALPHA_FLOOR, min(1.0, score))


def configure_axes(ax):
    ax.set(
        xlim=(-30, 30), ylim=(0, 60), xlabel="Left / right (m)", ylabel="Forward (m)"
    )
    ax.set_aspect("equal", adjustable="box")
    ax.set_xticks([-30, 0, 30])
    ax.set_yticks([0, 20, 40, 60])
    ax.tick_params(labelsize=FONT)
    ax.xaxis.label.set_size(FONT)
    ax.yaxis.label.set_size(FONT)
    ax.grid(alpha=0.2, lw=0.5)
    ax.plot(0, 0.5, "k^", ms=4)


def gallery_axes(n):
    height = HEADER + n * BEV_HEIGHT + (n - 1) * ROW_GAP + LABEL_BAND + LEGEND_BAND
    fig = plt.figure(figsize=(6.5, height))
    axes = []
    photo_height = 0.43 * 6.5 * 9 / 16
    for i in range(n):
        top = height - HEADER - i * (BEV_HEIGHT + ROW_GAP)
        image_ax = fig.add_axes(
            [0.025, (top - photo_height) / height, 0.43, photo_height / height]
        )
        bev_ax = fig.add_axes(
            [0.565, (top - BEV_HEIGHT) / height, 0.41, BEV_HEIGHT / height]
        )
        configure_axes(bev_ax)
        axes.append((image_ax, bev_ax))
    return fig, axes


def legend(fig, methods):
    handles = v3.handles(methods)
    for handle, (method, _) in zip(handles[3:], methods):
        if method.run.startswith("pgd/"):
            handle.set_markersize(PGD_SIZE)
            handle.set_alpha(0.6)
            handle.set_label(
                "PGD: all outputs above score 0.01\nopacity = score (minimum visible 0.12)"
            )
    return fig.legend(
        handles=handles,
        loc="lower center",
        ncol=1,
        frameon=False,
        fontsize=FONT,
        bbox_to_anchor=(0.5, 0.12 / fig.get_figheight()),
    )


def bev(ax, item, methods, inputs):
    for _, points, _ in v2.lidar_clusters(item):
        ax.scatter(*old.bev_xy(points).T, c=v2.BLUE, s=1.6, alpha=0.65, zorder=1)
    for method, source in methods:
        raw, _ = old.objects(method, source, item["clip"]["clip_id"])
        inputs.add(method.path(source, item["clip"]["clip_id"]))
        is_pgd = method.run.startswith("pgd/")
        display = (
            [(o, pgd_opacity(o.get("score", 1.0))) for o in raw]
            if is_pgd
            else [(o, 1.0) for o in raw]
        )
        display = [(o, a) for o, a in display if a is not None]
        objs = [o for o, _ in display]
        # PGD proposal IDs are independent of the image masks; never associate them by mask number.
        links = {} if is_pgd else associations(objs, item["gt"], item["masks"])
        color, marker, filled = v3.style(method)
        for i, (obj, alpha) in enumerate(display):
            xy = old.bev_xy(old.center_value(obj, method.key))
            if i in links:
                q = old.bev_xy(links[i]["center"])
                ax.plot([xy[0], q[0]], [xy[1], q[1]], color=".65", lw=0.5, zorder=2)
            ax.plot(
                *xy,
                marker,
                color=color,
                mfc=color if filled else "none",
                ms=PGD_SIZE if is_pgd else 4.7,
                mew=0.35 if is_pgd else 0.9,
                alpha=alpha,
                zorder=3 if is_pgd else 5,
            )
    scored = {g["ann_token"] for g in item["gt"]}
    for g in item["all_gt"]:
        if g["label"] not in ("car", "pedestrian"):
            continue
        ax.plot(
            *old.bev_xy(old.box_corners(g)).T,
            color=v2.GREEN if g["ann_token"] in scored else ".78",
            lw=1.2,
            ls="-" if g["label"] == "car" else "--",
            zorder=6,
        )


def gallery(
    data,
    ids,
    clips,
    cfg,
    out,
    stem,
    notes,
    inputs,
    conditions,
    detector=False,
    png=True,
):
    methods = (
        [(cfg["detector"], "gdino2_sam2"), (cfg["pgd"], "det3d")]
        if detector
        else [(cfg["free"], "oracle_gt"), (cfg["head"], "oracle_gt")]
    )
    fig, axes = gallery_axes(len(ids))
    for i, (cid, (image_ax, bev_ax)) in enumerate(zip(ids, axes)):
        item = v2.get_item(
            data, clips[cid], "gdino2_sam2" if detector else "oracle_gt", inputs
        )
        v3.image_panel(image_ax, item)
        title = v2.scene_title(clips[cid]["scene"], conditions[clips[cid]["scene"]])
        note = "Grounding DINO + SAM 2 masks" if detector else notes.get(cid, "")
        image_ax.set_title(
            title
            + "\n"
            + textwrap.fill(note, 59)
            + "\nImage mask IDs only (see caption)",
            loc="left",
            fontsize=FONT,
        )
        bev(bev_ax, item, methods, inputs)
        if i == 0:
            bev_ax.set_title("Bird's-eye view", fontsize=FONT)
    legend(fig, methods)
    return v3.export(fig, out / stem, png)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    if (out / "manifest.json").exists():
        print("skip completed revision4", out)
        return
    cv2.setNumThreads(2)
    plt.rcParams.update(
        {
            "font.size": FONT,
            "axes.titlesize": FONT,
            "axes.labelsize": FONT,
            "xtick.labelsize": FONT,
            "ytick.labelsize": FONT,
            "legend.fontsize": FONT,
        }
    )
    frozen = old.P / "root/outputs/s13_visuals/final_v3"
    previous = json.loads((frozen / "manifest.json").read_text())
    for name in (
        "selection.json",
        "pipeline_choice.json",
        "end_card.json",
        "stage_pipeline.pdf",
        "stage_pipeline.png",
    ):
        shutil.copy2(frozen / name, out / name)
    plan = json.loads((out / "selection.json").read_text())
    choice = json.loads((out / "pipeline_choice.json").read_text())
    cfg = v2.plain_config(choice)
    data = old.activate("val")
    clips = {c["clip_id"]: c for c in data.load_clips()}
    conditions = {s["scene"]: s["condition"] for s in plan["selected"]}
    notes = v2.captions(plan)
    inputs = {
        frozen / "selection.json",
        frozen / "pipeline_choice.json",
        frozen / "end_card.json",
        frozen / "manifest.json",
    }
    bounds = {"stage_pipeline": previous["bounds"]["stage_pipeline"]}
    ids = plan["main_clips"][:1] if args.smoke else plan["main_clips"]
    bounds["gallery_main"] = gallery(
        data, ids, clips, cfg, out, "gallery_main", notes, inputs, conditions
    )
    bounds["end_to_end"] = gallery(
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
    appendix = plan["appendix_clips"][:1] if args.smoke else plan["appendix_clips"]
    pages = out / "pages"
    pages.mkdir(exist_ok=True)
    combined = pymupdf.open()
    for start in range(0, len(appendix), 2):
        stem = f"appendix_{start // 2 + 1:02d}"
        gallery(
            data,
            appendix[start : start + 2],
            clips,
            cfg,
            pages,
            stem,
            notes,
            inputs,
            conditions,
            png=False,
        )
        with pymupdf.open(pages / (stem + ".pdf")) as doc:
            combined.insert_pdf(doc)
    combined.save(out / "gallery_appendix.pdf", garbage=4, deflate=True)
    combined.close()
    bounds["gallery_appendix"] = v3.pack_pdf(out / "gallery_appendix.pdf")
    v3.appendix_png(out / "gallery_appendix.pdf", out / "gallery_appendix.png")
    captions = {
        name: ID_NOTE
        for name in ("stage_pipeline", "gallery_main", "gallery_appendix", "end_to_end")
    }
    captions["end_to_end"] += (
        " All PGD outputs with score >0.01 are shown as smaller triangles; opacity equals score with a visibility floor of 0.12. No PGD-to-mask ID correspondence is implied. The display change does not alter any benchmark number."
    )
    (out / "captions.txt").write_text(
        "\n\n".join(k + ": " + v for k, v in captions.items()) + "\n"
    )
    (out / "README.md").write_text(
        "# S13 colour figures, revision4\n\nFrozen selection/methods/numbers/video. Stage PNG/PDF unchanged. Galleries have larger row/footer spaces. See captions.txt for image-only IDs and PGD score-opacity display.\n"
    )
    manifest = {
        "revision": 4,
        "scene_list": plan["selected"],
        "selection_frozen": old.identity(frozen / "selection.json"),
        "methods_frozen": old.identity(frozen / "pipeline_choice.json"),
        "numbers_frozen": old.identity(frozen / "end_card.json"),
        "stage_unchanged": old.identity(frozen / "stage_pipeline.png"),
        "video_unchanged": previous["video_unchanged"],
        "bounds": bounds,
        "layout_inches": {
            "header": HEADER,
            "bev_height": BEV_HEIGHT,
            "between_rows": ROW_GAP,
            "last_axis_label_band": LABEL_BAND,
            "legend_band": LEGEND_BAND,
        },
        "pgd_display_only": {
            "score_strictly_above": PGD_THRESHOLD,
            "marker_size_pt": PGD_SIZE,
            "alpha": "max(0.12,min(1,score))",
            "no_image_mask_id_association": True,
        },
        "id_caption": ID_NOTE,
        "palette": previous["palette"],
        "bev_limits": previous["bev_limits"],
        "provenance": old.provenance(args),
        "inputs": [old.identity(p) for p in sorted(inputs)],
        "files": [old.identity(p) for p in sorted(out.iterdir()) if p.is_file()],
        "visual_review": "pending one view per final PNG on done_4 wake",
    }
    old.json_write(out / "manifest.json", manifest)
    print(
        "Rendered revision4",
        out,
        "PDF bytes",
        {k: v["bytes"] for k, v in bounds.items()},
    )


if __name__ == "__main__":
    main()
