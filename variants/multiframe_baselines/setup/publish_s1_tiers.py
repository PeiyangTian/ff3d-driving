"""Publish scale-tier labels beside frozen S1 report cells, without rerunning evaluation.

Usage: python setup/publish_s1_tiers.py --out $P/runs/s1/tier_publication
Copy the resulting labelled/ tree to docs/results/s1/labelled/. Original reports stay unchanged.
The audit removes each inserted column and checks every original table line exactly.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

CODE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CODE / "geometry"), str(CODE / "setup")]
from lift_shard import variants  # noqa: E402
from scale_fusion import tier  # noqa: E402

CORE = ("localization_oracle_gt.md", "localization_gdino_sam2.md", "paired_scales.md",
        "scale.md", "depth.md", "pose.md", "coordinate_control.md", "s5_addendum.md", "planner_sync.md")
S5 = tuple(f"s5_sources/{m}_{kind}.md" for m in ("unidepth_v2", "pi3")
           for kind in ("localization", "paired", "depth", "pose", "scale_runtime"))
RUN = re.compile(r"[a-zA-Z][\w.-]*/[a-zA-Z][\w.+-]*")
SEPARATOR = re.compile(r"^\|[\s:|\-]+\|\s*$")


def file_hash(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def run_tiers():
    runs = variants() + [f"unidepth_v2/{s}" for s in ("lidar", "ground_plane", "native")]
    runs += [f"pi3/{s}" for s in ("lidar", "ground_plane", "ego_motion", "ego_or_ground",
                                  "mono_depth.unidepth_v2")]
    result = {r: "LiDAR" if r.startswith("lidar_oracle/") else tier(r.split("/", 1)[1]) for r in runs}
    result["gt_control/native"] = "LiDAR (annotation oracle control)"
    return result


def row_tier(line, context, mode, known):
    if mode == "inventory":
        return "Not applicable (inventory/runtime)"
    if mode == "pose":
        return ("Not applicable (no poses)" if "skipped" in line else
                "odometry upper bound (dataset-pose diagnostic)")
    if mode == "native_runtime":
        return "LiDAR-free (native output; LiDAR comparison reference)"
    first = line.split("|", 2)[1]
    matches = [known[r] for r in RUN.findall(first) if r in known]
    if not matches and context:
        matches = [known[context]]
    if not matches:
        raise ValueError(f"Unclassified result row: {line[:160]}")
    return matches[0] if len(set(matches)) == 1 else " vs ".join(matches)


def label_tables(text, mode, known):
    lines, labelled, restored, context = text.splitlines(keepends=True), [], [], None
    headers, data_rows = 0, 0
    for i, line in enumerate(lines):
        if line.startswith("#"):
            matches = [r for r in RUN.findall(line) if r in known]
            if matches:
                context = matches[0]
        if not line.startswith("|"):
            labelled.append(line)
            restored.append(line)
            continue
        if SEPARATOR.match(line):
            annotated = "|---" + line
        elif i + 1 < len(lines) and SEPARATOR.match(lines[i + 1]):
            annotated = "| scale tier " + line
            headers += 1
        else:
            annotated = "| " + row_tier(line, context, mode, known) + " " + line
            data_rows += 1
        labelled.append(annotated)
        restored.append(annotated[annotated.index("|", 1):])
    if "".join(restored) != text:
        raise AssertionError("Tier insertion changed source text/cells")
    return "".join(labelled), dict(tables=headers, rows=data_rows, exact_column_removal_replay=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    val = CODE / "docs/results/val"
    pairs = [(val / name, Path("val") / name) for name in CORE + S5]
    pairs += [(CODE / "docs/results/s1/g0_smoke.md", Path("mini/g0_smoke.md")),
              (CODE / "docs/results/s1/g0_pose.md", Path("mini/g0_pose.md"))]
    published = CODE / "docs/results/s1/labelled"
    mapped = {s.resolve(): published / relative for s, relative in pairs}
    known, records = run_tiers(), []
    for source, relative in pairs:
        raw = source.read_bytes()
        text = raw.decode("utf-8")
        mode = ("inventory" if source.name == "planner_sync.md" else "pose" if "pose" in source.name else
                "native_runtime" if "scale_runtime" in source.name else "runs")
        def rewrite(match):
            target = match.group(1)
            if re.match(r"[a-zA-Z]+://|/", target):
                return match.group(0)
            path, mark, anchor = target.partition("#")
            original = (source.parent / path).resolve()
            destination = mapped.get(original, original)
            return "](" + Path(os.path.relpath(destination, (published / relative).parent)).as_posix() + mark + anchor + ")"
        linked = re.sub(r"\]\(([^)]+)\)", rewrite, text)
        labelled, audit = label_tables(linked, mode, known)
        scope = ("mini smoke only: 47 clips, 5 scenes; original legacy intervals retained" if relative.parts[0] == "mini"
                 else "val and traincal full-cohort inventory/runtime" if mode == "inventory" else
                 "val FULL: 2,887 clips, 150 scenes; 5,767 cars and 2,143 pedestrians for localization")
        note = "> Publication labels only. Set: " + scope + ". Original numeric cells are unchanged.\n\n"
        if mode == "pose":
            note += "> Tier describes the dataset-pose-aligned diagnostic; the network input regime remains as recorded.\n\n"
        target = out / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((note + labelled).encode("utf-8"))
        # Link rewriting occurs outside the numeric cells in these reports.
        old_rows = [x for x in text.splitlines() if x.startswith("|")]
        new_rows = [x[x.index("|", 1):] for x in labelled.splitlines() if x.startswith("|")]
        if old_rows != new_rows:
            raise AssertionError(f"Original table cells changed: {source}")
        records.append(dict(source=str(source.relative_to(CODE)), publication=str(relative), mode=mode,
                            source_sha256=hashlib.sha256(raw).hexdigest(), labelled_sha256=file_hash(target), **audit))
    metadata = dict(source_revision=subprocess.check_output(["git", "-C", str(CODE), "rev-parse", "HEAD"], text=True).strip(),
                    dirty=bool(subprocess.check_output(["git", "-C", str(CODE), "status", "--porcelain"], text=True).strip()),
                    command=[sys.executable, *sys.argv], numerical_evaluations_run=0, gpu_jobs_launched=0,
                    run_tiers=known, documents=records)
    (out / "publication_audit.json").write_text(json.dumps(metadata, indent=2) + "\n")
    print(json.dumps(dict(documents=len(records), tables=sum(x["tables"] for x in records),
                          rows=sum(x["rows"] for x in records), exact_cell_replay=True)))


if __name__ == "__main__":
    main()
