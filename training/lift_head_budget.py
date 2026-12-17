"""Unattended, quota-budgeted S10 chains. No LLM monitoring is required."""

import argparse
import csv
import json
import os
import pickle
import subprocess
import sys
import time
import traceback
from pathlib import Path

import numpy as np

P = Path(os.environ.get("FF3D_PROJECT_ROOT", "/mnt/workspace/users/tianjun/research/cs543"))
W = Path(os.environ.get("FF3D_CODE_ROOT", str(Path(__file__).resolve().parents[1])))
R = P / "runs/s10"
O = P / "root/outputs"
D = W / "docs/results/s10/budget"
for key, value in dict(
    FF3D_ROOT=str(P / "root"),
    FF3D_DATAROOT=str(P.parent / "shared/data/nuscenes/full"),
    FF3D_NUSC_VERSION="v1.0-trainval",
    FF3D_CAN_ROOT=str(P.parent / "shared/data/nuscenes/full"),
    FF3D_OUTPUT_SET="s10_p1_unidepth_v2_val",
    FF3D_CLIPS=str(P / "runs/s1/lists/val.json"),
    OMP_NUM_THREADS="4",
    OPENBLAS_NUM_THREADS="4",
    MKL_NUM_THREADS="4",
    WANDB_MODE="disabled",
).items():
    os.environ.setdefault(key, value)
sys.path[:0] = [str(W / x) for x in ("training", "geometry", "datasets")]
from lift_head import GBTHead, columns, decode
from lift_head_apply import predict
from lift_head_features import load
from lift_head_train import cross_validate, folds_of, score
from lift_head_workflow import cpu_slot
from s2_stats import SceneBootstrap, cell, interval


def put(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(
            value,
            indent=1,
            default=lambda x: x.item() if isinstance(x, np.generic) else str(x),
        )
        + "\n"
    )


def data(name, run="unidepth_v2/native"):
    return load(run, out=str(O / name))


def ids(d):
    return list(zip(d["clip"], d["ann_token"]))


def xy(head, d, tier="lidar_free"):
    q = predict(head, d, tier)
    return np.einsum("nij,nj->ni", d["bev_basis"], q) + d["bev_offset"]


def bundle(name, run="unidepth_v2/native"):
    return pickle.loads(
        (
            O / name / "heads/oracle_gt" / run.replace("/", "__") / "heads.pkl"
        ).read_bytes()
    )


def boot():
    clips = json.loads((P / "runs/s4/val-clips.json").read_text())
    return SceneBootstrap(sorted({c["scene"] for c in clips}), 1000, seed=0)


def estimate(h, s):
    return (
        interval(*boot().samples(np.asarray(h, float), list(s), "mean"))
        if len(h)
        else {"value": None, "low": None, "high": None}
    )


def table(path, title, header, rows, note=""):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "# "
        + title
        + "\n\n"
        + note
        + "\n\n| "
        + " | ".join(header)
        + " |\n|"
        + "---|" * len(header)
        + "\n"
        + "\n".join("| " + " | ".join(map(str, r)) + " |" for r in rows)
        + "\n"
    )


def saved(path, ref):
    with Path(path).open() as f:
        values = {(r["clip"], r["ann_token"]): r for r in csv.DictReader(f)}
    return [values[k] for k in ids(ref)]


def finish_line(item):
    with (R / "STATUS.md").open("a") as f:
        f.write(
            f"\n- {time.strftime('%Y-%m-%dT%H:%M:%S%z')} Finished budget deliverable {item}; tables docs/results/s10/budget.\n"
        )


def anatomy():
    d = data("s10_p1_unidepth_v2_val")
    n = len(d["X"])
    assert n == 7910
    truth = d["true_xy"]
    scenes = d["scene"]
    names = list(d["names"])
    heads = {
        "primary": bundle("s10_p1_unidepth_v2_traincal")["heads"]["center_head"],
        "700": bundle("s10_curve_unidepth_n700")["heads"]["center_head"],
    }
    positions = {k: xy(v, d) for k, v in heads.items()}
    rows = {}
    for label, folder in [
        ("primary", "priority/unidepth_v2"),
        ("700", "learning_curve/n700"),
    ]:
        rows[label] = saved(
            R / f"{folder}/s4_rows/unidepth_v2_native__center_head__s10_s4.csv", d
        )
    for m in ("pgd", "fcos3d"):
        rows[m] = saved(O / f"val/eval/det3d/s4/{m}_native__center_prior.csv", d)
    hits = {k: np.array([r["hit@2"] == "True" for r in v]) for k, v in rows.items()}
    ranges = d["range"]
    area = np.exp(d["X"][:, names.index("log_area")])
    trunc = np.any(
        d["X"][
            :, [names.index("border_" + v) for v in ("left", "right", "top", "bottom")]
        ]
        > 0,
        axis=1,
    )
    groups = [
        ("range", f"{a}-{z}" if np.isfinite(z) else "40+", (ranges >= a) & (ranges < z))
        for a, z in zip((0, 10, 20, 30, 40), (10, 20, 30, 40, np.inf))
    ]
    groups += [("visibility", str(v), d["visibility"] == v) for v in (1, 2, 3, 4)]
    groups += [("border", str(v), trunc == v) for v in (False, True)]
    groups += [
        ("mask pixels", f"{a}-{z}", (area >= a) & (area < z))
        for a, z in zip((0, 256, 1024, 4096, 16384), (256, 1024, 4096, 16384, np.inf))
    ]
    out = []
    for group, bin_name, keep in groups:
        for cls in ("car", "pedestrian"):
            sel = keep & (d["label"] == cls)
            for m, h in hits.items():
                ci = estimate(h[sel], scenes[sel])
                out.append(
                    [
                        group,
                        bin_name,
                        cls,
                        m,
                        int(sel.sum()),
                        int((~h[sel]).sum()),
                        cell(ci, True) if sel.any() else "--",
                    ]
                )
    table(
        D / "A_tail.md",
        "Full-val tail anatomy",
        ["group", "bin", "class", "method", "N GT", "misses @2", "R@2 [95%]"],
        out,
        "Oracle masks for heads. S4 frozen detection matching; all GT denominators. 1,000 paired scene draws, seed0. Mask bins are fixed pixel areas; border derives from the mask. No val selection.",
    )
    pairs = []
    controls = []
    split = []
    for m in heads:
        for detector in ("pgd", "fcos3d"):
            for cls in ("car", "pedestrian"):
                s = d["label"] == cls
                a = hits[m][s]
                c = hits[detector][s]
                pairs.append(
                    [
                        m,
                        detector,
                        cls,
                        int(s.sum()),
                        int((a & c).sum()),
                        int((a & ~c).sum()),
                        int((~a & c).sum()),
                        int((~a & ~c).sum()),
                    ]
                )
        pred = positions[m]
        origin = d["camera_xy"]
        u = truth - origin
        v = pred - origin
        ru = np.linalg.norm(u, axis=1)
        rv = np.linalg.norm(v, axis=1)
        fixed_range = origin + v * ru[:, None] / np.maximum(rv[:, None], 1e-12)
        fixed_bearing = origin + u * rv[:, None] / np.maximum(ru[:, None], 1e-12)
        valid = np.isfinite(pred).all(1)
        hp = np.linalg.norm(pred - truth, axis=1) < 2
        hr = np.linalg.norm(fixed_range - truth, axis=1) < 2
        ht = np.linalg.norm(fixed_bearing - truth, axis=1) < 2
        for cls in ("car", "pedestrian"):
            s = d["label"] == cls
            for title, h in [
                ("predicted", hp),
                ("true range / predicted bearing", hr),
                ("predicted range / true bearing", ht),
            ]:
                controls.append(
                    [
                        m,
                        cls,
                        title,
                        int(s.sum()),
                        int((~h[s]).sum()),
                        cell(estimate(h[s], scenes[s]), True),
                    ]
                )
            miss = s & ~hp
            split.append(
                [
                    m,
                    cls,
                    int(miss.sum()),
                    int((miss & ~valid).sum()),
                    int((miss & valid & hr & ~ht).sum()),
                    int((miss & valid & ht & ~hr).sum()),
                    int((miss & valid & ~ht & ~hr).sum()),
                    int((miss & valid & ht & hr).sum()),
                ]
            )
    table(
        D / "A_pairs.md",
        "Paired hit counts",
        [
            "head",
            "detector",
            "class",
            "N GT",
            "both",
            "head only",
            "detector only",
            "neither",
        ],
        pairs,
        "S4 hit assignments on identical GT objects; exact population counts.",
    )
    table(
        D / "A_truth.md",
        "Range and bearing truth controls",
        ["head", "class", "control", "N GT", "misses", "R@2 [95%]"],
        controls,
        "Diagnostic fixed oracle annotation identities, ego BEV about the calibrated camera origin; distinct from detection reassignment above. Missing predictions stay misses. No inference claim for truth controls.",
    )
    table(
        D / "A_split.md",
        "Diagnostic miss decomposition",
        [
            "head",
            "class",
            "identity misses",
            "missing input",
            "range correction alone rescues",
            "bearing/centre correction alone rescues",
            "both errors",
            "either correction rescues",
        ],
        split,
        "Categories partition fixed-identity head misses. Bearing is a centre-offset diagnostic, not a causal object-size attribution.",
    )
    finish_line(1)
    from nuscenes_io import frame, lidar_in_camera

    clips = {
        c["clip_id"]: c for c in json.loads((P / "runs/s1/lists/val.json").read_text())
    }
    counts = np.zeros(n, int)
    for clip_name in dict.fromkeys(d["clip"]):
        c = clips[clip_name]
        f = frame(c["sample_data_tokens"][c["ref_index"]])
        uv, _ = lidar_in_camera(f["token"])
        with np.load(O / f"val/masks/oracle_gt/{clip_name}.npz") as masks:
            mm = masks["masks"][c["ref_index"]]
            lookup = {int(t): i for i, t in enumerate(masks["track_ids"])}
            u, v = np.round(uv[:, 0]).astype(int), np.round(uv[:, 1]).astype(int)
            ok = (u >= 0) & (v >= 0) & (u < mm.shape[2]) & (v < mm.shape[1])
            u, v = u[ok], v[ok]
            for i in np.flatnonzero(d["clip"] == clip_name):
                counts[i] = int(mm[lookup[int(d["track_id"][i])]][v, u].sum())
    ld = data("s10_p1_lidar_oracle_val", "lidar_oracle/native")
    lookup = {k: i for i, k in enumerate(ids(ld))}
    hp = bundle("s10_p1_lidar_oracle_traincal", "lidar_oracle/native")["heads"][
        "center_head"
    ]
    lp = xy(hp, ld, "lidar")
    rule = np.array(
        [
            ld["s2_xy"][
                i,
                list(ld["s2_keys"]).index(
                    "center_extent" if label == "car" else "center_q"
                ),
            ]
            for i, label in enumerate(ld["label"])
        ]
    )
    padded = {}
    for title, pred in [("lidar rule", rule), ("lidar head", lp)]:
        a = np.full((n, 2), np.nan)
        for j, k in enumerate(ids(d)):
            if k in lookup:
                a[j] = pred[lookup[k]]
        padded[title] = a
    padded["unidepth head"] = positions["primary"]
    out = []
    paired = []
    for cls in ("car", "pedestrian"):
        for lo, hi in zip((0, 10, 20, 30, 40), (10, 20, 30, 40, np.inf)):
            s = (d["label"] == cls) & (ranges >= lo) & (ranges < hi)
            for title, pred in padded.items():
                h = np.linalg.norm(pred - truth, axis=1) < 2
                out.append(
                    [
                        cls,
                        f"{lo}-{hi}",
                        title,
                        int(s.sum()),
                        int(np.isfinite(pred[s]).all(1).sum()),
                        cell(estimate(h[s], scenes[s]), True) if s.any() else "--",
                    ]
                )
        s = (d["label"] == cls) & (counts >= 5)
        for title, pred in padded.items():
            h = np.linalg.norm(pred - truth, axis=1) < 2
            ref = np.linalg.norm(positions["primary"] - truth, axis=1) < 2
            paired.append(
                [
                    cls,
                    title,
                    int(s.sum()),
                    cell(estimate(h[s], scenes[s]), True),
                    cell(
                        estimate(100 * (h[s].astype(float) - ref[s]), scenes[s]),
                        signed=True,
                    ),
                ]
            )
    table(
        D / "A_lidar.md",
        "LiDAR-in-mask coverage and localization",
        ["class", "range", "method", "N GT", "N lifted", "R@2 [95%]"],
        out,
        "Fixed oracle identities, all GT denominators; LiDAR rule/head tier LiDAR, native UniDepth inference tier LiDAR-free.",
    )
    table(
        D / "A_lidar5.md",
        "Paired restriction to at least five full-mask LiDAR returns",
        [
            "class",
            "method",
            "N restricted GT",
            "R@2 [95%]",
            "minus UniDepth points [95%]",
        ],
        paired,
        "Restriction uses LiDAR for diagnosis only. Points counted in the entire mask, not its eroded core. Paired 1,000 val-scene draws.",
    )
    np.savez_compressed(R / "chain_a_counts.npz", counts=counts)
    finish_line(2)


def fusion_matrix(base, split):
    chunks = [
        base["X"][
            :, [list(base["names"]).index(x) for x in columns("all", "lidar_free")]
        ]
    ]
    names = ["native:" + x for x in columns("all", "lidar_free")]
    chosen = {}
    for model in ("pi3", "vggt"):
        candidates = []
        for source in (f"s10_p1_{model}_traincal", "s10_secondary_traincal"):
            for cv in (O / source / "heads/oracle_gt").glob(model + "__*" + "/cv.json"):
                run = cv.parent.name.replace("__", "/", 1)
                from lift_head import tier_of

                if tier_of(run) != "lidar_free":
                    continue
                obj = json.loads(cv.read_text())
                numbers = []

                def visit(a):
                    if isinstance(a, dict):
                        for k, v in a.items():
                            if k == "median_err" and isinstance(v, (int, float)):
                                numbers.append(v)
                            else:
                                visit(v)

                visit(obj.get("cv", {}).get("center_head", {}))
                candidates.append(
                    (float(np.mean(numbers)) if numbers else np.inf, run, source)
                )
        assert candidates, model
        _, run, source = min(candidates)
        chosen[model] = run
        other = data(source.replace("_traincal", "_" + split), run)
        mapping = {k: i for i, k in enumerate(ids(other))}
        cols = columns("all", "lidar_free")
        idx = [list(other["names"]).index(c) for c in cols]
        x = np.full((len(base["X"]), len(cols)), np.nan)
        for j, k in enumerate(ids(base)):
            if k in mapping:
                x[j] = other["X"][mapping[k], idx]
        chunks.append(x)
        names += [model + ":" + c for c in cols]
    return np.concatenate(chunks, 1), names, chosen


def fit_report(train, val, X, V, names, label):
    parent = bundle("s10_p1_unidepth_v2_traincal")["heads"]["center_head"]
    keep = np.isfinite(train["target"]).all(1)
    fold = folds_of(train["scene"][keep], 5)
    model = GBTHead(names, **parent.params, seed=543)
    oof = cross_validate(
        lambda: GBTHead(names, **parent.params, seed=543),
        X[keep],
        train["target"][keep],
        fold,
    )
    model.fit(X[keep], train["target"][keep])
    out = R / "budget_heads"
    out.mkdir(exist_ok=True)
    (out / (label + ".pkl")).write_bytes(pickle.dumps(model))
    q = decode(val["anchor"][:, [0, 2]], model.predict(V))
    pred = np.einsum("nij,nj->ni", val["bev_basis"], q) + val["bev_offset"]
    single = xy(parent, val)
    rows = []
    for cls in ("car", "pedestrian"):
        s = val["label"] == cls
        a = np.linalg.norm(pred - val["true_xy"], axis=1) < 2
        b = np.linalg.norm(single - val["true_xy"], axis=1) < 2
        rows.append(
            [
                cls,
                int(s.sum()),
                cell(estimate(a[s], val["scene"][s]), True),
                cell(estimate(b[s], val["scene"][s]), True),
                cell(
                    estimate(100 * (a[s].astype(float) - b[s]), val["scene"][s]),
                    signed=True,
                ),
            ]
        )
    table(
        D / (label + ".md"),
        label,
        [
            "class",
            "N GT",
            "new head R@2 [95%]",
            "single source R@2 [95%]",
            "paired points [95%]",
        ],
        rows,
        "LiDAR-free inputs; oracle masks and fixed annotation identities, all GT denominators. Frozen native train-CV GBT configuration, five scene-grouped training folds, then refit traincal only. No val selection. Paired scene bootstrap 1,000 draws seed0.",
    )
    np.savez_compressed(out / (label + "_oof.npz"), prediction=oof, fold=fold)


def dino_worker():
    import torch
    from nuscenes_io import frame, nusc
    from PIL import Image
    from transformers import AutoImageProcessor, AutoModel

    while (
        int(
            subprocess.check_output(
                [
                    "nvidia-smi",
                    "--id=0",
                    "--query-gpu=memory.free",
                    "--format=csv,noheader,nounits",
                ],
                text=True,
            ).strip()
        )
        < 17000
    ):
        time.sleep(600)
    markers = {x.name: x.read_text() for x in (P / "gpu").glob("*.txt")}
    (R / "chain_b").mkdir(exist_ok=True)
    put(R / "chain_b/gpu_markers.json", markers)
    (P / "gpu/s10.txt").write_text(
        "GPU0 S10 frozen DINOv2-small crop inference, <=15GB share; batch8,5GB allocator cap; release after caches.\n"
    )
    try:
        torch.cuda.set_per_process_memory_fraction(
            5e9 / torch.cuda.get_device_properties(0).total_memory
        )
        model = (
            AutoModel.from_pretrained(
                "facebook/dinov2-small", cache_dir=str(P / "root/weights/s10_dino")
            )
            .eval()
            .requires_grad_(False)
            .cuda()
        )
        processor = AutoImageProcessor.from_pretrained(
            "facebook/dinov2-small", cache_dir=str(P / "root/weights/s10_dino")
        )
        for split in ("traincal", "val"):
            dest = R / f"chain_b/dino_{split}.npz"
            if dest.exists():
                continue
            d = data("s10_p1_unidepth_v2_" + split)
            names = list(d["names"])
            clips = {
                c["clip_id"]: c
                for c in json.loads((P / f"runs/s1/lists/{split}.json").read_text())
            }
            out = np.empty((len(d["X"]), 384), np.float32)
            for name in dict.fromkeys(d["clip"]):
                c = clips[name]
                token = c["sample_data_tokens"][c["ref_index"]]
                f = frame(token)
                K = f["K"]
                meta = nusc().get("sample_data", token)
                image = Image.open(Path(nusc().dataroot) / meta["filename"]).convert(
                    "RGB"
                )
                batch = []
                indices = []
                for i in np.flatnonzero(d["clip"] == name):

                    def angle(key):
                        return float(d["X"][i, names.index(key)])

                    x0 = np.tan(angle("ang_left")) * K[0, 0] + K[0, 2]
                    x1 = np.tan(angle("ang_right")) * K[0, 0] + K[0, 2]
                    y0 = np.tan(angle("elev_top")) * K[1, 1] + K[1, 2]
                    y1 = np.tan(angle("elev_bottom")) * K[1, 1] + K[1, 2]
                    dx = 0.1 * max(x1 - x0, 1)
                    dy = 0.1 * max(y1 - y0, 1)
                    box = (
                        max(0, int(x0 - dx)),
                        max(0, int(y0 - dy)),
                        min(image.width, max(int(x1 + dx), int(x0) + 1)),
                        min(image.height, max(int(y1 + dy), int(y0) + 1)),
                    )
                    batch.append(image.crop(box))
                    indices.append(i)
                    if len(batch) == 8 or i == np.flatnonzero(d["clip"] == name)[-1]:
                        inputs = processor(images=batch, return_tensors="pt").to("cuda")
                        with (
                            torch.inference_mode(),
                            torch.autocast("cuda", dtype=torch.float16),
                        ):
                            z = model(**inputs).last_hidden_state[:, 0]
                        out[indices] = (
                            torch.nn.functional.normalize(z.float(), dim=1)
                            .cpu()
                            .numpy()
                        )
                        batch = []
                        indices = []
            np.savez_compressed(dest, X=out)
    finally:
        (P / "gpu/s10.txt").write_text(
            "S10 RELEASED GPU share; frozen crop cache worker finished.\n"
        )


def multi():
    tr = data("s10_p1_unidepth_v2_traincal")
    va = data("s10_p1_unidepth_v2_val")
    X, names, chosen = fusion_matrix(tr, "traincal")
    V, names2, chosen2 = fusion_matrix(va, "val")
    assert names == names2 and chosen == chosen2
    with cpu_slot(P):
        fit_report(tr, va, X, V, names, "B_multisource")
    put(D / "B_sources.json", chosen)
    finish_line(3)


def appearance():
    subprocess.run(
        [str(W / ".venv-detector/bin/python"), str(Path(__file__)), "--dino"],
        cwd=W,
        check=True,
        env=dict(
            os.environ,
            CUDA_VISIBLE_DEVICES="0",
            CUDA_DEVICE_ORDER="PCI_BUS_ID",
            OMP_NUM_THREADS="1",
            MKL_NUM_THREADS="1",
            OPENBLAS_NUM_THREADS="1",
        ),
    )
    tr = data("s10_p1_unidepth_v2_traincal")
    va = data("s10_p1_unidepth_v2_val")
    cols = columns("all", "lidar_free")
    idx = [list(tr["names"]).index(c) for c in cols]
    X = np.concatenate(
        [tr["X"][:, idx], np.load(R / "chain_b/dino_traincal.npz")["X"]], 1
    )
    V = np.concatenate([va["X"][:, idx], np.load(R / "chain_b/dino_val.npz")["X"]], 1)
    with cpu_slot(P):
        fit_report(
            tr, va, X, V, cols + [f"dino{i}" for i in range(384)], "B_appearance"
        )
    finish_line(4)


def fit_existing(run, mask_source):
    from lift_head import tier_of
    from nuscenes_io import OUT

    d = load(run, mask_source)
    keep = np.isfinite(d["target"]).all(1)
    from nuscenes.utils.splits import train

    keep &= np.isin(d["scene"], train)
    assert keep.any()
    cols = columns("all", tier_of(run))
    idx = [list(d["names"]).index(c) for c in cols]
    X = d["X"][keep][:, idx]
    y = d["target"][keep]
    fold = folds_of(d["scene"][keep], 5)
    best = None
    for iterations in (100, 300):
        for leaves in (7, 15):

            def make():
                return GBTHead(
                    cols, max_iter=iterations, max_leaf_nodes=leaves, seed=543
                )

            pred = cross_validate(make, X, y, fold)
            subset = {
                k: (v[keep] if k not in ("names", "s2_keys") else v)
                for k, v in d.items()
            }
            err, _ = score(pred, subset)
            value = float(np.median(err))
            if best is None or value < best[0]:
                best = (value, iterations, leaves)
    model = GBTHead(cols, max_iter=best[1], max_leaf_nodes=best[2], seed=543).fit(X, y)
    meta = {
        "run": run,
        "tier": tier_of(run),
        "split": "train",
        "n_objects": int(keep.sum()),
        "n_scenes": len(set(d["scene"][keep])),
        "n_clips": len(set(d["clip"][keep])),
        "n_by_class": {
            c: int((d["label"][keep] == c).sum()) for c in ("car", "pedestrian")
        },
        "scenes": sorted(set(d["scene"][keep])),
        "commit": subprocess.check_output(
            ["git", "rev-parse", "HEAD"], text=True
        ).strip(),
    }
    meta.update(
        gbt=model.params,
        mlp={"not_run": "planner budget order"},
        seed=543,
        mask_source=mask_source,
    )
    path = Path(OUT) / "heads" / mask_source / run.replace("/", "__")
    path.mkdir(parents=True, exist_ok=True)
    (path / "heads.pkl").write_bytes(
        pickle.dumps({"heads": {"center_head": model}, "meta": meta})
    )
    put(path / "cv.json", {"meta": meta, "train_grouped_cv_median": best[0]})


def fine_tuned():
    from lift_head_transfer import dependencies
    from lift_head_workflow import Workflow

    f = Workflow(P, "budget_c")
    runs = []
    for kind in ("metric", "shape"):
        candidates = [
            x.name
            for x in (O / "val/recon").iterdir()
            if x.is_dir() and "ft" in x.name and kind in x.name
        ]
        assert len(candidates) == 1, ("Expected one frozen S7 model", kind, candidates)
        model = candidates[0]
        run = model + ("/native" if kind == "metric" else "/mono_depth.unidepth_v2")
        runs.append(run)
        while any(
            not (O / f"{split}/recon/{model}/{c['clip_id']}.npz").exists()
            for split in ("traincal", "val")
            for c in json.loads((P / f"runs/s1/lists/{split}.json").read_text())
        ):
            time.sleep(600)
        sets = {s: "s10_budget_" + kind + "_" + s for s in ("traincal", "val")}
        for split in sets:
            out = O / sets[split]
            for sub in ("masks", "recon", "cache"):
                f.link(O / split / sub, out / sub)
            env = f.env(sets[split], P / f"runs/s1/lists/{split}.json")
            for dep in dependencies(run) + [run]:
                jobs = [
                    (
                        [f.python, "geometry/lift.py", *dep.split("/"), "oracle_gt"],
                        dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(i)),
                    )
                    for i in range(4)
                ]
                f.command(
                    kind + "_" + split + "_lift_" + dep.replace("/", "_"),
                    [],
                    env,
                    parallel=jobs,
                )
            jobs = [
                (
                    [
                        f.python,
                        "training/lift_head_features.py",
                        run,
                        "--src",
                        sets[split],
                    ],
                    dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(i)),
                )
                for i in range(4)
            ]
            f.command(kind + "_" + split + "_features", [], env, parallel=jobs)
        env = f.env(sets["traincal"], P / "runs/s1/lists/traincal.json")
        f.command(
            kind + "_train",
            [
                f.python,
                str(Path(__file__)),
                "--fit-run",
                run,
                "--mask-source",
                "oracle_gt",
            ],
            env,
        )
        env = f.env(sets["val"], P / "runs/s1/lists/val.json")
        f.command(
            kind + "_apply",
            [
                f.python,
                "training/lift_head_apply.py",
                run,
                "--src",
                sets["val"],
                "--heads",
                sets["traincal"],
            ],
            env,
        )
        f.command(
            kind + "_score",
            [
                f.python,
                "training/lift_head_compare.py",
                run,
                "--project",
                str(P),
                "--out",
                str(D / ("C_" + kind)),
                "--keys",
                "center",
                "center_prior",
                "center_extent",
                "center_q",
                "center_head",
            ],
            env,
        )
    put(D / "C_models.json", runs)
    finish_line(5)


def end_to_end():
    while not (R / "detector_transfer/complete.done").exists():
        parent = int((R / "detector_transfer/controller.pid").read_text())
        state = Path(f"/proc/{parent}/stat")
        if not state.exists() or state.read_text().split()[2] == "Z":
            raise RuntimeError(
                "Existing end-to-end driver exited before completion; fix its failed source once"
            )
        time.sleep(600)
    links = []
    for p in sorted((W / "docs/results/s10/detector_transfer").glob("*/README.md")):
        links.append(str(p.relative_to(D.parent)))
    put(
        D / "C_end_to_end.json",
        {
            "tables": links,
            "protocol": "S4 frozen matching, all eligible GT denominators",
            "status": "finished",
        },
    )
    from lift_head_priority import MODELS

    rows = []
    for model, runs in MODELS.items():
        for run in runs:
            for variant in ("oracle", "detector"):
                x = json.loads(
                    (
                        R
                        / f"detector_transfer/{model}_{run.split('/')[1]}/{variant}/s4_metrics.json"
                    ).read_text()
                )
                for cls in ("car", "pedestrian"):
                    a = x["rows"][run + "/center_head:S4 detection"][cls]
                    rows.append(
                        [
                            run,
                            variant,
                            a["tier"],
                            cls,
                            a["n"],
                            cell(a["metrics"]["R@2"], True),
                            cell(a["metrics"]["median_error"]),
                        ]
                    )
    table(
        D / "C_end_to_end.md",
        "Heads on final S3 detector masks",
        [
            "source",
            "head training masks",
            "tier",
            "class",
            "N GT",
            "R@2 [95%]",
            "matched median m [95%]",
        ],
        rows,
        "Frozen S4 matching; every eligible GT object remains in recall denominators. Native 150/700-scene transfer tables also remain under detector_transfer/unidepth_curve.",
    )
    finish_line(6)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chain", type=int, choices=(1, 2, 3))
    ap.add_argument("--dino", action="store_true")
    ap.add_argument("--fit-run")
    ap.add_argument("--mask-source", default="oracle_gt")
    a = ap.parse_args()
    if a.dino:
        dino_worker()
        return
    if a.fit_run:
        fit_existing(a.fit_run, a.mask_source)
        return
    number = a.chain
    assert number
    if number > 1:
        previous = P / f"gates/s10_done_{number - 1}"
        while (
            not previous.exists()
            or previous.stat().st_mtime < (R / "BUDGET_ACTIVE").stat().st_mtime
        ):
            time.sleep(600)
    if number == 3:
        while not all(
            (P / "gates" / g).exists() for g in ("s7_recon_ready", "s3_det_masks_ready")
        ):
            time.sleep(600)
    tasks = {
        1: [("tail_and_lidar", anatomy)],
        2: [("multisource", multi), ("appearance", appearance)],
        3: [("fine_tuned", fine_tuned), ("end_to_end", end_to_end)],
    }[number]
    for name, fn in tasks:
        done = R / f"budget_{number}_{name}.done"
        if done.exists():
            continue
        try:
            if number == 1:
                with cpu_slot(P):
                    fn()
            else:
                fn()
            done.write_text("done\n")
        except Exception:
            attempt = R / f"budget_{number}_{name}.attempts"
            n = int(attempt.read_text()) + 1 if attempt.exists() else 1
            attempt.write_text(str(n))
            (R / f"FAILED_{number}").write_text(
                name + " attempt " + str(n) + "\n" + traceback.format_exc()
            )
            if n < 2:
                raise
            done.write_text("second failure; skipped, see FAILED_" + str(number) + "\n")
    final = {1: "A_tail.md", 2: "B_appearance.md", 3: "C_end_to_end.md"}[number]
    with (W / "docs/results/s10/README.md").open("a") as stream:
        stream.write(
            f"\n[Budget chain {number} results](budget/{final}); companion tables are in budget/.\n"
        )
    put(
        P / f"gates/s10_done_{number}",
        {
            "table": str(D / final),
            "chain": number,
            "finished": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        },
    )


if __name__ == "__main__":
    main()
