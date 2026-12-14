"""Refresh auditable report inputs, numbers and tables.

From report/: .venv/Scripts/python scripts/pull_numbers.py --refresh
Omit --refresh to rebuild offline from the committed source snapshots.
Only small reporting artifacts are copied; no model, dataset or experiment runs.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
DATA = ROOT / "data"
SETTLED_COMPARISON_PINS = {"s10": "8614201", "s16": "f5d76cc", "s14-aug": "88a40ad", "g1": "b86d6d0"}
ADDITION_PINS = {"docs/results/s10/budget/N_conditions.md": "ac5b0ac",
                 "docs/results/s10/budget/N_conditions.json": "ac5b0ac",
                 "code/s10/training/lift_head_train.py": {"revision":"8614201", "repository_path":"training/lift_head_train.py"}}
ADDITION_PINS.update({
    "docs/results/s10/budget/P_surround.md":"829fda3d38d44877ce05c53d804c0df14e0085eb",
    "docs/results/s10/budget/P_surround.json":"829fda3d38d44877ce05c53d804c0df14e0085eb",
    "docs/results/s10/budget/P2_choice.json":"829fda3d38d44877ce05c53d804c0df14e0085eb",
    "docs/results/s10/budget/Q_front_reference.md":"39d8a02",
    "docs/results/s10/budget/Q_front_reference.json":"39d8a02",
    "docs/results/s4/NATIVE_POSTPROC.md":{"revision":"12efaac", "ref":"yscdsw/s/s4"},
    "docs/results/s4/R_surround_references.md":{"revision":"12efaac", "ref":"yscdsw/s/s4"},
    "docs/results/s10/priority/unidepth_v2/center_traincal.json":"8614201",
    "code/s1/geometry/recon_pairs.py":{"revision":"9b5afc4","repository_path":"geometry/recon_pairs.py"},
    "code/s1/eval/gt_filter.py":{"revision":"9b5afc4","repository_path":"eval/gt_filter.py"},
    "code/s1/datasets/nuscenes_io.py":{"revision":"9b5afc4","repository_path":"datasets/nuscenes_io.py"},
    "code/s1/datasets/lists/README.md":{"revision":"9b5afc4","repository_path":"datasets/lists/README.md"},
    "code/s3/perception/detector_experiment.py":{"revision":"ce0e3df","repository_path":"perception/detector_experiment.py"},
    "code/s10/training/lift_head_scaled.py":{"revision":"8614201","repository_path":"training/lift_head_scaled.py"},
    "code/s10/training/lift_head_confidence.py":{"revision":"8614201","repository_path":"training/lift_head_confidence.py"},
    "code/s10/training/lift_head_metric3d.py":{"revision":"8614201","repository_path":"training/lift_head_metric3d.py"},
    "code/g1/geometry/g1_transfer.py":{"revision":"b86d6d0","repository_path":"geometry/g1_transfer.py"},
    "code/s10/training/lift_head_features.py":{"revision":"8614201","repository_path":"training/lift_head_features.py"},
    "code/s10/training/lift_head_fair.py":{"revision":"8614201","repository_path":"training/lift_head_fair.py"},
    "code/s10/geometry/center.py":{"revision":"8614201","repository_path":"geometry/center.py"},
    "code/s10/eval/metrics.py":{"revision":"8614201","repository_path":"eval/metrics.py"},
    "code/s2/geometry/scale_fusion.py":{"revision":"a782514","repository_path":"geometry/scale_fusion.py"},
    "code/s14-aug/training/s14_variants_train.py":{"revision":"88a40ad","repository_path":"training/s14_variants_train.py"},
    "code/s14-aug/training/s14_object_terms.py":{"revision":"88a40ad","repository_path":"training/s14_object_terms.py"},
    "code/s14-aug/training/s14_geometric.py":{"revision":"88a40ad","repository_path":"training/s14_geometric.py"},
})


def git(*args):
    return subprocess.check_output(["git", *args], cwd=REPO)


def snapshot():
    git("fetch", "yscdsw")
    records = []
    if (DATA / "manifest.json").exists():
        records = [r for r in json.loads((DATA / "manifest.json").read_text(encoding="utf-8"))
                   if r["path"].startswith(("history/", "rows/v6/", "derived/v6/", "remote/runs/s10/producer_replay/"))]
    for stream in ("s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8", "s9", "s10", "s12", "s13", "s14", "s15", "s16", "g1", "s12-s8"):
        ref = f"yscdsw/s/{stream}"
        commit = git("rev-parse", SETTLED_COMPARISON_PINS.get(stream, ref)).decode().strip()
        base = "docs/results/s12/s8" if stream == "s12-s8" else f"docs/results/{stream}"
        paths = git("ls-tree", "-r", "--name-only", commit, base).decode().splitlines()
        if stream == "s1":
            paths += git("ls-tree", "-r", "--name-only", commit, "docs/results/val").decode().splitlines()
        for path in paths:
            small_json = (path.endswith(("training_accounting.json", "provenance.json", "D_zs_plus_ft.json", "F_fair_detector.json", "F_precision_recall.json", "E_mini_exclusion.json")) and stream in ("s7", "s10")
                          or stream == "s16" and path.endswith(".json"))
            comparison_pdf = stream == "s10" and path.endswith("/F_precision_recall.pdf")
            if (not path.endswith(".md") and not small_json and not comparison_pdf) or any(t in path for t in ("/mini/", "/smoke/", "/takeover_smoke/", "/mini_smoke/")):
                continue
            keep = (path == f"docs/results/{stream}/README.md"
                    or stream in ("s2", "s3", "s4", "s5", "s6", "s7", "s13", "s14", "s15", "s16", "g1", "s12-s8")
                    or stream == "s1" and ("/labelled/val/" in path or path.endswith("planner_sync.md"))
                    or stream == "s8" and ("/val/" in path or path.endswith(("OVERVIEW.md", "FINAL2.md")))
                    or stream == "s9" and any(t in path for t in ("/vggt_full_phase2/", "/final_budget_1/"))
                    or stream == "s10" and any(t in path for t in ("/priority/", "/learning_curve/", "/source_matrix/", "/budget/", "/detector_transfer/"))
                    or stream == "s12")
            if not keep:
                continue
            raw = git("show", f"{commit}:{path}")
            dest = DATA / "sources" / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(raw)
            records.append({"path": path, "ref": ref, "commit": commit,
                            "sha256": hashlib.sha256(raw).hexdigest()})
    # Unpublished diagnosis and inventories are read once from the named NAS records.
    project = "/mnt/workspace/users/tianjun/research/cs543"
    remote_files = {
        "s14": ["runs/s14/config.json", "runs/s14/splits.json", "runs/s14/report_inputs.json", "wt/s14/docs/results/s14/diagnosis.md"],
        "g1": ["runs/g1/manifest.json", "runs/g1/kitti_data.json", "runs/g1/final_2.json", "runs/g1/source_traincal.json", "runs/g1/source_700.json"],
    }
    remote_files["g1"] += [f"runs/g1/heads/M3_{target}.json" for target in ("CAM_BACK", "CAM_FRONT_LEFT", "KITTI")]
    remote_files["g1"] += [f"runs/g1/cohorts/{target}_{split}.json" for target in ("CAM_BACK", "CAM_FRONT_LEFT") for split in ("traincal", "val")]
    remote_files["g1"] += ["runs/g1/cohorts/KITTI_train.json", "runs/g1/cohorts/KITTI_val.json"]
    for stream, paths in remote_files.items():
        commit = git("rev-parse", f"yscdsw/s/{stream}").decode().strip()
        dirty = subprocess.check_output(["ssh", "yscdsw", f"git -C {project}/wt/{stream} status --porcelain"], text=True).strip()
        for remote in paths:
            raw = subprocess.check_output(["ssh", "yscdsw", f"cat {project}/{remote}"])
            path = "remote/" + remote
            dest = DATA / "sources" / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(raw)
            records.append({"path": path, "ref": f"yscdsw/s/{stream} plus named NAS file", "commit": commit,
                            "remote_path": project + "/" + remote, "dirty": dirty,
                            "sha256": hashlib.sha256(raw).hexdigest()})
    DATA.mkdir(exist_ok=True)
    for stream, path in (("s10", "geometry/lift.py"), ("s10", "geometry/lift_head.py"), ("s7", "training/common.py")):
        ref = "yscdsw/s/" + stream
        commit = git("rev-parse", ref).decode().strip()
        raw = git("show", commit + ":" + path)
        destination = "code/" + stream + "/" + path
        dest = DATA / "sources" / destination
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw)
        records.append({"path": destination, "ref": ref, "commit": commit, "sha256": hashlib.sha256(raw).hexdigest()})
    records = list({r["path"]: r for r in records}.values())
    (DATA / "manifest.json").write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"Snapshotted {len(records)} reporting files at recorded commits")
    snapshot_comparison(fetch=False)


def snapshot_comparison(fetch=True):
    """Refresh the exact settled comparison revisions, leaving other streams pinned."""
    if fetch:
        git("fetch", "yscdsw")
    records = json.loads((DATA / "manifest.json").read_text(encoding="utf-8"))
    # Earlier ensemble analyses remain historical, rather than silently changing
    # their reference model when the new selected backbone changes.
    if not any(r["path"].startswith("history/pass4/docs/results/s16/") for r in records):
        for r in list(records):
            if r["path"].startswith("docs/results/s16/"):
                path = "history/pass4/" + r["path"]
                dest = DATA / "sources" / path
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes((DATA / "sources" / r["path"]).read_bytes())
                records.append({**r, "path": path, "repository_path": r["path"]})
    pins = SETTLED_COMPARISON_PINS
    for stream, revision in pins.items():
        commit = git("rev-parse", revision).decode().strip()
        base = "docs/results/s14/" if stream == "s14-aug" else f"docs/results/{stream}/"
        tree = git("ls-tree", "-r", "--name-only", commit, base).decode().splitlines()
        existing = {r["path"] for r in records if r["path"].startswith(base)}
        chosen = [p for p in tree if stream != "s14-aug" and p in existing or stream == "s16" and p.endswith((".md", ".json"))
                  or stream == "s10" and p.rsplit("/", 1)[-1].startswith(("E_mini_exclusion.", "F_fair_detector.", "F_precision_recall.", "G_confidence_head.", "G_precision_recall.", "M_metric3d_backbone.", "M_stage_A.", "M_curve.", "M_precision_recall.", "M_H_threshold_precision_recall.", "H_end_to_end_scaled.", "H_precision_recall."))
                  or stream == "g1" and p.rsplit("/", 1)[-1].startswith(("K_",))
                  or stream == "s14-aug" and p.rsplit("/", 1)[-1] in ("variants.md", "variants_item3.md", "ring_checks.md", "diagnosis_examples_all_variants.png")]
        for path in chosen:
            raw = git("show", commit + ":" + path)
            dest = DATA / "sources" / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(raw)
            records = [r for r in records if r["path"] != path]
            records.append({"path": path, "ref": "yscdsw/s/" + stream, "commit": commit,
                            "sha256": hashlib.sha256(raw).hexdigest()})
    commit = git("rev-parse", pins["s14-aug"]).decode().strip()
    source = "training/s14_rings.py"
    path = "code/s14-aug/" + source
    raw = git("show", commit + ":" + source)
    dest = DATA / "sources" / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(raw)
    records = [r for r in records if r["path"] != path]
    records.append({"path": path, "ref": "yscdsw/s/s14-aug", "commit": commit,
                    "repository_path": source, "sha256": hashlib.sha256(raw).hexdigest()})
    for path, pin in ADDITION_PINS.items():
        revision = pin["revision"] if isinstance(pin, dict) else pin
        source_path = pin.get("repository_path",path) if isinstance(pin, dict) else path
        commit = git("rev-parse", revision).decode().strip()
        raw = git("show", commit + ":" + source_path)
        dest = DATA / "sources" / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw)
        records = [r for r in records if r["path"] != path]
        source_ref=pin.get("ref", "yscdsw/s/s10, addition only") if isinstance(pin,dict) else "yscdsw/s/s10, addition only"
        records.append({"path": path, "repository_path": source_path, "ref": source_ref, "commit": commit,
                        "sha256": hashlib.sha256(raw).hexdigest()})
    (DATA / "manifest.json").write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("Pinned settled detector, metric-depth and corrected-adaptation reporting sources")


def clean(s):
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    return s.replace("`", "").replace("**", "").strip()


def tables(path):
    """Markdown tables as (heading context, list of dictionaries); keep source precision."""
    lines = (DATA / "sources" / path).read_text(encoding="utf-8").splitlines()
    context = ""
    out = []
    i = 0
    while i < len(lines):
        if lines[i].startswith("#"):
            context = lines[i].lstrip("# ")
        if lines[i].startswith("|") and i + 1 < len(lines) and re.match(r"\|[ :|\-]+\|", lines[i + 1]):
            headers = [clean(x) for x in lines[i].strip("|").split("|")]
            # S2 has two 'after' columns (AbsRel and ratio). Do not overwrite the first.
            occurrences = {}
            unique = []
            for h in headers:
                occurrences[h] = occurrences.get(h, 0) + 1
                unique.append(h if occurrences[h] == 1 else f"{h} [{occurrences[h]}]")
            headers = unique
            rows = []
            i += 2
            while i < len(lines) and lines[i].startswith("|"):
                cells = [clean(x) for x in lines[i].strip("|").split("|")]
                if len(cells) == len(headers):
                    rows.append(dict(zip(headers, cells)))
                i += 1
            out.append((context, rows))
        else:
            i += 1
    return out


def source_paths(stream, suffix):
    return [r["path"] for r in MANIFEST if r["path"].startswith(f"docs/results/{stream}/") and r["path"].endswith(suffix)]


def tex(s):
    from report_labels import display
    s = display(str(s))
    return (str(s).replace("\\", r"\textbackslash{}")
            .replace("_", r"\_").replace("%", r"\%").replace("&", r"\&")
            .replace("–", "--").replace("−", "-").replace("≥", r"$\ge$")
            .replace("π", r"$\pi$").replace("³", "3").replace("Δ", r"$\Delta$"))


def floats(s):
    return [float(x) for x in re.findall(r"[+-]?\d+(?:\.\d+)?(?:e[+-]?\d+)?", s)]


MANIFEST = []
MACROS = {}
SERIAL = 0


def number(value, path, selector, name=None):
    global SERIAL
    if name is None:
        SERIAL += 1
        name = f"value{SERIAL}"
    if name in MACROS and MACROS[name][0] != str(value):
        raise ValueError(f"Conflicting macro {name}")
    MACROS[name] = (str(value), path, selector)
    return rf"\csname {name}\endcsname"


def metric(s, path, selector, name=None, digits=None, factor=1):
    values = floats(s)
    if digits is not None:
        fmt = lambda v: f"{v * factor:.{digits}f}"
        s = fmt(values[0]) + (" [" + ", ".join(fmt(v) for v in values[1:3]) + "]" if len(values) >= 3 else "")
    else:
        s = s.replace("%", "")
    ref = number(tex(s), path, selector, name)
    if name:
        number(f"{values[0]*factor:.{digits if digits is not None else 1}f}", path, selector + "; point estimate", name + "Point")
    return ref


def write_table(name, headers, rows, aligns=None):
    aligns = aligns or "l" + "r" * (len(headers) - 1)
    content = ["% Generated by scripts/pull_numbers.py; sources in data/manifest.json.",
               rf"\begin{{tabular}}{{@{{}}{aligns}@{{}}}}", r"\toprule",
               " & ".join(headers) + r" \\", r"\midrule"]
    content += [" & ".join(row) + r" \\" for row in rows]
    content += [r"\bottomrule", r"\end{tabular}"]
    (ROOT / "tables" / f"{name}.tex").write_text("\n".join(content) + "\n", encoding="utf-8", newline="\n")


def build():
    inventory = "docs/results/s1/labelled/val/planner_sync.md"
    counts = tables(inventory)[0][1]
    datarows = []
    for split, tag in (("val", "Val"), ("traincal", "Traincal")):
        row = next(r for r in counts if r["set"] == split)
        names = {"scenes": "Scenes", "clips/reference images": "Clips", "unique input images": "Images",
                 "scored cars": "Cars", "scored pedestrians": "Peds"}
        vals = {col: number(row[col], inventory, split + "/" + col, "n" + tag + end) for col, end in names.items()}
        datarows.append([split] + [vals[k] for k in names])
    s7 = "docs/results/s7/README.md"
    ft = (DATA / "sources" / s7).read_text(encoding="utf-8")
    s7 = "docs/results/s7/training_accounting.json"
    accounting = json.loads((DATA / "sources" / s7).read_text(encoding="utf-8"))["ft_metric"]["manifest"]
    train = [number(accounting["train"][k], s7, "ft_metric/manifest/train/" + k, n) for k, n in zip(("n_scenes", "n_clips", "n_unique_images"), ("nFtTrainScenes", "nFtTrainClips", "nFtTrainImages"))]
    held_key = next(k for k in ("heldout", "held_out", "monitor") if k in accounting)
    held = [number(accounting[held_key][k], s7, "ft_metric/manifest/" + held_key + "/" + k, n) for k, n in zip(("n_scenes", "n_clips", "n_unique_images"), ("nHeldoutScenes", "nFtHeldoutClips", "nFtHeldoutImages"))]
    datarows += [["Fine-tuning train"] + train + [r"\tbd", r"\tbd"], ["Held-out train monitor"] + held + [r"\tbd", r"\tbd"]]
    kread = "docs/results/s6/README.md"
    kt = (DATA / "sources" / kread).read_text(encoding="utf-8")
    km = re.search(r"Clips: (\d+) consecutive frames.*?: (\d+) clips \((.*?)\)\.", kt, re.S)
    assert km
    sequences = re.findall(r"(\d\d): (\d+)", km[3])
    number(len(sequences), kread, "Clips: sequence inventory", "nKittiSeqs")
    number(", ".join(x[0] for x in sequences), kread, "Clips: sequence inventory", "kittiSeqList")
    nk = int(km[2])
    number(nk, kread, "Clips: total", "nKittiClips")
    number(nk * int(km[1]), kread, "Clips: total times frames; clips do not overlap", "nKittiImages")
    datarows += [["SemanticKITTI", r"\nKittiSeqs{} seq.", r"\nKittiClips", r"\nKittiImages", "--", "--"]]
    write_table("data", ["set", "scenes", "clips", "images", "cars", "pedestrians"], datarows)
    for name, pattern in (("kittiBlocks", r"\((\d+) blocks over the full set"), ("kittiBlockLen", r"blocks of (\d+) consecutive"),
                          ("kittiMinPts", r"at least (\d+) points")):
        m = re.search(pattern, kt)
        if not m and name == "kittiMinPts":
            m = re.search(r"[≥>=]+\s*(\d+)\s*(?:LiDAR )?points", kt)
        assert m, name
        number(m[1], kread, pattern, name)
    for name, pattern in (("kittiMovCar", r"moving car (\d+)"), ("kittiMovPed", r"person (\d+), two-wheeler"),
                          ("kittiMovTwo", r"two-wheeler (\d+), large vehicle"), ("kittiMovLarge", r"large vehicle (\d+);"),
                          ("kittiStatCar", r"static car (\d+)"), ("kittiStatPed", r"static car \d+, person (\d+)"),
                          ("kittiStatTwo", r"static car \d+, person \d+, two-wheeler (\d+)"),
                          ("kittiStatLarge", r"static car \d+, person \d+, two-wheeler \d+, large vehicle (\d+)")):
        m = re.search(pattern, kt)
        assert m, name
        number(m[1], kread, pattern, name)
    number(sum(int(MACROS[k][0]) for k in ("kittiMovCar", "kittiMovPed", "kittiMovTwo", "kittiMovLarge")), kread, "sum moving class-group observations", "kittiMovInstFrames")

    # Full-val localization; retain source point precision and published scene intervals.
    s1 = "docs/results/s1/labelled/val/localization_oracle_gt.md"
    def loc(path, run, cls, key="center_prior"):
        candidates = [rows for h, rows in tables(path) if f"`{key}`" in h and rows and "run / class" in rows[0] and "N" in rows[0]]
        assert len(candidates) == 1, (path, key)
        base = next(r for r in candidates[0] if r["run / class"] == f"{run} / {cls}")
        n = base["N"]
        assert int(n) == int(MACROS["nValCars" if cls == "car" else "nValPeds"][0]), (path, n)
        ci = next(r for h, rows in tables(path) if f"`{key}`" in h for r in rows
                  if "run / class" in r and "N" not in r and r["run / class"] == f"{run} / {cls}")
        return {**base, **ci, "path": path, "run": run, "class": cls, "key": key}

    labels = {"lidar_oracle": "LiDAR in mask", "vggt": "VGGT", "cut3r": "CUT3R", "mast3r": "MASt3R (pairs)",
              "monst3r": "MonST3R (pairs)", "dav2_metric": "Depth Anything V2", "pi3": "Pi3", "unidepth_v2": "UniDepth V2 (K)",
              "vggt_omega": r"VGGT-$\Omega$ (416)", "mapanything": "MapAnything (images)", "mapanything_k": "MapAnything (K)",
              "mapanything_kp": "MapAnything (K, poses)", "da3_metric": "Depth Anything 3 Metric"}
    short = {"lidar_oracle": "Lidar", "vggt": "Vggt", "cut3r": "Cut", "mast3r": "Mast", "monst3r": "Monst",
             "dav2_metric": "Dav", "pi3": "Pi", "unidepth_v2": "Uni", "vggt_omega": "Omega", "mapanything": "Map", "mapanything_k": "MapK", "mapanything_kp": "MapKP", "da3_metric": "DaThree"}
    all_loc = {}
    mainrows = []
    main_models = ["lidar_oracle", "vggt", "cut3r", "mast3r", "monst3r", "dav2_metric", "pi3", "vggt_omega", "mapanything", "mapanything_k", "mapanything_kp", "da3_metric", "unidepth_v2"]
    def locmetric(r, field, name=None):
        return metric(r[field], r["path"], f'{r["key"]}/{r["run"]}/{r["class"]}/{field}', name)
    for model in main_models:
        p = s1 if model in main_models[:6] else f"docs/results/s5/val/{model}_localization.md"
        run = model + ("/native" if model == "lidar_oracle" else "/lidar")
        pair = [loc(p, run, c) for c in ("car", "pedestrian")]
        all_loc[model] = pair
        vals = []
        for r, c in zip(pair, ("Car", "Ped")):
            vals.append(locmetric(r, "R@2", "main" + short[model] + c))
            locmetric(r, "R@1", "one" + short[model] + c)
            locmetric(r, "median err (m)", "err" + short[model] + c)
        mainrows.append([labels[model], "L", *vals])
    native = [loc("docs/results/s5/val/unidepth_v2_localization.md", "unidepth_v2/native", c) for c in ("car", "pedestrian")]
    mainrows.append(["UniDepth V2 (K), native", "F", *[locmetric(r, "R@2", "nativeUni" + c) for r, c in zip(native, ("Car", "Ped"))]])
    for model, scale, tier, label in (("pi3", "mono_depth.unidepth_v2", "F", "Pi3, UniDepth scale"), ("mapanything_kp", "native", "O", "MapAnything (K, poses), native"), ("vggt", "ego_motion", "O", "VGGT, dataset-pose scale")):
        p = s1 if model == "vggt" else f"docs/results/s5/val/{model}_localization.md"
        mainrows.append([label, tier, *[locmetric(loc(p, model + "/" + scale, c), "R@2") for c in ("car", "pedestrian")]])
    s4 = "docs/results/s4/val.md"
    det = {}
    for model, tag in (("pgd", "Pgd"), ("fcos3d", "Fcos")):
        rows = next(rows for h, rows in tables(s4) if h == model + "/native" and rows and "group" in rows[0])
        det[model] = [next(r for r in rows if r["group"] == c) for c in ("car", "pedestrian")]
        mainrows.append([model.upper() if model == "pgd" else "FCOS3D", "F, trained", *[metric(r["R@2"], s4, model + "/" + c, "main" + tag + c) for r, c in zip(det[model], ("Car", "Ped"))]])
        for r, c in zip(det[model], ("Car", "Ped")):
            metric(r["R@1"], s4, model + "/" + c + "/R@1", "one" + tag + c)
    write_table("main", ["depth source / detector", "tier", r"car R@2 [95\%]", r"pedestrian R@2 [95\%]"], mainrows, "llrr")

    # S2 stages are eligible only when the declared val cohort is complete.
    stagepaths = {}
    for p in source_paths("s2", "/headline.md"):
        text = (DATA / "sources" / p).read_text(encoding="utf-8")
        if "2887 official val clips; 150 scenes" in text:
            stagepaths[p.split("/")[-2].rsplit("_", 1)[0]] = p.rsplit("/", 1)[0]
    assert "pi3" in stagepaths
    selectedrows, scalerows, centrerows, correctionrows = [], [], [], []
    plot = {"budget": [], "depth": [], "recall_range": [], "learning": [], "kitti": {}, "frames": []}
    for model, stem in sorted(stagepaths.items()):
        p = stem + "/headline.md"
        rows = tables(p)[0][1]
        for r in rows:
            bits = r["subset / run / key / tier"].split(" / ")
            if bits[1].startswith(model + "/"):
                scale_label = bits[1].split("/", 1)[1]
                scale_label = "LiDAR" if scale_label == "lidar" else "constant (F)" if scale_label == "constant" else "native (F)" if scale_label == "native" else "fusion (F)"
                selectedrows.append([labels.get(model, tex(model)), scale_label, "car" if bits[0] == "car" else "ped.",
                                     number(r["N GT"], p, bits[0] + "/N"), metric(r["R@1"], p, r["subset / run / key / tier"] + "/R@1"),
                                     metric(r["R@2"], p, r["subset / run / key / tier"] + "/R@2", "selected" + short.get(model, model.title()) + ("Car" if bits[0] == "car" else "Ped") + ("Lidar" if bits[1].endswith("/lidar") else "Const" if bits[1].endswith("/constant") else "Free")),
                                     metric(r["median_error"], p, r["subset / run / key / tier"] + "/median")])
        p = stem + "/scale_sources.md"
        rows = tables(p)[0][1]
        chosen = re.search(r"frozen on traincal: `([^`]+)`", (DATA / "sources" / p).read_text(encoding="utf-8"))[1]
        for method in dict.fromkeys(("ego_motion", "ego_motion_can", "mono_depth.unidepth_v2", "constant", chosen)):
            r = next((r for r in rows if r["method"] == method), None)
            if r is None:
                continue
            if model != "pi3" and method not in ("constant", chosen):
                continue
            alias = {"ego_motion": "dataset poses", "ego_motion_can": "wheel odometry", "mono_depth.unidepth_v2": "UniDepth scale", "constant": "constant", chosen: "selected native" if chosen == "native" else "selected fusion"}[method]
            scalerows.append([labels.get(model, tex(model)).replace(" (pairs)", "").replace(" (K)", ""), alias, "O" if "upper bound" in r["tier"] else "F",
                              number(r["valid / reference clips"].replace(" / ", "/"), p, method + "/valid"),
                              metric(r["median scale / LiDAR"], p, method + "/ratio"),
                              metric(r["within 10%, all"], p, method + "/within10", "scalePi" + {"ego_motion": "Pose", "ego_motion_can": "Wheel", "mono_depth.unidepth_v2": "Uni", "constant": "Const", chosen: "Fused"}[method] if model == "pi3" else None)])
        # Main centre table: use one complete stage with all LiDAR estimators.
        if model == "pi3":
            p = stem + "/centre_estimators.md"
            rows = tables(p)[0][1]
            for cls in ("car", "pedestrian"):
                for key in ("center", "center_prior", "center_bbox_ray", "center_extent", "center_core", "center_lshape"):
                    identity = f"{cls} / lidar_oracle/native / {key} / LiDAR"
                    r = next(r for r in rows if r["subset / run / key / tier"] == identity)
                    centrerows.append(["car" if cls == "car" else "ped.", tex(key.replace("center", "centre")),
                                       number(r["N lifted"], p, identity + "/finite"),
                                       metric(r["R@1"], p, identity + "/R@1", "centre" + key.replace("_", "").title() + cls.title() + "One"),
                                       metric(r["R@2"], p, identity + "/R@2"), metric(r["median_error"], p, identity + "/median")])
        p = stem + "/depth_correction.md"
        rows = tables(p)[0][1]
        for r in rows:
            if ("/ background / 30-50" in r["source / tier / region / range m"]
                    and r["source / tier / region / range m"].startswith(chosen + " /")):
                correctionrows.append([labels.get(model, tex(model)), number(r["clips / points / scenes"], p, "far support"),
                                       metric(r["AbsRel before"], p, "far AbsRel before"), metric(r["after"], p, "far AbsRel after"),
                                       metric(r["paired delta AbsRel"], p, "far paired change")])
    write_table("centers", ["class", "LiDAR depth rule", "finite n", r"R@1 [95\%]", r"R@2 [95\%]", r"median m [95\%]"], centrerows, "llrrrr")
    write_table("scale", ["model", "scale source", "tier", "valid/total", r"$s/s_L$ [95\%]", r"within 10\% [95\%]"], scalerows, "lllrrr")
    # Source names wrap in a dedicated appendix table rather than reducing font size.
    write_table("selected", ["model", "scale", "class", r"R@1 [95\%]", r"R@2 [95\%]", r"median m [95\%]"], [r[:3] + r[4:] for r in selectedrows], "lllrrr")
    write_table("range", ["model", "clips / points / scenes", "AbsRel before", "after", r"paired change [95\%]"], correctionrows, "lrrrr")

    # Head results: fixed oracle identity. S4 rematching is a separate table.
    headrows, rematchrows = [], []
    headpairs = {}
    for model, folder in (("unidepth_v2", "unidepth_v2"), ("lidar_oracle", "lidar_oracle")):
        p = f"docs/results/s10/priority/{folder}/headline.md"
        rows = tables(p)[0][1]
        headpairs[model] = {}
        for cls, c in (("car", "Car"), ("pedestrian", "Ped")):
            for key, label in (("center_extent" if cls == "car" else "center_q", "geometric reference"), ("center_head", "GBT head"), ("center_head_mlp", "MLP head"), ("center_head_shuffled", "shuffled target")):
                r = next(r for r in rows if r["class"] == cls and r["key"] == key)
                tag = "head" + short[model] + c + {"center_head": "Gbt", "center_head_mlp": "Mlp", "center_head_shuffled": "Shuffle"}.get(key, "Geom")
                headrows.append(["UniDepth native" if model == "unidepth_v2" else "LiDAR", "car" if cls == "car" else "ped.", label,
                                 number(r["N objects (scenes)"], p, cls + "/n (nonempty scenes)"),
                                 metric(r["R@1 [95%]"], p, cls + "/" + key + "/R@1", tag + "One"),
                                 metric(r["R@2 [95%]"], p, cls + "/" + key + "/R@2", tag),
                                 metric(r["median BEV m [95%]"], p, cls + "/" + key + "/median")])
                if key == "center_head":
                    headpairs[model][cls] = {"R@1": r["R@1 [95%]"], "R@2": r["R@2 [95%]"]}
        p = f"docs/results/s10/priority/{folder}/s4_comparison.md"
        rows = tables(p)[0][1]
        for cls, c in (("car", "Car"), ("pedestrian", "Ped")):
            run = model + "/native/center_head"
            r = next(r for r in rows if r["method/key"] == run and r["class"] == cls)
            rematchrows.append(["UniDepth native head" if model == "unidepth_v2" else "LiDAR head", "car" if cls == "car" else "ped.",
                                number(r["N GT"], p, run + "/" + cls + "/n"), metric(r["R@1"], p, run + "/" + cls + "/R@1"),
                                metric(r["R@2"], p, run + "/" + cls + "/R@2", "matched" + short[model] + c),
                                metric(r["median BEV m"], p, run + "/" + cls + "/median")])
    for model in ("pgd", "fcos3d"):
        for r, cls in zip(det[model], ("car", "ped.")):
            rematchrows.append([model.upper(), cls, number(r["N GT"], s4, model + "/" + cls + "/n"), metric(r["R@1"], s4, model + "/" + cls + "/R@1"), metric(r["R@2"], s4, model + "/" + cls + "/R@2"), metric(r["median BEV"], s4, model + "/" + cls + "/median")])
    write_table("head", ["depth", "class", "rule", r"R@1 [95\%]", r"R@2 [95\%]", r"median m [95\%]"], [r[:3] + r[4:] for r in headrows], "lllrrr")
    write_table("matched", ["method", "class", "n", r"R@1 [95\%]", r"R@2 [95\%]", r"matched median m [95\%]"], rematchrows, "llrrrr")
    p = "docs/results/s10/priority/unidepth_v2/tables.md"
    for cls, c in (("car", "Car"), ("pedestrian", "Ped")):
        for key, tag in (("center_head", "gainHeadUni" + c), ("center_head_shuffled", "lossShuffleUni" + c)):
            r = next(r for h, rows in tables(p) for r in rows if r.get("subset / key") == cls + " / " + key)
            for threshold, end in (("1", "One"), ("2", "Two")):
                col = next(k for k in r if k.startswith("ΔR@" + threshold))
                metric(r[col], p, cls + "/" + key + "/" + col, tag + end)
    for model, key, label in (("vggt", "center", "VGGT surface, LiDAR scale"), ("vggt", "center_prior", "VGGT prior, LiDAR scale"), ("pi3", "center_prior", "Pi3 prior, LiDAR scale"), ("unidepth_v2", "center_prior", "UniDepth prior, native scale"), ("lidar_oracle", "center_prior", "LiDAR prior")):
        p = s1 if model in ("vggt", "lidar_oracle") else f"docs/results/s5/val/{model}_localization.md"
        run = model + ("/native" if model in ("unidepth_v2", "lidar_oracle") else "/lidar")
        pair = [loc(p, run, c, key) for c in ("car", "pedestrian")]
        plot["budget"].append({"label": label, "classes": [{"R@1": r["R@1"], "R@2": r["R@2"]} for r in pair], "path": p})
    for model, label in (("unidepth_v2", "UniDepth GBT, native scale"), ("lidar_oracle", "LiDAR GBT")):
        plot["budget"].append({"label": label, "classes": [headpairs[model][c] for c in ("car", "pedestrian")], "path": f"docs/results/s10/priority/{model}/headline.md"})
    for model in ("pgd", "fcos3d"):
        plot["budget"].append({"label": model.upper() + " (trained detector)", "classes": det[model], "path": s4})

    # Published background ratio and per-object range strata (no new evaluation).
    dr = []
    for model in ("vggt", "cut3r", "mast3r", "monst3r", "dav2_metric", "pi3", "unidepth_v2"):
        p = "docs/results/s1/labelled/val/depth.md" if model in main_models[:6] else f"docs/results/s5/val/{model}_depth.md"
        rows = next(rows for h, rows in tables(p) if h == model + "/lidar" and rows and "where / range (m)" in rows[0])
        vals = []
        ns = []
        for b in ("0–10", "10–20", "20–30", "30–50"):
            r = next(r for r in rows if r["where / range (m)"] == "background / " + b)
            vals.append(float(r["median ratio"]))
            ns.append(int(r["LiDAR points"]))
        plot["depth"].append({"model": labels[model], "ratios": vals, "n_points": ns, "path": p})
        dr.append([labels[model]] + [number(str(v), p, "background / " + b + "/median ratio", "ratio" + short[model] + suffix) for v, b, suffix in zip(vals, ("0-10", "10-20", "20-30", "30-50"), ("Near", "Ten", "Twenty", "Far"))])
        pair = all_loc[model]
        pp = pair[0]["path"]
        rr = next(rows for h, rows in tables(pp) if "center_prior" in h and rows and "run / range (m)" in rows[0])
        selected = [r for r in rr if r["run / range (m)"].startswith(model + "/lidar /")]
        plot["recall_range"].append({"model": labels[model], "class": "pooled eligible car/pedestrian", "rows": selected, "path": pp})
    write_table("depthratio", ["depth source", "0--10 m", "10--20 m", "20--30 m", "30--50 m"], dr)
    plot["recall_by_class"] = []
    for cls in ("car", "pedestrian"):
        for source, key, label in (("unidepth_v2", "center_head", "UniDepth native GBT"), ("lidar_oracle", "center_head", "LiDAR GBT"), ("pi3", "center_prior", "Pi3 prior, LiDAR scale"), ("pgd", "detector", "PGD (detection matching)")):
            if source in ("unidepth_v2", "lidar_oracle"):
                p = f"docs/results/s10/priority/{source}/tables.md"
                all_rows = [r for h, rows in tables(p) for r in rows if "subset / key" in r]
            elif source == "pi3":
                p = stagepaths["pi3"] + "/centre_estimators.md"
                all_rows = tables(p)[0][1]
            else:
                p = s4
                all_rows = next(rows for h, rows in tables(p) if h == "pgd/native" and rows and "group" in rows[0])
            rr = []
            for b in ("0-10", "10-20", "20-30", "30-50"):
                if source in ("unidepth_v2", "lidar_oracle"):
                    r = next(r for r in all_rows if r["subset / key"] == cls + ", " + b.replace("-", "–") + " m / " + key)
                    n = int(floats(r["N objects (scenes)"])[0])
                elif source == "pi3":
                    identity = f"{cls} / {b} m / pi3/lidar / center_prior / LiDAR"
                    r = next(r for r in all_rows if r["subset / run / key / tier"] == identity)
                    n = int(r["N GT"])
                else:
                    source_bin = "30-40" if cls == "pedestrian" and b == "30-50" else b
                    r = next(r for r in all_rows if r["group"] == cls + "/range/" + source_bin)
                    n = int(r["N GT"])
                rr.append({"range": b, "n": n, "R@2": r["R@2"]})
            assert sum(r["n"] for r in rr) == int(MACROS["nValCars" if cls == "car" else "nValPeds"][0])
            plot["recall_by_class"].append({"class": cls, "model": label, "rows": rr, "path": p})

    # Track fusion: only complete intended clip lists; use paired changes, not a blanket failure claim.
    trackrows = []
    p = "docs/results/s8/OVERVIEW.md"
    for r in tables(p)[1][1]:
        identity = r["run / class"]
        run, cls = identity.rsplit(" / ", 1)
        if int(r["N GT"]) != int(MACROS["nValCars" if cls == "car" else "nValPeds"][0]):
            continue
        for method, col, change in (("Single", "single R@2 % [95%]", None), ("KF", "KF R@2 % [95%]", "paired KF change pp [95%]"), ("RTS", "RTS R@2 % [95%]", "paired RTS change pp [95%]")):
            tag = "track" + ("Lidar" if run.startswith("lidar_oracle") else "Dav") + cls.title() + method.title()
            trackrows.append(["LiDAR" if run.startswith("lidar_oracle") else "DAV2, focal scale", "car" if cls == "car" else "ped.", method,
                              number(r["N GT"], p, identity + "/n"), metric(r[col], p, identity + "/" + method, tag, digits=1),
                              metric(r[change], p, identity + "/" + method + "/paired delta", tag + "Delta", digits=1) if change else "--"])
    assert len(trackrows) >= 12
    write_table("tracks", ["input depth / scale", "class", "method", "n", r"R@2 [95\%]", r"$\Delta$R@2 pp [95\%]"], trackrows, "ll l r r r")

    # Masking mean-fill interventions cover full val. Blur and CUT3R remain partial and are omitted.
    p = "docs/results/s9/val/vggt_full_phase2/exact_primary_tables.md"
    maskrows = []
    for r in tables(p)[0][1]:
        if "blur" in r["variant"]:
            continue
        m = r["split / metric"]
        if m not in ("all / depth_abs_rel_0_80", "all / ground_plane_within10", "all/pedestrian/all/lidar / recall2"):
            continue
        f = 100 if "within10" in m or "recall2" in m else 1
        d = 1 if f == 100 else 4
        tag = "mask" + r["variant"].removeprefix("vggt_s9_").replace("_", "").title() + ("Depth" if f == 1 else "Scale" if "within10" in m else "Ped")
        maskrows.append([tex(r["variant"].removeprefix("vggt_s9_")), "depth AbsRel" if f == 1 else r"scale within 10\% (\%)" if "within10" in m else r"ped. R@2 (\%)",
                         number(r["n"], p, r["variant"] + "/" + m + "/n"),
                         metric(r["baseline"], p, r["variant"] + "/" + m + "/baseline", digits=d, factor=f),
                         metric(r["masked"], p, r["variant"] + "/" + m + "/masked", digits=d, factor=f),
                         metric(r["delta [95% CI]"], p, r["variant"] + "/" + m + "/paired delta", tag, digits=d, factor=f)])
    write_table("masking", ["VGGT intervention", "metric", "n", "baseline", "masked", r"paired change [95\%]"], maskrows, "llrrrr")

    # S6 is a separate dataset/protocol. Generate all legacy prose aliases from its source table.
    p = "docs/results/s6/summary_all.md"
    tabs = tables(p)
    bg = next(rows for h, rows in tabs if h.startswith("Scale fit `static`"))
    gaps = next(rows for h, rows in tabs if h.startswith("Range-matched gap"))
    diffs = next(rows for h, rows in tabs if h.startswith("Gap minus the single-image"))
    far = next(rows for h, rows in tabs if h.startswith("Static background only:"))
    frames = next(rows for h, rows in tabs if h.startswith("vggt input frames:"))
    krows = []
    def splitmetric(s, name, selector):
        values = floats(s)
        number(f"{values[0]:.1f}" if "Ratio" not in selector else f"{values[0]:.3f}", p, selector, name)
        if len(values) >= 3:
            number("[" + ", ".join(f"{v:.1f}" if "Ratio" not in selector else f"{v:.3f}" for v in values[1:3]) + "]", p, selector + "/95% CI", name + "CI")
    for model in ("vggt", "vggt_n1", "cut3r", "mast3r", "monst3r", "dav2_metric", "pi3", "unidepth_v2", "mapanything"):
        tag = {**short, "vggt_n1": "VggtOne"}[model]
        b = next(r for r in bg if r["run"] == model)
        g = next(r for r in gaps if r["run"] == model)
        f = next(r for r in far if r["run"] == model and r["fit"] == "static")
        number(floats(b["background"])[0], p, model + "/background AbsRel", "kbg" + tag)
        splitmetric(f["30-50"], "krFar" + tag, model + "/Ratio 30-50")
        splitmetric(g["car abs"], "kgCar" + tag, model + "/car gap")
        splitmetric(g["person abs"], "kgPed" + tag, model + "/person gap")
        splitmetric(g["all abs"], "kgAll" + tag, model + "/all gap")
        d = next((r for r in diffs if r["run"] == model), None)
        if d:
            splitmetric(d["car"], "kdCar" + tag, model + "/car gap minus DA V2")
            splitmetric(d["all"], "kdAll" + tag, model + "/all gap minus DA V2")
        krows.append([labels.get(model, "VGGT (one frame)"), metric(b["background"], p, model + "/background"), metric(f["30-50"], p, model + "/far ratio"), metric(g["car abs"], p, model + "/car gap"), metric(g["person abs"], p, model + "/person gap")])
        plot["kitti"][model] = {"gap": g, "far": f, "background": b}
    splitmetric(next(r for r in gaps if r["run"] == "vggt")["car signed"], "kgCarSignedVggt", "vggt/car signed gap")
    one = next(r for r in frames if r["frames"] == "1")
    for name, col in (("kfCarOneMinusEight", "car gap − gap with 8 frames"), ("kfAllOneMinusEight", "gap − gap with 8 frames")):
        splitmetric(one[col], name, "VGGT 1 minus 8/" + col)
    for m in ("vggt_n2", "vggt_n4"):
        r = next(r for r in bg if r["run"] == m)
        number(floats(r["background"])[0], p, m + "/background", "kbgVggt" + ("Two" if m.endswith("2") else "Four"))
    write_table("kitti", ["depth model", "background AbsRel", r"car gap pp [95\%]", r"person gap pp [95\%]"], [r[:2] + r[3:] for r in krows], "lrrr")
    plot["kitti_frames"] = frames

    # Learning curve is explicitly S4 matching and excludes all S2-fitted features.
    p = "docs/results/s10/learning_curve/README.md"
    learning = tables(p)[0][1]
    plot["learning"] = learning
    for cls, c in (("car", "Car"), ("pedestrian", "Ped")):
        for which, count in (("Low", min(int(r["selected train scenes"]) for r in learning)), ("High", max(int(r["selected train scenes"]) for r in learning))):
            r = next(r for r in learning if r["class"] == cls and r["head"] == "center_head" and int(r["selected train scenes"]) == count)
            number(count, p, "nested selected train scenes/" + which, "curveScenes" + which)
            metric(r["R@2 [95%]"], p, str(count) + "/" + cls + "/GBT", "curve" + c + which)

    # S12's current shared paired cohort is partial: preserve its label and keep it out of main totals.
    frametable = []
    p = "docs/results/s12/val/README.md"
    text = (DATA / "sources" / p).read_text(encoding="utf-8")
    coverage = re.search(r"(\d+) paired clips from (\d+) scenes", text)
    number(coverage[1], p, "shared paired cohort coverage", "nFramesClips")
    number(coverage[2], p, "shared paired cohort coverage", "nFramesScenes")
    s12summary = tables(p)
    for model, c in (("vggt", "Vggt"), ("pi3", "Pi")):
        r = next(r for r in s12summary[0][1] if r["model"] == model)
        col = next(k for k in r if "n8 − n1" in k and "object" not in k)
        metric(r[col], p, model + "/background paired n8-n1", "frames" + c + "Depth")
    for model in ("vggt", "pi3"):
        rp = f"docs/results/s12/val/{model}/README.md"
        text = (DATA / "sources" / rp).read_text(encoding="utf-8")
        filename = re.search(r"\[(localization_[^\]]+_lidar_center_prior.md)\]", text)[1]
        p = rp.rsplit("/", 1)[0] + "/" + filename
        rows = tables(p)[0][1]
        for cls, c in (("car", "Car"), ("pedestrian", "Ped")):
            for frames_n in (1, 2, 4, 8):
                r = next(r for r in rows if r["class / objects"] == cls + " / all" and r["run"] == model + f"_n{frames_n}/lidar")
                delta = next(v for k, v in r.items() if "R@2 (points)" in k)
                frametable.append([labels[model], cls if cls == "car" else "ped.", str(frames_n), number(r["n"], p, r["run"] + "/" + cls + "/n"), metric(r["R@2"], p, r["run"] + "/" + cls + "/R@2"), metric(delta, p, r["run"] + "/" + cls + "/paired delta", "frames" + short[model] + c + "Gain") if frames_n == 8 else "--"])
                plot["frames"].append({"model": labels[model], "class": cls, "frames": frames_n, "R@2": r["R@2"], "n": r["n"], "path": p})
    write_table("frames", ["model", "class", "frames", "n (partial val)", r"R@2 [95\%]", r"$\Delta$ vs one frame pp [95\%]"], frametable, "llrrrr")

    # Pass two extends the same registry, snapshots and figure inputs.
    import pass2_results
    pass2_results.extend(globals(), plot)
    import pass3_results
    pass3_results.extend(globals(), plot)
    import pass4_results
    pass4_results.extend(globals(), plot)
    import pass5_results
    pass5_results.extend(globals(), plot)
    import pass6_results
    pass6_results.extend(globals(), plot)
    import pass7_results
    pass7_results.extend(globals(), plot)
    import pass8_results
    pass8_results.extend(globals(), plot)
    import pass9_results
    pass9_results.extend(globals(), plot)
    import pass10_results
    pass10_results.extend(globals(), plot)
    import pass11_results
    pass11_results.extend(globals(), plot)
    import v6_assets
    v6_assets.extend(globals(), plot)
    # Save figures' exact inputs with their source paths and pinned manifest.
    # Figure values also enter the macro registry, from the same source cells.
    for entry in plot["budget"]:
        for cls, row in zip(("car", "pedestrian"), entry["classes"]):
            for key in ("R@1", "R@2"):
                metric(row[key], entry["path"], "figure budget/" + entry["label"] + "/" + cls + "/" + key)
    for entry in plot["recall_by_class"]:
        for row in entry["rows"]:
            selector = "figure range/" + entry["class"] + "/" + entry["model"] + "/" + row["range"]
            number(row["n"], entry["path"], selector + "/n")
            metric(row["R@2"], entry["path"], selector + "/R@2")
    for row in learning:
        for key, value in row.items():
            if floats(value):
                metric(value, "docs/results/s10/learning_curve/README.md", "figure learning/" + row["selected train scenes"] + "/" + row["class"] + "/" + row["head"] + "/" + key)
    (DATA / "plot_data.json").write_text(json.dumps(plot, indent=2, ensure_ascii=True) + "\n", encoding="utf-8", newline="\n")
    commits = {r["path"]: r["commit"] for r in MANIFEST}
    design = (DATA / "design_numbers.tex").read_text(encoding="utf-8")
    out = ["% Generated by scripts/pull_numbers.py. Do not edit result values.", design]
    for name, (value, path, selector) in MACROS.items():
        out += [f"% Source: {path} @ {commits[path]}; {selector}", rf"\expandafter\def\csname {name}\endcsname{{{value}}}"]
    (ROOT / "numbers.tex").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print(f"Generated {len(MACROS)} auditable macros; full-val S2 models: {', '.join(sorted(stagepaths))}")


def main():
    global MANIFEST
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true")
    parser.add_argument("--refresh-comparison", action="store_true", help="pin the exact settled detector, confidence and adaptation revisions")
    parser.add_argument("--inventory", action="store_true")
    parser.add_argument("--tables-only", action="store_true", help="skip figure rendering (used by the deterministic audit)")
    args = parser.parse_args()
    if args.refresh_comparison:
        snapshot_comparison()
    elif args.refresh:
        snapshot()
    MANIFEST = json.loads((DATA / "manifest.json").read_text(encoding="utf-8"))
    for record in MANIFEST:
        raw = (DATA / "sources" / record["path"]).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == record["sha256"], record["path"]
    if args.inventory:
        for record in MANIFEST:
            p = record["path"]
            if any(t in p for t in ("localization_oracle_gt.md", "scale_sources.md", "scale.md", "headline.md", "summary_all.md", "exact_primary", "learning_curve/README", "centre_estimators.md", "val.md")):
                print(p)
                print(ascii([(h, list(rows[0]) if rows else [], len(rows)) for h, rows in tables(p)][:5]))
        return
    build()
    if not args.tables_only:
        subprocess.run([sys.executable, str(ROOT / "scripts/plot_results.py")], check=True)


if __name__ == "__main__":
    main()
