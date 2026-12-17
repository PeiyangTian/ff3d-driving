"""Final bounded S8 scope: ready full-val KF/RTS comparisons and one bias/noise table.

Usage: .venv/bin/python -u eval/s8_finish2.py --project /.../cs543
Uses completed, frozen full-val measurements/fits; drops unavailable producer inputs. No waits,
new fitting, filter choices, innovation audits or replay. Writes s8_done_2 or FAILED_2, then exits.
"""
import argparse
import json
import os
import subprocess
import sys
import traceback
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]


def components(errors):
    import numpy as np
    mean = np.mean(errors, axis=0)
    return len(errors) * float(mean @ mean), float(np.square(errors - mean).sum())


def diagnosis(project, batch, key):
    import numpy as np
    from nuscenes_io import frame, ground_truth, nusc
    from gt_filter import scored
    from track_stats import scene_draws
    clips = json.loads((project / "runs/s8/batches" / batch["tag"] / "val_clips.json").read_text())
    scenes = list(dict.fromkeys(c["scene"] for c in clips))
    tracks = {}
    for clip in clips:
        f = frame(clip["sample_data_tokens"][clip["ref_index"]])
        truth = {g["ann_token"]: g for g in scored(ground_truth(f["token"]))}
        path = Path(batch["val_snapshot"]) / "lifted/oracle_gt" / batch["run"] / f"{clip['clip_id']}.json"
        for obj in json.loads(path.read_text())["objects"]:
            token = obj.get("gt_ann_token")
            if token not in truth or key not in obj:
                continue
            point = np.asarray(obj[key], float)
            if point.shape != (3,) or not np.isfinite(point).all():
                continue
            ann = nusc().get("sample_annotation", token)
            predicted = f["T_global_ego"][:3, :3] @ point + f["T_global_ego"][:3, 3]
            entry = tracks.setdefault(ann["instance_token"], dict(label=obj["label"],
                scene=scenes.index(clip["scene"]), errors=[], speeds=[]))
            entry["errors"].append(predicted[:2] - np.asarray(ann["translation"][:2]))
            entry["speeds"].append(truth[token]["speed"])
    rows = []
    draws = scene_draws(len(scenes), 1000, 0)
    for label in ("car", "pedestrian"):
        for motion in ("static", "moving"):
            matrix = np.zeros((len(scenes), 3))
            count = 0
            for entry in tracks.values():
                speeds = np.asarray([np.nan if s is None else s for s in entry["speeds"]])
                if entry["label"] != label or len(speeds) < 3 or not np.isfinite(speeds).all():
                    continue
                group = "static" if speeds.max() <= .5 else "moving"
                if group != motion:
                    continue
                bias, noise = components(np.asarray(entry["errors"]))
                matrix[entry["scene"]] += [len(speeds), bias, noise]
                count += 1
            n, bias, noise = matrix.sum(axis=0)
            sample = draws @ matrix
            fraction = np.divide(sample[:, 1], sample[:, 1:].sum(axis=1),
                                 out=np.full(len(sample), np.nan), where=sample[:, 1:].sum(axis=1) > 0)
            ci = np.nanpercentile(fraction * 100, [2.5, 97.5]).tolist()
            rows.append(dict(source=batch["source"], run=batch["run"], key=key, label=label, motion=motion,
                n=int(n), tracks=count, bias_mse=float(bias / n), noise_mse=float(noise / n),
                bias_percent=float(100 * bias / (bias + noise)), bias_ci=ci,
                noise_percent=float(100 * noise / (bias + noise)), noise_ci=[100 - ci[1], 100 - ci[0]]))
    return rows


def main(project):
    os.environ.update(FF3D_ROOT=str(project / "root"), FF3D_OUTPUT_SET="s8_cache_trainval",
        FF3D_NUSC_VERSION="v1.0-trainval", FF3D_DATAROOT=str(project.parent / "shared/data/nuscenes/full"),
        CUDA_VISIBLE_DEVICES="", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    sys.path[:0] = [str(CODE / "eval"), str(CODE / "geometry"), str(CODE / "datasets")]
    from s8_batches import deliver, now, save
    from tracks import method_tier
    import numpy as np
    assert np.allclose(components(np.array([[1., 0.], [3., 0.]])), [8., 2.])
    selected = {}
    for path in (project / "runs/s8/batches").glob("*/completed.json"):
        b = json.loads(path.read_text())
        if b["smoke"] or b["n_val"] != 2887 or b["val_scenes"] != 150:
            continue
        if not Path(b["summary"]).is_file() or not Path(b["val_snapshot"]).is_dir():
            continue
        key = "center_head" if b["source"] == "s10" else "center_prior"
        if key not in b["keys"]:
            continue
        identity = b["source"], b["run"], key
        if identity not in selected or b["completed"] > selected[identity]["completed"]:
            selected[identity] = b
    prior = selected.get(("s2", "unidepth_v2/native", "center_prior"))
    assert prior is not None, "required ready full-val UniDepth native baseline is absent"
    md = ["# S8 final ready-input comparisons", "",
          "Full official val: 2887 references / 150 scenes. Frozen completed fits and outputs only; "
          "unavailable producer inputs are dropped, with no waiting or new fitting. No val tuning. "
          "All differences compare the same key and objects; 95% paired scene bootstrap, 1000 draws, seed 0.", "",
          "| source / run / key / class | input -> fusion tier | GT n | single R@2 % [95%] | "
          "KF delta pp [95%] | RTS delta pp [95%] | single median m [95%] | KF delta m [95%] | RTS delta m [95%] |",
          "|---|---|---:|---|---|---|---|---|---|"]
    comparisons = []
    for (source, run, key), b in sorted(selected.items()):
        data = json.loads(Path(b["summary"]).read_text())["rows"]
        for label in ("car", "pedestrian"):
            rows = {r["method"]: r for r in data if r["key"] == key and r["group"] == label}
            if not all(m in rows for m in ("single", "kf", "kfs")):
                continue
            s, k, r = (rows[m] for m in ("single", "kf", "kfs"))
            cells = [f"{source} / {run} / {key} / {label}",
                     method_tier(run, "single") + " -> " + method_tier(run, "kf"), str(s["n"])]
            for row, field in ((s, "r@2"), (k, "delta_r@2"), (r, "delta_r@2"),
                               (s, "median"), (k, "delta_median"), (r, "delta_median")):
                cells.append(f"{row[field]:.6f} [{row[field+'_ci'][0]:.6f}, {row[field+'_ci'][1]:.6f}]")
            md.append("| " + " | ".join(cells) + " |")
            comparisons.append(dict(batch=b["tag"], source=source, run=run, key=key, label=label, rows=rows))
    target = [(prior, "center_prior")]
    head = selected.get(("s10", "unidepth_v2/native+head", "center_head"))
    if head:
        target.append((head, "center_head"))
    decomposition = [row for b, key in target for row in diagnosis(project, b, key)]
    md += ["", "## One track-level bias/noise diagnosis", "",
           "For each track, e is the 2D global centre residual, b=mean(e), noise=e-b. "
           "The observation-weighted squared error splits exactly into ||b||² and ||noise||². "
           "This is a descriptive constant-error share, not an identified irreducible bias fraction. "
           "Use tracks with >=3 finite scored observations and known GT speeds at every observation. "
           "A static track has maximum GT speed <=0.5 m/s; otherwise moving. Whole-track grouping "
           "preserves the decomposition. Unknown-speed and shorter tracks are excluded only here. "
           "Global coordinates use dataset ego poses (odometry upper bound); GT is used for reporting. "
           "Intervals resample scenes, not frames. RTS is offline. No innovation or replay audits.", "",
           "| measurement / class / motion | observations / tracks | constant MSE m² | frame MSE m² | "
           "constant share % [95%] | frame share % [95%] |", "|---|---:|---:|---:|---|---|"]
    for r in decomposition:
        md.append(f"| {r['key']} / {r['label']} / {r['motion']} | {r['n']} / {r['tracks']} | "
                  f"{r['bias_mse']:.6f} | {r['noise_mse']:.6f} | {r['bias_percent']:.4f} "
                  f"[{r['bias_ci'][0]:.4f}, {r['bias_ci'][1]:.4f}] | {r['noise_percent']:.4f} "
                  f"[{r['noise_ci'][0]:.4f}, {r['noise_ci'][1]:.4f}] |")
    dest = CODE / "docs/results/s8"
    (dest / "FINAL2.md").write_text("\n".join(md) + "\n")
    save(dest / "final2.json", dict(measured=now(), command=sys.argv, comparisons=comparisons,
        diagnosis=decomposition, provenance=list(selected.values()), seed=0, bootstrap=1000,
        revision=subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=CODE, text=True).strip()))
    (dest / "README.md").write_text("# S8 E5 final scope\n\n[Final full-val comparisons and one diagnosis table]"
                                    "(FINAL2.md). [Earlier regression diagnosis](diagnosis/FINDINGS.md).\n")
    deliver(project, request_merge=False)
    save(project / "gates/s8_done_2", dict(completed=now(), report=str(dest / "FINAL2.md"),
        handback="Await watcher wake; final hand-back <=1500 characters; stream then finished"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True)
    args = parser.parse_args()
    try:
        main(args.project)
    except Exception:
        (args.project / "runs/s8/FAILED_2").write_text(traceback.format_exc())
        raise
