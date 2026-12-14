"""Colour-only report revision from frozen final_v2 inputs; never renders or changes the video.

python viz/figures_v3.py --out "$FF3D_ROOT/outputs/s13_visuals/final_v3" [--smoke]
Four PDFs/PNGs and a manifest. PDF images use bounded JPEG compression; plot/text remain vectors.
"""

import argparse
import io
import json
import shutil
import textwrap
from pathlib import Path

import cv2
import matplotlib.pyplot as plt
import numpy as np
import presentation_v2 as v2
import pymupdf
from common import associations
from matplotlib.lines import Line2D
from PIL import Image

old = v2.old
MASK_COLORS = (
    "#0072B2",
    "#E69F00",
    "#009E73",
    "#D55E00",
    "#CC79A7",
    "#56B4E9",
    "#F0E442",
    "#000000",
)
PDF_LIMIT = 600000
FONT = 7.2


def style(method):
    if method.run.startswith("lidar_oracle/"):
        return v2.BLUE, "X", True
    if method.run.startswith("pgd/"):
        return "#009E73", "^", True
    if method.run.endswith("+kfs"):
        return v2.ORANGE, "s", True
    if method.key == "center_head":
        return v2.RED, "o", True
    if method.run.startswith("vggt/"):
        return "#B8860B", "P", True
    return v2.PURPLE, "D", False


def image_panel(ax, item):
    ax.imshow(item["image"])
    occupied = []
    pixels_per_point = item["f"]["size"][0] / (
        ax.figure.get_figwidth() * ax.get_position().width * 72
    )
    width = FONT * 1.9 * pixels_per_point
    height = FONT * 1.6 * pixels_per_point
    for mask, label, track in zip(
        item["masks"].get("masks", []),
        item["masks"].get("labels", []),
        item["masks"].get("track_ids", []),
    ):
        if str(label) not in ("car", "pedestrian") or not mask.any():
            continue
        color = MASK_COLORS[int(track) % len(MASK_COLORS)]
        contours, _ = cv2.findContours(
            mask.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
        )
        for contour in contours:
            xy = contour[:, 0]
            ax.plot(*xy.T, color="white", lw=1.6)
            ax.plot(*xy.T, color=color, lw=0.85, ls="-" if label == "car" else "--")
        yy, xx = np.nonzero(mask)
        anchor = np.array([float(np.median(xx)), float(yy.min())])
        position = anchor.copy()
        for dy in (0, -height, -2 * height, height):
            for dx in (0, -width, width, -2 * width, 2 * width):
                x = np.clip(anchor[0] + dx, width / 2, item["f"]["size"][0] - width / 2)
                y = np.clip(anchor[1] + dy, height, item["f"]["size"][1])
                box = (x - width / 2, y - height, x + width / 2, y)
                if all(
                    box[2] < q[0] or box[0] > q[2] or box[3] < q[1] or box[1] > q[3]
                    for q in occupied
                ):
                    position = np.array([x, y])
                    break
            else:
                continue
            break
        occupied.append(
            (
                position[0] - width / 2,
                position[1] - height,
                position[0] + width / 2,
                position[1],
            )
        )
        if np.linalg.norm(position - anchor) > 1:
            ax.plot(
                [position[0], anchor[0]], [position[1], anchor[1]], color=color, lw=0.5
            )
        ax.text(
            *position,
            str(int(track)),
            ha="center",
            va="bottom",
            fontsize=FONT,
            color="black" if color in ("#E69F00", "#F0E442", "#56B4E9") else "white",
            bbox={
                "facecolor": color,
                "edgecolor": "white",
                "linewidth": 0.3,
                "pad": 0.6,
            },
        )
    ax.set(xlim=(0, item["f"]["size"][0]), ylim=(item["f"]["size"][1], 0))
    ax.axis("off")


def handles(methods):
    result = [
        Line2D(
            [],
            [],
            color=v2.GREEN,
            lw=1.2,
            label="Scored ground truth: cars solid, pedestrians dashed",
        ),
        Line2D(
            [], [], color=".75", lw=1.1, label="Other annotated cars and pedestrians"
        ),
        Line2D(
            [],
            [],
            color=v2.BLUE,
            marker=".",
            lw=0,
            label="LiDAR points in the mask (LiDAR)",
        ),
    ]
    for method, _ in methods:
        color, marker, filled = style(method)
        result.append(
            Line2D(
                [],
                [],
                color=color,
                marker=marker,
                lw=0,
                mfc=color if filled else "none",
                label=method.label,
            )
        )
    return result


def bev(ax, item, methods, inputs):
    scored = {g["ann_token"] for g in item["gt"]}
    for g in item["all_gt"]:
        if g["label"] not in ("car", "pedestrian"):
            continue
        ax.plot(
            *old.bev_xy(old.box_corners(g)).T,
            color=v2.GREEN if g["ann_token"] in scored else ".78",
            lw=1.2,
            ls="-" if g["label"] == "car" else "--",
            zorder=2,
        )
    for _, points, _ in v2.lidar_clusters(item):
        ax.scatter(*old.bev_xy(points).T, c=v2.BLUE, s=1.6, alpha=0.65, zorder=1)
    for method, source in methods:
        objs, _ = old.objects(method, source, item["clip"]["clip_id"])
        inputs.add(method.path(source, item["clip"]["clip_id"]))
        links = associations(objs, item["gt"], item["masks"])
        color, marker, filled = style(method)
        for i, obj in enumerate(objs):
            xy = old.bev_xy(old.center_value(obj, method.key))
            if i in links:
                q = old.bev_xy(links[i]["center"])
                ax.plot([xy[0], q[0]], [xy[1], q[1]], color=".65", lw=0.5, zorder=2)
            ax.plot(
                *xy,
                marker,
                color=color,
                mfc=color if filled else "none",
                ms=4.7,
                mew=0.9,
                zorder=4,
            )
    ax.set(
        xlim=(-30, 30), ylim=(0, 60), xlabel="Left / right (m)", ylabel="Forward (m)"
    )
    ax.set_aspect("equal", adjustable="box")
    ax.set_xticks([-30, 0, 30])
    ax.set_yticks([0, 20, 40, 60])
    ax.tick_params(labelsize=FONT)
    ax.grid(alpha=0.2, lw=0.5)
    ax.plot(0, 0.5, "k^", ms=4)


def pack_pdf(path):
    if path.stat().st_size > PDF_LIMIT:
        doc = pymupdf.open(path)
        seen = set()
        for page in doc:
            for img in page.get_images(full=True):
                if img[0] in seen:
                    continue
                seen.add(img[0])
                pix = pymupdf.Pixmap(doc, img[0])
                if pix.colorspace is None:
                    continue
                if pix.alpha:
                    pix = pymupdf.Pixmap(pix, 0)
                page.replace_image(img[0], stream=pix.tobytes("jpeg", jpg_quality=60))
                if img[1]:
                    doc.xref_set_key(img[0], "SMask", f"{img[1]} 0 R")
        temp = path.with_suffix(".compact.pdf")
        doc.save(temp, garbage=4, deflate=True)
        doc.close()
        temp.replace(path)
    with pymupdf.open(path) as doc:
        fonts = [
            s["size"]
            for p in doc
            for b in p.get_text("dict")["blocks"]
            if b["type"] == 0
            for line in b["lines"]
            for s in line["spans"]
            if s["text"].strip()
        ]
        if (
            path.stat().st_size > PDF_LIMIT
            or min(fonts) < 7 - 1e-3
            or any(abs(p.rect.width - 468) > 1e-3 for p in doc)
        ):
            raise ValueError(
                f"PDF delivery bounds failed: {path}, {path.stat().st_size} bytes, min font {min(fonts)}"
            )
        return {
            "bytes": path.stat().st_size,
            "pages": len(doc),
            "minimum_font_pt": min(fonts),
            "width_pt": 468.0,
        }


def export(fig, stem, png=True):
    if png:
        fig.savefig(str(stem) + ".png", dpi=220, facecolor="white")
    buffer = io.BytesIO()
    fig.savefig(buffer, format="pdf", dpi=140, facecolor="white")
    plt.close(fig)
    doc = pymupdf.open(stream=buffer.getvalue(), filetype="pdf")
    seen = set()
    for page in doc:
        for img in page.get_images(full=True):
            if img[0] in seen:
                continue
            seen.add(img[0])
            pix = pymupdf.Pixmap(doc, img[0])
            if pix.colorspace is None:
                continue
            if pix.alpha:
                pix = pymupdf.Pixmap(pix, 0)
            page.replace_image(img[0], stream=pix.tobytes("jpeg", jpg_quality=82))
            if img[1]:
                doc.xref_set_key(img[0], "SMask", f"{img[1]} 0 R")
    path = Path(str(stem) + ".pdf")
    doc.save(path, garbage=4, deflate=True)
    doc.close()
    return pack_pdf(path)


def stage(data, clip, cfg, out, inputs, title):
    item = v2.get_item(data, clip, "oracle_gt", inputs)
    methods = [(cfg[k], "oracle_gt") for k in ("ceiling", "zero", "free", "head")]
    fig = plt.figure(figsize=(6.5, 5.5))
    image_ax = fig.add_axes([0.025, 3.4 / 5.5, 0.38, 0.38 * 6.5 * 9 / 16 / 5.5])
    image_panel(image_ax, item)
    image_ax.set_title("(a) Image + object-ID mask outlines", fontsize=FONT)
    depth_ax = fig.add_axes([0.025, 1.75 / 5.5, 0.38, 0.38 * 6.5 * 9 / 16 / 5.5])
    depth, paths, error = old.depth_image(item, cfg["free"], "oracle_gt")
    inputs.update(paths)
    if depth is None:
        raise ValueError(error)
    im = depth_ax.imshow(np.ma.masked_invalid(depth), cmap="viridis", vmin=2, vmax=60)
    depth_ax.axis("off")
    depth_ax.set_title("(b) UniDepth V2 z-depth", fontsize=FONT)
    bar = fig.add_axes([0.025, 1.50 / 5.5, 0.38, 0.06 / 5.5])
    fig.colorbar(im, cax=bar, orientation="horizontal", ticks=[2, 30, 60])
    bar.set_title("Camera z-depth (m)", fontsize=FONT, pad=3)
    ax = fig.add_axes([0.49, 1.75 / 5.5, 0.47, 0.47 * 6.5 / 5.5])
    bev(ax, item, methods, inputs)
    ax.set_title("(c) Lifted points + object centres", fontsize=FONT)
    fig.suptitle(title + " | forward up, left left", fontsize=8.5, y=0.985)
    fig.legend(
        handles=handles(methods),
        loc="lower center",
        frameon=False,
        ncol=1,
        fontsize=FONT,
        bbox_to_anchor=(0.5, 0.025),
    )
    return export(fig, out / "stage_pipeline")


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
    fig_height = len(ids) * 2.45 + 1.5
    fig = plt.figure(figsize=(6.5, fig_height))
    for i, cid in enumerate(ids):
        item = v2.get_item(
            data, clips[cid], "gdino2_sam2" if detector else "oracle_gt", inputs
        )
        top = fig_height - 0.65 - i * 2.45
        photo_height = 0.43 * 6.5 * 9 / 16
        image_ax = fig.add_axes(
            [0.025, (top - photo_height) / fig_height, 0.43, photo_height / fig_height]
        )
        image_panel(image_ax, item)
        title = v2.scene_title(clips[cid]["scene"], conditions[clips[cid]["scene"]])
        note = "Grounding DINO + SAM 2 masks" if detector else notes.get(cid, "")
        image_ax.set_title(
            title + "\n" + textwrap.fill(note, 59), loc="left", fontsize=FONT
        )
        ax = fig.add_axes([0.565, (top - 2.10) / fig_height, 0.41, 2.10 / fig_height])
        bev(ax, item, methods, inputs)
        ax.set_title("Bird's-eye view" if i == 0 else "", fontsize=FONT)
    fig.legend(
        handles=handles(methods),
        loc="lower center",
        ncol=1,
        frameon=False,
        fontsize=FONT,
        bbox_to_anchor=(0.5, 0.025),
    )
    return export(fig, out / stem, png)


def appendix_png(pdf, path):
    pages = []
    with pymupdf.open(pdf) as doc:
        for page in doc:
            pix = page.get_pixmap(
                matrix=pymupdf.Matrix(180 / 72, 180 / 72), alpha=False
            )
            pages.append(Image.frombytes("RGB", [pix.width, pix.height], pix.samples))
    canvas = Image.new(
        "RGB", (max(p.width for p in pages), sum(p.height for p in pages)), "white"
    )
    y = 0
    for page in pages:
        canvas.paste(page, (0, y))
        y += page.height
    canvas.save(path)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    if (out / "manifest.json").exists():
        print("skip completed colour figures", out)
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
    frozen = old.P / "root/outputs/s13_visuals/final_v2"
    for name in ("selection.json", "pipeline_choice.json", "end_card.json"):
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
    bounds = {}
    clip = clips[plan["stage_clip"]]
    bounds["stage_pipeline"] = stage(
        data,
        clip,
        cfg,
        out,
        inputs,
        v2.scene_title(clip["scene"], conditions[clip["scene"]]),
    )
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
    page_dir = out / "pages"
    page_dir.mkdir(exist_ok=True)
    combined = pymupdf.open()
    for start in range(0, len(appendix), 2):
        stem = f"appendix_{start // 2 + 1:02d}"
        gallery(
            data,
            appendix[start : start + 2],
            clips,
            cfg,
            page_dir,
            stem,
            notes,
            inputs,
            conditions,
            png=False,
        )
        with pymupdf.open(page_dir / (stem + ".pdf")) as doc:
            combined.insert_pdf(doc)
    combined.save(out / "gallery_appendix.pdf", garbage=4, deflate=True)
    combined.close()
    bounds["gallery_appendix"] = pack_pdf(out / "gallery_appendix.pdf")
    appendix_png(out / "gallery_appendix.pdf", out / "gallery_appendix.png")
    manifest = {
        "revision": 3,
        "scene_list": plan["selected"],
        "selection_frozen": old.identity(frozen / "selection.json"),
        "methods_frozen": old.identity(frozen / "pipeline_choice.json"),
        "numbers_frozen": old.identity(frozen / "end_card.json"),
        "video_unchanged": old.identity(frozen / "demo.mp4"),
        "bounds": bounds,
        "palette": {
            "ground_truth": v2.GREEN,
            "LiDAR": v2.BLUE,
            "geometric": v2.PURPLE,
            "head": v2.RED,
            "VGGT": "#B8860B",
            "PGD": "#009E73",
            "mask_ids": MASK_COLORS,
        },
        "bev_limits": {
            "lateral_m": [-30, 30],
            "forward_m": [0, 60],
            "equal_metre_scale": True,
        },
        "pdf_images": "140dpi JPEG82, bounded JPEG60 fallback; text/plots vector; <=600000 bytes each",
        "provenance": old.provenance(args),
        "inputs": [old.identity(p) for p in sorted(inputs)],
        "files": [old.identity(p) for p in sorted(out.iterdir()) if p.is_file()],
        "visual_review": "pending; look at each of the four final PNGs once on done_3 wake",
    }
    old.json_write(out / "manifest.json", manifest)
    print(
        "Rendered four colour figures",
        out,
        "PDF bytes",
        {k: v["bytes"] for k, v in bounds.items()},
    )


if __name__ == "__main__":
    main()
