"""Synthetic provenance controls; these dummy artifacts are never scientific results.
Usage: python tests/test_s5_reuse.py
"""
import copy
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "setup"))
from s5_reuse import ARTIFACTS, STAGES, sha256, validate


def test_reuse_requires_identical_cohort_weights_dependencies_environment_and_code():
    with tempfile.TemporaryDirectory() as directory:
        project = Path(directory)
        current = project / "current"
        previous = project / "runs/s5/code/old"
        source = project / "completed"
        source.mkdir()
        for root in (current, previous):
            for name in STAGES:
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(b"synthetic frozen-stage identity\n")
        for name in ARTIFACTS:
            (source / name).write_bytes(b"synthetic artifact identity\n")
        record = {"model": "pi3", "clips": 2, "scenes": 1, "clips_sha256": "cohort-a",
                  "dependencies": {"numpy": "version-a"}, "smoke_only": True, "seed": 0, "bootstrap_seed": 0,
                  "runtime_threads": {"OPENCV_FOR_THREADS_NUM": "1"},
                  "model_identity": {"expected_sha256": "weights-a"},
                  "environment": {"FF3D_ROOT": "private-root", "FF3D_DATAROOT": "data-a",
                                  "FF3D_NUSC_VERSION": "v1.0-mini"}}
        prior = dict(record, code_revision="old", complete=True, paired_baselines=False,
                     commands=[{"returncode": 0}])
        (source / "run.json").write_text(json.dumps(prior))
        accepted = validate(source, record, current, project)
        assert accepted["artifact_sha256"] == {p: sha256(source / p) for p in ARTIFACTS}
        for field, replacement in (("clips_sha256", "cohort-b"), ("model", "unidepth_v2"),
                                   ("dependencies", {"numpy": "version-b"}),
                                   ("model_identity", {"expected_sha256": "weights-b"}),
                                   ("smoke_only", False), ("seed", 1), ("bootstrap_seed", 1),
                                   ("runtime_threads", {"OPENCV_FOR_THREADS_NUM": "34"})):
            changed = dict(record, **{field: replacement})
            assert validate(source, changed, current, project) is None
        changed = copy.deepcopy(record)
        changed["environment"]["FF3D_DATAROOT"] = "another-dataset"
        assert validate(source, changed, current, project) is None
        (current / STAGES[0]).write_bytes(b"changed geometry code\n")
        assert validate(source, record, current, project) is None
        (current / STAGES[0]).write_bytes(b"synthetic frozen-stage identity\n")
        (source / ARTIFACTS[0]).unlink()
        assert validate(source, record, current, project) is None


if __name__ == "__main__":
    test_reuse_requires_identical_cohort_weights_dependencies_environment_and_code()
    print("ok exact-cohort reuse guards")
