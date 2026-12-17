"""Report E1's LiDAR ceiling before the reconstruction-model scale experiments finish.

Usage: python eval/s2_ceiling.py --train-clips TRAIN.json --val-clips VAL.json
  --train-output /outputs/s2_traincal_TAG --val-output /outputs/s2_ceiling_TAG
  --params /frozen/center_traincal.json --out /runs/s2/ceiling_TAG --revision SHA
Both oracle/native lifts must exist. Only certified cached GT is read; no upstream cache is written.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CODE / d) for d in ("datasets", "geometry", "eval")]
import nuscenes_io as io  # noqa: E402
import s2_tables as tables  # noqa: E402
from localization import context  # noqa: E402
from s2_stats import SceneBootstrap, object_summary  # noqa: E402


def cached_context(clips, output):
    previous = io.CACHE
    cache = output / "cache" / Path(previous).name
    assert all((cache / "gt" / f"{c['sample_data_tokens'][c['ref_index']]}.json").exists() for c in clips)
    try:
        io.CACHE = str(cache)
        return {c["clip_id"]: context(c) for c in clips}
    finally:
        io.CACHE = previous


def main():
    from nuscenes.utils.splits import train, val
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("train-clips", "val-clips", "train-output", "val-output", "params", "out"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--revision", required=True)
    args = parser.parse_args()
    training, reporting = (json.loads(p.read_text()) for p in (args.train_clips, args.val_clips))
    assert training and reporting
    assert {c["scene"] for c in training} <= set(train)
    assert {c["scene"] for c in reporting} <= set(val)
    params = json.loads(args.params.read_text())
    assert params["split"] == "train" and params["n_clips"] == len(training)
    for clips, root in ((training, args.train_output), (reporting, args.val_output)):
        for clip in clips:
            lifted = tables.read_json(root / f"lifted/oracle_gt/lidar_oracle/native/{clip['clip_id']}.json")
            assert lifted.get("center_params") == params["name"], "ceiling lift did not use the fitted train constants"
    args.out.mkdir(parents=True, exist_ok=True)
    tables.OUT = str(args.train_output)
    choices_file = args.out / "best_centers.json"
    tables.select_centers("lidar_oracle", training, cached_context(training, args.train_output), choices_file)
    choices = tables.read_json(choices_file)
    choices["lidar_oracle"]["commit"] = args.revision
    tables.write_json(choices_file, choices)
    tables.OUT = str(args.val_output)
    rows = tables.rows_for("lidar_oracle/native", tables.KEYS, reporting,
                           cached_context(reporting, args.val_output), args.out / "rows")
    bootstrap = SceneBootstrap([c["scene"] for c in reporting], 1000, 0)
    md = ["# E1 LiDAR ceiling: partial staged official-val cohort", "",
          f"Offsets/fallbacks and key selection: {len(training)} official-train clips, "
          f"{len({c['scene'] for c in training})} scenes. Class dimensions use all official train annotations. "
          f"Reporting: {len(reporting)} official-val clips, {len(bootstrap.scenes)} scenes. "
          "Oracle masks; LiDAR tier; no reconstruction model or scale fitting on val. "
          "All intervals are 95% scene bootstrap, 1000 draws, seed 0; fitted parameters stay fixed. "
          "Missing returns count as recall misses; error medians use lifted objects. Units: metres. "
          "Visibility 1/2/3/4 means 0-40/40-60/60-80/80-100% across all cameras. "
          "Prior mini development exposed official-val scenes 0103/0553/0916 (D9).", ""]
    md += tables.table_header(["subset / key / tier", "N GT", "N lifted"] + list(tables.METRICS))
    for key in tables.KEYS:
        for subset, selected in tables.subsets(rows[key], visibility=True):
            md.append(tables.summary_line(f"{subset} / {key} / LiDAR", selected, bootstrap))
    md += ["", "Paired estimator differences versus center_prior; recall differences are percentage points.", ""]
    md += tables.table_header(["subset / key minus center_prior", "N paired"] + ["delta " + k for k in tables.METRICS])
    reference = dict(tables.subsets(rows["center_prior"], visibility=True))
    for key in tables.KEYS:
        if key != "center_prior":
            for subset, selected in tables.subsets(rows[key], visibility=True):
                md.append(tables.paired_line(f"{subset} / {key} - center_prior", selected, reference[subset], bootstrap))
    (args.out / "README.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    headline, metrics = [], {}
    for label, key in choices["lidar_oracle"]["keys"].items():
        selected = [r for r in rows[key] if r["label"] == label]
        stat = object_summary(selected, bootstrap)
        metrics[label] = dict(key=key, n=len(selected), metrics=stat)
        headline.append(tables.summary_line(f"{label} / {key} / LiDAR", selected, bootstrap, stat))
    (args.out / "headline.md").write_text("\n".join(md[:4] + tables.table_header(
        ["class / train-selected key / tier", "N GT", "N lifted"] + list(tables.METRICS)) + headline) + "\n", encoding="utf-8")
    tables.write_json(args.out / "metrics.json", metrics)
    exposed = {"scene-0103", "scene-0553", "scene-0916"}
    clean = [c for c in reporting if c["scene"] not in exposed]
    if clean:
        clean_bootstrap = SceneBootstrap([c["scene"] for c in clean], 1000, 0)
        sensitivity = ["# E1 LiDAR ceiling excluding prior mini-development val scenes", "",
                       f"{len(clean)} clips / {len(clean_bootstrap.scenes)} scenes remain after excluding "
                       "0103/0553/0916. Identical train-fitted parameters and train-selected keys; no reselection. "
                       "95% scene-bootstrap intervals, 1000 draws, seed 0; LiDAR tier; metres.", ""]
        sensitivity += tables.table_header(["subset / key / tier", "N GT", "N lifted"] + list(tables.METRICS))
        for label, key in choices["lidar_oracle"]["keys"].items():
            for current_key in dict.fromkeys(["center_prior", key]):
                selected = [r for r in rows[current_key] if r["label"] == label and r["scene"] not in exposed]
                for subset, selected_rows in tables.subsets(selected):
                    if subset.startswith(label):
                        sensitivity.append(tables.summary_line(f"{subset} / {current_key} / LiDAR",
                                                               selected_rows, clean_bootstrap))
        sensitivity += ["", "Paired selected-key differences versus center_prior; recall changes are percentage points.", ""]
        sensitivity += tables.table_header(["class / selected key minus center_prior", "N paired"]
                                            + ["delta " + k for k in tables.METRICS])
        for label, key in choices["lidar_oracle"]["keys"].items():
            selected = [r for r in rows[key] if r["label"] == label and r["scene"] not in exposed]
            reference = [r for r in rows["center_prior"] if r["label"] == label and r["scene"] not in exposed]
            sensitivity.append(tables.paired_line(f"{label} / {key} - center_prior", selected, reference, clean_bootstrap))
        (args.out / "development_exclusion.md").write_text("\n".join(sensitivity) + "\n", encoding="utf-8")
    tables.write_json(args.out / "manifest.json", dict(code=args.revision, dirty=False, seed=0, boot=1000, unit="scene",
        argv=sys.argv, train_clips=str(args.train_clips), val_clips=str(args.val_clips),
        train_sha256=hashlib.sha256(args.train_clips.read_bytes()).hexdigest(),
        val_sha256=hashlib.sha256(args.val_clips.read_bytes()).hexdigest(),
        params=str(args.params), params_sha256=hashlib.sha256(args.params.read_bytes()).hexdigest(),
        train_output=str(args.train_output), val_output=str(args.val_output), gpu_hours=0))
    print(f"LiDAR ceiling complete: {len(reporting)} clips, {len(bootstrap.scenes)} scenes", flush=True)


if __name__ == "__main__":
    main()
