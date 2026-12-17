"""Export audited train-only parameters for legacy S2 consumers, without changing scientific generations.

Usage: python geometry/s2_compat.py --project /.../cs543 [--revision SHA]
New consumers should use load_bundle(run): it reads immutable snapshot bytes, avoiding mixed live files.
"""
import argparse
import copy
import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path

MODELS = ("dav2_metric", "vggt", "cut3r", "mast3r", "monst3r", "pi3", "unidepth_v2")


def read(path):
    return json.loads(Path(path).read_text())


def encoded(value):
    return (json.dumps(value, indent=1, sort_keys=True) + "\n").encode()


def sha(value):
    return hashlib.sha256(value).hexdigest()


def atomic(path, raw):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + ".s2-export.tmp")
    temp.write_bytes(raw)
    temp.replace(path)


def load_bundle(run):
    """A single manifest pins immutable bytes; concurrent publication cannot mix component versions."""
    pointer = read(Path(run) / "compatibility.json")
    folder = Path(pointer["snapshot"])
    manifest = read(folder / "manifest.json")
    files = {name: (folder / name).read_bytes() for name in manifest["files"]}
    assert all(sha(raw) == manifest["files"][name] for name, raw in files.items())
    return manifest, files


def export_parameters(project, revision=None, models=MODELS, official_train=None):
    import fcntl
    run = Path(project) / "runs/s2"
    run.mkdir(parents=True, exist_ok=True)
    with (run / "compatibility.lock").open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        return _export_parameters(project, revision, models, official_train)


def _export_parameters(project, revision, models, official_train):
    project = Path(project)
    run = project / "runs/s2"
    if official_train is None:
        from nuscenes.utils.splits import train
        official_train = set(train)
    candidates = {m: [] for m in models}
    for marker in sorted((run / "generations").glob("*/done_choose"), key=lambda f: (f.read_text(), str(f))):
        folder = marker.parent
        spec = read(folder / "generation.json")
        model = spec["model"]
        if model not in candidates:
            continue
        clips = read(folder / "cohorts/traincal.json")
        assert clips and {c["scene"] for c in clips} <= set(official_train), "non-train calibration export"
        params = {n: read(folder / f"params/{n}_traincal.json") for n in ("center", "depth", "scale_fusion")}
        assert params["center"]["split"] == "train" and params["center"]["n_clips"] == len(clips)
        assert params["depth"][model]["split"] == "train"
        assert params["scale_fusion"][model]["constant"]["split"] == "train"
        choices = read(folder / "params/best_centers.json")[model]
        assert choices["split"] == "official train" and choices["clips"] == clips
        free = dict(line.split() for line in (folder / "best_free_traincal.txt").read_text().splitlines() if line.strip())[model]
        provenance = dict(folder=str(folder), clips=str(folder / "cohorts/traincal.json"), n_clips=len(clips),
                          n_scenes=len({c["scene"] for c in clips}),
                          clips_sha256=sha((folder / "cohorts/traincal.json").read_bytes()),
                          params_sha256={n: sha((folder / f"params/{n}_traincal.json").read_bytes()) for n in params})
        candidates[model].append(dict(spec=spec, params=params, provenance=provenance, free=free))
    if not candidates.get("vggt"):
        return None
    complete = all(any(c["spec"]["full"]["traincal"] for c in candidates[m]) for m in models)
    selected = {m: ([c for c in rows if c["spec"]["full"]["traincal"]][-1] if complete else rows[0])
                for m, rows in candidates.items() if rows}
    anchor = selected["vggt"]
    center = copy.deepcopy(anchor["params"]["center"])
    center["depth_quantile"], center["depth_quantile_fit"] = {}, {}
    center["s2_component_provenance"] = {m: c["provenance"] for m, c in selected.items()}
    center["s2_compatibility_note"] = ("Shared class dimensions/offsets/fallbacks use the VGGT anchor fit. "
        "Per-model quantiles use their recorded train cohorts. Legacy scalar fit metadata describes the anchor; "
        "s2_component_provenance is authoritative per model. Consumer re-lifts may differ from S2 generation tables.")
    for model, candidate in selected.items():
        source = candidate["params"]["center"]
        for key in ("depth_quantile", "depth_quantile_fit"):
            if model in source.get(key, {}):
                center[key][model] = copy.deepcopy(source[key][model])
        if complete:
            for key in ("dims", "offsets", "extent_fallback"):
                assert source.get(key) == anchor["params"]["center"].get(key), "full-model centre bases differ"
    files = {"center_traincal.json": encoded(center),
             "depth_traincal.json": encoded({m: c["params"]["depth"][m] for m, c in selected.items()}),
             "scale_fusion_traincal.json": encoded({m: c["params"]["scale_fusion"][m] for m, c in selected.items()}),
             "best_free_traincal.txt": "".join(f"{m} {c['free']}\n" for m, c in sorted(selected.items())).encode()}
    identity = sha(encoded(dict(files={n: sha(v) for n, v in files.items()}, complete=complete)))[:16]
    snapshot = run / "parameter_exports" / identity
    snapshot.mkdir(parents=True, exist_ok=True)
    manifest = dict(schema="s2_compat_train_v1", id=identity, full_train=complete,
                    mode="all models full train" if complete else "first completed fit per model; fixed VGGT base",
                    anchor=anchor["provenance"], models={m: c["provenance"] for m, c in selected.items()},
                    files={n: sha(v) for n, v in files.items()}, revision=revision,
                    exporter_sha256=sha(Path(__file__).read_bytes()), created=datetime.now(timezone.utc).isoformat())
    if not (snapshot / "manifest.json").exists():
        for name, raw in files.items():
            atomic(snapshot / name, raw)
        atomic(snapshot / "manifest.json", encoded(manifest))
    else:
        assert all((snapshot / name).read_bytes() == raw for name, raw in files.items())
        manifest = read(snapshot / "manifest.json")
    previous = read(run / "compatibility.json") if (run / "compatibility.json").exists() else {}
    if previous.get("id") != identity:
        for name, raw in files.items():
            target = run / name if name.endswith(".txt") else run / "params" / name
            if target.exists() and not previous:
                atomic(run / "parameter_exports/preserved_legacy" / name, target.read_bytes())
            atomic(target, raw)
        atomic(run / "compatibility.json", encoded(dict(id=identity, snapshot=str(snapshot), full_train=complete)))
    for model, candidate in selected.items():
        atomic(run / "state" / f"traincal_{model}", encoded(dict(bundle=identity, snapshot=str(snapshot),
               source=candidate["provenance"], free=candidate["free"], official_train_only=True)))
    return manifest


def export_full_output_aliases(project, published, models=MODELS):
    """Final legacy output roots point to completed full generations; preserve any prototype directories."""
    project = Path(project)
    assert all(m in published and all(published[m]["full"].values()) for m in models)
    anchor = Path(published["vggt"]["generation"])
    preserved = []
    for kind in ("traincal", "val"):
        root = project / "root/outputs" / f"s2_{kind}"
        links = {"clips.json": anchor / f"cohorts/{kind}.json"}
        links.update({x: project / f"root/outputs/{kind}/{x}" for x in ("masks", "recon", "cache")})
        links.update({f"lifted/oracle_gt/{m}": project / f"root/outputs/s2_{kind}_{published[m]['tag']}/lifted/oracle_gt/{m}"
                      for m in models})
        links["lifted/oracle_gt/lidar_oracle"] = project / f"root/outputs/s2_{kind}_{published['vggt']['tag']}/lifted/oracle_gt/lidar_oracle"
        for name, source in links.items():
            assert source.exists(), source
            destination = root / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            if destination.is_symlink() and destination.resolve() == source.resolve():
                continue
            if destination.exists() and not destination.is_symlink():
                backup = project / "runs/s2/parameter_exports/preserved_outputs" / kind / name
                assert not backup.exists(), f"refusing to replace an existing backup: {backup}"
                backup.parent.mkdir(parents=True, exist_ok=True)
                destination.rename(backup)
                preserved.append(str(backup))
            temp = destination.with_name(destination.name + ".s2-export.tmp")
            if temp.is_symlink():
                temp.unlink()
            temp.symlink_to(source, target_is_directory=source.is_dir())
            os.replace(temp, destination)
    record_path = project / "runs/s2/compatibility_output_aliases.json"
    previous = read(record_path) if record_path.exists() else {}
    atomic(record_path, encoded(dict(models={m: published[m]["generation"] for m in models},
           preserved=previous.get("preserved", []) + preserved)))
    return preserved


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--revision")
    args = parser.parse_args()
    result = export_parameters(args.project, args.revision)
    print("exported " + result["id"] if result else "waiting for a completed VGGT training fit", flush=True)
