"""Correct the video cards from pinned S10 tables while preserving its decoded scene frames.

python viz/video_v5.py --out "$FF3D_ROOT/outputs/s13_visuals/final_v5" [--smoke]
No reconstruction, scoring, prediction or scene selection runs. Only cards and the legend wording
change; all source body frames, repeats, counters and plotted predictions remain in the same order.
"""

import argparse
import hashlib
import json
import re
import shutil
import subprocess
from dataclasses import replace
from pathlib import Path

import imageio_ffmpeg
import matplotlib.pyplot as plt
import numpy as np
import presentation_v2 as v2

old = v2.old
PIN = "8614201"
PREFIX = "docs/results/s10/budget/"
JSON_NAMES = (
    "M_stage_A.json",
    "F_fair_detector.json",
    "G_confidence_head.json",
    "M_H_threshold_precision_recall.json",
)
DOC_NAMES = ("M_metric3d_backbone.md", "F_fair_detector.md")
FPS = 12
OLD_TITLE_FRAMES = 4 * FPS
NEW_TITLE_FRAMES = 6 * FPS
NEW_END_FRAMES = 20 * FPS
LEGEND_TOP = 938


def one(rows, **keys):
    chosen = [r for r in rows if all(r.get(k) == v for k, v in keys.items())]
    if len(chosen) != 1:
        raise ValueError(
            f"Expected one pinned source row for {keys}; found {len(chosen)}"
        )
    return chosen[0]


def cell(stats, n):
    return {"value": stats["value"], "low": stats["low"], "high": stats["high"], "n": n}


def assemble(stage, fair, confidence, metric, scenes, clips):
    """Use conditional R1 recall for the single PGD output, and AP2 for end-to-end rows."""
    classes = ("car", "pedestrian")
    budget = confidence["choices"]["150"]["selected_scenes"]
    score_choice = confidence["choices"]["150"]["chosen"]
    given = []
    for method, label in (
        ("Metric3D_primary150", "Frozen Metric3D v2 + lifting head"),
        ("head150", "Frozen UniDepth V2 + lifting head"),
    ):
        values = {}
        for c in classes:
            r = one(stage["summary"], method=method, label=c, range="all")
            values[c] = cell(r["stats"]["R@2"], r["n"])
        given.append(
            {"label": label + f"\n{budget} training scenes", "classes": values}
        )
    given.append(
        {
            "label": "PGD best single output per object\nHighest-score centre inside the mask",
            "classes": {
                c: cell(
                    (r := one(fair["F1"], method="pgd_R1", label=c, range="all"))[
                        "metrics"
                    ]["R@2"],
                    r["n"],
                )
                for c in classes
            },
        }
    )
    end_to_end = [
        {
            "label": f"Metric3D v2 pipeline ({budget} scenes)\nBox threshold fixed on training",
            "classes": {
                c: cell(
                    metric["metrics"]["Metric3D_150"][c]["AP2"],
                    metric["metrics"]["Metric3D_150"][c]["n_gt"],
                )
                for c in classes
            },
        },
        {
            "label": "UniDepth V2 pipeline\nWith confidence head",
            "classes": {
                c: cell(
                    confidence["metrics"][f"150/{score_choice}"][c]["AP2"],
                    one(fair["F2"], method="pipeline", label=c)["n_gt"],
                )
                for c in classes
            },
        },
    ]
    for method, label in (("pgd", "PGD"), ("fcos3d", "FCOS3D")):
        end_to_end.append(
            {
                "label": label,
                "classes": {
                    c: cell(
                        (r := one(fair["F2"], method=method, label=c))["AP2_interval"],
                        r["n_gt"],
                    )
                    for c in classes
                },
            }
        )
    return {
        "cohort": {"scenes": scenes, "clips": clips},
        "given_mask_recall_at_2m": given,
        "end_to_end_AP_at_2m": end_to_end,
        "training_choices": {
            "Metric3D": metric["choice"],
            "UniDepth_confidence": confidence["choices"]["150"],
        },
        "source_commit_requested": PIN,
        "protocol": "Conditional mask identities / PGD R1 single output in (a); confidence-ranked AP2 in (b). No all-output recall row.",
    }


def pinned_cards(out):
    repo = old.P / "ff3d.git"
    commit = subprocess.check_output(
        ["git", "--git-dir", str(repo), "rev-parse", PIN + "^{commit}"], text=True
    ).strip()
    payload, sources = {}, []
    for name in (*JSON_NAMES, *DOC_NAMES):
        path = PREFIX + name
        raw = subprocess.check_output(
            ["git", "--git-dir", str(repo), "show", commit + ":" + path]
        )
        payload[name] = json.loads(raw) if name.endswith(".json") else raw.decode()
        sources.append(
            {
                "commit": commit,
                "path": path,
                "bytes": len(raw),
                "sha256": hashlib.sha256(raw).hexdigest(),
            }
        )
    cohort = re.search(
        r"Full val:\s*([\d,]+) clips/([\d,]+) scenes", payload["F_fair_detector.md"]
    )
    if cohort is None:
        raise ValueError("Pinned F table lacks its full-validation cohort")
    if (
        "train"
        not in payload["M_H_threshold_precision_recall.json"]["choice"]["rule"].lower()
    ):
        raise ValueError("Metric3D box threshold must be a frozen train-only choice")
    cards = assemble(
        *(payload[n] for n in JSON_NAMES),
        int(cohort[2].replace(",", "")),
        int(cohort[1].replace(",", "")),
    )
    cards["source_commit"] = commit
    cards["sources"] = sources
    old.json_write(out / "end_card.json", cards)
    return cards


def config():
    choice = json.loads(
        (old.P / "root/outputs/s13_visuals/final_v2/pipeline_choice.json").read_text()
    )
    return {
        k: replace(m, label=m.label.replace("camera only", "LiDAR-free"))
        for k, m in v2.plain_config(choice).items()
    }


def legend_strip(cfg):
    fig = plt.figure(
        figsize=(19.2, (1080 - LEGEND_TOP) / 100), dpi=100, facecolor="white"
    )
    fig.legend(
        handles=v2.video_handles(cfg), loc="center", ncol=2, frameon=False, fontsize=14
    )
    return old.rgb_frame(fig)


def replace_legend(frame, strip):
    result = frame.copy()
    result[LEGEND_TOP:] = strip
    return result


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
        fontsize=25,
    )
    fig.text(0.04, 0.65, "CS543 final project, group 35", fontsize=23)
    fig.text(
        0.04,
        0.53,
        "The clips show the UniDepth V2 pipeline.\nThe best reported pipeline numbers use Metric3D v2.",
        fontsize=22,
    )
    fig.text(
        0.04,
        0.37,
        "LiDAR-free head inputs can include vehicle speed; blue LiDAR is a diagnostic reference.\n"
        "The geometric centre and offline smoother use oracle-mask observations.\n"
        "The smoother uses future frames and dataset poses (odometry upper bound).",
        fontsize=19,
        linespacing=1.4,
    )
    fig.text(
        0.04,
        0.22,
        "Frozen scene frames and predictions; references held at half speed; 12 fps; no audio.",
        fontsize=17,
    )
    fig.legend(
        handles=v2.video_handles(cfg),
        loc="lower center",
        ncol=2,
        frameon=False,
        fontsize=14,
        bbox_to_anchor=(0.5, 0.025),
    )
    return old.rgb_frame(fig)


def draw_rows(fig, rows, positions):
    for row, y in zip(rows, positions):
        fig.text(0.035, y, row["label"], fontsize=19, va="center", linespacing=1.15)
        for x, c in ((0.60, "car"), (0.81, "pedestrian")):
            a = row["classes"][c]
            text = f"{100 * a['value']:.1f}% (N={a['n']})\n95% CI [{100 * a['low']:.1f}, {100 * a['high']:.1f}]"
            fig.text(x, y, text, fontsize=17, va="center", linespacing=1.15)


def end_card(cards):
    fig = plt.figure(figsize=(19.2, 10.8), dpi=100, facecolor="white")
    fig.text(
        0.035,
        0.96,
        f"Fair comparisons on full validation: {cards['cohort']['scenes']} scenes",
        fontsize=26,
        weight="bold",
        va="top",
    )
    fig.text(
        0.035,
        0.865,
        "(a) Given the object mask: recall within 2 m",
        fontsize=21,
        weight="bold",
    )
    fig.text(0.60, 0.825, "Cars", fontsize=19, weight="bold")
    fig.text(0.81, 0.825, "Pedestrians", fontsize=19, weight="bold")
    draw_rows(fig, cards["given_mask_recall_at_2m"], [0.755, 0.685, 0.615])
    fig.text(
        0.035,
        0.525,
        "(b) End-to-end AP at 2 m; pipelines use zero-shot masks",
        fontsize=21,
        weight="bold",
    )
    fig.text(0.60, 0.485, "Cars", fontsize=19, weight="bold")
    fig.text(0.81, 0.485, "Pedestrians", fontsize=19, weight="bold")
    draw_rows(fig, cards["end_to_end_AP_at_2m"], [0.425, 0.35, 0.275, 0.20])
    fig.text(
        0.035,
        0.065,
        "Full nuScenes validation, front camera, no LiDAR at test time; oracle masks in (a) come from ground-truth boxes.",
        fontsize=16.5,
    )
    return old.rgb_frame(fig)


def preview_frames(video, out, frame_numbers):
    exe = imageio_ffmpeg.get_ffmpeg_exe()
    for name, frame in frame_numbers.items():
        subprocess.run(
            [
                exe,
                "-hide_banner",
                "-loglevel",
                "error",
                "-threads",
                "2",
                "-ss",
                f"{frame / FPS:.8f}",
                "-i",
                str(video),
                "-frames:v",
                "1",
                "-threads",
                "1",
                "-y",
                str(out / (name + ".png")),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
        )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    if (out / "manifest.json").exists():
        print("skip completed corrected video", out)
        return
    source = old.P / "root/outputs/s13_visuals/final_v2"
    source_meta = json.loads((source / "video.json").read_text())
    records = source_meta["source_frames"]
    body_count = sum(r["encoded_repeats"] for r in records)
    limit = min(body_count, 2 * FPS) if args.smoke else body_count
    cards = pinned_cards(out)
    cfg = config()
    title, ending, strip = title_card(cfg), end_card(cards), legend_strip(cfg)
    title_count = FPS if args.smoke else NEW_TITLE_FRAMES
    end_count = FPS if args.smoke else NEW_END_FRAMES
    encoder = imageio_ffmpeg.write_frames(
        str(out / "demo.partial.mp4"),
        (1920, 1080),
        fps=FPS,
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
        ],
    )
    reader = imageio_ffmpeg.read_frames(
        str(source / "demo.mp4"), pix_fmt="rgb24", input_params=["-threads", "2"]
    )
    meta = next(reader)
    if tuple(meta["size"]) != (1920, 1080) or abs(meta["fps"] - FPS) > 1e-6:
        raise ValueError("Source resolution/frame rate differs from the frozen video")
    encoder.send(None)
    sent = 0
    try:
        for _ in range(title_count):
            encoder.send(title)
        for i, raw in enumerate(reader):
            if i < OLD_TITLE_FRAMES:
                continue
            if sent == limit:
                break
            frame = np.frombuffer(raw, np.uint8).reshape(1080, 1920, 3)
            encoder.send(replace_legend(frame, strip))
            sent += 1
        if sent != limit:
            raise ValueError(f"Truncated source body: {sent}/{limit}")
        for _ in range(end_count):
            encoder.send(ending)
    finally:
        reader.close()
        encoder.close()
    (out / "demo.partial.mp4").replace(out / "demo.mp4")
    previews = {"preview_title": title_count // 2}
    offset = 0
    for r in records:
        scene = r["clip"].split("_CAM_")[0]
        if offset < limit:
            previews.setdefault(
                "preview_" + scene.replace("-", "_"), title_count + offset
            )
        offset += r["encoded_repeats"]
    previews["preview_end"] = title_count + sent + end_count // 2
    preview_frames(out / "demo.mp4", out, previews)
    description = (
        "CS543 final project, group 35. The clips show the frozen UniDepth V2 pipeline; the best reported "
        "pipeline numbers use Metric3D v2. The lifting head is LiDAR-free and can use vehicle speed. "
        "The same selected day, night and rain scenes, reference frames, predictions and within-2m counters "
        "are retained. Geometric-centre and offline-smoother observations use oracle masks; the smoother "
        "uses future frames and dataset poses and is an odometry upper bound. Blue LiDAR is diagnostic. "
        "The corrected end card separates given-mask recall (PGD highest-score single output inside each "
        "mask) from end-to-end AP with zero-shot masks for the two pipelines. Values/95% scene intervals/N "
        "are read from S10 commit8614201; the all-output low-precision PGD recall row is removed. Full nuScenes "
        "validation, front camera, no LiDAR at test time; oracle masks come from ground-truth boxes. "
        "Silent H.264,1920x1080,12fps; source references remain held at half speed. User uploads the video.\n"
    )
    (out / "video_description.txt").write_text(description)
    frozen = old.P / "root/outputs/s13_visuals/final_v4"
    unchanged = []
    if not args.smoke:
        for name in ("selection.json", "pipeline_choice.json"):
            shutil.copy2(frozen / name, out / name)
        for stem in (
            "stage_pipeline",
            "gallery_main",
            "gallery_appendix",
            "end_to_end",
        ):
            for ext in (".pdf", ".png"):
                unchanged.append(old.identity(frozen / (stem + ext)))
    old.json_write(
        out / "video.json",
        {
            "width": 1920,
            "height": 1080,
            "fps": FPS,
            "seconds": (title_count + sent + end_count) / FPS,
            "source_body_frames": sent,
            "source_references": records,
            "new_title_frames": title_count,
            "new_end_frames": end_count,
            "preview_frames": previews,
            "body_edit": "Only bottom legend rows938:1080; decoded upper scene pixels/predictions/repeats unchanged; H264 re-encoded.",
        },
    )
    (out / "README.md").write_text(
        "# S13 final video revision5\n\n"
        + description
        + "\nFour report figures remain unchanged in final_v4. New end_card.json records separate recall/AP groups and pinned source identities. Five preview PNGs are extracted from the encoded video for the requested review.\n"
    )
    manifest = {
        "revision": 5,
        "source_video": old.identity(source / "demo.mp4"),
        "source_video_metadata": old.identity(source / "video.json"),
        "pinned_result_commit": cards["source_commit"],
        "result_sources": cards["sources"],
        "report_figures_unchanged": unchanged,
        "source_body_frames": sent,
        "preview_frames": previews,
        "provenance": old.provenance(args),
        "files": [old.identity(p) for p in sorted(out.iterdir()) if p.is_file()],
        "visual_review": "pending title,one encoded frame/scene,and corrected end card on done_5 wake",
    }
    old.json_write(out / "manifest.json", manifest)
    print(
        "Encoded corrected video",
        out,
        "body frames",
        sent,
        "new frames",
        title_count + sent + end_count,
    )


if __name__ == "__main__":
    main()
