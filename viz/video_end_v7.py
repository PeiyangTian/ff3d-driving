"""Replace only video6's end card with the generated report-v6 table values.

python viz/video_end_v7.py --out "$FF3D_ROOT/outputs/s13_visuals/final_v7" [--card-only]
No metric computation, inference, scene choice or uploader-description generation.
"""

import argparse
import hashlib
import json
import os
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import imageio_ffmpeg
import matplotlib.pyplot as plt

from common import identity, json_write, provenance
from video_title_v6 import FPS, frame_hashes, preview, run

ROWS = (
    ("a", "Metric3D v2 + lifting head", "Metric3D v2~", "81.1 [79.0, 83.1]", "80.0 [76.9, 83.4]"),
    ("a", "UniDepth V2 + lifting head", "UniDepth V2~", "76.0 [73.6, 78.3]", "74.8 [71.2, 78.5]"),
    ("a", "PGD, one output per object", "PGD~", "70.8 [67.8, 73.8]", "68.5 [64.5, 72.2]"),
    ("b", "Ours, Metric3D v2", "Metric3D v2 (\\nTraincalScenes{} scenes)", "71.3 [68.2, 74.2]", "63.2 [57.0, 68.6]"),
    ("b", "Ours, UniDepth V2", "UniDepth V2 (\\nTraincalScenes{} scenes)", "65.0 [61.4, 68.3]", "56.0 [50.0, 62.4]"),
    ("b", "PGD", "PGD &", "68.8 [65.5, 71.9]", "48.3 [42.5, 53.4]"),
    ("b", "FCOS3D", "FCOS3D &", "64.2 [60.6, 67.7]", "45.4 [39.2, 51.5]"),
)
HEADING = "Results on the nuScenes validation set (150 scenes, front camera)"
BLOCK_A = "(a) With oracle masks: objects located within 2 m"
BLOCK_B = "(b) End to end, without ground-truth masks: average precision at 2 m"
FOOTER = "No LiDAR at test time. Heads fitted on 150 training scenes. Brackets: 95% bootstrap intervals over scenes."


def printed_cell(text):
    m = re.fullmatch(r"\s*([\d.]+)\s*\[\s*([\d.]+),\s*([\d.]+)\s*\]\s*", text)
    if m is None:
        raise ValueError(f"Expected printed value and scene interval: {text!r}")
    return dict(value=m[1], low=m[2], high=m[3])


def table_rows(tables, numbers):
    macros = dict(re.findall(r"\\expandafter\\def\\csname ([^\\]+)\\endcsname\{([^\n]*)\}", numbers))
    # The same depth backbones also appear above group (c) with geometric centres.
    # Only the frozen lifting-head group and the detector-reference group belong here.
    main = tables["a"]
    marker = main.find("(c) Frozen metric depth and lifting head")
    if marker >= 0:
        tables = dict(tables, a=main[marker:])
    rows, differences = [], []
    for block, label, selector, car, pedestrian in ROWS:
        lines = [line for line in tables[block].splitlines() if line.startswith(selector)]
        if len(lines) != 1:
            raise ValueError(f"Expected one report row for {selector!r}; found {len(lines)}")
        cells = lines[0].split("&")
        row = dict(block=block, label=label, classes={})
        for name, index, expected in (("car", 1, car), ("pedestrian", 2 if block=="a" else 3, pedestrian)):
            macro = re.search(r"\\csname ([^\\]+)\\endcsname", cells[index])[1]
            actual = printed_cell(macros[macro])
            row["classes"][name] = dict(actual, macro=macro, report_printed=macros[macro])
            if actual != printed_cell(expected):
                differences.append(dict(method=label, block=block, label=name, requested=expected, report=macros[macro]))
        rows.append(row)
    return rows, differences


def report_cards(project, revision):
    repo = project / "ff3d.git"
    commit = subprocess.check_output(["git", "--git-dir", str(repo), "rev-parse", revision+"^{commit}"], text=True).strip()
    names = dict(a="report/v6/tables/main.tex", b="report/v6/tables/e2e.tex", numbers="report/numbers.tex")
    payload, sources = {}, []
    for key, path in names.items():
        raw = subprocess.check_output(["git", "--git-dir", str(repo), "show", commit+":"+path])
        payload[key] = raw.decode()
        sources.append(dict(path=path, commit=commit, sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw)))
    rows, differences = table_rows(payload, payload["numbers"])
    return dict(report_branch=revision, report_commit=commit, report_sources=sources,
                rows=rows, requested_vs_report_differences=differences,
                cohort="Full nuScenes validation, 150 scenes, front camera; heads fitted on 150 training scenes")


def end_card(cards, footer_fontsize=16.5):
    fig = plt.figure(figsize=(19.2,10.8), dpi=100, facecolor="white")
    fig.text(.035,.96,HEADING,fontsize=28,weight="bold",va="top")
    fig.text(.035,.85,BLOCK_A,fontsize=23,weight="bold",va="top")
    fig.text(.035,.475,BLOCK_B,fontsize=22,weight="bold",va="top")
    for y in (.805,.43):
        fig.text(.64,y,"Cars (%)",fontsize=20,weight="bold",va="top")
        fig.text(.83,y,"Pedestrians (%)",fontsize=20,weight="bold",va="top")
    positions = dict(a=iter((.735,.655,.575)), b=iter((.36,.28,.20,.12)))
    for row in cards["rows"]:
        y = next(positions[row["block"]])
        fig.text(.035,y,row["label"],fontsize=21,va="center")
        for x, label in ((.64,"car"),(.83,"pedestrian")):
            c = row["classes"][label]
            fig.text(x,y,f"{c['value']}\n[{c['low']}, {c['high']}]",fontsize=20,va="center",linespacing=1.1)
    fig.text(.035,.026,FOOTER,fontsize=footer_fontsize,va="bottom")
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    boxes = [t.get_window_extent(renderer) for t in fig.texts]
    for b in boxes:
        if b.x0<0 or b.y0<0 or b.x1>1920 or b.y1>1080:
            raise ValueError(f"Clipped end-card text: {b.bounds}")
    for i,a in enumerate(boxes):
        for b in boxes[i+1:]:
            if a.overlaps(b):
                raise ValueError("Overlapping end-card text")
    return fig


def encode_end_replacement(exe, source, ending, video, hashes, prefix_frames, end_frames):
    graph = (
        f"[0:v]trim=end_frame={prefix_frames},setpts=PTS-STARTPTS[p];"
        f"[1:v]format=yuv420p,trim=end_frame={end_frames},setpts=PTS-STARTPTS[e];"
        f"[p][e]concat=n=2:v=1:a=0,fps={FPS},split=2[v][control]"
    )
    run(exe,"-threads",2,"-i",source,"-loop",1,"-framerate",FPS,"-i",ending,
        "-filter_complex_threads",1,"-filter_complex",graph,"-map","[v]","-an",
        "-c:v","libx264","-pix_fmt","yuv420p","-r",FPS,"-fps_mode","cfr",
        "-crf",18,"-preset","medium","-threads",2,"-map_metadata",-1,
        "-movflags","+faststart","-y",video,"-map","[control]","-c:v","rawvideo",
        "-threads",1,"-fps_mode","passthrough","-f","framemd5","-y",hashes)


def verify_prefix(source, filtered, prefix, total):
    if len(source)!=total or len(filtered)!=total:
        raise ValueError(f"Wrong frame counts {len(source)}/{len(filtered)}; expected {total}")
    if source[:prefix]!=filtered[:prefix]:
        raise ValueError("Accepted title or scene-body input frames changed")
    return dict(total_frames=total, unchanged_prefix_frames=prefix, changed_end_frames=total-prefix,
                title_and_body_input_hashes_equal=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",required=True,type=Path)
    parser.add_argument("--report-revision",default="s/report-v6")
    parser.add_argument("--card-only",action="store_true")
    args = parser.parse_args()
    out=args.out;out.mkdir(parents=True,exist_ok=True)
    if (out/"video_v7_manifest.json").exists() and not args.card_only:
        print("Skip completed video7",out);return
    project=Path(os.environ["FF3D_ROOT"]).parent
    cards=report_cards(project,args.report_revision)
    json_write(out/"end_card_data.json",cards)
    fig=end_card(cards);fig.savefig(out/"end_card.png",dpi=100,facecolor="white");plt.close(fig)
    if args.card_only:
        print(json.dumps(dict(report_commit=cards["report_commit"],differences=cards["requested_vs_report_differences"])));return
    source=project/"root/outputs/s13_visuals/final_v6"
    source_meta=json.loads((source/"video_v6_manifest.json").read_text())
    refs=source_meta["source_references"];total=source_meta["output_frames"]
    title=source_meta["control"]["title_frames"];body=source_meta["control"]["body_frames"]
    ending=source_meta["control"]["end_frames"];prefix=title+body
    assert len(refs)==59 and (title,body,ending,total)==(72,1413,240,1725)
    exe=imageio_ffmpeg.get_ffmpeg_exe()
    def encode():
        encode_end_replacement(exe,source/"demo.mp4",out/"end_card.png",out/"demo.partial.mp4",
                               out/"video_filtered_frames.md5",prefix,ending)
    def source_hashes():
        run(exe,"-threads",2,"-i",source/"demo.mp4","-map","0:v:0","-an","-c:v","rawvideo",
            "-threads",1,"-f","framemd5","-y",out/"video_source_frames.md5")
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures=[pool.submit(encode),pool.submit(source_hashes)]
        for f in futures:f.result()
    control=verify_prefix(frame_hashes(out/"video_source_frames.md5"),frame_hashes(out/"video_filtered_frames.md5"),prefix,total)
    (out/"demo.partial.mp4").replace(out/"demo.mp4")
    reader=imageio_ffmpeg.read_frames(str(out/"demo.mp4"),input_params=["-threads","2"])
    meta=next(reader);count=sum(1 for _ in reader);reader.close()
    assert count==total and tuple(meta["size"])==(1920,1080) and abs(meta["fps"]-FPS)<1e-6
    frames=dict(preview_title=title//2,preview_scene=title,preview_end=prefix+ending//2)
    for name,frame in frames.items():preview(exe,out/"demo.mp4",frame,out/(name+".png"))
    manifest=dict(revision=7,edit="Only end card replaced; accepted title, scenes and duration retained",
                  source_video=identity(source/"demo.mp4"),source_metadata=identity(source/"video_v6_manifest.json"),
                  output_video=identity(out/"demo.mp4"),width=1920,height=1080,fps=FPS,seconds=count/FPS,
                  output_frames=count,source_references=refs,control=control,preview_frames=frames,
                  report=cards,codec="H.264/yuv420p, libx264 CRF18, same lossy re-encoding procedure as revision6",
                  provenance=provenance(args,[source/"demo.mp4",source/"video_v6_manifest.json",out/"end_card_data.json"]),
                  visual_review="pending")
    json_write(out/"video_v7_manifest.json",manifest)
    print(json.dumps(dict(control=control,bytes=(out/"demo.mp4").stat().st_size,
                          report_commit=cards["report_commit"],differences=cards["requested_vs_report_differences"])))


if __name__=="__main__":main()
