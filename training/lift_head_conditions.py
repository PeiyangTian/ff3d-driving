"""N: scene weather/lighting breakdowns from frozen cached predictions only."""

import json
import sys
import time
import traceback
from pathlib import Path

import numpy as np

W = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(W / part) for part in ("training", "geometry", "datasets")]
import lift_head_fair as fair
from lift_head_confidence import curve, put, read
from lift_head_workflow import cpu_slot
from s2_stats import SceneBootstrap, cell, interval

P, O = fair.P, fair.O
R = P / "runs/s10/budget_12"
D = W / "docs/results/s10/budget"
CONDITIONS = ("day_clear", "rain", "night")
CLASSES = fair.CLASSES
STAGE = "scene_conditions"


def tagged(text, n):
    return str(text) + (" †" if n < 50 else "")


def stat_text(stats, n, percent=True):
    return tagged(cell(stats, percent), n)


def table(header, rows):
    return "\n".join(fair.md_table(header, rows))


def metadata(base):
    root = Path(fair.io.DATAROOT)
    scenes = json.loads((root / "v1.0-trainval/scene.json").read_text())
    order = sorted({clip["scene"] for clip in fair.clips()})
    context = {
        s["name"]: fair.io.scene_conditions(s["description"])
        for s in scenes
        if s["name"] in order
    }
    assert len(context) == len(order) == 150
    scene_condition = {name: row["condition"] for name, row in context.items()}
    groups = {
        condition: [s for s in order if scene_condition[s] == condition]
        for condition in CONDITIONS
    }
    conditions = np.asarray([scene_condition[s] for s in base["scene"]])
    rows = []
    for condition in CONDITIONS:
        counts = {
            label: int(((conditions == condition) & (base["label"] == label)).sum())
            for label in CLASSES
        }
        rows.append(
            dict(
                condition=condition,
                scenes=len(groups[condition]),
                counts=counts,
                clips=sum(
                    scene_condition[c["scene"]] == condition for c in fair.clips()
                ),
            )
        )
    overlap = sum(row["night"] and row["rain"] for row in context.values())
    return order, groups, conditions, rows, overlap


def cached_lift_errors(base, model, scale, s2_rule=False):
    name = f"{model}/{scale} " + ("S2 geometric rule" if s2_rule else "fixed offset")
    folder_suffix = Path("lifted/oracle_gt") / model
    preferred = [
        O / f"s10_p1_{model}_val" / folder_suffix / (scale + "+head"),
        O / f"s10_p1_{model}_val" / folder_suffix / scale,
        O / "val" / folder_suffix / scale,
    ]
    for output in sorted(O.glob("*val*")):
        preferred.extend(
            [output / folder_suffix / scale, output / folder_suffix / (scale + "+head")]
        )
    files, seen = {}, set()
    for folder in preferred:
        if folder in seen or not folder.is_dir():
            continue
        seen.add(folder)
        for path in folder.glob("*.json"):
            files.setdefault(path.stem, path)
    clips = fair.clips()
    cached = sum(c["clip_id"] in files for c in clips)
    availability = dict(method=name, cached_clips=cached, total_clips=len(clips))
    if cached != len(clips):
        availability["status"] = "unavailable on full val: incomplete cached lifts"
        return name, None, availability
    indices = {
        (c, a): i for i, (c, a) in enumerate(zip(base["clip"], base["ann_token"]))
    }
    errors = np.full(len(base["clip"]), np.inf)
    identity_tokens, usable_keys = 0, 0
    for clip in clips:
        payload = json.loads(files[clip["clip_id"]].read_text())
        for obj in payload["objects"]:
            token = obj.get("gt_ann_token", obj.get("ann_token"))
            if not token:
                continue
            identity_tokens += 1
            index = indices.get((clip["clip_id"], token))
            if index is None:
                continue
            key = (
                ("center_extent" if base["label"][index] == "car" else "center_q")
                if s2_rule
                else "center_prior"
            )
            if key in obj:
                usable_keys += 1
                value = np.asarray(obj[key], float)[:2]
                if np.isfinite(value).all():
                    errors[index] = np.linalg.norm(value - base["true_xy"][index])
    if not identity_tokens or not usable_keys:
        availability["status"] = (
            "unavailable: cached lifts lack fixed-identity tokens or requested centre key"
        )
        return name, None, availability
    availability["status"] = (
        "complete cached clip support; missing object estimates count as misses"
    )
    return name, errors, availability


def localization(base, groups, conditions):
    a = read(P / "runs/s10/budget_9/A.pkl")
    b = read(P / "runs/s10/budget_9/B1.pkl")
    errors = {
        "UniDepth head150": a["errors"]["head150"],
        "Metric3D head150 primary": a["errors"]["Metric3D_primary150"],
        "Metric3D head700 curve": b["errors"]["Metric3D_curve700_CAN"],
        "PGD R1": a["errors"]["pgd_R1"],
        "FCOS3D R1": a["errors"]["fcos3d_R1"],
    }
    tiers = {method: "LiDAR-free" for method in errors}
    availability = []
    requests = [
        (model, "lidar", False)
        for model in ("vggt", "cut3r", "mast3r", "monst3r", "pi3")
    ]
    requests += [("unidepth_v2", "native", False), ("lidar_oracle", "native", True)]
    for model, scale, rule in requests:
        name, values, status = cached_lift_errors(base, model, scale, rule)
        errors[name] = values
        tiers[name] = (
            "LiDAR" if scale == "lidar" or model == "lidar_oracle" else "LiDAR-free"
        )
        availability.append(status)
    rows, paired = [], []
    for condition in CONDITIONS:
        if not groups[condition]:
            continue
        bootstrap = SceneBootstrap(groups[condition], 1000, seed=0)
        for label in CLASSES:
            selected = (conditions == condition) & (base["label"] == label)
            n = int(selected.sum())
            scenes = base["scene"][selected]
            for method, values in errors.items():
                if values is None:
                    rows.append(
                        dict(
                            condition=condition,
                            label=label,
                            method=method,
                            tier=tiers[method],
                            n=n,
                            available=False,
                        )
                    )
                    continue
                e = values[selected]
                rows.append(
                    dict(
                        condition=condition,
                        label=label,
                        method=method,
                        tier=tiers[method],
                        n=n,
                        available=True,
                        finite=int(np.isfinite(e).sum()),
                        R2=interval(
                            *bootstrap.samples((e < 2).astype(float), scenes, "mean")
                        ),
                        median=interval(
                            *bootstrap.samples(
                                np.where(np.isfinite(e), e, np.nan), scenes
                            )
                        ),
                    )
                )
            for method in ("Metric3D head150 primary", "Metric3D head700 curve"):
                difference = (errors[method][selected] < 2).astype(float) - (
                    errors["PGD R1"][selected] < 2
                )
                paired.append(
                    dict(
                        condition=condition,
                        label=label,
                        method=method,
                        n=n,
                        delta=interval(*bootstrap.samples(difference, scenes, "mean")),
                    )
                )
    return rows, paired, availability


def detection(base, order, groups, conditions):
    hrun = P / "runs/s10/budget_8"
    hchoice = json.loads((hrun / "CHOICE_BEFORE_VAL.json").read_text())
    tag = hchoice["threshold"]
    mrun = P / "runs/s10/budget_10"
    mchoice = json.loads((mrun / "CHOICE_BEFORE_VAL.json").read_text())
    assert mchoice["threshold"] == tag, "The fixed H/M thresholds must agree"
    detector = read(P / "runs/s10/budget_6/detections.pkl")
    mscenes = read(mrun / f"template_val_{tag}_700.pkl")["scenes"]
    hscenes = read(hrun / f"template_val_{tag}_700.pkl")["scenes"]
    results = {
        "Metric3D pipeline150": (read(mrun / f"val_150_{tag}.pkl")["arrays"], mscenes),
        "UniDepth pipeline150": (read(hrun / f"val_150_{tag}.pkl")["arrays"], hscenes),
        "PGD": (detector["methods"]["pgd"], detector["scenes"]),
        "FCOS3D": (detector["methods"]["fcos3d"], detector["scenes"]),
    }
    rows = []
    for condition in CONDITIONS:
        selected_scenes = groups[condition]
        if not selected_scenes:
            continue
        draws = np.random.default_rng(0).integers(
            0, len(selected_scenes), (1000, len(selected_scenes))
        )
        for label in CLASSES:
            gt = np.asarray(
                [
                    int(((base["scene"] == s) & (base["label"] == label)).sum())
                    for s in selected_scenes
                ],
                dtype=int,
            )
            n = int(gt.sum())
            for method, (arrays, scenes) in results.items():
                source = arrays[label, 2.0]
                codes = {
                    scenes.index(scene): i for i, scene in enumerate(selected_scenes)
                }
                keep = np.isin(source[:, 3], list(codes))
                values = source[keep].copy()
                values[:, 3] = [codes[int(i)] for i in values[:, 3]]
                clustered = [
                    np.flatnonzero(values[:, 3] == i)
                    for i in range(len(selected_scenes))
                ]
                samples = []
                for draw in draws:
                    den = int(gt[draw].sum())
                    samples.append(
                        fair.ap(
                            values[np.concatenate([clustered[i] for i in draw])], den
                        )
                        if den
                        else np.nan
                    )
                estimate = fair.ap(values, n) if n else np.nan
                c = curve(values, n) if n else dict(at_precision=[np.nan] * 3)
                rows.append(
                    dict(
                        condition=condition,
                        label=label,
                        method=method,
                        n=n,
                        AP2=interval(estimate, samples),
                        R_P07=c["at_precision"][2],
                        predictions=len(values),
                    )
                )
    coverage = np.zeros((len(base["clip"]), 4), dtype=bool)
    for shard in range(4):
        with np.load(hrun / f"coverage_{shard}.npz") as a:
            coverage[a["indices"]] = a["hits"]
    column = ("present", "020", "015", "010").index(tag)
    missing = []
    for condition in CONDITIONS:
        if not groups[condition]:
            continue
        bootstrap = SceneBootstrap(groups[condition], 1000, seed=0)
        for label in CLASSES:
            selected = (conditions == condition) & (base["label"] == label)
            values = (~coverage[selected, column]).astype(float)
            missing.append(
                dict(
                    condition=condition,
                    label=label,
                    n=int(selected.sum()),
                    count=int(values.sum()),
                    share=interval(
                        *bootstrap.samples(values, base["scene"][selected], "mean")
                    ),
                )
            )
    return (
        rows,
        missing,
        dict(threshold=tag, M_radius=mchoice["radius"], H_radius=hchoice["radius"]),
    )


def main():
    global STAGE
    R.mkdir(parents=True, exist_ok=True)
    base = fair.base()
    order, groups, conditions, counts, overlap = metadata(base)
    STAGE = "cached_localization"
    with cpu_slot(P):
        loc, paired, availability = localization(base, groups, conditions)
    STAGE = "cached_detection_AP"
    with cpu_slot(P):
        det, missing, choice = detection(base, order, groups, conditions)
    STAGE = "report"
    summary_methods = (
        "vggt/lidar fixed offset",
        "UniDepth head150",
        "Metric3D head150 primary",
        "Metric3D head700 curve",
        "PGD R1",
    )
    summary = []
    for condition in CONDITIONS:
        r = [condition]
        for method in summary_methods:
            row = next(
                v
                for v in loc
                if v["condition"] == condition
                and v["label"] == "car"
                and v["method"] == method
            )
            r.append(
                stat_text(row["R2"], row["n"])
                if row["available"]
                else tagged("unavailable", row["n"])
            )
        summary.append(r)
    car_ap = []
    for condition in CONDITIONS:
        row = [condition]
        for method in ("Metric3D pipeline150", "UniDepth pipeline150", "PGD", "FCOS3D"):
            v = next(
                v
                for v in det
                if v["condition"] == condition
                and v["label"] == "car"
                and v["method"] == method
            )
            row.append(stat_text(v["AP2"], v["n"]))
        car_ap.append(row)
    body = [
        "# Results by weather and lighting",
        "",
        "Cached predictions only: no inference, fitting or choices. Full val has 2887 clips and 150 scenes. "
        "Conditions use the existing S1/frozen S4 `nuscenes_io.scene_conditions` metadata rule: whole-word night/nighttime and rain/rainy/raining/rainfall/rains; "
        f"night takes precedence over rain. {overlap} val scenes match both and belong to night. "
        "Day clear means neither description flag, rather than a measured weather state. "
        "Brackets are 95% scene-bootstrap intervals (1000 draws, seed 0), resampling only scenes within the stated condition, including empty class clusters. "
        "† marks fewer than 50 GT objects: too small to interpret; every affected object-count/metric cell is marked. Zero-GT bootstrap draws are excluded from intervals.",
        "",
        "## N1. Object and scene counts",
        "",
        table(
            ["condition", "scenes", "clips", "cars", "pedestrians"],
            [
                [
                    v["condition"],
                    v["scenes"],
                    v["clips"],
                    tagged(v["counts"]["car"], v["counts"]["car"]),
                    tagged(v["counts"]["pedestrian"], v["counts"]["pedestrian"]),
                ]
                for v in counts
            ],
        ),
        "",
        "## Car R@2 summary",
        "",
        table(
            [
                "condition",
                "VGGT LiDAR scale",
                "UniDepth head150",
                "Metric3D head150",
                "Metric3D head700",
                "PGD R1",
            ],
            summary,
        ),
        "",
        "## End-to-end car AP@2 summary",
        "",
        table(["condition", "Metric3D150", "UniDepth150", "PGD", "FCOS3D"], car_ap),
        "",
        "## N2. One estimate per oracle-mask object",
        "",
        "Identities come from cached gt_ann_token lifts and F/M per-object rows; absent estimates miss. Medians condition on finite estimates and include errors beyond 4 m. "
        "Multi-frame rows use LiDAR-fitted scale and the fixed offset. UniDepth fixed offset uses native scale. "
        "LiDAR in-mask uses S2's traincal-frozen car center_extent / pedestrian center_q rule. Metric3D150 is the S16 primary traincal head; "
        "Metric3D700 is the declared no-S2 learning-curve head. LiDAR-free head rows use CAN speed. "
        "A model with incomplete cached clip coverage is unavailable for this full-val table; uncomputed clips are not presented as measured failures.",
        "",
        table(
            [
                "condition",
                "class",
                "method",
                "tier",
                "N GT",
                "finite estimates",
                "R@2",
                "median m",
            ],
            [
                [
                    v["condition"],
                    v["label"],
                    v["method"],
                    v["tier"],
                    tagged(v["n"], v["n"]),
                    tagged(v["finite"], v["n"])
                    if v["available"]
                    else tagged("unavailable", v["n"]),
                    stat_text(v["R2"], v["n"])
                    if v["available"]
                    else tagged("unavailable", v["n"]),
                    stat_text(v["median"], v["n"], False)
                    if v["available"]
                    else tagged("unavailable", v["n"]),
                ]
                for v in loc
            ],
        ),
        "",
        "Paired contrasts compare Metric3D and PGD R1 on the same objects within each condition; no night-minus-day or rain-minus-day contrast is labelled paired.",
        "",
        table(
            [
                "condition",
                "class",
                "head minus PGD R1",
                "N GT",
                "paired R@2 difference pp",
            ],
            [
                [
                    v["condition"],
                    v["label"],
                    v["method"],
                    tagged(v["n"], v["n"]),
                    stat_text(v["delta"], v["n"]),
                ]
                for v in paired
            ],
        ),
        "",
        "## N3. End-to-end detection",
        "",
        f"H's training-selected box threshold is {choice['threshold']} (0.15); Metric3D and UniDepth both use 150-scene detector-mask-trained heads and learned confidence. "
        f"Duplicate radii are M={choice['M_radius']}, H={choice['H_radius']} m, fixed from training. "
        "Cached per-image TP/FP/ignore assignments are retained; confidence-ranked AP is recomputed within each condition using the frozen S4 range/ignore/AP rules. "
        "All GT objects remain in each denominator. All end-to-end rows are LiDAR-free at inference.",
        "",
        table(
            ["condition", "class", "method", "N GT", "AP@2", "recall at precision 0.7"],
            [
                [
                    v["condition"],
                    v["label"],
                    v["method"],
                    tagged(v["n"], v["n"]),
                    stat_text(v["AP2"], v["n"]),
                    tagged(f"{100 * v['R_P07']:.1f}%", v["n"]),
                ]
                for v in det
            ],
        ),
        "",
        "Detector-mask coverage uses the cached H/G4 implementation of the 2D R2 criterion: same-class prompt-box versus oracle-mask bounding-box IoU >=0.3, "
        "with a nonempty SAM mask, at the selected threshold. F's trained-3D-detector R2 uses the projected 3D-box rectangle. "
        "Missing-mask shares below are common to the two head pipelines and are measured before any head correction or suppression.",
        "",
        table(
            [
                "condition",
                "class",
                "N GT",
                "without associated detector mask",
                "missing share",
            ],
            [
                [
                    v["condition"],
                    v["label"],
                    tagged(v["n"], v["n"]),
                    tagged(v["count"], v["n"]),
                    stat_text(v["share"], v["n"]),
                ]
                for v in missing
            ],
        ),
        "",
        "## Cached model availability",
        "",
        table(
            ["method", "cached clips / 2887", "status"],
            [[v["method"], v["cached_clips"], v["status"]] for v in availability],
        ),
        "",
    ]
    D.mkdir(parents=True, exist_ok=True)
    (D / "N_conditions.md").write_text("\n".join(body))
    put(
        D / "N_conditions.json",
        dict(
            counts=counts,
            night_and_rain_scenes=overlap,
            localization=loc,
            paired=paired,
            detection=det,
            missing_masks=missing,
            availability=availability,
            choice=choice,
        ),
    )
    label = "[Weather and lighting breakdowns](budget/N_conditions.md)"
    with (W / "docs/results/s10/README.md").open("a") as stream:
        stream.write("\n" + label + ".\n")
    with (P / "runs/s10/STATUS.md").open("a") as stream:
        stream.write(
            f"\n- {time.strftime('%Y-%m-%dT%H:%M:%S%z')} Finished N cached weather/lighting tables.\n"
        )
    put(
        P / "gates/s10_done_12",
        dict(
            table=str(D / "N_conditions.md"),
            finished=time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        ),
    )


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        put(
            P / "runs/s10/FAILED_12",
            dict(
                step=STAGE,
                error=str(exc),
                traceback=traceback.format_exc(),
                time=time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            ),
        )
        raise
