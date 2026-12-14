"""Gate/cohort controls for the detached S2 driver, using synthetic filesystem inputs only."""
import importlib.util
import json
import subprocess
import tempfile
from pathlib import Path

spec = importlib.util.spec_from_file_location("s2_watch", Path(__file__).resolve().parents[1] / "setup/s2_watch.py")
watch = importlib.util.module_from_spec(spec)
spec.loader.exec_module(watch)


def test_staged_models_and_mono_require_both_gates():
    with tempfile.TemporaryDirectory() as temp:
        project = Path(temp)
        gates = {}
        for kind in ("traincal", "val"):
            clips = [dict(clip_id=f"{kind}-{i}", scene=f"synthetic-{i}", sample_data_tokens=[str(i)], ref_index=0)
                     for i in range(2)]
            watch.write(project / f"runs/s1/lists/{kind}.inputs.json",
                        dict(metadata_audit=dict(split_checked=kind), entries=[dict(clip=c) for c in clips]))
            cohort = project / f"{kind}.json"
            watch.write(cohort, clips[:1])
            gates[f"s1_{kind}_recon_ready"] = dict(clip_list=str(cohort), models=["vggt", "dav2_metric"], masks=["oracle_gt"])
            root = project / f"root/outputs/{kind}"
            for clip in clips:
                for relative in ("masks/oracle_gt", "recon/vggt", "recon/dav2_metric", "recon/unidepth_v2", "recon/pi3"):
                    path = root / relative / f"{clip['clip_id']}.npz"
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_bytes(b"synthetic presence marker, not a reconstruction")
        staged = watch.snapshot(project, gates, "vggt")
        assert staged["mono"] == "" and not any(staged["full"].values())
        assert all(len(c) == 1 for c in staged["cohorts"].values())  # ignore extra ungated files
        assert watch.snapshot(project, {"s1_val_recon_ready": gates["s1_val_recon_ready"]}, "vggt") is None
        for kind in ("traincal", "val"):
            gates[f"s5_{kind}_recon_ready"] = dict(cohort=str(project / f"{kind}.json"), models={"unidepth_v2": {}, "pi3": {}})
            # S1 may certify more clips than the metric-source gate even while all cache files exist.
            full = project / f"full_{kind}.json"
            watch.write(full, [e["clip"] for e in watch.read(project / f"runs/s1/lists/{kind}.inputs.json")["entries"]])
            gates[f"s1_{kind}_recon_ready"]["clip_list"] = str(full)
        assert watch.snapshot(project, gates, "vggt")["mono"] == "unidepth_v2"
        assert all(len(c) == 1 for c in watch.snapshot(project, gates, "vggt")["cohorts"].values())
        assert watch.snapshot(project, gates, "pi3")["mono"] == "unidepth_v2"
        assert watch.snapshot(project, gates, "unidepth_v2")["mono"] == ""
        uncertified = dict(gates)
        uncertified["s1_traincal_recon_ready"] = dict(gates["s1_traincal_recon_ready"], masks=["gdino_sam2"])
        assert watch.snapshot(project, uncertified, "vggt") is None
        assert watch.snapshot(project, uncertified, "unidepth_v2") is None
        bad = project / "bad.json"
        watch.write(bad, [dict(clip_id="outside-frozen-cohort")])
        try:
            watch.gated_cohort(project, dict(cohort=str(bad)), "traincal")
        except AssertionError:
            pass
        else:
            raise AssertionError("accepted a cohort outside the S1 intended list")
        assert json.loads((project / "traincal.json").read_text())[0]["clip_id"] == "traincal-0"


def test_merge_requests_keep_the_integrators_inflight_hash():
    with tempfile.TemporaryDirectory() as temp:
        run = Path(temp)
        watch.queue_merge_request(run, "first\npart one\nmeasured\n")
        watch.queue_merge_request(run, "second\npart two\nmeasured\n")
        watch.queue_merge_request(run, "latest\nincludes both parts\nmeasured\n")
        assert (run / "MERGE_REQUEST").read_text().startswith("first\n")
        (run / "MERGE_REQUEST").rename(run / "MERGED_first")
        watch.promote_merge_request(run)
        assert (run / "MERGE_REQUEST").read_text().startswith("latest\n")
        assert not (run / "MERGE_REQUEST_NEXT").exists()


def test_git_push_race_is_retried_and_bounded():
    original = watch.run_command
    attempts, always_fail = [0], [False]

    def fake(argv, cwd):
        if argv[1] == "push":
            attempts[0] += 1
            if attempts[0] == 1 or always_fail[0]:
                raise subprocess.CalledProcessError(1, argv)
        return "synthetic-head" if argv[1] == "rev-parse" else ""

    try:
        watch.run_command = fake
        assert watch.integrate_final(Path("project"), Path("checkout")) == "synthetic-head"
        assert attempts[0] == 2
        attempts[0], always_fail[0] = 0, True
        try:
            watch.integrate_final(Path("project"), Path("checkout"))
        except subprocess.CalledProcessError:
            assert attempts[0] == 3
        else:
            raise AssertionError("unbounded/ignored synchronization failure")
    finally:
        watch.run_command = original


def test_checkpoint_preserves_frozen_generation_and_finishes_state():
    original_execute, original_publish = watch.execute_generation, watch.publish
    with tempfile.TemporaryDirectory() as temp:
        run = Path(temp)
        tag, signature = "vggt_0123456789ab", "0123456789ab"
        spec = dict(model="vggt", mono="", full=dict(traincal=False, val=False), cohorts=dict(traincal=[], val=[]))
        folder = run / "generations" / tag
        folder.mkdir(parents=True)
        (folder / "done_center").write_text("preserved")
        watch.write(run / "inflight.json", dict(model="vggt", tag=tag, signature=signature, spec=spec))
        entry, frozen = watch.read_inflight(run)
        assert entry["tag"] == tag and frozen == spec

        def execute(project, worktree, record, selected, selected_tag, status):
            assert selected == spec and selected_tag == tag
            assert (folder / "done_center").read_text() == "preserved"
            return folder

        try:
            watch.execute_generation = execute
            watch.publish = lambda *args: "synthetic-commit"
            done = watch.run_generation(Path("project"), Path("checkout"), run, frozen, tag, signature, lambda x: None)
            assert done["vggt"]["signature"] == signature and done["vggt"]["folder"] == str(folder)
            assert done["vggt"]["mono"] == ""
            assert not (run / "inflight.json").exists()
            assert (folder / "done_center").read_text() == "preserved"
        finally:
            watch.execute_generation, watch.publish = original_execute, original_publish


def test_full_completion_requires_unidepth_scale_in_every_pose_model():
    done = {m: dict(full=dict(traincal=True, val=True), mono="unidepth_v2" if m in watch.POSE else "")
            for m in watch.MODELS}
    assert watch.completed_full_protocol(done)
    # S5 can open after MASt3R's earlier full-data run: full clip counts alone are insufficient.
    done["mast3r"]["mono"] = ""
    assert not watch.completed_full_protocol(done)
    with tempfile.TemporaryDirectory() as temp:
        watch.write(Path(temp) / "generation.json", dict(mono="unidepth_v2"))
        done["mast3r"].pop("mono")
        done["mast3r"]["folder"] = temp
        assert watch.completed_full_protocol(done)  # Read old checkpoint provenance without changing it.


if __name__ == "__main__":
    test_staged_models_and_mono_require_both_gates()
    test_merge_requests_keep_the_integrators_inflight_hash()
    test_git_push_race_is_retried_and_bounded()
    test_checkpoint_preserves_frozen_generation_and_finishes_state()
    test_full_completion_requires_unidepth_scale_in_every_pose_model()
    print("5 gate/cohort, integration and checkpoint controls passed (synthetic)")
