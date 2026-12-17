"""K: all-keyframe multicamera portable head. --smoke or --run; no polling.

The driver ends with an external completion marker. Source inference and fits
use training scenes only; frozen validation inputs are evaluated once at end.
"""
import argparse
import json
import os
import pickle
import subprocess
import sys
import time
import traceback
from pathlib import Path

os.environ.setdefault("FF3D_OUTPUT_SET", "g1_K_3")
import g1_generalization as g
import numpy as np

BASE = g.P / "runs/g1"
OLD = g.P / "root/outputs/g1_1"
RUN = BASE / "K_3"
OUT = g.P / "root/outputs/g1_K_3"
DOC = g.W / "docs/results/g1"
CAMERAS = ("CAM_FRONT", "CAM_FRONT_LEFT", "CAM_FRONT_RIGHT", "CAM_BACK", "CAM_BACK_LEFT", "CAM_BACK_RIGHT")
FIELDS = ("X", "target", "anchor", "truth", "m0", "m1", "label", "ann", "image", "cluster", "range")
g.RUN = RUN
g.OUT = OUT


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(".tmp.npz")
    np.savez_compressed(temp, **data)
    temp.replace(path)


def load_arrays(path):
    with np.load(path) as z:
        return {k: z[k] for k in z.files}


def concat(parts):
    assert parts
    return {k: np.concatenate([d[k] for d in parts]) for k in FIELDS}


def indices_by(values):
    groups = {}
    for i, value in enumerate(values):
        groups.setdefault(str(value), []).append(i)
    return {k: np.array(v, int) for k, v in groups.items()}


def reuse_rows(data, positions, item):
    """Reuse only the identical eligible object set; never lose a missing GT row."""
    if positions is None:
        return None
    order = {str(data["ann"][i]): i for i in positions}
    tokens = [x["ann"] for x in item["gts"]]
    if len(tokens) != len(order) or set(tokens) != set(order):
        return None
    idx = np.array([order[t] for t in tokens], int)
    result = {k: data[k][idx].copy() for k in FIELDS}
    result["image"] = np.full(len(idx), item["id"])
    return result


def source_reference():
    path = RUN / "arrays/a700.npz"
    clips = json.loads((g.P / "runs/s10/extended/train700_all.json").read_text())
    if path.exists():
        return load_arrays(path), clips
    data, clips = g.source_data("traincal", extended=True)
    save(path, {k: data[k] for k in FIELDS})
    return data, clips


def scene_samples(scene):
    token = scene["first_sample_token"]
    samples = []
    while token:  # finite immutable annotation chain, not job/status polling
        sample = g.nusc().get("sample", token)
        assert sample["scene_token"] == scene["token"]
        samples.append(sample)
        token = sample["next"]
    assert len(samples) == scene["nbr_samples"]
    return samples


def item_of(scene, sample, camera):
    clip = dict(clip_id=f"K_{sample['token']}", scene=scene["name"],
                sample_data_tokens=[sample["data"]["CAM_FRONT"]], ref_index=0)
    item = next(g.ns_items("traincal", camera, [clip]))
    assert g.nusc().get("sample_data", sample["data"][camera])["is_key_frame"]
    return item


def build_data(model, scene_ids, reference, clips):
    by_image = indices_by(reference["image"])
    by_token = {c["sample_data_tokens"][c["ref_index"]]: by_image.get(c["clip_id"]) for c in clips}
    lookup = {s["name"]: s for s in g.nusc().scene}
    parts, counts = [], []
    for scene in scene_ids:
        samples = scene_samples(lookup[scene])
        for camera in CAMERAS:
            path = OUT / "train" / f"{scene}__{camera}.npz"
            record = path.with_suffix(".json")
            if path.exists() and record.exists():
                data, meta = load_arrays(path), json.loads(record.read_text())
            else:
                rows, images = [], []
                reused, inferred = 0, 0
                for sample in samples:
                    item = item_of(lookup[scene], sample, camera)
                    data = reuse_rows(reference, by_token.get(sample["data"][camera]), item) if camera == "CAM_FRONT" else None
                    if data is not None:
                        reused += 1
                        digest = g.sha(item["path"])
                    else:
                        data = model.image(item, None, persist=False)
                        digest = str(data["image_sha256"])
                        inferred += bool(item["gts"])
                    rows.append({k: data[k] for k in FIELDS})
                    images.append(dict(id=item["id"], token=sample["data"][camera], image_sha256=digest,
                                       objects=len(data["X"])))
                data = concat(rows)
                meta = dict(scene=scene, camera=camera, n_images=len(images), n_objects=len(data["X"]),
                            usable_objects=int(valid_fit(data).sum()),
                            cars=int((data["label"] == "car").sum()), pedestrians=int((data["label"] == "pedestrian").sum()),
                            reused_reference_images=reused, inferred_nonempty_images=inferred, images=images)
                save(path, data)
                meta["feature_sha256"] = g.sha(path)
                g.put(record, meta)
            parts.append((scene, camera, path))
            counts.append({k: v for k, v in meta.items() if k != "images"})
    g.put(RUN / "image_object_counts.json", counts)
    return parts, counts


def cohort(parts, scene_ids, cameras):
    chosen = set(scene_ids)
    return concat([load_arrays(path) for s, c, path in parts if s in chosen and c in cameras])


def valid_fit(data):
    return np.isfinite(data["anchor"]).all(1) & np.isfinite(data["target"]).all(1)


def class_counts(data):
    valid = valid_fit(data)
    return ({label: int((data["label"] == label).sum()) for label in ("car", "pedestrian")}
            | {f"fit_{label}": int(((data["label"] == label) & valid).sum()) for label in ("car", "pedestrian")})


def fold_map(scene_ids):
    order = np.random.default_rng(543).permutation(sorted(scene_ids))
    return {str(s): i % 5 for i, s in enumerate(order)}


def choose_head(data, name, folds):
    dest = RUN / f"heads/{name}.pkl"
    if dest.exists():
        return pickle.loads(dest.read_bytes()), json.loads(dest.with_suffix(".json").read_text())
    valid = valid_fit(data)
    y = data["target"]
    assignment = np.array([folds[str(s)] for s in data["cluster"]])
    results = []
    for rounds in (300, 600, 1200):
        pred = np.full((len(y), 2), np.nan)
        for f in range(5):
            train = valid & (assignment != f)
            test = valid & (assignment == f)
            head = g.GBTHead(g.FEATURES, max_iter=rounds, max_leaf_nodes=15, seed=543)
            head.fit(data["X"][train], y[train])
            pred[test] = g.decode(data["anchor"][test][:, [0, 2]], head.predict(data["X"][test]))
        err = g.errors(pred, data["truth"])
        results.append(dict(rounds=rounds, oof_hits_2m=int((err < 2).sum()), n_objects=len(y),
                            oof_R2=float(np.mean(err < 2))))
    best = max(results, key=lambda r: (r["oof_hits_2m"], -r["rounds"]))["rounds"]
    head = g.fit(data, name, dict(max_iter=best, max_leaf_nodes=15))
    meta = json.loads(dest.with_suffix(".json").read_text())
    meta.update(selection="pooled scene-grouped OOF R@2", candidates=results, n_eligible=len(y))
    g.put(dest.with_suffix(".json"), meta)
    return head, meta


def table_metrics(data, images, units, predictions, target):
    boot = g.Bootstrap(data, units)
    rows, ranges, effects, summaries = [], [], [], {}
    errors = {k: g.errors(v, data["truth"]) for k, v in predictions.items()}
    for name, err in errors.items():
        for label in ("car", "pedestrian", "overall"):
            keep = data["label"] == label if label != "overall" else np.ones(len(err), bool)
            stats = [boot.mean((err < t).astype(float), keep) for t in g.THRESHOLDS]
            median = boot.median(err, keep)
            row = [name, label, len(images), int(keep.sum()), *[g.cell(v) for v in stats], g.cell(median, False)]
            rows.append(row)
            summaries[name, label] = dict(n_images=len(images), n_objects=int(keep.sum()), recall=stats, median=median)
            for low, high, label_bin in ((0, 10, "0-10"), (10, 20, "10-20"), (20, 30, "20-30"), (30, 40, "30-40"), (40, np.inf, "40+")):
                chosen = keep & (data["range"] >= low) & (data["range"] < high)
                ranges.append([name, label, label_bin, len(images), int(chosen.sum()),
                               *[g.cell(boot.mean((err < t).astype(float), chosen)) for t in g.THRESHOLDS],
                               g.cell(boot.median(err, chosen), False)])
    base = "a700" if "a700" in errors else "M2"
    pairs = [(k, base) for k in errors if k != base]
    if "M3" in errors and "c700" in errors:
        pairs.append(("M3", "c700"))
    for first, second in pairs:
        for label in ("car", "pedestrian", "overall"):
            keep = data["label"] == label if label != "overall" else np.ones(len(data["X"]), bool)
            delta = (errors[first] < 2).astype(float) - (errors[second] < 2).astype(float)
            effects.append([f"{first} minus {second}", label, len(images), int(keep.sum()), g.cell(boot.mean(delta, keep))])
    header = ["head", "class", "N images", "N objects", "R@0.5 % [95%]", "R@1", "R@2", "R@4", "median m [95%]"]
    text = f"## {target}\n\n" + g.table(header, rows)
    text += "\n" + g.table(["paired difference", "class", "N images", "N objects", "R@2 points [95%]"], effects)
    (DOC / f"K_{target}_range.md").write_text(g.table(["head", "class", "range", *header[2:]], ranges))
    g.put(RUN / f"tables/{target}.json", {"metrics": {f"{k[0]}:{k[1]}": v for k, v in summaries.items()},
                                        "paired_differences": effects})
    return text, summaries, effects


def cached_val(target):
    meta = json.loads((BASE / f"cohorts/{target}_val.json").read_text())
    data = concat([load_arrays(OLD / target / "val" / f"{im}.npz") for im in meta["images"]])
    return data, meta["images"], sorted(set(meta["clusters"]))


def front_val():
    data, clips = g.source_data("val")
    assert len(clips) == 2887
    assert int((data["label"] == "car").sum()) == 5767
    assert int((data["label"] == "pedestrian").sum()) == 2143
    return data, [c["clip_id"] for c in clips], sorted({c["scene"] for c in clips})


def fair_table(data, predictions, units):
    raw = g.load("unidepth_v2/native", out=str(g.source_paths("s10_p1_unidepth_v2_val")))
    assert list(zip(raw["clip"], raw["ann_token"])) == list(zip(data["image"], data["ann"]))
    boot = g.Bootstrap(data, units)
    rows = []
    for name in ("source150", "a700", "c700"):
        xy = np.einsum("nij,nj->ni", raw["bev_basis"], predictions[name]) + raw["bev_offset"]
        err = g.errors(xy, raw["true_xy"])
        for label in ("car", "pedestrian"):
            keep = data["label"] == label
            rows.append([name + " portable", label, 2887, int(keep.sum()), g.cell(boot.mean((err < 2).astype(float), keep))])
    source = (RUN / "fair_detector_source.md").read_text()
    for line in source.splitlines():
        if line.startswith("| pgd |"):
            cells = [s.strip() for s in line.split("|")[1:-1]]
            if cells[1] in ("car", "pedestrian") and len(cells) == 7:
                rows.append(["PGD R1 published", cells[1], 2887, cells[2], cells[3]])
    assert len(rows) == 8
    return ("## K4: like-for-like PGD R1 reference\n\nExact ego BEV, fixed oracle identities, all eligible GT; "
            "unbounded finite estimates. PGD R1 is read from frozen S10 F_fair_detector, no detector rerun.\n\n"
            + g.table(["method", "class", "N images", "N objects", "R@2 % [95%]"], rows))


def figure(metrics, counts):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
    for ax, label in zip(axes, ("car", "pedestrian")):
        for names, title, marker in ((["a700", "b700"], "CAM_FRONT", "o"),
                                     (["c150", "c300", "c700"], "Six cameras", "s")):
            x = [counts[n][f"fit_{label}"] for n in names]
            y = [100*metrics[n, label]["recall"][2][0] for n in names]
            lower = [v-100*metrics[n, label]["recall"][2][1] for v, n in zip(y, names)]
            upper = [100*metrics[n, label]["recall"][2][2]-v for v, n in zip(y, names)]
            ax.errorbar(x, y, yerr=[lower, upper], marker=marker, capsize=3, label=title)
            for xx, yy, n in zip(x, y, names):
                ax.annotate(n, (xx, yy), xytext=(4, 5), textcoords="offset points", fontsize=8)
        ax.set_xscale("log")
        ax.set_xlabel(f"Fit {label} observations (log scale)")
        ax.set_title(label.capitalize())
        ax.grid(alpha=.25)
    axes[0].set_ylabel("CAM_FRONT val R@2 (%)")
    axes[1].legend()
    fig.tight_layout()
    fig.savefig(DOC / "K_multicamera_head.png", dpi=180)
    plt.close(fig)


def setup_record():
    RUN.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    scenes = {n: json.loads((g.P / f"runs/s10/extended/scenes_{n:03d}.json").read_text()) for n in (150, 300, 700)}
    from nuscenes.utils.splits import train, val
    for n, ids in scenes.items():
        assert len(ids) == len(set(ids)) == n and set(ids) <= set(train) and not set(ids) & set(val)
    assert set(scenes[150]) <= set(scenes[300]) <= set(scenes[700])
    g.put(RUN / "manifest.json", {"revision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=g.W, text=True).strip(),
          "dirty": subprocess.check_output(["git", "status", "--porcelain"], cwd=g.W, text=True),
          "seed": 543, "bootstrap_seed": 0, "draws": 1000, "cameras": CAMERAS, "features": g.FEATURES,
          "round_grid": [300, 600, 1200], "reference_rounds": 300, "GPU": os.environ.get("CUDA_VISIBLE_DEVICES"),
          "allocator_GB": 12, "hard_hours": 36, "source_heads": {str(p): g.sha(p) for p in (BASE / "heads").glob("M2*.pkl")},
          "scene_lists": {str(n): {"ids": ids, "sha256": g.sha(g.P / f"runs/s10/extended/scenes_{n:03d}.json")} for n, ids in scenes.items()},
          "upstream_G1_manifest_sha256": g.sha(BASE / "manifest.json"),
          "frozen_models": {str(p): g.sha(p) for p in (g.P / "root/weights/sam2.1_hiera_large.pt", g.P / "root/weights/s5_unidepth_v2/pytorch_model.bin") if p.exists()},
          "protocol_sha256": g.sha(DOC / "K_PROTOCOL.md"), "dependencies": g.versions(("numpy", "scikit-learn", "torch", "torchvision", "nuscenes-devkit")),
          "fair_detector_source_sha256": g.sha(RUN / "fair_detector_source.md"),
          "fair_detector_source_revision": "6e64fffa4ab5777a4879bd2a8fcf243485c31c7c:s/s10",
          "scientific_code": {str(p.relative_to(g.W)): g.sha(p) for p in (Path(__file__), g.W / "analysis/g1_generalization.py", g.W / "geometry/g1_transfer.py", g.W / "geometry/lift_head.py")}})
    (RUN / "COMMANDS.md").write_text("python tests/test_g1_multicamera_k.py\npython analysis/g1_multicamera_k.py --smoke\nnohup bash scripts/g1_run_3.sh >$P/runs/g1/K_3/driver.log 2>&1 </dev/null &\n")
    return scenes


def main(smoke):
    start = time.monotonic()
    RUN.mkdir(parents=True, exist_ok=True)
    scenes = setup_record()
    if smoke:
        # Fixed four train-camera views exercise the new transient I/O path.
        model = g.Inference()
        lookup = {s["name"]: s for s in g.nusc().scene}
        scene_names = scenes[150][::30][:5]
        checked = []
        for camera in ("CAM_FRONT", "CAM_BACK", "CAM_FRONT_LEFT", "CAM_BACK_RIGHT"):
            candidates = []
            for name in scene_names:
                scene = lookup[name]
                samples = scene_samples(scene)
                candidates.extend((scene, s) for s in samples[::max(1, len(samples)//3)][:3])
            item = next(item for item in (item_of(sc, s, camera) for sc, s in candidates) if item["gts"])
            data = model.image(item, None, persist=False)
            assert data["X"].shape[1] == 22 and valid_fit(data).any()
            assert set(data["cluster"]) <= set(scenes[700])
            checked.append(dict(camera=camera, image=item["id"], n_objects=len(data["X"])))
        g.put(RUN / "smoke.json", {"scientific_result": False, "images": checked, "inference_seconds": model.seconds})
        print("K smoke passed: four training images; no scientific metrics")
        return
    reference, clips = source_reference()
    a = g.fit(reference, "a700", dict(max_iter=300, max_leaf_nodes=15))
    frozen = pickle.loads((BASE / "heads/M2_train700.pkl").read_bytes())
    np.testing.assert_array_equal(a.predict(reference["X"][:64]), frozen.predict(reference["X"][:64]))
    model = g.Inference()
    parts, image_counts = build_data(model, scenes[700], reference, clips)
    inference_seconds = model.seconds
    gpu_reservation_seconds = time.monotonic()-start
    # Release the model/GPU before CPU CV; no dependency or allocation polling.
    del model
    import torch
    torch.cuda.empty_cache()
    (g.P / "gpu/g1.txt").write_text("G1 K GPU inference released; CPU-only fitting/evaluation follows\n")
    folds = fold_map(scenes[700])
    g.put(RUN / "folds.json", folds)
    heads = {"a700": a}
    counts = {"a700": class_counts(reference)}
    training_rows = []
    for name, ids, cameras in (("b700", scenes[700], ["CAM_FRONT"]), ("c150", scenes[150], CAMERAS),
                               ("c300", scenes[300], CAMERAS), ("c700", scenes[700], CAMERAS)):
        data = cohort(parts, ids, cameras)
        head, meta = choose_head(data, name, folds)
        heads[name] = head
        counts[name] = class_counts(data)
        training_rows.append([name, len(ids), sum(r["n_images"] for r in image_counts if r["scene"] in set(ids) and r["camera"] in cameras),
                              counts[name]["car"], counts[name]["pedestrian"], int(valid_fit(data).sum()), meta["params"]["max_iter"]])
        del data
    training_rows.insert(0, ["a700", 700, len(clips), counts["a700"]["car"], counts["a700"]["pedestrian"], int(valid_fit(reference).sum()), 300])
    g.put(RUN / "training_counts.json", {"rows": training_rows, "class_counts": counts})
    # From here onward no fitted state or setting changes.
    data, images, units = front_val()
    predictions = {name: g.predict(head, data) for name, head in heads.items()}
    old_prediction = g.predict(frozen, data)
    np.testing.assert_array_equal(predictions["a700"], old_prediction)
    old_tables = json.loads((BASE / "tables/CAM_FRONT_reference.json").read_text())
    for label in ("car", "pedestrian"):
        expected = next(r["recall"]["2.0"][0] for r in old_tables["rows"] if r["method"] == "M2_700" and r["label"] == label)
        observed = float(np.mean(g.errors(predictions["a700"], data["truth"])[data["label"] == label] < 2))
        assert observed == expected, (label, observed, expected)
    main_text, metrics, paired = table_metrics(data, images, units, predictions, "CAM_FRONT")
    figure(metrics, counts)
    front_predictions, front_data, front_units = predictions, data, units
    sections = [main_text]
    for camera in ("CAM_BACK", "CAM_FRONT_LEFT"):
        data, images, units = cached_val(camera)
        source = pickle.loads((BASE / "heads/M2_traincal150.pkl").read_bytes())
        target = pickle.loads((BASE / f"heads/M3_{camera}.pkl").read_bytes())
        predictions = {"M2": g.predict(source, data), "a700": g.predict(a, data), "M3": g.predict(target, data), "c700": g.predict(heads["c700"], data)}
        sections.append(table_metrics(data, images, units, predictions, camera)[0])
    data, images, units = cached_val("KITTI")
    source = pickle.loads((BASE / "heads/M2_traincal150.pkl").read_bytes())
    target = pickle.loads((BASE / "heads/M3_KITTI.pkl").read_bytes())
    predictions = {"M1": data["m1"], "M2": g.predict(source, data), "M3": g.predict(target, data),
                   "a700": g.predict(a, data), "c700": g.predict(heads["c700"], data)}
    kitti_text, kitti_metrics, kitti_paired = table_metrics(data, images, units, predictions, "KITTI")
    sections.append(kitti_text)
    did_fair = time.monotonic()-start < 35.75*3600
    if did_fair:
        source150 = pickle.loads((BASE / "heads/M2_traincal150.pkl").read_bytes())
        front_predictions["source150"] = g.predict(source150, front_data)
        sections.append(fair_table(front_data, front_predictions, front_units))
    else:
        sections.append("K4 omitted: fewer than 15 minutes remained in the driver budget.\n")
    by_camera = []
    for camera in CAMERAS:
        records = [r for r in image_counts if r["camera"] == camera]
        by_camera.append([camera, sum(r["n_images"] for r in records), sum(r["cars"] for r in records), sum(r["pedestrians"] for r in records),
                          sum(r["usable_objects"] for r in records), sum(r["reused_reference_images"] for r in records)])
    text = ("# K: scaling the portable head with multicamera boxes\n\n"
            "Frozen recipe: [K_PROTOCOL.md](K_PROTOCOL.md). No target or val selection; all inference LiDAR-free, privileged oracle masks. "
            "Camera-plane errors and 1000 paired cluster draws, seed 0; each range table is linked below. "
            "Reference a700 reproduces the earlier G1 portable M2_700 predictions exactly.\n\n"
            "D7: empty eligible images contribute image counts but need no model output; old CAM_FRONT features are reused only after exact annotation-set equality. "
            "D8: the main tables retain G1 camera-plane scoring; K4 uses ego BEV to match S10's PGD R1 definition.\n\n"
            "## K1: 700 training scenes, every keyframe\n\n"
            + g.table(["camera", "N images", "N cars", "N pedestrians", "N usable objects", "reused reference images"], by_camera)
            + "\n## K2: fitted cohorts\n\n" + g.table(["head", "N scenes", "N images", "N cars", "N pedestrians", "N fit objects", "rounds"], training_rows)
            + "\n![R@2 versus training observations](K_multicamera_head.png)\n\n" + "\n".join(sections)
            + "\n" + "\n".join(f"[By range: {target}](K_{target}_range.md)" for target in ("CAM_FRONT", "CAM_BACK", "CAM_FRONT_LEFT", "KITTI"))
            + "\n\nExact source lists, feature/model hashes, folds, OOF counts, image hashes and runtime are in `$P/runs/g1/K_3/`. "
            "Per-scene camera features: `$P/root/outputs/g1_K_3/`. Every image and object count includes missing inputs.\n")
    (DOC / "K_multicamera_head.md").write_text(text)
    (RUN / "README.md").write_text(text)
    g.put(RUN / "final.json", {"completed": ["K1", "K2", "K3"] + (["K4"] if did_fair else []), "failures": {}, "training_counts": training_rows,
          "camera_counts": by_camera, "front_metrics": {f"{n}:{c}": v for (n, c), v in metrics.items()},
          "front_paired": paired, "kitti_paired": kitti_paired, "inference_GPU_hours": inference_seconds/3600,
          "GPU_reservation_hours": gpu_reservation_seconds/3600,
          "elapsed_seconds": time.monotonic()-start})
    g.put(RUN / "HANDOFF_TABLE.json", {
        "completed": ["K1", "K2", "K3"] + (["K4"] if did_fair else []),
        "training_rows": training_rows, "camera_counts": by_camera,
        "front_R2": [[n, c, metrics[n, c]["recall"][2]] for n in ("a700", "b700", "c700") for c in ("car", "pedestrian")],
        "front_paired": [r for r in paired if r[0] in ("b700 minus a700", "c700 minus a700") and r[1] != "overall"],
        "KITTI_c700": [[c, kitti_metrics["c700", c]["n_images"], kitti_metrics["c700", c]["n_objects"],
                        kitti_metrics["c700", c]["recall"][2]] for c in ("car", "pedestrian")],
        "KITTI_transfer_cost": [r for r in kitti_paired if r[0] == "M3 minus c700" and r[1] != "overall"],
        "inference_GPU_hours": inference_seconds/3600, "GPU_reservation_hours": gpu_reservation_seconds/3600})


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--smoke", action="store_true")
    mode.add_argument("--run", action="store_true")
    args = ap.parse_args()
    try:
        main(args.smoke)
    except Exception:
        g.put(RUN / "failure.json", {"smoke": args.smoke, "traceback": traceback.format_exc()})
        raise
