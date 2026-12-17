"""Q unattended cached-output correction; does not alter the P chain or our models."""

import json
import os
import pickle
import subprocess
import sys
import time
import traceback
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

W = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(W / p) for p in ("training", "geometry", "datasets")]
import lift_head_fair as f
import lift_head_confidence as c
import lift_head_conditions as n
from lift_head_workflow import lock
from s2_stats import SceneBootstrap, cell, interval

P, O = f.P, f.O
R = P / "runs/s10/Q"
D = W / "docs/results/s10/budget"
METHODS = (
    "pgd/raw",
    "pgd/nms_front",
    "pgd/official",
    "fcos3d/raw",
    "fcos3d/nms_front",
    "fcos3d/official",
    "sparse4dv3/official",
)
TAUS = (0.5, 1.0, 2.0, 4.0)
STAGE = "NMS"


def md(header, rows):
    return "\n".join(f.md_table(header, rows))


def dump(path, value):
    c.dump(path, value)


def bootstrap_stats(
    case, label, packed, base, scene_order, selected=None, thresholds=TAUS
):
    selected = (
        np.arange(len(scene_order)) if selected is None else np.asarray(selected, int)
    )
    seed = np.random.default_rng(0).integers(0, len(selected), (1000, len(selected)))
    draws = selected[seed]
    counts = np.asarray(
        [
            int(((base["scene"] == s) & (base["label"] == label)).sum())
            for s in scene_order
        ],
        int,
    )
    den = int(counts[selected].sum())
    point = {}
    samples = {}
    curves = {}
    for tau in thresholds:
        array = packed[case][label, tau]
        groups = [np.flatnonzero(array[:, 3] == i) for i in range(len(scene_order))]
        chosen = f.ordered(array[np.concatenate([groups[i] for i in selected])])
        ap = []
        recall = []
        for draw in draws:
            sample = f.ordered(array[np.concatenate([groups[i] for i in draw])])
            ngt = int(counts[draw].sum())
            ap.append(f.ap(sample, ngt) if ngt else np.nan)
            if tau == 2.0:
                recall.append(
                    c.curve(sample, ngt)["at_precision"][2] if ngt else np.nan
                )
        key = str(tau)
        samples[key] = np.asarray(ap)
        point[key] = interval(f.ap(chosen, den), ap)
        if tau == 2.0:
            point["R_P07"] = interval(c.curve(chosen, den)["at_precision"][2], recall)
            samples["R_P07"] = np.asarray(recall)
            curves = c.curve(chosen, den)
    return dict(method=case, label=label, n=den, AP=point, plot=curves, samples=samples)


def prepare():
    destination = R / "prepared.pkl"
    if destination.exists():
        return c.read(destination)
    clips = f.clips()
    base = f.base()
    scenes = sorted({x["scene"] for x in clips})
    scene_code = {s: i for i, s in enumerate(scenes)}
    selectors = json.loads((R / "nms_front_indices.json").read_text())
    objects = {case: {} for case in METHODS}
    for model in ("pgd", "fcos3d", "sparse4dv3"):
        path = P / f"runs/s10/surround/front/{model}/{model}_converted_objects.json"
        objects[model + "/official"] = {
            key: value["objects"] for key, value in json.loads(path.read_text()).items()
        }
    for model in ("pgd", "fcos3d"):
        for clip in clips:
            raw = json.loads(
                (
                    O / f"val/lifted/det3d/{model}/native/{clip['clip_id']}.json"
                ).read_text()
            )["objects"]
            objects[model + "/raw"][clip["clip_id"]] = raw
            objects[model + "/nms_front"][clip["clip_id"]] = [
                raw[i] for i in selectors[model][clip["clip_id"]]
            ]
    data = {case: dict(xy=[], label=[], clips=[]) for case in METHODS}
    scores = {case: [] for case in METHODS}
    outputs = {case: {label: [] for label in f.CLASSES} for case in METHODS}
    for clip in clips:
        context = f.frozen_localization.context(clip)
        si = scene_code[clip["scene"]]
        targets = [
            dict(xy=g["center"][:2], label=g["label"]) for g in context["scored"]
        ]
        ignore = [dict(xy=g["center"][:2], label=g["label"]) for g in context["ignore"]]
        for case in METHODS:
            d = data[case]
            rows = []
            current = objects[case][clip["clip_id"]]
            for label in f.CLASSES:
                outputs[case][label].append(
                    sum(obj["label"] == label for obj in current)
                )
            for obj in current:
                label = obj["label"]
                if label not in f.CLASSES:
                    continue
                xy = np.asarray(obj["center"])[:2]
                if (
                    not np.isfinite(xy).all()
                    or np.linalg.norm(xy) > f.frozen_localization.EVAL_RANGE[label]
                ):
                    continue
                rows.append(len(d["xy"]))
                d["xy"].append(xy)
                d["label"].append(label)
                scores[case].append(float(obj["score"]))
            d["clips"].append(
                dict(rows=np.asarray(rows, int), gts=targets, ignore=ignore, scene=si)
            )
    packed = {}
    for case, d in data.items():
        d["xy"] = np.asarray(d["xy"]).reshape(-1, 2)
        d["label"] = np.asarray(d["label"])
        packed[case] = c.evaluate(d, np.asarray(scores[case]), 0, TAUS)["arrays"]
    native = c.read(P / "runs/s10/budget_6/detections.pkl")
    for model in ("pgd", "fcos3d"):
        for label in f.CLASSES:
            ngt = int((base["label"] == label).sum())
            for tau in TAUS:
                assert (
                    abs(
                        f.ap(packed[model + "/raw"][label, tau], ngt)
                        - f.ap(native["methods"][model][label, tau], ngt)
                    )
                    < 1e-12
                ), (model, label, tau, "raw reproduction")
            assert (
                c.curve(packed[model + "/raw"][label, 2.0], ngt)["at_precision"][2]
                == c.curve(native["methods"][model][label, 2.0], ngt)["at_precision"][2]
            )
    for budget in (150, 700):
        packed[f"Metric3D/{budget}"] = c.read(
            P / f"runs/s10/budget_10/val_{budget}_015.pkl"
        )["arrays"]
    result = dict(
        base=base, scenes=scenes, objects=objects, packed=packed, outputs=outputs
    )
    dump(destination, result)
    return result


def part1(prepared):
    destination = R / "part1.pkl"
    if destination.exists():
        return c.read(destination)
    cases = (*METHODS, "Metric3D/150", "Metric3D/700")

    def work(pair):
        case, label = pair
        return bootstrap_stats(
            case, label, prepared["packed"], prepared["base"], prepared["scenes"]
        )

    with ThreadPoolExecutor(max_workers=4) as pool:
        rows = list(
            pool.map(work, [(case, label) for case in cases for label in f.CLASSES])
        )
    lookup = {(r["method"], r["label"]): r for r in rows}
    paired = []
    for budget in (150, 700):
        for case in METHODS:
            for label in f.CLASSES:
                a, b = lookup[f"Metric3D/{budget}", label], lookup[case, label]
                for tau in TAUS:
                    key = str(tau)
                    stats = interval(
                        a["AP"][key]["value"] - b["AP"][key]["value"],
                        a["samples"][key] - b["samples"][key],
                    )
                    paired.append(
                        dict(
                            head=budget,
                            reference=case,
                            label=label,
                            threshold=tau,
                            delta=stats,
                        )
                    )
    result = dict(rows=rows, paired=paired)
    dump(destination, result)
    return result


def indices_for_clip(by_clip, clip_id):
    return by_clip.get(clip_id, np.empty(0, dtype=int))


def extras(prepared, variant):
    destination = R / f"extras_{variant}.pkl"
    if destination.exists():
        return c.read(destination)
    base = prepared["base"]
    scenes = prepared["scenes"]
    _, groups, conditions, counts, overlap = n.metadata(base)
    cases = (
        ("pgd/nms_front", "fcos3d/nms_front")
        if variant == "nms_front"
        else ("pgd/official", "fcos3d/official", "sparse4dv3/official")
    )
    weather = []
    for condition, order in groups.items():
        ids = [scenes.index(s) for s in order]
        stats = {}
        for case in (f"pgd/{variant}", "Metric3D/150"):
            cached = R / f"weather_{condition}_{case.replace('/', '_')}.pkl"
            if cached.exists():
                stats[case] = c.read(cached)
            else:
                stats[case] = bootstrap_stats(
                    case, "car", prepared["packed"], base, scenes, ids, (2.0,)
                )
                dump(cached, stats[case])
        for case in (f"pgd/{variant}",):
            a, b = stats["Metric3D/150"], stats[case]
            weather.append(
                dict(
                    condition=condition,
                    reference=case,
                    n=b["n"],
                    AP2=b["AP"]["2.0"],
                    delta=interval(
                        a["AP"]["2.0"]["value"] - b["AP"]["2.0"]["value"],
                        a["samples"]["2.0"] - b["samples"]["2.0"],
                    ),
                )
            )
    errors = {case: np.full(len(base["clip"]), np.inf) for case in cases}
    by_clip = {
        clip: np.flatnonzero(base["clip"] == clip)
        for clip in dict.fromkeys(base["clip"])
    }
    for clip in f.clips():
        selected_indices = indices_for_clip(by_clip, clip["clip_id"])
        if not len(selected_indices):
            # R1 has no GT rows here. Its detector false positives stay in the
            # unchanged AP arrays prepared for the accepted part 1.
            continue
        frame = f.io.frame(clip["sample_data_tokens"][clip["ref_index"]])
        with np.load(O / f"val/masks/oracle_gt/{clip['clip_id']}.npz") as a:
            masks = a["masks"][clip["ref_index"]]
            tracks = {int(t): i for i, t in enumerate(a["track_ids"])}
            for case in cases:
                current = [
                    obj
                    for obj in prepared["objects"][case][clip["clip_id"]]
                    if obj["label"] in f.CLASSES
                ]
                if not current:
                    continue
                centres = np.asarray([o["center"] for o in current])
                score = np.asarray([o["score"] for o in current])
                labels = np.asarray([o["label"] for o in current])
                t = np.asarray(frame["T_ego_sensor"])
                cam = (centres - t[:3, 3]) @ t[:3, :3]
                pixels = cam @ np.asarray(frame["K"]).T
                with np.errstate(invalid="ignore", divide="ignore"):
                    pixels = pixels[:, :2] / pixels[:, 2, None]
                finite = np.isfinite(pixels).all(1) & (cam[:, 2] > 0)
                uv = np.floor(np.where(finite[:, None], pixels, 0)).astype(int)
                valid = (
                    finite
                    & (uv[:, 0] >= 0)
                    & (uv[:, 0] < masks.shape[2])
                    & (uv[:, 1] >= 0)
                    & (uv[:, 1] < masks.shape[1])
                )
                for index in selected_indices:
                    mask = masks[tracks[int(base["track_id"][index])]]
                    candidates = np.flatnonzero(
                        valid & (labels == base["label"][index])
                    )
                    candidates = candidates[mask[uv[candidates, 1], uv[candidates, 0]]]
                    if len(candidates):
                        chosen = candidates[np.argmax(score[candidates])]
                        errors[case][index] = np.linalg.norm(
                            centres[chosen, :2] - base["true_xy"][index]
                        )
    a = c.read(P / "runs/s10/budget_9/A.pkl")["errors"]
    bootstrap = SceneBootstrap(scenes, 1000, seed=0)
    r1 = []
    for case in cases:
        for label in f.CLASSES:
            selected = base["label"] == label
            e = errors[case][selected]
            scene = base["scene"][selected]
            head = a["Metric3D_primary150"][selected]
            r1.append(
                dict(
                    method=case,
                    label=label,
                    n=len(e),
                    R2=interval(
                        *bootstrap.samples((e < 2).astype(float), scene, "mean")
                    ),
                    missing=interval(
                        *bootstrap.samples(
                            (~np.isfinite(e)).astype(float), scene, "mean"
                        )
                    ),
                    head_delta=interval(
                        *bootstrap.samples(
                            (head < 2).astype(float) - (e < 2), scene, "mean"
                        )
                    ),
                )
            )
    result = dict(
        weather=weather, R1=r1, condition_counts=counts, night_and_rain_scenes=overlap
    )
    dump(destination, result)
    return result


def render(prepared, first, more=None):
    metadata = json.loads((R / "nms_metadata.json").read_text())
    lookup = {(r["method"], r["label"]): r for r in first["rows"]}
    cause = (
        "Native CAM_FRONT outputs already received the released model's per-image post-NMS test path "
        "(PGD score floor0.01,FCOS3D0.05,max200/image), and geometry/det3d.py only converted their gravity centres without invoking the nuScenes camera formatter. "
        "The official six-camera files additionally received the formatter's class-range filtering and stricter class-wise rotated BEV NMS; "
        "nms_front applies that exact installed second NMS to CAM_FRONT alone, retaining original coordinates and testing its effect separately from six-camera inputs/serialization."
    )
    lines = [
        "# Front-camera detector references with standard post-processing",
        "",
        cause,
        "",
        f"Installed {metadata['formatter']} -> `{metadata['function']}` / `{metadata['nms_bev']}`; "
        f"MMDetection3D{metadata['versions']['mmdet3d']},MMCV{metadata['versions']['mmcv']},Torch{metadata['versions']['torch']}. "
        "Exact installed configuration: `"
        + repr(metadata["config"])
        + "`. All tensors stay on CPU. The standard ego-range filter precedes NMS; selected original objects are retained by index.",
        "",
        "Native released per-image test configurations: `"
        + repr(metadata.get("native_test_cfg"))
        + "`.",
        "",
        "Full unchanged front protocol:2887 frames/150 scenes;5767 cars within50m,2143 pedestrians within40m. "
        "Frozen S4 matching/ignore/AP; 95% scene bootstrap1000 draws,seed0,shared across methods. "
        "Raw reproduces all four cached F AP values and recall/P.7 exactly. Our Metric3D detector-mask pipelines remain unchanged at training-selected t=.15,radius0; "
        "applying another BEV suppression to them would require training-scene selection and is not performed on val.",
        "",
        "The planner fixes nms_front as the detector reference for the end-to-end report; official is a separate check.",
        "",
        "## Tasks1–3: headline AP@2",
        "",
        md(
            ["method", "class", "N GT", "AP@2 [95%]", "recall/P.7 [95%]"],
            [
                [
                    r["method"],
                    r["label"],
                    r["n"],
                    cell(r["AP"]["2.0"], True),
                    cell(r["AP"]["R_P07"], True),
                ]
                for r in first["rows"]
            ],
        ),
        "",
        "## All fixed distances and prediction counts",
        "",
        md(
            [
                "method",
                "class",
                "AP.5",
                "AP1",
                "AP2",
                "AP4",
                "R/P.7",
                "outputs before range/frame",
                "outputs after range/frame",
                "N after range",
            ],
            [
                [
                    r["method"],
                    r["label"],
                    *[cell(r["AP"][str(t)], True) for t in TAUS],
                    cell(r["AP"]["R_P07"], True),
                    f"{np.mean(prepared['outputs'][r['method']][r['label']]):.3f}"
                    if r["method"] in prepared["outputs"]
                    else "NA (cached pipeline)",
                    f"{len(prepared['packed'][r['method']][r['label'], 2.0]) / 2887:.3f}",
                    len(prepared["packed"][r["method"]][r["label"], 2.0]),
                ]
                for r in first["rows"]
            ],
        ),
        "",
        "## Paired pipeline minus each detector variant (percentage points)",
        "",
        md(
            ["head scenes", "reference", "class", "distance m", "delta AP [95%]"],
            [
                [
                    v["head"],
                    v["reference"],
                    v["label"],
                    v["threshold"],
                    cell(v["delta"], True),
                ]
                for v in first["paired"]
            ],
        ),
        "",
        "The change nms_front−raw isolates the added standard post-processing on the same cached camera outputs. "
        "Official−nms_front also includes the other cameras, global/common-pose serialization and the requested centre-in-front-image filter; it is not solely a suppression effect. "
        "Native inputs do not recover boxes below their original model score floors. Output counts include ignored predictions; AP removes the frozen scorer's ignored rows.",
        "",
    ]
    if more:
        lines += [
            "## Task4: car weather groups",
            "",
            "Day clear111 scenes,rain24,night15; night takes precedence over rain. Differences pair methods on the same resampled scenes within a condition.",
            "",
            md(
                [
                    "condition",
                    "PGD variant",
                    "N cars",
                    "PGD AP2 [95%]",
                    "Metric3D150 minus PGD AP2 pp",
                ],
                [
                    [
                        v["condition"],
                        v["reference"],
                        v["n"],
                        cell(v["AP2"], True),
                        cell(v["delta"], True),
                    ]
                    for v in more["weather"]
                ],
            ),
            "",
            "## Task5: one estimate per oracle-mask object (F rule R1)",
            "",
            "Highest-scoring same-class projected centre inside the oracle mask; no output means a miss. Metric3D150 here is the cached oracle-mask primary head; AP tables above use the detector-mask-trained end-to-end heads.",
            "",
            md(
                [
                    "method",
                    "class",
                    "N GT",
                    "R@2 [95%]",
                    "no inside-mask output share [95%]",
                    "oracle Metric3D150 minus reference R@2 pp",
                ],
                [
                    [
                        v["method"],
                        v["label"],
                        v["n"],
                        cell(v["R2"], True),
                        cell(v["missing"], True),
                        cell(v["head_delta"], True),
                    ]
                    for v in more["R1"]
                ],
            ),
            "",
        ]
    lines += [
        "## Task6: precision–recall arrays",
        "",
        "`Q_front_reference.json` contains `plot[method][class]` with `recall`, `precision`, `threshold`, and `at_precision` in the existing curve-file format; both nms_front and official PGD/FCOS3D variants are present.",
        "",
    ]
    D.mkdir(parents=True, exist_ok=True)
    temp = D / "Q_front_reference.md.tmp"
    temp.write_text("\n".join(lines))
    temp.replace(D / "Q_front_reference.md")
    metrics = {r["method"]: {} for r in first["rows"]}
    plot = {r["method"]: {} for r in first["rows"]}
    for row in first["rows"]:
        metrics[row["method"]][row["label"]] = {
            k: v for k, v in row.items() if k not in ("samples", "plot")
        }
        plot[row["method"]][row["label"]] = row["plot"]
    c.put(
        D / "Q_front_reference.json",
        dict(
            cause=cause,
            installed_postprocessing=metadata,
            metrics=metrics,
            paired=first["paired"],
            plot=plot,
            per_frame_output_counts=prepared["outputs"],
            frames=[clip["clip_id"] for clip in f.clips()],
            weather=more["weather"] if more else None,
            R1=more["R1"] if more else None,
            part1_complete=True,
            complete=more is not None and more.get("complete", True),
            extras_complete_variants=more.get("variants", []) if more else [],
            primary_detector_reference="nms_front",
            our_pipeline_changed=False,
        ),
    )


def publish(title, request=False):
    with lock(P / "runs/s10/workflow_git.lock"):
        files = [
            "docs/results/s10/budget/Q_front_reference.md",
            "docs/results/s10/budget/Q_front_reference.json",
        ]
        subprocess.run(["git", "add", *files], cwd=W, check=True)
        readme = "docs/results/s10/README.md"
        label = "[Detector reference post-processing correction](budget/Q_front_reference.md)"
        base = subprocess.check_output(
            ["git", "show", f"HEAD:{readme}"], cwd=W, text=True
        )
        if label not in base:
            text = (
                "\n"
                + label
                + ": raw per-image, standard front-only formatter BEV NMS, and official six-camera front projections are separately reported; our pipeline is unchanged. Use these labelled variants for detector-reference comparisons.\n"
            )
            blob = subprocess.check_output(
                ["git", "hash-object", "-w", "--stdin"],
                cwd=W,
                input=base + text,
                text=True,
            ).strip()
            subprocess.run(
                ["git", "update-index", "--add", "--cacheinfo", "100644", blob, readme],
                cwd=W,
                check=True,
            )
            if label not in (W / readme).read_text():
                with (W / readme).open("a") as stream:
                    stream.write(text)
        if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=W).returncode:
            name = subprocess.check_output(
                ["git", "show", "-s", "--format=%an", "HEAD"], cwd=W, text=True
            ).strip()
            email = subprocess.check_output(
                ["git", "show", "-s", "--format=%ae", "HEAD"], cwd=W, text=True
            ).strip()
            subprocess.run(
                [
                    "git",
                    "-c",
                    f"user.name={name}",
                    "-c",
                    f"user.email={email}",
                    "commit",
                    "-qm",
                    title,
                ],
                cwd=W,
                check=True,
            )
        subprocess.run(["git", "push", "origin", "HEAD:s/s10"], cwd=W, check=True)
        sha = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=W, text=True
        ).strip()
        if request:
            text = (
                sha
                + "\nQ detector references: raw, exact installed CPU formatter NMS on CAM_FRONT, and official six-camera front projections; all distance AP/recall intervals, paired frozen-pipeline differences, weather, R1, and PR arrays; no inference or tuning.\nNew namespaced Q code/results only; own pipeline and P driver untouched. Legacy geometry fallback/defaults, train exclusions, frames/units and shared scorer remain unchanged.\n"
            )
            temp = P / "runs/s10/MERGE_REQUEST.Q.tmp"
            temp.write_text(text)
            temp.replace(P / "runs/s10/MERGE_REQUEST")
        return sha


def main():
    global STAGE
    R.mkdir(parents=True, exist_ok=True)
    if not (R / "nms_metadata.json").exists():
        e = dict(
            os.environ,
            CUDA_VISIBLE_DEVICES="",
            OMP_NUM_THREADS="2",
            MKL_NUM_THREADS="2",
            OPENBLAS_NUM_THREADS="2",
        )
        with (R / "nms.log").open("a") as log:
            subprocess.run(
                [
                    str(P / "wt/s4/.venv/bin/python"),
                    str(W / "analysis/front_reference_nms.py"),
                ],
                env=e,
                cwd=W,
                stdout=log,
                stderr=subprocess.STDOUT,
                check=True,
            )
    STAGE = "front_scoring"
    prepared = prepare()
    STAGE = "paired_bootstrap_part1"
    first = part1(prepared)
    if not (P / "gates/s10_q_part1_ready").exists():
        render(prepared, first)
        sha = publish("Publish Q tasks1-3 detector post-processing comparison")
        c.put(
            P / "gates/s10_q_part1_ready",
            dict(
                table=str(D / "Q_front_reference.md"),
                commit=sha,
                finished=time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            ),
        )
    STAGE = "nms_front_weather_and_R1"
    primary = extras(prepared, "nms_front")
    render(prepared, first, dict(primary, complete=False, variants=["nms_front"]))
    sha = publish("Complete Q primary nms_front weather and oracle R1 sections")
    c.put(
        R / "nms_front_completed.json",
        dict(commit=sha, table=str(D / "Q_front_reference.md")),
    )
    STAGE = "official_weather_and_R1"
    official = extras(prepared, "official")
    more = dict(
        weather=primary["weather"] + official["weather"],
        R1=primary["R1"] + official["R1"],
        condition_counts=primary["condition_counts"],
        night_and_rain_scenes=primary["night_and_rain_scenes"],
        complete=True,
        variants=["nms_front", "official"],
    )
    render(prepared, first, more)
    sha = publish("Complete Q corrected front detector references", request=True)
    with (P / "runs/s10/STATUS.md").open("a") as stream:
        stream.write(
            f"\n- {time.strftime('%Y-%m-%dT%H:%M:%S%z')} Finished Q corrected detector references and curves.\n"
        )
    c.put(
        P / "gates/s10_done_16",
        dict(
            table=str(D / "Q_front_reference.md"),
            commit=sha,
            finished=time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        ),
    )


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        c.put(
            P / "runs/s10" / os.environ.get("S10_Q_FAILURE", "FAILED_16"),
            dict(
                step=STAGE,
                error=str(exc),
                traceback=traceback.format_exc(),
                time=time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            ),
        )
        raise
