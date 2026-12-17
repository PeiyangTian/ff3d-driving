"""Shared, CPU-only readers and drawing for the S13 qualitative tools."""
import argparse
import functools
import hashlib
import io
import json
import os
import subprocess
import sys
import types
from dataclasses import dataclass
from datetime import datetime
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

import cv2
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from PIL import Image

CODE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CODE / p) for p in ("datasets", "eval", "geometry")]
COLORS = {"car": "#0072B2", "pedestrian": "#D55E00"}
METHOD_COLORS = ("#CC3311", "#009988", "#AA4499", "#332288", "#997700")
MARKERS = ("o", "s", "^", "D", "v")
plt.rcParams.update({"font.size": 7, "axes.titlesize": 7, "axes.labelsize": 7,
                     "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7,
                     "pdf.fonttype": 42})


def activate(output_set):
    """Set the output root before importing the standard dataset reader (mini is the legacy root)."""
    if output_set == "mini":
        os.environ.pop("FF3D_OUTPUT_SET", None)
    else:
        if output_set in (".", "..") or "/" in output_set or "\\" in output_set:
            raise ValueError("set must be one directory name")
        os.environ["FF3D_OUTPUT_SET"] = output_set
    import nuscenes_io
    return nuscenes_io


@dataclass(frozen=True)
class Method:
    run: str
    key: str
    label: str
    output_set: str

    def root(self):
        root = Path(os.environ.get("FF3D_ROOT", CODE)) / "outputs"
        return root if self.output_set == "mini" else root / self.output_set

    def path(self, source, clip_id):
        return self.root() / "lifted" / source / self.run / f"{clip_id}.json"


def method_spec(text, output_set):
    """[set@]model/scale:key[=display label]; a missing key is recorded, never substituted."""
    spec, _, label = text.partition("=")
    run, sep, key = spec.rpartition(":")
    if not sep or not key or "/" not in run:
        raise argparse.ArgumentTypeError("Expected [set@]model/scale:key[=label]")
    if "@" in run:
        output_set, run = run.split("@", 1)
    if any(p in ("", ".", "..") for p in run.split("/")) or "\\" in run:
        raise argparse.ArgumentTypeError("Invalid method path")
    if "/" in output_set or "\\" in output_set or output_set in (".", ".."):
        raise argparse.ArgumentTypeError("Invalid method set")
    if ">" in key:
        pairs = [p.split(">") for p in key.split(",")]
        if any(len(p) != 2 or not all(p) for p in pairs) or len({p[0] for p in pairs}) != len(pairs):
            raise argparse.ArgumentTypeError("Class keys use car>center_extent,pedestrian>center_q")
    return Method(run, key, label or f"{run} [{key}]", output_set)


def add_arguments(ap):
    ap.add_argument("set", help="mini (legacy root), val, traincal, mini_tracks, ...")
    ap.add_argument("--mask-source", default="oracle_gt")
    ap.add_argument("--method", action="append", required=True, help="[set@]model/scale:key[=label]")
    ap.add_argument("--depth-method", help="same syntax; defaults to first method with a reconstruction")
    ap.add_argument("--depth-range", type=float, nargs=2, default=(2, 60), metavar=("MIN", "MAX"))
    ap.add_argument("--log-limit", type=float, default=float(np.log(2)), help="symmetric log(pred/LiDAR) limit")
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--overwrite", action="store_true")
    ap.add_argument("--smoke", action="store_true", help="label every output as a mini smoke check")
    ap.add_argument("--title-note", default="", help="visible scope/tier/availability note, fixed before image inspection")


def setup(args):
    data = activate(args.set)
    methods = [method_spec(x, args.set) for x in args.method]
    if len(methods) > len(METHOD_COLORS):
        raise ValueError(f"At most {len(METHOD_COLORS)} methods fit the figure legend")
    depth = method_spec(args.depth_method, args.set) if args.depth_method else next(
        (m for m in methods if (m.root() / "recon" / m.run.split("/")[0]).exists()), methods[0])
    if args.depth_range[0] >= args.depth_range[1] or args.log_limit <= 0:
        raise ValueError("Invalid color range")
    return data, methods, depth


def json_write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    tmp.replace(path)


def identity(path):
    p = Path(path)
    if not p.exists():
        return {"path": str(p), "exists": False}
    h = hashlib.sha256()
    with p.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return {"path": str(p.resolve()), "bytes": p.stat().st_size, "sha256": h.hexdigest()}


@functools.lru_cache(maxsize=1)
def scale_policy():
    """Pin the producer's tier policy instead of guessing from an older integration checkout."""
    project = Path(os.environ.get("FF3D_ROOT", CODE)).parent
    path = project / "wt/s2/geometry/scale_fusion.py"
    if not path.is_file():
        path = CODE / "geometry/scale_fusion.py"
    before = identity(path)
    # Compile directly so reading another stream's policy cannot create a __pycache__ there.
    module = types.ModuleType("s13_producer_scale_policy")
    module.__file__ = str(path)
    exec(compile(path.read_bytes(), str(path), "exec"), module.__dict__)  # noqa: S102 -- trusted local producer module
    if before != identity(path):
        raise RuntimeError("Producer scale policy changed while loading")
    return module, before


def is_free_scale(method, model):
    if method == "native":
        return model == "unidepth_v2"
    return scale_policy()[0].is_lidar_free(method)


def provenance(args, inputs=()):
    def git(*cmd):
        return subprocess.check_output(["git", "-C", str(CODE), *cmd], text=True).strip()
    packages = {}
    for name in ("numpy", "opencv-python", "matplotlib", "Pillow", "nuscenes-devkit", "pyquaternion",
                 "imageio-ffmpeg", "PyMuPDF"):
        try:
            packages[name] = version(name)
        except PackageNotFoundError:
            packages[name] = None
    return {"created": datetime.now().astimezone().isoformat(), "git_revision": git("rev-parse", "HEAD"),
                "dirty": bool(git("status", "--porcelain")), "seed": getattr(args, "seed", 543),
                "command": [sys.executable, *sys.argv], "config": {k: str(v) if isinstance(v, Path) else v
                                                         for k, v in vars(args).items()},
                "dependencies": packages, "precision": "CPU NumPy float64 geometry; stored depth dtype preserved",
                "image_order": "Pillow RGB; no inference in renderer", "smoke": getattr(args, "smoke", False),
                "inputs": [identity(p) for p in dict.fromkeys(map(str, inputs))],
                "weights": "No weights loaded by visualization; cache producer provenance is authoritative.",
                "coordinates": "reference camera-timestamp ego: x forward/up on plot, y left/left on plot; metres"}


def center_value(obj, key):
    """Resolve an explicit per-class selector without falling back to another centre estimate."""
    if ">" in key:
        mapping = dict(part.split(">", 1) for part in key.split(","))
        key = mapping.get(obj.get("label"), mapping.get("*"))
    return obj.get(key)


def valid_center(obj, key):
    c = center_value(obj, key)
    return c is not None and np.shape(c) == (3,) and np.isfinite(c).all()


def load_predictions(method, source, clip_id):
    p = method.path(source, clip_id)
    if not p.exists():
        return [], {"label": method.label, "file": str(p), "status": "missing_file", "missing_key": None}
    try:
        raw = json.loads(p.read_text())
    except (OSError, json.JSONDecodeError) as e:
        return [], {"label": method.label, "file": str(p), "status": "invalid_or_in_progress", "missing_key": None,
                    "error": str(e)}
    objects = raw.get("objects", [])
    selected = [o for o in objects if valid_center(o, method.key)]
    status = "no_scale" if raw.get("scale") is None else "ok"
    return selected, {"label": method.label, "file": str(p), "status": status, "objects": len(selected),
                          "missing_key": len(objects) - len(selected), "key": method.key}


def box_corners(g):
    w, length, _ = g["wlh"]
    a = g["yaw"]
    rot = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    corners = np.array([[length, w], [length, -w], [-length, -w], [-length, w], [length, w]]) / 2
    return corners @ rot.T + np.asarray(g["center"][:2])


def bev_xy(xyz):
    """Horizontal plot coordinate is -y, vertical is x: left in the image remains left in BEV."""
    p = np.asarray(xyz)
    return np.stack([-p[..., 1], p[..., 0]], axis=-1)


def in_footprint(points, g):
    delta = np.asarray(points)[:, :2] - np.asarray(g["center"][:2])
    a = g["yaw"]
    rot = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    local = delta @ rot
    return (np.abs(local[:, 0]) <= g["wlh"][1] / 2) & (np.abs(local[:, 1]) <= g["wlh"][0] / 2)


def project_ego(points, f):
    p = np.asarray(points)
    camera = (p - f["T_ego_sensor"][:3, 3]) @ f["T_ego_sensor"][:3, :3]
    uvz = camera @ f["K"].T
    return uvz[..., :2] / uvz[..., 2:3], camera


def read_gt(data, token):
    path = Path(data.CACHE) / "gt" / f"{token}.json"
    return json.loads(path.read_text()) if path.exists() else data._ground_truth(token)


def read_lidar(data, token):
    path = Path(data.CACHE) / "lidar" / f"{token}_1.npz"
    if path.exists():
        with np.load(path) as d:
            return d["uv"], d["xyz"]
    # Do not populate another stream's cache, including initial video frames without 8-frame context.
    return data._lidar_in_camera(token)


def load_clip(data, clip, source):
    from gt_filter import scored
    f = data.frame(clip["sample_data_tokens"][clip["ref_index"]])
    path = Path(data.OUT) / "masks" / source / f"{clip['clip_id']}.npz"
    masks = {}
    if path.exists():
        with np.load(path) as m:
            masks = {k: m[k] for k in m.files if k != "masks"}
            masks["masks"] = m["masks"][clip["ref_index"]]
    uv, xyz = read_lidar(data, f["token"])
    return {"clip": clip, "f": f, "image": Image.open(f["path"]).convert("RGB"), "masks": masks,
                "gt": scored(read_gt(data, f["token"])), "uv": uv, "xyz": xyz,
                "ego": data.cam_to_ego(f, xyz), "mask_path": path}


def associations(objects, gts, masks):
    """Oracle token association, otherwise class-compatible prompt/mask-box IoU >= .3 (score greedy)."""
    by_token = {g["ann_token"]: g for g in gts}
    out, used = {}, set()
    by_track = {int(t): i for i, t in enumerate(masks.get("track_ids", []))}
    for oi in sorted(range(len(objects)), key=lambda i: -objects[i].get("score", 1)):
        o = objects[oi]
        if o.get("gt_ann_token") in by_token:
            out[oi] = by_token[o["gt_ann_token"]]
            continue
        k = by_track.get(o.get("track_id"))
        if k is None:
            continue
        yy, xx = np.nonzero(masks["masks"][k])
        if not len(xx):
            continue
        b = np.array([xx.min(), yy.min(), xx.max() + 1, yy.max() + 1])
        best, best_iou = None, .3
        for g in gts:
            if g["ann_token"] in used or g["label"] != o["label"]:
                continue
            q = np.array(g["box2d"])
            inter = np.maximum(0, np.minimum(b[2:], q[2:]) - np.maximum(b[:2], q[:2])).prod()
            union = (b[2:] - b[:2]).prod() + (q[2:] - q[:2]).prod() - inter
            iou = inter / union if union else 0
            if iou > best_iou:
                best, best_iou = g, iou
        if best is not None:
            out[oi] = best
            used.add(best["ann_token"])
    return out


def draw_image(ax, item, objects=None, method=None, fontsize=7):
    ax.imshow(item["image"])
    masks = item["masks"]
    occupied = []
    # Place IDs in source-pixel coordinates with a physical font-size margin at the final page width.
    per_point = item["f"]["size"][0] / (ax.figure.get_figwidth() * ax.get_position().width * 72)
    for k, mk in enumerate(masks.get("masks", [])):
        color = COLORS.get(str(masks["labels"][k]), "#009988")
        if mk.any():
            ax.contour(mk, levels=[.5], colors=[color], linewidths=.6)
            yy, xx = np.nonzero(mk)
            label = str(int(masks["track_ids"][k]))
            width = fontsize * (len(label) * .65 + .7) * per_point
            height = fontsize * 1.5 * per_point
            anchor = (float(np.median(xx)), float(yy.min()))
            pos = anchor
            for dy in (0, -height, -2 * height, height):
                for dx in (0, -width, width, -2 * width, 2 * width):
                    x = np.clip(anchor[0] + dx, width / 2, item["f"]["size"][0] - width / 2)
                    y = np.clip(anchor[1] + dy, height, item["f"]["size"][1])
                    box = (x - width / 2, y - height, x + width / 2, y)
                    if all(box[2] < q[0] or box[0] > q[2] or box[3] < q[1] or box[1] > q[3] for q in occupied):
                        pos = (x, y)
                        break
                else:
                    continue
                break
            occupied.append((pos[0] - width / 2, pos[1] - height, pos[0] + width / 2, pos[1]))
            if np.linalg.norm(np.asarray(pos) - anchor) > 1:
                ax.plot([anchor[0], pos[0]], [anchor[1], pos[1]], color=color, lw=.5)
            ax.text(*pos, label,
                    color="white", fontsize=fontsize, ha="center", va="bottom",
                    bbox={"facecolor": color, "edgecolor": "none", "pad": .5})
    if objects is not None:
        assoc = associations(objects, item["gt"], masks)
        # A side list avoids covering distant, crowded objects with distance labels.
        lines = []
        for oi, o in enumerate(objects):
            pred = np.linalg.norm(np.asarray(center_value(o, method.key))[:2])
            g = assoc.get(oi)
            true = f"{g['range']:.1f}" if g else "?"
            lines.append(f"{o['track_id']}: {pred:.1f} / {true}")
        ax.text(.01, .98, "ID: predicted / true range (m)\n" + "\n".join(lines), transform=ax.transAxes,
                color="white", fontsize=fontsize, va="top", bbox={"facecolor": "black", "alpha": .7, "pad": 3})
    ax.set_xlim(0, item["f"]["size"][0])
    ax.set_ylim(item["f"]["size"][1], 0)
    ax.axis("off")


def draw_bev(ax, item, methods, source, trails=None):
    pts = item["ego"]
    keep = pts[:, 2] > .3
    p = bev_xy(pts[keep])
    ax.scatter(*p.T, s=.5, c=".8")
    for g in item["gt"]:
        c = bev_xy(box_corners(g))
        ax.plot(*c.T, color=COLORS[g["label"]], lw=.65)
        ax.plot(*bev_xy(g["center"]), "+", color=COLORS[g["label"]], ms=3, mew=.6)
    statuses = []
    for mi, m in enumerate(methods):
        objects, status = load_predictions(m, source, item["clip"]["clip_id"])
        status["outside_bev"] = sum(not (-22 <= -center_value(o, m.key)[1] <= 22 and -2 <= center_value(o, m.key)[0] <= 60) for o in objects)
        statuses.append(status)
        assoc = associations(objects, item["gt"], item["masks"])
        for oi, o in enumerate(objects):
            p = bev_xy(center_value(o, m.key))
            ax.plot(*p, MARKERS[mi], color=METHOD_COLORS[mi], ms=3, mfc="none", mew=.8)
            if oi in assoc:
                q = bev_xy(assoc[oi]["center"])
                ax.plot([p[0], q[0]], [p[1], q[1]], color=METHOD_COLORS[mi], lw=.45, alpha=.75)
        if trails:
            for p in trails.get(mi, []):
                q = bev_xy(p)
                ax.plot(*q.T, color=METHOD_COLORS[mi], lw=.8, alpha=.6)
        if status["outside_bev"]:
            ax.text(.02, .03 + .065 * mi, f"{mi + 1}: {status['outside_bev']} off view", color=METHOD_COLORS[mi],
                    transform=ax.transAxes, fontsize=7)
    ax.plot(0, 0, "k^", ms=4)
    ax.set(xlim=(-22, 22), ylim=(-2, 60), xlabel="-y (m); left is left", ylabel="x forward (m)")
    ax.set_aspect("equal")
    ax.set_xticks([-20, 0, 20])
    ax.set_yticks([0, 20, 40, 60])
    ax.grid(alpha=.2, lw=.4)
    unavailable = [str(i + 1) for i, s in enumerate(statuses)
                   if s["status"] != "ok" or (s.get("missing_key") and not s.get("objects"))]
    if unavailable:
        ax.text(.02, .98, "Missing: " + ",".join(unavailable), transform=ax.transAxes,
                va="top", fontsize=7, bbox={"facecolor": "white", "edgecolor": "none", "alpha": .85, "pad": 1})
    return statuses


def legend(methods):
    return [Line2D([], [], color=COLORS[k], lw=1, label=f"GT {k}") for k in COLORS] + [
        Line2D([], [], color=METHOD_COLORS[i], marker=MARKERS[i], mfc="none", lw=0, label=f"{i + 1}: {m.label}")
        for i, m in enumerate(methods)]


def depth_image(item, method, source):
    path = method.path(source, item["clip"]["clip_id"])
    recon = method.root() / "recon" / method.run.split("/")[0] / f"{item['clip']['clip_id']}.npz"
    if not path.exists() or not recon.exists():
        return None, [path, recon], "missing depth/scale file"
    top = json.loads(path.read_text())
    if top.get("scale") is None:
        return None, [path, recon], "scale unavailable"
    with np.load(recon) as r:
        depth = cv2.resize(r["depth"], item["f"]["size"], interpolation=cv2.INTER_NEAREST) * top["scale"]
    if top.get("depth_correction"):
        from depth_calib import correct
        depth = correct(depth, top["depth_correction"])
    return depth, [path, recon], None


def draw_row(fig, spec, item, methods, depth_method, args):
    axes = [fig.add_subplot(spec[i]) for i in range(4)]
    draw_image(axes[0], item)
    from check_coordinates import audit
    coordinates = audit(item)
    mask_note = (f"GT centres in masks: {coordinates['centers_inside']}/{coordinates['centers_tested']}"
                 if coordinates["centers_tested"] else "labels: mask track ID; GT link absent")
    axes[0].set_title("(a) RGB + mask outlines\n" + mask_note)
    depth, inputs, error = depth_image(item, depth_method, args.mask_source)
    metrics = {}
    if depth is None:
        for ax in axes[1:3]:
            ax.text(.5, .5, error, ha="center", va="center", transform=ax.transAxes)
            ax.axis("off")
    else:
        norm = matplotlib.colors.Normalize(*args.depth_range)
        im = axes[1].imshow(np.ma.masked_where(~np.isfinite(depth) | (depth <= 0), depth), cmap="viridis", norm=norm)
        uv, xyz = item["uv"], item["xyz"]
        axes[1].scatter(*uv.T, c=xyz[:, 2], s=.7, cmap="viridis", norm=norm, linewidths=0)
        fig.colorbar(im, ax=axes[1], orientation="horizontal", fraction=.075, pad=.04, label="z-depth (m)",
                     ticks=[args.depth_range[0], np.mean(args.depth_range), args.depth_range[1]])
        u, v = np.rint(uv).astype(int).T
        pred = depth[v, u]
        ok = np.isfinite(pred) & (pred > 0)
        ratio = np.log(pred[ok] / xyz[ok, 2])
        axes[2].imshow(item["image"], alpha=.28)
        sc = axes[2].scatter(*uv[ok].T, c=ratio, s=1.2, cmap="RdBu_r", vmin=-args.log_limit,
                             vmax=args.log_limit, linewidths=0)
        fig.colorbar(sc, ax=axes[2], orientation="horizontal", fraction=.075, pad=.04,
                     label="ln(pred / LiDAR)", ticks=[-args.log_limit, 0, args.log_limit], format="%.2f")
        metrics = {"lidar_points": int(ok.sum()), "abs_rel": float(np.mean(np.abs(np.exp(ratio) - 1))) if ok.any() else None,
                       "median_log_ratio": float(np.median(ratio)) if ok.any() else None}
        for ax in axes[1:3]:
            ax.set_xlim(0, item["f"]["size"][0])
            ax.set_ylim(item["f"]["size"][1], 0)
            ax.axis("off")
    axes[1].set_title("(b) Scaled model depth\nLiDAR dots: same colour range")
    axes[2].set_title("(c) Signed depth error\nred: too far; blue: too near")
    statuses = draw_bev(axes[3], item, methods, args.mask_source)
    axes[3].set_title("(d) BEV; forward is up")
    inputs += [item["mask_path"], item["f"]["path"]] + [m.path(args.mask_source, item["clip"]["clip_id"]) for m in methods]
    return {"clip_id": item["clip"]["clip_id"], "depth_method": depth_method.label, "methods": statuses,
                "metrics": metrics, "coordinate_audit": coordinates, "missing_masks": not bool(item["masks"])}, inputs


def save_figure(fig, stem):
    """Keep plot primitives as vectors and replace PDF raster payloads with quality-90 JPEGs."""
    import pymupdf
    stem = Path(stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(str(stem) + ".png", dpi=220, facecolor="white")
    pdf = io.BytesIO()
    fig.savefig(pdf, format="pdf", facecolor="white", dpi=220)
    doc = pymupdf.open(stream=pdf.getvalue(), filetype="pdf")
    seen = set()
    for page in doc:
        for img in page.get_images(full=True):
            xref = img[0]
            if xref in seen:
                continue
            seen.add(xref)
            pix = pymupdf.Pixmap(doc, xref)
            if pix.colorspace is None:
                continue
            if pix.alpha:
                pix = pymupdf.Pixmap(pix, 0)
            page.replace_image(xref, stream=pix.tobytes("jpeg", jpg_quality=90))
            if img[1]:
                # JPEG has no alpha. Keep matplotlib's lossless soft mask so faded/invalid pixels
                # composite exactly as in the PNG rather than becoming opaque in the report PDF.
                doc.xref_set_key(xref, "SMask", f"{img[1]} 0 R")
    doc.save(str(stem) + ".pdf", garbage=4, deflate=True)
    doc.close()
    plt.close(fig)
