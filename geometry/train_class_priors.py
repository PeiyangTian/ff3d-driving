"""Annotation-weighted class dimensions from official train, with scene bootstrap intervals.

Usage: FF3D_NUSC_VERSION=v1.0-trainval python geometry/train_class_priors.py --out /runs/s2/class_priors
No sensor images, masks or reconstructions are needed. Size is nuScenes wlh, converted to lwh metres.
Point estimates must agree with fit_center.class_dims, which supplies E1's deployed class constants.
"""
import argparse
import hashlib
import importlib.metadata
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

CODE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CODE / d) for d in ("datasets", "geometry")]
from fit_center import class_dims, git_commit  # noqa: E402
from nuscenes_io import DATAROOT, VERSION, nusc  # noqa: E402
from s2_stats import SceneBootstrap, cell, interval  # noqa: E402


def main():
    from nuscenes.eval.detection.utils import category_to_detection_name
    from nuscenes.utils.splits import train
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--source-revision", help="immutable source archive revision, when launched outside its checkout")
    args = parser.parse_args()
    start, checkout = time.monotonic(), git_commit()
    revision = args.source_revision or checkout
    assert VERSION == "v1.0-trainval", "full official train metadata required"
    dataset = nusc()
    scenes = {s["token"]: s["name"] for s in dataset.scene if s["name"] in set(train)}
    assert set(scenes.values()) == set(train), "official train scenes missing from metadata"
    scene_of = {s["token"]: scenes[s["scene_token"]] for s in dataset.sample if s["scene_token"] in scenes}
    values, units = {k: [] for k in ("car", "pedestrian")}, {k: [] for k in ("car", "pedestrian")}
    for annotation in dataset.sample_annotation:
        label = category_to_detection_name(annotation["category_name"])
        scene = scene_of.get(annotation["sample_token"])
        if scene is not None and label in values:
            values[label].append(np.asarray(annotation["size"], float)[[1, 0, 2]])
            units[label].append(scene)
    scene_names = sorted(scenes.values())
    bootstrap = SceneBootstrap(scene_names, 1000, 0)
    reference = class_dims(scene_names)
    metrics = {}
    md = ["# E1 class-size priors from official train", "",
          "All official train annotations of the two nuScenes detection classes, including annotations outside "
          "CAM_FRONT. Annotation-weighted means; a tracked object's repeated annotations remain in its scene. "
          "95% intervals resample whole training scenes, 1000 draws, seed 0. Sizes are metres, nuScenes wlh "
          "converted to length/width/height. No sensor, mask or reconstruction inputs, and no val annotations.", "",
          f"Declared train scenes: {len(scene_names)}.", "",
          "| class | annotations | scenes with class | mean length (m) | mean width (m) | mean height (m) |",
          "|---|---|---|---|---|---|"]
    for label in values:
        array = np.asarray(values[label])
        assert len(array) == reference[label]["n"] > 0
        assert np.allclose(array.mean(0), reference[label]["lwh"], rtol=0, atol=1e-10)
        metrics[label] = dict(n_annotations=len(array), n_scenes=len(set(units[label])), lwh={})
        for i, name in enumerate(("length", "width", "height")):
            metrics[label]["lwh"][name] = interval(*bootstrap.samples(array[:, i], units[label], "mean"))
        md.append(f"| {label} | {len(array)} | {len(set(units[label]))} | "
                  + " | ".join(cell(s) for s in metrics[label]["lwh"].values()) + " |")
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "README.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    provenance = dict(code=revision, checkout_revision=checkout, dirty=bool(checkout and checkout.endswith("+dirty")),
                      version=VERSION, dataroot=DATAROOT, scene_names=scene_names,
                      scene_list_sha256=hashlib.sha256(json.dumps(scene_names).encode()).hexdigest(),
                      python=sys.version, argv=sys.argv, seed=0, boot=1000, unit="scene", gpu_hours=0,
                      dependencies={k: importlib.metadata.version(k) for k in ("numpy", "nuscenes-devkit")},
                      ff3d_root=os.environ.get("FF3D_ROOT"), elapsed_seconds=time.monotonic() - start,
                      weights="none; annotation-only train class priors", parity="fit_center.class_dims passed")
    (args.out / "results.json").write_text(json.dumps(dict(metrics=metrics, provenance=provenance), indent=1) + "\n")
    print("\n".join(md), flush=True)


if __name__ == "__main__":
    main()
