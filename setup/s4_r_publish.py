"""Official all-val devkit control; only passing rows receive public ready gates."""
import argparse
import importlib.metadata
import json
import math
import shutil
from pathlib import Path

from s4_r_common import DATA, ROOT, SPECS, P, R, atomic_json, provenance, sha256, stamp


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", choices=tuple(SPECS))
    args = parser.parse_args()
    name, spec = args.model, SPECS[args.model]
    work = R / name / "test"
    formatted = json.loads((work / "formatted_result.json").read_text())
    path = formatted["path"]
    assert sha256(path) == formatted["sha256"]
    result = json.loads(Path(path).read_text())
    tokens = json.loads((R / "val_tokens.json").read_text())
    assert len(tokens) == 6019 and set(result["results"]) == set(tokens)
    for token, boxes in result["results"].items():
        assert len(boxes) <= 500
        for box in boxes:
            assert box["sample_token"] == token
            assert all(math.isfinite(x) for k in ("translation", "size", "rotation", "velocity") for x in box[k])
            assert all(x > 0 for x in box["size"])
            assert math.isfinite(box["detection_score"])
    from nuscenes import NuScenes
    from nuscenes.eval.detection.config import config_factory
    from nuscenes.eval.detection.evaluate import NuScenesEval

    evaluation = work / "official_eval"
    if not (evaluation / "metrics_summary.json").exists():
        nusc = NuScenes("v1.0-trainval", dataroot=str(DATA), verbose=False)
        evaluator = NuScenesEval(nusc, config=config_factory("detection_cvpr_2019"), result_path=path,
                                eval_set="val", output_dir=str(evaluation), verbose=True)
        evaluator.main(plot_examples=0, render_curves=False)
    metrics = json.loads((evaluation / "metrics_summary.json").read_text())
    measured = {"mAP": metrics["mean_ap"], "NDS": metrics["nd_score"]}
    differences = {k: measured[k] - spec["reference"][k] for k in measured}
    passed = all(abs(x) <= 0.005 for x in differences.values())
    ap = {cls: {**{f"AP_{d}m": metrics["label_aps"][cls][str(d)] for d in (0.5, 1.0, 2.0, 4.0)},
                "mean_AP": metrics["mean_dist_aps"][cls]} for cls in ("car", "pedestrian")}
    manifest = json.loads((work / "test_manifest.json").read_text())
    if name in ("pgd", "fcos3d"):
        literature = json.loads((P / "runs/s4/literature.json").read_text())[name]
        origin = literature["checkpoint_source"]
        reference_url = literature["log_source"]
        training_evidence = manifest["training_split_evidence"]
    else:
        origin, reference_url = spec["url"], spec["published_source"]
        training_evidence = manifest["training_split_evidence"]
    meta = {**provenance(), "model": name, "year": spec["year"], "checkpoint": str(spec["weights"]),
            "sha256": sha256(spec["weights"]), "origin_url": origin,
            "training_data": "nuScenes official train (700 scenes), no val tuning", "training_split_evidence": training_evidence,
            "config": manifest["config"], "config_sha256": sha256(manifest["config"]),
            "external_code_revision": manifest["upstream_revision"], "command": manifest["command"],
            "input_resolution_wh": spec["input_size"], "backbone": spec["backbone"], "cameras": 6,
            "frames": manifest.get("frames", 1), "split": "full official val", "samples": 6019, "scenes": 150,
            "scale_tier": "LiDAR-free camera metric detector; dataset poses used only for official global-frame serialization (odometry upper bound)",
            "coordinate_frame": "nuScenes global; meters; quaternion wxyz; global xy velocity m/s",
            "devkit": {"version": importlib.metadata.version("nuscenes-devkit"), "configuration": "detection_cvpr_2019",
                       **measured, "class_AP": ap, "metrics_summary": str(evaluation / "metrics_summary.json")},
            "reference": {"source": reference_url, "values": spec["reference"], "difference": differences,
                          "tolerance_absolute": 0.005, "passed": passed},
            "dependencies": {x: importlib.metadata.version(x) for x in ("torch", "mmcv", "mmdet", "numpy", "nuscenes-devkit")},
            "test_manifest": manifest, "result_sha256": formatted["sha256"], "published_at": stamp()}
    atomic_json(R / name / "control.json", meta)
    assert passed, f"{name} failed the predeclared checkpoint control: {differences}; stop this row without tuning."
    destination = ROOT / "outputs/surround" / name
    destination.mkdir(parents=True, exist_ok=True)
    temporary = destination / "results_nusc.json.tmp"
    shutil.copyfile(path, temporary)
    temporary.replace(destination / "results_nusc.json")
    atomic_json(destination / "meta.json", meta)
    (P / "gates" / f"s4_surround_{name}_ready").write_text(str(destination) + "\n" + stamp() + "\n")


if __name__ == "__main__":
    main()
