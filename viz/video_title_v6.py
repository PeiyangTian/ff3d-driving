"""Replace only the revision-5 opening card; retain all 59 references and the end card.

python viz/video_title_v6.py --out "$FF3D_ROOT/outputs/s13_visuals/final_v6"
CPU H.264 encoding. The input YUV hashes prove that every body/end frame enters
the encoder unchanged; H.264 compression itself is lossy. No uploader description.
"""

import argparse
import ast
import json
import os
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import imageio_ffmpeg
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

from common import CODE, identity, json_write, provenance

FPS = 12
TITLE_FRAMES = 72
TITLE = (
    "Evaluating Feed-Forward 3D Reconstruction\n"
    "as a LiDAR Replacement for Locating Objects\n"
    "in Driving Scenes"
)
EXPLANATIONS = (
    "We locate cars and pedestrians on the ground plane from one front-camera image:\n"
    "object mask, frozen metric depth, and a small learned lifting head.",
    "No LiDAR is used at test time; LiDAR points are shown for reference only.",
    "The clips use UniDepth V2 depth; the best results in the report use Metric3D v2.",
)


def title_card():
    fig = plt.figure(figsize=(19.2, 10.8), dpi=100, facecolor="white")
    fig.text(.045, .95, TITLE, fontsize=36, weight="bold", va="top", linespacing=1.1)
    fig.text(.045, .705, "CS543 final project, Group 35", fontsize=24, va="top")
    for text, y in zip(EXPLANATIONS, (.60, .465, .385)):
        fig.text(.045, y, text, fontsize=22, va="top", linespacing=1.3)
    handles = [
        Line2D([], [], color="#175D2F", lw=2.2, label="Ground-truth boxes (cars solid, pedestrians dashed)"),
        Line2D([], [], color=".78", lw=2.2, label="Other annotated objects"),
        Line2D([], [], color="#1769C2", marker="X", ms=10, lw=0, label="LiDAR points in the mask (reference)"),
        Line2D([], [], color="#713B92", marker="D", mfc="none", ms=10, lw=0, label="Geometric centre, no training"),
        Line2D([], [], color="#D32F2F", marker="o", ms=10, lw=0, label="Lifting head (ours)"),
        Line2D([], [], color="#E68200", marker="s", ms=10, lw=0,
               label="Offline smoother over the track (uses future frames)"),
    ]
    fig.legend(handles=handles, loc="lower left", bbox_to_anchor=(.04, .055), ncol=2,
               frameon=False, fontsize=18, columnspacing=2.5, labelspacing=.85,
               handletextpad=.7, borderaxespad=0)
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    for artist in [*fig.texts, *fig.legends]:
        b = artist.get_window_extent(renderer)
        if b.x0 < 0 or b.y0 < 0 or b.x1 > 1920 or b.y1 > 1080:
            raise ValueError(f"Title-card text clipped: {b.bounds}")
    return fig


def run(exe, *args):
    result = subprocess.run([exe, "-nostdin", "-hide_banner", "-loglevel", "error", *map(str, args)],
                            stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    if result.returncode:
        raise RuntimeError(result.stderr.decode(errors="replace")[-3000:])


def encode_title_replacement(exe, source, title, video, hashes, title_frames=TITLE_FRAMES):
    graph = (
        f"[0:v]format=yuv420p,trim=end_frame={title_frames},setpts=PTS-STARTPTS[t];"
        f"[1:v]trim=start_frame={title_frames},setpts=PTS-STARTPTS[b];"
        f"[t][b]concat=n=2:v=1:a=0,fps={FPS},split=2[v][control]"
    )
    run(exe, "-threads", 2, "-loop", 1, "-framerate", FPS, "-i", title,
        "-threads", 2, "-i", source, "-filter_complex_threads", 1,
        "-filter_complex", graph, "-map", "[v]", "-an", "-c:v", "libx264",
        "-pix_fmt", "yuv420p", "-r", FPS, "-fps_mode", "cfr", "-crf", 18,
        "-preset", "medium", "-threads", 2, "-map_metadata", -1,
        "-movflags", "+faststart", "-y", video, "-map", "[control]",
        "-c:v", "rawvideo", "-threads", 1, "-fps_mode", "passthrough",
        "-f", "framemd5", "-y", hashes)


def frame_hashes(path):
    return [line.split(",")[-1].strip() for line in path.read_text().splitlines()
            if line and not line.startswith("#")]


def verify_frames(source_hashes, filtered_hashes, title_frames, body_frames, end_frames):
    total = title_frames + body_frames + end_frames
    if len(source_hashes) != total or len(filtered_hashes) != total:
        raise ValueError(f"Wrong source/output frame counts: {len(source_hashes)}/{len(filtered_hashes)} != {total}")
    if source_hashes[title_frames:] != filtered_hashes[title_frames:]:
        raise ValueError("A body or end-card input frame changed")
    return dict(total_frames=total, title_frames=title_frames, body_frames=body_frames,
                end_frames=end_frames, body_and_end_input_hashes_equal=True,
                unchanged_frames=body_frames+end_frames)


def old_title_locations(code):
    phrases = ("Camera-based 3D localization in driving scenes", "Can feed-forward 3D reconstruction replace LiDAR")
    found = []
    for node in ast.parse(code).body:
        if isinstance(node, ast.FunctionDef):
            for value in ast.walk(node):
                if isinstance(value, ast.Constant) and isinstance(value.value, str):
                    if any(p in value.value for p in phrases):
                        found.append(node.name)
    if not found or set(found) != {"title_card"}:
        raise ValueError(f"Old title may appear outside the opening-card generator: {found}")
    return dict(functions=sorted(set(found)), occurrences=len(found))


def preview(exe, video, frame, path):
    run(exe, "-threads", 2, "-ss", f"{frame/FPS:.8f}", "-i", video,
        "-frames:v", 1, "-threads", 1, "-y", path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    if (out / "video_v6_manifest.json").exists():
        print("Skip completed title-only video", out)
        return
    project = Path(os.environ["FF3D_ROOT"]).parent
    source = project / "root/outputs/s13_visuals/final_v5"
    source_meta = json.loads((source / "video.json").read_text())
    refs = source_meta["source_references"]
    assert len(refs) == 59 and source_meta["new_title_frames"] == TITLE_FRAMES
    body = source_meta["source_body_frames"]
    end = source_meta["new_end_frames"]
    assert body == sum(r["encoded_repeats"] for r in refs) == 1413 and end == 240
    old_title_control = {file: old_title_locations((CODE/"viz"/file).read_text())
                         for file in ("video_v5.py", "presentation_v2.py")}
    fig = title_card()
    fig.savefig(out / "title_card.png", dpi=100, facecolor="white")
    plt.close(fig)
    exe = imageio_ffmpeg.get_ffmpeg_exe()
    def encode():
        encode_title_replacement(exe, source/"demo.mp4", out/"title_card.png",
                                 out/"demo.partial.mp4", out/"video_filtered_frames.md5")

    def source_control():
        run(exe, "-threads", 2, "-i", source/"demo.mp4", "-map", "0:v:0", "-an",
            "-c:v", "rawvideo", "-threads", 1, "-f", "framemd5", "-y", out/"video_source_frames.md5")

    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = [pool.submit(encode), pool.submit(source_control)]
        for f in futures:
            f.result()
    control = verify_frames(frame_hashes(out/"video_source_frames.md5"),
                            frame_hashes(out/"video_filtered_frames.md5"), TITLE_FRAMES, body, end)
    (out/"demo.partial.mp4").replace(out/"demo.mp4")
    reader = imageio_ffmpeg.read_frames(str(out/"demo.mp4"), input_params=["-threads", "2"])
    meta = next(reader)
    output_frames = sum(1 for _ in reader)
    reader.close()
    assert output_frames == control["total_frames"], f"Encoded frames {output_frames}, expected {control['total_frames']}"
    assert tuple(meta["size"]) == (1920,1080) and abs(meta["fps"]-FPS) < 1e-6
    frames = {"preview_title": TITLE_FRAMES//2}
    offset = 0
    for r in refs:
        scene = r["clip"].split("_CAM_")[0].replace("-", "_")
        frames.setdefault("preview_"+scene, TITLE_FRAMES+offset)
        offset += r["encoded_repeats"]
    frames["preview_end"] = TITLE_FRAMES+body+end//2
    for name, frame in frames.items():
        preview(exe, out/"demo.mp4", frame, out/(name+".png"))
    # Source generation draws the old wording only on its first 72 frames.
    # All subsequent body titles come from scene_title(); the fair end-card title differs.
    manifest = dict(revision=6, edit="Only opening title card changed; no uploader description written",
                    source_video=identity(source/"demo.mp4"), source_metadata=identity(source/"video.json"),
                    output_video=identity(out/"demo.mp4"), source_references=refs,
                    width=1920, height=1080, fps=FPS, seconds=output_frames/FPS,
                    output_frames=output_frames, control=control, preview_frames=frames,
                    codec="H.264 / yuv420p / libx264 CRF18; lossily re-encoded",
                    old_title_check=dict(source_locations=old_title_control,
                        result="Old strings occur only in opening-card generators; the entire 72-frame card is excluded. Body uses Scene headings; end uses Fair comparisons."),
                    title_text=TITLE, explanation_lines=list(EXPLANATIONS),
                    provenance=provenance(args, [source/"demo.mp4", source/"video.json"]),
                    visual_review="pending")
    json_write(out/"video_v6_manifest.json", manifest)
    print(json.dumps(dict(frames=output_frames, controls=control, bytes=(out/"demo.mp4").stat().st_size)))


if __name__ == "__main__":
    main()
