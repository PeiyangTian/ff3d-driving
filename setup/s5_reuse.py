"""Validate reuse of completed diagnostics for an identical paired-evaluation cohort."""
import hashlib
import json
from pathlib import Path

STAGES = ("datasets/nuscenes_io.py", "geometry/lift.py", "geometry/center.py",
          "geometry/depth_calib.py", "geometry/scale_fusion.py", "geometry/can_odometry.py",
          "geometry/recon_s5_utils.py", "geometry/recon_pi3.py", "geometry/recon_vggt_omega.py",
          "geometry/recon_mapanything.py", "geometry/recon_unidepth_v2.py", "geometry/recon_da3_metric.py",
          "eval/localization.py", "eval/metrics.py", "eval/depth.py", "eval/pose.py",
          "eval/s5_positive_control.py", "eval/s5_scale_runtime.py", "eval/s5_summary.py")
ARTIFACTS = ("coordinate_control.json", "localization.md", "depth.md", "depth.json", "pose.md",
             "scale_runtime.md", "scale_runtime.json", "summary.json")


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def validate(folder, record, code, project):
    """Return immutable provenance if every reuse guard matches; otherwise use the full pipeline."""
    folder, code = Path(folder), Path(code)
    original = folder / "run.json"
    if not original.is_file():
        return None
    prior = json.loads(original.read_text())
    if not prior.get("complete") or prior.get("paired_baselines"):
        return None
    fields = ("model", "clips", "scenes", "clips_sha256", "dependencies", "model_identity", "smoke_only",
              "seed", "bootstrap_seed", "runtime_threads")
    if any(prior.get(k) != record.get(k) for k in fields):
        return None
    if any(prior["environment"].get(k) != record["environment"].get(k)
           for k in ("FF3D_ROOT", "FF3D_DATAROOT", "FF3D_NUSC_VERSION")):
        return None
    if not prior.get("commands") or any(c["returncode"] for c in prior["commands"]):
        return None
    previous_code = Path(project) / "runs/s5/code" / prior["code_revision"]
    if any(not (previous_code / p).is_file() or not (code / p).is_file() or
           sha256(previous_code / p) != sha256(code / p) for p in STAGES):
        return None
    if any(not (folder / p).is_file() for p in ARTIFACTS):
        return None
    return {"source": str(folder), "source_record_sha256": sha256(original),
            "source_code_revision": prior["code_revision"],
            "stage_sha256": {p: sha256(code / p) for p in STAGES},
            "artifact_sha256": {p: sha256(folder / p) for p in ARTIFACTS}}
