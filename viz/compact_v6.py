"""Compact Metric3D final-pipeline figures, using frozen frames and cached predictions.

python viz/compact_v6.py --predictions /own/cached_predictions.json --out /own/final_v6
No model application, training, frame selection, or video changes occur here.
"""

import argparse
import io
import json
from pathlib import Path

import cv2
import matplotlib.patheffects as effects
import matplotlib.pyplot as plt
import numpy as np
import pymupdf
from matplotlib.lines import Line2D

from common import (
    activate, bev_xy, box_corners, json_write, load_clip, provenance,
)
FONT = 7.2

WIDTH = 165 / 25.4
BLUE = "#0072B2"
GREEN = "#175D2F"
GREY = "#444444"
CLIPS = (
    "scene-0519_CAM_FRONT_032",
    "scene-0911_CAM_FRONT_008",
    "scene-1061_CAM_FRONT_020",
)
SOURCE = "gdino2_sam2"
OUTPUT_SET = "s10_m16_015_val"


def image_panel(ax, item, numbered=True):
    """Thin mask outlines and unobtrusive source IDs at the actual print font size."""
    ax.imshow(item["image"])
    w, h = item["f"]["size"]
    scale = w / (ax.figure.get_figwidth() * ax.get_position().width * 72)
    occupied = []
    for mask, label, track in zip(item["masks"]["masks"], item["masks"]["labels"], item["masks"]["track_ids"]):
        if str(label) not in ("car", "pedestrian") or not mask.any():
            continue
        contours, _ = cv2.findContours(mask.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        for contour in contours:
            xy = contour[:, 0]
            ax.plot(*xy.T, color="white", lw=.9)
            ax.plot(*xy.T, color=BLUE, lw=.48)
        if not numbered:
            continue
        v, u = np.nonzero(mask)
        anchor = np.array([float(np.median(u)), float(v.min())])
        text = str(int(track))
        tw, th = FONT * (.56 * len(text) + .2) * scale, FONT * 1.1 * scale
        position = anchor.copy()
        for dy in (0, -th, -2 * th, th, -3 * th):
            for dx in (0, -tw, tw, -2 * tw, 2 * tw):
                x = np.clip(anchor[0] + dx, tw/2, w-tw/2)
                y = np.clip(anchor[1] + dy, th, h)
                box = (x-tw/2, y-th, x+tw/2, y)
                if all(box[2] < q[0] or box[0] > q[2] or box[3] < q[1] or box[1] > q[3] for q in occupied):
                    position = np.array([x, y])
                    break
            else:
                continue
            break
        occupied.append((position[0]-tw/2, position[1]-th, position[0]+tw/2, position[1]))
        if np.linalg.norm(position-anchor) > 1:
            ax.plot([anchor[0], position[0]], [anchor[1], position[1]], color="white", lw=.7)
            ax.plot([anchor[0], position[0]], [anchor[1], position[1]], color=BLUE, lw=.35)
        ax.text(*position, text, ha="center", va="bottom", fontsize=FONT, color="black",
                path_effects=[effects.withStroke(linewidth=1.1, foreground="white")])
    ax.set(xlim=(0, w), ylim=(h, 0))
    ax.axis("off")


def surface_points(mask, depth, intrinsics, camera_to_ego, limit=1200):
    """Deterministic row-major uniform subsample of valid camera z-depth pixels."""
    v, u = np.nonzero(mask & np.isfinite(depth) & (depth > 0))
    take = np.arange(len(v)) if len(v) <= limit else np.linspace(0, len(v) - 1, limit).astype(int)
    u, v = u[take], v[take]
    z = depth[v, u]
    rays = np.stack([u, v, np.ones(len(u))], axis=1) @ np.linalg.inv(intrinsics).T
    camera = rays * z[:, None]
    return camera @ camera_to_ego[:3, :3].T + camera_to_ego[:3, 3]


def axis(fig, x, y, w, h):
    return fig.add_axes([x / WIDTH, y / fig.get_figheight(), w / WIDTH, h / fig.get_figheight()])


def bev(ax, item, predictions, pgd=(), surfaces=None, ylabel=True, anchors=False):
    if surfaces:
        for points in surfaces:
            xy = bev_xy(points)
            ax.scatter(*xy.T, s=.7, c=BLUE, alpha=.25, linewidths=0, zorder=2)
    # PGD's independent proposal IDs are never joined to the mask IDs.
    for obj in pgd:
        score = float(obj.get("score", 0))
        if obj.get("label") in ("car", "pedestrian") and score > .01:
            x, y = bev_xy(obj["center"])
            ax.plot(x, y, "^", color=GREY, ms=2.7, mew=0, alpha=max(.12, min(1, score)), zorder=3)
    for obj in predictions:
        if obj.get("eligible", True):
            x, y = bev_xy(obj["center"])
            if anchors and "anchor" in obj:
                a = bev_xy(obj["anchor"])
                ax.plot([a[0], x], [a[1], y], color=BLUE, lw=.45, alpha=.6, zorder=3)
                ax.plot(*a, "D", color=BLUE, ms=3.6, mfc="white", mew=.7, zorder=4)
            ax.plot(x, y, "o", color=BLUE, ms=3.7, mec="white", mew=.35, zorder=5)
    for gt in item["gt"]:
        xy = bev_xy(box_corners(gt))
        ax.plot(*xy.T, color=GREEN, lw=.9, ls="-" if gt["label"] == "car" else "--", zorder=6)
    ax.set(xlim=(-30, 30), ylim=(0, 60), xticks=[-30, 0, 30], yticks=[0, 30, 60])
    ax.set_xlabel("Lateral (m)", fontsize=FONT, labelpad=.4)
    if ylabel:
        ax.set_ylabel("Forward (m)", fontsize=FONT, labelpad=.5)
    ax.tick_params(labelsize=FONT, length=2, width=.5, pad=1)
    ax.grid(alpha=.16, lw=.4)
    ax.set_axisbelow(True)
    for spine in ax.spines.values():
        spine.set_linewidth(.5)


def short_legend(fig, gallery=False):
    handles = [Line2D([], [], color=GREEN, lw=1, label="Ground-truth box")]
    if not gallery:
        handles.append(Line2D([], [], color=BLUE, marker=".", lw=0, ms=3, alpha=.4, label="Surface points"))
        handles.append(Line2D([], [], color=BLUE, marker="D", lw=0, ms=3.6, mfc="white", mew=.7, label="Anchor"))
    handles.append(Line2D([], [], color=BLUE, marker="o", lw=0, ms=3.7,
                          label="Our centre" if gallery else "Lifted centre"))
    if gallery:
        handles.append(Line2D([], [], color=GREY, marker="^", lw=0, ms=3,
                              label="PGD (score > 0.01; opacity = score)"))
    return fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(.5, -.002),
                      ncol=len(handles), frameon=False, fontsize=FONT, handletextpad=.4,
                      columnspacing=1.15, borderpad=0, borderaxespad=0)


def export(fig, path, max_height_cm):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    # Reserve enough space for every tick/label/legend instead of cropping and changing print scale.
    bounds = [a.get_tightbbox(renderer) for a in fig.axes]
    bounds += [x.get_window_extent(renderer) for x in fig.legends]
    for b in bounds:
        if b.x0 < -1 or b.y0 < -1 or b.x1 > fig.bbox.width + 1 or b.y1 > fig.bbox.height + 1:
            raise ValueError(f"Clipped figure artist in {path.name}: {b.bounds}")
    for legend in fig.legends:
        top = legend.get_window_extent(renderer).y1
        for ax in fig.axes:
            if ax.get_xlabel() and ax.xaxis.label.get_window_extent(renderer).y0 < top + 2:
                raise ValueError(f"Legend touches axis label in {path.name}")
    fig.savefig(path.with_suffix(".png"), dpi=240, facecolor="white")
    buffer = io.BytesIO()
    fig.savefig(buffer, format="pdf", dpi=180, facecolor="white")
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
            page.replace_image(img[0], stream=pix.tobytes("jpeg", jpg_quality=86))
            if img[1]:
                doc.xref_set_key(img[0], "SMask", f"{img[1]} 0 R")
    pdf = path.with_suffix(".pdf")
    doc.save(pdf, garbage=4, deflate=True)
    doc.close()
    with pymupdf.open(pdf) as d:
        p = d[0]
        fonts = [s["size"] for b in p.get_text("dict")["blocks"] if "lines" in b
                 for line in b["lines"] for s in line["spans"]]
        assert abs(p.rect.width - WIDTH * 72) < .001
        assert p.rect.height <= max_height_cm / 2.54 * 72 + .001
        assert fonts and min(fonts) >= 7 - .001
        return dict(width_cm=16.5, height_cm=p.rect.height / 72 * 2.54,
                    minimum_font_pt=min(fonts), pdf_bytes=pdf.stat().st_size)


def stage(item, predictions, depth, out):
    fig = plt.figure(figsize=(WIDTH, 2.15))
    # Full camera fields of view retain their native aspect; the square BEV is larger in height.
    ia = axis(fig, .015, .59, 2.11, 2.11 * 9 / 16)
    da = axis(fig, 2.21, .59, 2.11, 2.11 * 9 / 16)
    ba = axis(fig, 4.76, .40, 1.57, 1.57)
    image_panel(ia, item)
    ia.set_title("(a) Image + masks", fontsize=FONT, pad=3)
    im = da.imshow(np.ma.masked_invalid(depth), cmap="viridis", vmin=0, vmax=60)
    da.axis("off")
    da.set_title("(b) Metric3D v2 depth", fontsize=FONT, pad=3)
    ca = axis(fig, 2.23, .47, 2.07, .045)
    fig.colorbar(im, cax=ca, orientation="horizontal", ticks=[0, 30, 60])
    ca.tick_params(labelsize=FONT, length=1.5, pad=1)
    ca.set_xlabel("Depth (m)", fontsize=FONT, labelpad=.3)
    ca.spines[:].set_linewidth(.4)
    surfaces = [surface_points(m, depth, item["f"]["K"], item["f"]["T_ego_sensor"])
                for m, label in zip(item["masks"]["masks"], item["masks"]["labels"])
                if str(label) in ("car", "pedestrian")]
    bev(ba, item, predictions, surfaces=surfaces, anchors=True)
    ba.set_aspect("equal")
    ba.set_title("(c) Lifted centres", fontsize=FONT, pad=3)
    short_legend(fig)
    result = export(fig, out / "stage_pipeline", 5.5)
    result["surface_points_per_mask"] = [len(p) for p in surfaces]
    return result


def gallery(items, predictions, pgd, out):
    fig = plt.figure(figsize=(WIDTH, 2.74))
    starts = [.29, 2.44, 4.59]
    for col, (item, title, x) in enumerate(zip(items, ("Day", "Rain", "Night"), starts)):
        ia = axis(fig, x - .21, 1.435, 2.075, 2.075 * 9 / 16)
        ba = axis(fig, x, .39, 1.80, .91)
        image_panel(ia, item, numbered=False)
        ia.set_title(title, fontsize=FONT, pad=2)
        cid = item["clip"]["clip_id"]
        bev(ba, item, predictions[cid], pgd=pgd[cid], ylabel=col == 0)
        # Compact two-row layout: identical limits/ticks, with a shared forward-axis label.
    short_legend(fig, gallery=True)
    return export(fig, out / "gallery_main", 7)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--predictions", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--smoke", action="store_true", help="Allow missing centres for layout checks only")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    data = activate("val")
    root = Path(data.OUT).parent
    clips_path = Path(data.OUT) / "clips.json"
    clips = {c["clip_id"]: c for c in json.loads(clips_path.read_text())}
    loaded = json.loads(args.predictions.read_text())
    assert loaded.get("schema") == 2
    assert loaded["box_threshold"] == .15 and loaded["training_scenes"] == 150
    predictions = loaded["predictions"]
    if not args.smoke and any(not predictions.get(cid) for cid in CLIPS):
        raise ValueError("Final rendering requires cached head centres for all three fixed frames")
    if not args.smoke and not loaded.get("control", {}).get("passed"):
        raise ValueError("Final rendering requires passed cached score/error reproduction controls")
    inputs = [args.predictions, clips_path]
    items, pgd = [], {}
    for cid in CLIPS:
        data.OUT = str(root / OUTPUT_SET)
        item = load_clip(data, clips[cid], SOURCE)
        items.append(item)
        inputs += [item["mask_path"], item["f"]["path"]]
        path = root / f"val/lifted/det3d/pgd/native/{cid}.json"
        pgd[cid] = json.loads(path.read_text())["objects"]
        inputs.append(path)
    oracle = loaded["oracle"]
    data.OUT = str(root / oracle["output_set"])
    stage_item = load_clip(data, clips[CLIPS[0]], oracle["source"])
    inputs.append(stage_item["mask_path"])
    depth_path = root / OUTPUT_SET / "recon/metric3d_v2" / f"{CLIPS[0]}.npz"
    with np.load(depth_path) as d:
        depth = d["depth"]
        metadata = json.loads(str(d["metadata_json"]))
    assert metadata["depth_type"] == "z" and depth.shape == stage_item["masks"]["masks"].shape[1:]
    inputs.append(depth_path)
    weights_path = root.parent.parent / "runs/s16/weights/metric3d_v2/selected.json"
    weights = json.loads(weights_path.read_text())
    inputs.append(weights_path)
    plt.rcParams.update({"font.size": FONT, "pdf.fonttype": 42})
    figures = {"stage_pipeline": stage(stage_item, oracle["predictions"], depth, args.out),
               "gallery_main": gallery(items, predictions, pgd, args.out)}
    captions = (
        "Figure A (fig:stages). Intermediate outputs of the final LiDAR-free pipeline on the fixed "
        "nuScenes validation frame from Scene 0519 (day): SAM 2 oracle-mask outlines (prompted by projected ground-truth boxes) "
        "and mask IDs; frozen Metric3D v2 camera z-depth in metres; unprojected mask surface points, "
        "the surface anchors (open diamonds), the lifting-head centres (filled circles), and scored ground-truth boxes "
        "in the camera-timestamp ego frame. Each anchor lies on the mask bounding-box centre-column ray at the robust "
        "median surface z-depth; a thin blue segment joins it to its lifted centre. The frozen oracle-mask head uses "
        "a 150-scene training budget and is applied without refitting. Depth colours saturate at 60 m. "
        "Surface points are uniformly subsampled in row-major pixel order to at most 1,200 per mask "
        "for display. Ground-truth cars are solid and pedestrians dashed. IDs refer to the image only. "
        "No LiDAR points are displayed. The bird-eye panel has equal metre scale, forward up.\n\n"
        "Figure B (fig:gallery). End-to-end qualitative results on the unchanged validation frames "
        "from Scenes 0519 (day), 0911 (rain), and 1061 (night). Top: Grounding DINO + SAM 2 masks "
        "at box threshold 0.15. Bottom: scored ground-truth boxes (dark green), final frozen "
        "Metric3D v2 + lifting head + confidence head centres (blue; 150 training scenes), and PGD "
        "centres (dark grey triangles, all outputs with score > 0.01, opacity proportional to score "
        "with a 0.12 visibility floor). No confidence cutoff or additional validation selection is "
        "introduced; the final pipeline's class-range validity rules are retained. The fixed examples "
        "are a partial qualitative list of three clips from three scenes, not a performance estimate. "
        "All panels use lateral -30 to 30 m and forward 0 to 60 m; gallery axes use a compact display "
        "aspect. Gallery mask IDs are omitted for readability; PGD proposal IDs are independent. Both estimated "
        "pipelines are LiDAR-free at test time; our head can use CAN-bus vehicle speed.\n"
    )
    (args.out / "captions.txt").write_text(("LAYOUT SMOKE ONLY; head predictions omitted.\n\n" if args.smoke else "") + captions)
    manifest = provenance(args, inputs)
    manifest.update(revision=6, split="val, fixed qualitative partial list", scene_count=3, clip_count=3,
                    fixed_frames=list(CLIPS), models=loaded.get("provenance"), figures=figures,
                    depth_weights={k: weights[k] for k in ("hub_id", "filename", "revision", "sha256", "bytes")},
                    depth_metadata=metadata, selection="Revision 4 frames unchanged; Day/Rain/Night order requested in revision 6",
                    controls=loaded.get("control"), stage_mask_source="oracle_gt", gallery_mask_source=SOURCE,
                    video="Revision 5 unchanged; not read or written", tiers={"ours": "LiDAR-free", "PGD": "LiDAR-free"})
    json_write(args.out / "manifest.json", manifest)
    print(json.dumps(figures, indent=2))


if __name__ == "__main__":
    main()
