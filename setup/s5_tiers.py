"""Label S5 Markdown tables by scale/input tier without changing measured cells.

Usage: python setup/s5_tiers.py --root docs/results/s5 --audit /path/to/audit.json
Captions distinguish scale inputs from LiDAR/dataset-pose evaluation references.
Immutable experiment tables and caches outside the paper-results directory are untouched.
"""
import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

MODELS = ("mapanything_kp", "mapanything_k", "mapanything", "unidepth_v2", "da3_metric",
          "vggt_omega", "monst3r", "mast3r", "cut3r", "pi3", "vggt")
RUN = re.compile(r"\b(" + "|".join(MODELS) + r")/(mono_depth\.unidepth_v2|ego_or_ground|ego_motion|"
                 r"ground_plane|mono_depth_focal|mono_depth|native|lidar)\b")
MARKER = "<!-- s5-scale-tier -->"
SET_MARKER = "<!-- s5-reporting-set -->"


def scale_tier(model, method):
    if method == "lidar":
        return "LiDAR"
    if model == "mapanything_kp" or method in ("ego_motion", "ego_or_ground"):
        return "odometry upper bound"
    return "LiDAR-free"


def models_in(text):
    found = set()
    # Longest names first prevents a conditioned regime from becoming images-only.
    pattern = (r"(?<![\w])(" + "|".join(MODELS) +
               r")(?=$|[^\w]|_(?:mini|localization|depth|pose|scale|paired|unidepth))")
    for line in text.splitlines():
        low = line.lower()
        line_models = set(re.findall(pattern, low))
        if "mapanything" in low:
            line_models.discard("mapanything")
            line_models.add("mapanything_kp" if "mapanything_kp" in low or "poses" in low or "odometry" in low else
                            "mapanything_k" if "mapanything_k" in low or re.search(r"\bK\b", line) else "mapanything")
        found.update(line_models)
        if "unidepth" in low:
            found.add("unidepth_v2")
        if "da3" in low:
            found.add("da3_metric")
        if "omega" in low:
            found.add("vggt_omega")
    return found


def input_caption(models):
    parts = []
    if models - {"mapanything_kp"}:
        parts.append("LiDAR-free inference inputs (images/K; arbitrary-unit models do not thereby gain metric scale)")
    if "mapanything_kp" in models:
        parts.append("odometry upper bound for `mapanything_kp` (dataset ego poses from LiDAR-map localization)")
    return "; ".join(parts)


def caption(path, heading, table):
    low = (heading + "\n" + table.splitlines()[0]).lower()
    runs = sorted(set(RUN.findall(table)))
    models = models_in(table)
    file_models = models_in(path.name.replace("_mini", "/mini").replace("_localization", "/localization"))
    models = models or file_models
    pose_input = (" Dataset ego poses are also inference inputs to `mapanything_kp`."
                  if "mapanything_kp" in models else "")
    if "pose" in path.stem and not path.stem.endswith("exposure"):
        reference = " LiDAR reference also enters pose/depth scale-ratio columns." if "lidar" in table.lower() else ""
        return ("odometry upper bound — dataset ego poses are used for pose comparison/alignment; "
                "this label does not imply that poses were neural inputs to other models." + reference + pose_input,
                "pose diagnostic")
    if runs:
        grouped = {}
        for model, method in runs:
            grouped.setdefault(scale_tier(model, method), []).append(f"`{model}/{method}`")
        text = "; ".join(tier + ": " + ", ".join(names) for tier, names in grouped.items())
        return text + "." + pose_input, "per-run"
    context_runs = RUN.findall(heading)
    if context_runs:
        model, method = context_runs[-1]
        return (f"{scale_tier(model, method)} (`{model}/{method}`); "
                "LiDAR is the depth evaluation reference." +
                (" Dataset ego poses are also model inputs." if model == "mapanything_kp" else ""), "depth")
    if path.stem in ("CACHES", "DATA_COVERAGE", "TRAINING_DATA", "WEIGHTS", "PREPROCESSING", "PROGRESSIVE"):
        return "not applicable — metadata/counts/exposure audit, not a scaled performance result." + pose_input, "metadata"
    if "native" in low or "within 10" in low or "native / lidar" in table.lower():
        return ("LiDAR reference diagnostic for native/LiDAR ratios and tolerance shares; "
                "native input tiers: " + input_caption(models) + ".", "native calibration")
    if "inference cost" in low or "cost and resources" in low or "seconds" in table.splitlines()[0].lower():
        return input_caption(models) + "; inference cost only, no fitted metric scale.", "cost"
    if "unidepth as a lidar-free" in low:
        return input_caption(models) + "; scale source `mono_depth.unidepth_v2`.", "monocular scale"
    if "depth shape against lidar" in low:
        return "LiDAR — per-clip LiDAR-fitted depth scale." + pose_input, "depth summary"
    if path.stem in ("README", "HAND_BACK", "VAL", "CORE_FULL", "CORE_950", "CORE_MILESTONE") or "lidar-fitted" in low:
        return "LiDAR — per-clip LiDAR-fitted localization scale." + pose_input, "headline"
    if "localization with lidar" in low:
        return "LiDAR — per-clip LiDAR-fitted localization scale." + pose_input, "headline"
    raise ValueError(f"Unclassified table in {path.name}: {heading!r}: {table.splitlines()[0]}")


def annotate_text(path, text):
    # A generated caption is always one physical line and can be refreshed safely.
    text = re.sub(re.escape(MARKER) + r"\n\*\*Scale tier.*?\n\n", "", text)
    text = re.sub(re.escape(SET_MARKER) + r"\n\*\*Set:.*?\n\n", "", text)
    lines = text.splitlines()
    output, tables = [], []
    heading = ""
    i = 0
    while i < len(lines):
        if lines[i].startswith("#"):
            heading = lines[i].lstrip("# ")
        if not lines[i].startswith("|"):
            output.append(lines[i])
            i += 1
            continue
        end = i
        while end < len(lines) and lines[end].startswith("|"):
            end += 1
        block = "\n".join(lines[i:end])
        label, kind = caption(path, heading, block)
        output += [MARKER, "**Scale tier / diagnostic reference:** " + label, "", *lines[i:end]]
        tables.append({"heading": heading, "kind": kind, "caption": label})
        i = end
    result = "\n".join(output).rstrip() + "\n"
    if "_mini_" in path.name or path.stem in ("legacy_mini_reference", "MINI_SMOKE"):
        scope = "mini smoke; fixed smoke list: 47 clips / 5 scenes. Not val or traincal."
    elif path.stem.startswith("core_common_") or path.stem == "CORE_MILESTONE":
        scope = "val; PARTIAL: 128 / 2887 clips, 7 / 150 scenes."
    elif path.stem == "CORE_950":
        scope = "val; PARTIAL: 950 / 2887 clips, 50 / 150 scenes."
    elif path.stem == "VAL":
        cohorts = set(re.findall(r"\|\s*\[[^]]+\]\([^)]+\)\s*\|[^|]+\|\s*(\d+)\s*\|\s*(\d+)\s*\|", text))
        scope = ("val; FULL intended S1 list: 2887 clips / 150 scenes." if cohorts == {("2887", "150")} else
                 "val; PARTIAL/MIXED cohorts: " + "; ".join(f"{n} / 2887 clips, {s} / 150 scenes"
                                                          for n, s in sorted(cohorts)) +
                 ". Per-model clip and scene counts are in the table.")
    elif path.parent.name == "val":
        coverage = re.search(r"(\d+)/2887 clips,\s*(\d+)/150 scenes", text)
        if not coverage:
            raise ValueError(f"Missing explicit val coverage: {path}")
        n, scenes = coverage.groups()
        complete = (n, scenes) == ("2887", "150")
        scope = f"val; {'FULL' if complete else 'PARTIAL'}: {n} / 2887 clips, {scenes} / 150 scenes."
    elif path.stem in ("README", "HAND_BACK", "CORE_FULL", "FIGURES"):
        scope = "val; FULL intended S1 list: 2887 clips / 150 scenes. Traincal cache counts are labelled separately."
    else:
        scope = None
    if scope:
        result = SET_MARKER + "\n**Set:** " + scope + "\n\n" + result
    assert [x for x in text.splitlines() if x.startswith("|")] == [
        x for x in result.splitlines() if x.startswith("|")], "Measured table cells changed"
    return result, tables


def annotate_directory(root, audit=None):
    records = {}
    changes = {}
    for path in sorted(Path(root).rglob("*.md")):
        before = path.read_text(encoding="utf-8")
        after, tables = annotate_text(path, before)
        again, _ = annotate_text(path, after)
        assert after == again, f"Not idempotent: {path}"
        if before != after:
            changes[path] = after
        if tables:
            records[str(path)] = {"tables": tables, "before_sha256": hashlib.sha256(before.encode()).hexdigest(),
                                  "after_sha256": hashlib.sha256(after.encode()).hexdigest(),
                                  "original_table_lines_sha256": hashlib.sha256("\n".join(
                                      x for x in before.splitlines() if x.startswith("|")).encode()).hexdigest(),
                                  "all_original_table_lines_unchanged": True}
    for path, after in changes.items():
        path.write_text(after, encoding="utf-8")
    result = {"reporting_only": True, "metric_recomputation": False, "files": records,
              "labeler_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "table_count": sum(len(v["tables"]) for v in records.values()),
              "kinds": dict(Counter(t["kind"] for v in records.values() for t in v["tables"]))}
    if audit:
        Path(audit).write_text(json.dumps(result, indent=2) + "\n")
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--audit", type=Path)
    args = ap.parse_args()
    result = annotate_directory(args.root, args.audit)
    print(json.dumps({k: v for k, v in result.items() if k != "files"}))


if __name__ == "__main__":
    main()
