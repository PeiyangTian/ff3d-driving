"""M: isolated, CPU-only Metric3D backbone experiment; no Git operations."""

import argparse
import json
import os
import subprocess
import sys
import time
import traceback
from pathlib import Path

import numpy as np

W = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(W / p) for p in ("training", "geometry", "datasets")]
import lift_head_fair as fair
import lift_head_confidence as confidence
import lift_head_scaled as scaled
import lift_head_budget as budget
from lift_head import GBTHead, GROUPS, columns
from lift_head_features import load
from lift_head_mask_filter import filter_mask_arrays
from lift_head_train import GBT_GRID, cross_validate, folds_of, score
from lift_head_workflow import cpu_slot
from s2_stats import SceneBootstrap, cell, interval

P, O = fair.P, fair.O
R = P / "runs/s10/budget_9"
D = W / "docs/results/s10/budget"
MODEL, RUN = "metric3d_v2", "metric3d_v2/native"
TABLE = D / "M_metric3d_backbone.md"
FAILURE = P / "runs/s10/FAILED_9b"
STAGE = "A"
put, dump, read = confidence.put, confidence.dump, confidence.read
FLOW = fair.NoPullWorkflow(P, "budget_9")


def configure():
    # Only this interpreter is changed; the simultaneous H process is untouched.
    scaled.R, scaled.RUN = R, RUN
    scaled.feature_set = lambda split, tag: f"s10_m_{tag}_{split}"


def md_table(header, rows):
    """The shared F formatter returns lines; M's reports compose text blocks."""
    return "\n".join(fair.md_table(header, rows))


def cohort():
    return fair.base()


def boot(exclude=False):
    scenes = sorted({c["scene"] for c in fair.clips()})
    if exclude:
        scenes = [
            s for s in scenes if s not in ("scene-0103", "scene-0553", "scene-0916")
        ]
    return SceneBootstrap(scenes, 1000, seed=0)


def aligned_xy(data, xy):
    base = cohort()
    lookup = dict(zip(budget.ids(data), xy))
    return np.asarray([lookup.get(k, [np.inf, np.inf]) for k in budget.ids(base)])


def error(xy):
    return np.linalg.norm(xy - cohort()["true_xy"], axis=1)


def summarize(errors, exclude=False):
    base, bootstrap = cohort(), boot(exclude)
    out = []
    for label in fair.CLASSES:
        for name, lo, hi in fair.BINS:
            selected = (
                (base["label"] == label) & (base["range"] >= lo) & (base["range"] < hi)
            )
            if exclude:
                selected &= np.isin(base["scene"], bootstrap.scenes)
            scenes = base["scene"][selected]
            for method, values in errors.items():
                e = values[selected]
                stats = {
                    f"R@{t:g}": interval(
                        *bootstrap.samples((e < t).astype(float), scenes, "mean")
                    )
                    for t in (0.5, 1, 2, 4)
                }
                stats["median"] = interval(
                    *bootstrap.samples(np.where(np.isfinite(e), e, np.nan), scenes)
                )
                stats["missing"] = interval(
                    *bootstrap.samples((~np.isfinite(e)).astype(float), scenes, "mean")
                )
                out.append(
                    dict(
                        method=method,
                        label=label,
                        range=name,
                        n=len(e),
                        finite=int(np.isfinite(e).sum()),
                        stats=stats,
                    )
                )
    return out


def paired(errors, pairs):
    base, bootstrap = cohort(), boot()
    out = []
    for label in fair.CLASSES:
        for name, lo, hi in fair.BINS:
            selected = (
                (base["label"] == label) & (base["range"] >= lo) & (base["range"] < hi)
            )
            scenes = base["scene"][selected]
            for a, b in pairs:
                x, y = errors[a][selected] < 2, errors[b][selected] < 2
                out.append(
                    dict(
                        a=a,
                        b=b,
                        label=label,
                        range=name,
                        n=len(x),
                        delta=interval(
                            *bootstrap.samples(x.astype(float) - y, scenes, "mean")
                        ),
                        counts=[
                            int((x & y).sum()),
                            int((x & ~y).sum()),
                            int((~x & y).sum()),
                            int((~x & ~y).sum()),
                        ],
                    )
                )
    return out


def stage_a():
    destination = R / "A.pkl"
    if destination.exists():
        render_a()
        return
    base = cohort()
    errors = {m: np.full(len(base["clip"]), np.inf) for m in fair.METHODS}
    for shard in range(4):
        with np.load(fair.R / f"associated_{shard}.npz") as a:
            for j, method in enumerate(fair.METHODS):
                errors[method][a["indices"]] = a["errors"][:, j]
    data = load(RUN, out=str(O / "s16_val"))
    bundle = read(P / f"runs/s16/heads/{MODEL}.pkl")
    from nuscenes.utils.splits import train, val

    assert set(bundle["meta"]["scenes"]) <= set(train)
    assert not set(bundle["meta"]["scenes"]) & set(val)
    xy = budget.xy(bundle["head"], data)
    errors["Metric3D_primary150"] = error(aligned_xy(data, xy))
    truth = data["true_xy"] - data["camera_xy"]
    predicted = xy - data["camera_xy"]
    tr, pr = np.linalg.norm(truth, axis=1), np.linalg.norm(predicted, axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        controls = {
            "true_range_predicted_bearing": data["camera_xy"]
            + predicted * (tr / pr)[:, None],
            "predicted_range_true_bearing": data["camera_xy"]
            + truth * (pr / tr)[:, None],
        }
    for name, points in controls.items():
        values = error(aligned_xy(data, points))
        errors[name] = np.where(np.isfinite(values), values, np.inf)
    comparisons = [
        ("Metric3D_primary150", m)
        for m in ("pgd_R1", "pgd_R2", "fcos3d_R1", "fcos3d_R2", "head150")
    ]
    dump(
        destination,
        dict(
            errors=errors,
            summary=summarize(errors),
            paired=paired(errors, comparisons),
            exclusion=summarize(errors, True),
            head_training=bundle["meta"],
        ),
    )
    render_a()


def metric_rows(rows):
    return [
        [
            r["method"],
            r["label"],
            r["range"],
            r["n"],
            r["finite"],
            *[cell(r["stats"][f"R@{t:g}"], True) for t in (0.5, 1, 2, 4)],
            cell(r["stats"]["median"]),
            cell(r["stats"]["missing"], True),
        ]
        for r in rows
    ]


def render_a():
    result = read(R / "A.pkl")
    lines = [
        "# Metric3D v2 through the frozen S10 recipe",
        "",
        "Stage A complete; extended training and detector-mask stages are pending.",
        "",
        "Tier: LiDAR-free at inference; native metric depth and CAN speed. Strict camera-only rows later exclude CAN. "
        "All heads use official train scenes only. Primary150 reuses the S16 traincal-selected frozen head; "
        "oracle masks fix identity, missing estimates miss. Detectors use F R1/R2 fixed associations on exactly the same "
        "7910 GT objects (5767 cars, 2143 pedestrians; 2887 clips, 150 scenes). Scene bootstrap: 1000 draws, seed 0, 95% intervals. "
        "Median conditions on finite estimates. Thresholds are strict (<).",
        "",
        "## A1. Fixed identity and A2. truth controls",
        "",
        md_table(
            [
                "method",
                "class",
                "range m",
                "N GT",
                "finite N",
                "R@0.5",
                "R@1",
                "R@2",
                "R@4",
                "median m",
                "missing share",
            ],
            metric_rows(result["summary"]),
        ),
        "",
        "## Paired recall and 2-by-2 counts at 2 m",
        "",
        md_table(
            [
                "head",
                "comparison",
                "class",
                "range",
                "N",
                "delta R@2 pp [95%]",
                "both hit",
                "head only",
                "comparison only",
                "neither",
            ],
            [
                [
                    r["a"],
                    r["b"],
                    r["label"],
                    r["range"],
                    r["n"],
                    cell(r["delta"], True),
                    *r["counts"],
                ]
                for r in result["paired"]
            ],
        ),
        "",
        "Truth controls are separate interventions about the reference camera's BEV position; they are not disjoint causes. "
        "The first removes radial error; the second removes bearing/centre-offset error. Missing input remains missing in both.",
        "",
        md_table(
            [
                "class",
                "range",
                "N GT",
                "primary misses",
                "true-range misses",
                "true-bearing misses",
                "missing input",
            ],
            truth_counts(result["errors"]),
        ),
        "",
        "## A3. Exclude development mini scenes 0103, 0553 and 0916",
        "",
        md_table(
            [
                "method",
                "class",
                "range m",
                "N GT",
                "finite N",
                "R@0.5",
                "R@1",
                "R@2",
                "R@4",
                "median m",
                "missing share",
            ],
            metric_rows(result["exclusion"]),
        ),
        "",
    ]
    TABLE.parent.mkdir(parents=True, exist_ok=True)
    TABLE.write_text("\n".join(lines))
    put(
        D / "M_stage_A.json",
        dict(
            summary=result["summary"],
            paired=result["paired"],
            exclusion=result["exclusion"],
            truth_counts=truth_counts(result["errors"]),
        ),
    )


def truth_counts(errors):
    base, rows = cohort(), []
    for label in fair.CLASSES:
        for name, lo, hi in fair.BINS:
            s = (base["label"] == label) & (base["range"] >= lo) & (base["range"] < hi)
            keys = (
                "Metric3D_primary150",
                "true_range_predicted_bearing",
                "predicted_range_true_bearing",
            )
            rows.append(
                [
                    label,
                    name,
                    int(s.sum()),
                    *[int((~(errors[k][s] < 2)).sum()) for k in keys],
                    int((~np.isfinite(errors[keys[0]][s])).sum()),
                ]
            )
    return rows


def wait_for(path, hours=8):
    deadline = time.monotonic() + 3600 * hours
    while not path.exists():
        if time.monotonic() >= deadline:
            raise TimeoutError(f"Timed out after {hours} h: {path}")
        time.sleep(600)


def depth_index():
    paths = list(O.glob(f"s16*/recon/{MODEL}"))
    gate = P / "gates/s16_done_4"
    try:
        content = json.loads(gate.read_text())

        def strings(value):
            if isinstance(value, dict):
                for v in value.values():
                    yield from strings(v)
            elif isinstance(value, list):
                for v in value:
                    yield from strings(v)
            elif isinstance(value, str):
                yield value

        for value in strings(content):
            folder = Path(value)
            if folder.is_absolute() and folder.is_dir():
                paths.extend([folder / "recon" / MODEL, folder / MODEL, folder])
    except (ValueError, TypeError):
        pass
    found = {}
    for folder in paths:
        if folder.is_dir():
            for file in folder.glob("*.npz"):
                # Only model-labelled paths are accepted; never alias UniDepth silently.
                if MODEL in str(file) or "metric3d" in str(file):
                    found.setdefault(file.stem, file)
    return found


def prepare():
    all_lists = scaled.lists()
    depth = depth_index()
    put(
        R / "cache_layout.json",
        dict(
            model=MODEL,
            run=RUN,
            adaptation="Read native Metric3D caches directly, retain model name; private S10 output links only.",
            directories=sorted({str(p.parent) for p in depth.values()}),
        ),
    )
    for split, clips in all_lists.items():
        put(R / f"{split}.json", clips)
        root = O / f"s10_m_oracle_{split}"
        for clip in clips:
            name = clip["clip_id"]
            assert name in depth, f"Metric3D cache missing after S16 gate: {name}"
            scaled.link(depth[name], root / f"recon/{MODEL}/{name}.npz")
            if split == "train":
                sources = [
                    O / f"{s}/masks/oracle_gt/{name}.npz"
                    for s in ("traincal", "s10_extra_train", "s10_train700")
                ]
                source = next((s for s in sources if s.exists()), None)
                assert source is not None, (
                    f"Cached 700-scene oracle mask missing: {name}"
                )
                scaled.link(source, root / f"masks/oracle_gt/{name}.npz")


def extract(split, source="oracle_gt", tag="oracle"):
    output = (
        f"s10_m_oracle_{split}"
        if source == "oracle_gt"
        else scaled.feature_set(split, tag)
    )
    root = O / output
    if source != "oracle_gt":
        FLOW.link(O / f"s10_m_oracle_{split}/recon", root / "recon")
        master = O / f"s10_h_v2_low_{split}/masks/{source}"
        for clip in scaled.lists()[split]:
            target = root / f"masks/{source}/{clip['clip_id']}.npz"
            if target.exists():
                continue
            cached = master / target.name
            assert cached.exists(), (
                f"H detector mask cache missing; M will not regenerate: {cached}"
            )
            with np.load(cached) as a:
                arrays = filter_mask_arrays(
                    dict(a),
                    clip["ref_index"],
                    lambda label: scaled.threshold(label, tag),
                )
            target.parent.mkdir(parents=True, exist_ok=True)
            temp = target.with_suffix(".tmp.npz")
            np.savez_compressed(temp, **arrays)
            temp.replace(target)
    env = FLOW.env(output, R / f"{split}.json")
    jobs = [
        (
            [FLOW.python, "geometry/lift.py", MODEL, "native", source],
            dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(i)),
        )
        for i in range(4)
    ]
    FLOW.command(f"{split}_{tag}_lift", [], env, parallel=jobs)
    args = [
        FLOW.python,
        "training/lift_head_features.py",
        RUN,
        "--src",
        output,
        "--mask-source",
        source,
    ]
    if source != "oracle_gt":
        args += ["--match-detector" if split == "train" else "--inference-only"]
    jobs = [(args, dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(i))) for i in range(4)]
    FLOW.command(f"{split}_{tag}_features", [], env, parallel=jobs)


def curve(n, camera_only):
    destination = R / f"oracle_{n}_{int(camera_only)}.pkl"
    if destination.exists():
        return
    data = load(RUN, out=str(O / "s10_m_oracle_train"))
    keep = (
        np.isin(data["scene"], list(scaled.scenes(n)))
        & np.isin(data["label"], fair.CLASSES)
        & np.isfinite(data["target"]).all(1)
    )
    data = {k: v if k in ("names", "s2_keys") else v[keep] for k, v in data.items()}
    from nuscenes.utils.splits import train, val

    assert set(data["scene"]) <= set(train) and not set(data["scene"]) & set(val)
    cols = [
        c
        for c in columns("all", "lidar_free")
        if c not in GROUPS["s2"] and (not camera_only or c not in GROUPS["ego_can"])
    ]
    X = data["X"][:, [list(data["names"]).index(c) for c in cols]]
    folds, grid = folds_of(data["scene"], 5), []
    for params in GBT_GRID:
        prediction = cross_validate(
            lambda: GBTHead(cols, seed=543, **params), X, data["target"], folds
        )
        grid.append((float(np.median(score(prediction, data)[0])), params))
    params = min(grid, key=lambda pair: pair[0])[1]
    head = GBTHead(cols, seed=543, **params).fit(X, data["target"])
    dump(
        destination,
        dict(
            head=head,
            training=dict(
                selected_scenes=n,
                nonempty_scenes=len(set(data["scene"])),
                objects=len(X),
                camera_only=camera_only,
                without_s2=True,
                cols=cols,
                grid=grid,
                seed=543,
            ),
        ),
    )


def curve_val():
    destination = R / "B1.pkl"
    if destination.exists():
        return
    data = load(RUN, out=str(O / "s16_val"))
    errors, pairs = {}, []
    ud = load("unidepth_v2/native", out=str(O / "s10_p1_unidepth_v2_val"))
    for n in (150, 300, 700):
        uh = budget.bundle(f"s10_curve_unidepth_n{n:03d}")["heads"]["center_head"]
        key = f"UniDepth_curve{n}"
        errors[key] = error(aligned_xy(ud, budget.xy(uh, ud)))
        for camera in (False, True):
            name = f"Metric3D_curve{n}" + ("_camera_only" if camera else "_CAN")
            fitted = read(R / f"oracle_{n}_{int(camera)}.pkl")
            errors[name] = error(aligned_xy(data, budget.xy(fitted["head"], data)))
            pairs.append((name, key))
    dump(
        destination,
        dict(errors=errors, summary=summarize(errors), paired=paired(errors, pairs)),
    )


def choose():
    path = R / "CHOICE_BEFORE_VAL.json"
    if path.exists():
        return
    h = P / "runs/s10/budget_8/CHOICE_BEFORE_VAL.json"
    if (P / "gates/s10_done_8").exists() and h.exists():
        choice = json.loads(h.read_text())
        put(
            path,
            dict(
                threshold=choice["threshold"],
                radius=choice["radius"],
                rule="Use completed H train-only threshold/radius unchanged",
                fixed_at=time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            ),
        )
    else:
        for tag in scaled.TS:
            task("detfeatures", split="train", tag=tag)
            task("detcv", tag=tag)
        scaled.choose()
    # Both localizer and probability recipe stay fixed; no score-variant search.


def detection_report(prefix="M"):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    base = read(P / "runs/s10/budget_6/detections.pkl")
    choice = json.loads((R / "CHOICE_BEFORE_VAL.json").read_text())
    tag = choice["threshold"]
    template = scaled.template("val", tag)
    scenes, gt = template["scenes"], template["gt"]

    def remap(arrays, original):
        mapping = np.asarray([scenes.index(s) for s in original], dtype=int)
        result = {}
        for key, value in arrays.items():
            a = value.copy()
            a[:, 3] = mapping[a[:, 3].astype(int)]
            result[key] = a
        return result

    results = {
        f"Metric3D_{n}": read(R / f"val_{n}_{tag}.pkl")["arrays"] for n in (150, 700)
    }
    for name in ("pgd", "fcos3d"):
        results[name] = remap(base["methods"][name], base["scenes"])
    gr = P / "runs/s10/budget_7"
    largest = json.loads((gr / "inputs.json").read_text())["largest"]
    variant = json.loads((gr / f"choice_{largest}.json").read_text())["chosen"]
    results["UniDepth_G"] = remap(
        read(gr / f"evaluated_{largest}.pkl")[variant]["arrays"],
        read(gr / "data_val.pkl")["scenes"],
    )
    hr = P / "runs/s10/budget_8"
    hnote = ""
    if (P / "gates/s10_done_8").exists():
        htag = json.loads((hr / "CHOICE_BEFORE_VAL.json").read_text())["threshold"]
        hscenes = read(hr / f"template_val_{htag}_700.pkl")["scenes"]
        for n in (150, 700):
            results[f"UniDepth_H_{n}"] = remap(
                read(hr / f"val_{n}_{htag}.pkl")["arrays"], hscenes
            )
    else:
        hnote = "H comparison unavailable: H has not completed; cached G comparison is reported."
    draws = np.random.default_rng(0).integers(0, len(scenes), (1000, len(scenes)))
    samples, metrics, plot = {}, {}, {}
    for method, arrays in results.items():
        metrics[method], plot[method] = {}, {}
        for label in fair.CLASSES:
            ngt = int(gt[label].sum())
            a = arrays[label, 2.0]
            groups = [np.flatnonzero(a[:, 3] == i) for i in range(len(scenes))]
            original = base["methods"]["pipeline"][label, 2.0]
            original_map = np.asarray(
                [scenes.index(s) for s in base["scenes"]], dtype=int
            )
            budgets = np.bincount(
                original_map[original[:, 3].astype(int)], minlength=len(scenes)
            )
            ap_values, recall_values = [], []
            for draw in draws:
                selected = fair.ordered(a[np.concatenate([groups[i] for i in draw])])
                den = int(gt[label][draw].sum())
                count = int(budgets[draw].sum())
                ap_values.append(fair.ap(selected, den))
                recall_values.append(
                    float(selected[:count, 1].sum() / den) if den else np.nan
                )
            samples[method, label] = np.asarray(ap_values)
            curve = confidence.curve(a, ngt)
            k = len(original)
            values = dict(
                AP={str(t): fair.ap(arrays[label, t], ngt) for t in (0.5, 1, 2, 4)},
                AP2=interval(fair.ap(a, ngt), ap_values),
                curve=curve,
                n_gt=ngt,
                F_budget=k,
                n_predictions=len(a),
                matched_recall=interval(
                    float(fair.ordered(a)[:k, 1].sum() / ngt), recall_values
                ),
            )
            metrics[method][label] = values
            plot[method][label] = curve
    rows, differences = [], []
    for method, labels in metrics.items():
        for label, values in labels.items():
            rows.append(
                [
                    method,
                    label,
                    values["n_gt"],
                    *[f"{100 * values['AP'][str(t)]:.1f}" for t in (0.5, 1, 2, 4)],
                    cell(values["AP2"], True),
                    *[f"{100 * p:.1f}" for p in values["curve"]["at_precision"][1:]],
                    values["F_budget"],
                    cell(values["matched_recall"], True),
                ]
            )
    for n in (150, 700):
        for other in results:
            if other.startswith("Metric3D"):
                continue
            for label in fair.CLASSES:
                a, b = f"Metric3D_{n}", other
                difference = interval(
                    metrics[a][label]["AP2"]["value"]
                    - metrics[b][label]["AP2"]["value"],
                    samples[a, label] - samples[b, label],
                )
                differences.append([a, b, label, cell(difference, True)])
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    for axis, label in zip(axes, fair.CLASSES):
        for method in results:
            if method == "Metric3D_150":
                continue
            c = plot[method][label]
            axis.step(c["recall"], c["precision"], where="post", label=method)
        axis.set(
            title=label, xlabel="Recall", ylabel="Precision", xlim=(0, 1), ylim=(0, 1)
        )
        axis.grid(alpha=0.2)
    axes[1].legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(D / f"{prefix}_precision_recall.pdf")
    plt.close(fig)
    put(
        D / f"{prefix}_precision_recall.json",
        dict(
            metrics=metrics,
            plot=plot,
            paired_ap2=differences,
            choice=choice,
            H_note=hnote,
        ),
    )
    return "\n".join(
        [
            "## B2. Detector masks, lifting head and learned confidence",
            "",
            f"Frozen train-only choice: threshold={tag}, duplicate radius={choice['radius']} m. {choice['rule'] if 'rule' in choice else 'Five scene-held-out folds for both heads, macro AP at 2 m; probability score fixed from G.'}",
            "",
            "F2 scorer/ignore/range rules unchanged; score-ordered greedy matching, all GT denominators. "
            "AP is the frozen S4/nuScenes interpolated AP with its 0.1 minimum recall and precision. "
            "Matched-count recall takes the highest-scoring predictions globally per class before ignore removal, at F's fixed budget. "
            "Bootstrap resamples the same scenes and F budgets for all methods. Other AP thresholds are reported without selection.",
            "",
            hnote,
            "",
            md_table(
                [
                    "method",
                    "class",
                    "N GT",
                    "AP.5 %",
                    "AP1 %",
                    "AP2 %",
                    "AP4 %",
                    "AP2 [95%]",
                    "R/P.5 %",
                    "R/P.7 %",
                    "F predictions",
                    "matched R@2 [95%]",
                ],
                rows,
            ),
            "",
            md_table(
                ["head", "comparison", "class", "paired delta AP2 pp [95%]"],
                differences,
            ),
            "",
            f"[Precision–recall figure]({prefix}_precision_recall.pdf) · [Plot data and metrics]({prefix}_precision_recall.json)",
            "",
        ]
    )


def task(name, **options):
    args = [FLOW.python, "training/lift_head_metric3d.py", "--task", name]
    for key, value in options.items():
        args.extend(["--" + key.replace("_", "-"), str(value)])
    tag = name + "".join(f"_{k}{v}" for k, v in options.items())
    # These steps acquire the shared CPU lease internally for their subprocesses.
    if name in ("extract", "detfeatures"):
        destination = R / f"{tag}.done"
        if not destination.exists():
            subprocess.run(
                args, cwd=W, env=FLOW.env("s10_m_boot", R / "train.json"), check=True
            )
            destination.write_text(time.strftime("%Y-%m-%dT%H:%M:%S%z") + "\n")
    else:
        FLOW.command(tag, args, FLOW.env("s10_m_boot", R / "train.json"))


def main():
    global STAGE
    STAGE = "stage_A"
    with cpu_slot(P):
        stage_a()
    STAGE = "wait_s16_done_4"
    wait_for(P / "gates/s16_done_4", 8)
    STAGE = "prepare_B"
    prepare()
    task("extract", split="train")
    for n in (150, 300, 700):
        for camera in (0, 1):
            STAGE = f"curve_{n}_{camera}"
            task("curve", n=n, camera=camera)
    STAGE = "oracle_val"
    with cpu_slot(P):
        curve_val()
    STAGE = "detector_train_choice"
    choose()
    choice = json.loads((R / "CHOICE_BEFORE_VAL.json").read_text())
    tag = choice["threshold"]
    task("detfeatures", split="train", tag=tag)
    for n in (150, 700):
        STAGE = f"detector_fit_{n}"
        task("detfit", n=n, tag=tag)
    STAGE = "detector_val_features"
    task("detfeatures", split="val", tag=tag)
    for n in (150, 700):
        STAGE = f"detector_val_{n}"
        task("detval", n=n, tag=tag)
    STAGE = "wait_H_comparison"
    deadline = time.monotonic() + 8 * 3600
    while not (P / "gates/s10_done_8").exists():
        if (P / "runs/s10/FAILED_8c").exists() or time.monotonic() >= deadline:
            break
        time.sleep(600)
    STAGE = "report"
    with cpu_slot(P):
        render_a()
        b = read(R / "B1.pkl")
        body = TABLE.read_text().replace(
            "Stage A complete; extended training and detector-mask stages are pending.",
            "Stages A and B complete.",
        )
        body += "\n## B1. Scene-budget curve and strict camera-only variants\n\n"
        body += "Nested 150/300/700 official train-scene lists are identical to the UniDepth learning curve. "
        body += "Each GBT selects the same four settings by five scene-grouped training folds, pooled median BEV error; no S2-fitted inputs. "
        body += "CAN variants use wheel speed; strict camera-only variants drop CAN and dataset ego speed. All remain native-scale, LiDAR-free at inference. "
        body += "GT supervision is train-only. Val is evaluated once per frozen fit; all comparisons keep GT identity.\n\n"
        body += md_table(
            [
                "method",
                "class",
                "range",
                "N GT",
                "finite N",
                "R@0.5",
                "R@1",
                "R@2",
                "R@4",
                "median m",
                "missing share",
            ],
            metric_rows(b["summary"]),
        )
        body += "\n\n" + md_table(
            [
                "Metric3D",
                "UniDepth",
                "class",
                "range",
                "N",
                "delta R@2 [95%]",
                "both",
                "M only",
                "U only",
                "neither",
            ],
            [
                [
                    r["a"],
                    r["b"],
                    r["label"],
                    r["range"],
                    r["n"],
                    cell(r["delta"], True),
                    *r["counts"],
                ]
                for r in b["paired"]
            ],
        )
        body += "\n\n" + detection_report()
        layout = json.loads((R / "cache_layout.json").read_text())
        body += (
            "\nCache adaptation: "
            + layout["adaptation"]
            + " No masks/depth recomputed; all M lifts/features/models live under s10_m_* sets.\n"
        )
        TABLE.write_text(body)
        put(D / "M_curve.json", dict(summary=b["summary"], paired=b["paired"]))
    link = "[Metric3D v2 full recipe](budget/M_metric3d_backbone.md)"
    with (W / "docs/results/s10/README.md").open("a") as stream:
        stream.write("\n" + link + ".\n")
    with (P / "runs/s10/STATUS.md").open("a") as stream:
        stream.write(
            f"\n- {time.strftime('%Y-%m-%dT%H:%M:%S%z')} Finished M Metric3D backbone tables and PR figure.\n"
        )
    put(
        P / "gates/s10_done_9",
        dict(table=str(TABLE), finished=time.strftime("%Y-%m-%dT%H:%M:%S%z")),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--task",
        choices=("extract", "curve", "detfeatures", "detcv", "detfit", "detval"),
    )
    parser.add_argument("--split", choices=("train", "val"))
    parser.add_argument("--tag", choices=scaled.TS)
    parser.add_argument("--n", type=int)
    parser.add_argument("--camera", type=int, default=0)
    args = parser.parse_args()
    configure()
    if args.task == "extract":
        extract(args.split)
    elif args.task == "curve":
        curve(args.n, bool(args.camera))
    elif args.task == "detfeatures":
        extract(args.split, scaled.SOURCE, args.tag)
    elif args.task == "detcv":
        scaled.cv700(args.tag)
    elif args.task == "detfit":
        path = R / f"model_{args.n}_{args.tag}.pkl"
        if not path.exists():
            scaled.full_fit(scaled.template("train", args.tag, args.n), path)
    elif args.task == "detval":
        path = R / f"val_{args.n}_{args.tag}.pkl"
        if not path.exists():
            model = read(R / f"model_{args.n}_{args.tag}.pkl")
            data = scaled.placed(scaled.template("val", args.tag), model["local"])
            probability = confidence.probability(model["classifier"], data["X"])
            choice = json.loads((R / "CHOICE_BEFORE_VAL.json").read_text())
            dump(path, confidence.evaluate(data, probability, choice["radius"]))
    else:
        try:
            main()
        except Exception as exc:
            put(
                FAILURE,
                dict(
                    step=STAGE,
                    error=str(exc),
                    traceback=traceback.format_exc(),
                    time=time.strftime("%Y-%m-%dT%H:%M:%S%z"),
                ),
            )
            raise
