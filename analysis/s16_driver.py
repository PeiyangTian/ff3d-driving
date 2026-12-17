"""S16 single unattended server driver; no polling, sleeps, git updates, or merge waits.

Launch: nohup $P/envs/ff3d/bin/python -u analysis/s16_driver.py >$P/runs/s16/driver.log 2>&1 </dev/null &
Each new model has at most 3600 seconds for dependency/weight setup and two-image smoke.
Completion writes gates/s16_done_<attempt> or runs/s16/FAILED_<attempt> after reports.
"""
import hashlib
import importlib.metadata
import json
import os
import signal
import shutil
import subprocess
import sys
import tarfile
import time
import traceback
from pathlib import Path

P = Path(os.environ.get("S16_PROJECT", "/mnt/workspace/users/tianjun/research/cs543"))
W = Path(__file__).resolve().parents[1]
RUN = P / "runs/s16"
ROOT = P / "root"
PY = str(P / "envs/ff3d/bin/python")
NEW = ("metric3d_v2", "moge2", "unik3d", "depthpro")
ATTEMPT = int(os.environ.get("S16_ATTEMPT", "1"))


def attempt_tag(tag):
    return tag if ATTEMPT == 1 else f"a{ATTEMPT}_{tag}"


def put(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix+".tmp")
    tmp.write_text(json.dumps(value, indent=1)+"\n")
    tmp.replace(path)


def revision():
    return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=W, text=True).strip()


def env(kind):
    e = dict(os.environ, FF3D_ROOT=str(ROOT), FF3D_OUTPUT_SET=f"s16_{kind}",
             FF3D_CLIPS=str(RUN / f"cohorts/{kind}.json"), FF3D_NUSC_VERSION="v1.0-trainval",
             FF3D_DATAROOT=str(P.parent / "shared/data/nuscenes/full"), FF3D_CAN_ROOT=str(P.parent / "shared/data/nuscenes/full"),
             FF3D_SEED="543", PYTHONHASHSEED="543", OMP_NUM_THREADS="4", MKL_NUM_THREADS="4",
             OPENBLAS_NUM_THREADS="4", NUMEXPR_NUM_THREADS="4", WANDB_MODE="disabled", DO_NOT_TRACK="1",
             HF_HUB_DISABLE_TELEMETRY="1", HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1", CUDA_VISIBLE_DEVICES="")
    for key in ("FF3D_SHARD", "FF3D_SHARDS", "FF3D_CENTER_PARAMS", "FF3D_DEPTH_PARAMS", "FF3D_FUSION_PARAMS"):
        e.pop(key, None)
    return e


COMMANDS = []
FAILURES = []
SKIPS = {}


def command(tag, argv, e, gpu=False, timeout=None, resume=True):
    folder = RUN / "commands"
    folder.mkdir(parents=True, exist_ok=True)
    done = folder / f"{tag}.done"
    if resume and done.exists():
        return
    environment = dict(e)
    gpu_index = None
    if gpu:
        rows = subprocess.check_output(["nvidia-smi", "--query-gpu=index,memory.free", "--format=csv,noheader,nounits"], text=True)
        options = [(int(free.strip()), int(idx.strip())) for idx, free in (line.split(",") for line in rows.strip().splitlines())]
        free, gpu_index = max(options)
        assert free >= 30000, f"No 30 GB GPU share available at job start: {options}; no wait/retry"
        environment["CUDA_VISIBLE_DEVICES"] = str(gpu_index)
        (P / "gpu/s16.txt").write_text(f"GPU {gpu_index}; cap 26 decimal GB; {tag}; released at process exit; {time.strftime('%FT%T%z')}\n")
    record = dict(tag=tag, argv=[str(a) for a in argv], revision=revision(),
                  dirty=subprocess.check_output(["git", "status", "--porcelain"], cwd=W, text=True),
                  started=time.strftime("%FT%T%z"), gpu=gpu_index,
                  environment={k: v for k, v in environment.items() if k.startswith(("FF3D_", "CUDA_", "OMP_", "HF_", "WANDB_"))})
    start = time.monotonic()
    with (folder / f"{tag}.log").open("w") as log:
        process = subprocess.Popen(argv, cwd=W, env=environment, stdout=log, stderr=log, start_new_session=True)
        try:
            code = process.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGTERM)
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                os.killpg(process.pid, signal.SIGKILL)
                process.wait()
            code = 124
    record.update(seconds=time.monotonic()-start, returncode=code, finished=time.strftime("%FT%T%z"))
    record["gpu_hours"] = record["seconds"]/3600 if gpu else 0.
    put(folder / f"{tag}.json", record)
    COMMANDS.append(record)
    if gpu:
        (P / "gpu/s16.txt").write_text(f"Released GPU {gpu_index} after {tag}, {record['finished']}; no S16 CUDA worker\n")
    with (RUN / "STATUS.md").open("a") as f:
        f.write(f"- {record['finished']} {tag}: exit {code}, {record['seconds']:.2f} s\n")
    if code:
        raise RuntimeError(f"{tag}: exit {code}; {folder / (tag+'.log')}")
    done.write_text(record["finished"]+"\n")


def stage(tag, action, models, kind="traincal"):
    command(tag, [PY, "analysis/s16_stages.py", action, *models, "--kind", kind], env(kind))


def link(path, target):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() and not path.is_symlink():
        path.symlink_to(target, target_is_directory=True)


def prepare():
    RUN.mkdir(parents=True, exist_ok=True)
    (P / "gpu").mkdir(exist_ok=True)
    (P / "gates").mkdir(exist_ok=True)
    cohorts = {}
    from nuscenes.utils.splits import train, val
    for kind, count in (("traincal", 2898), ("val", 2887)):
        clips = json.loads((P / f"runs/s1/lists/{kind}.json").read_text())
        assert len(clips) == count and len({c["scene"] for c in clips}) == 150
        assert {c["scene"] for c in clips} <= set(train if kind == "traincal" else val)
        cohorts[kind] = clips
        put(RUN / f"cohorts/{kind}.json", clips)
        out = ROOT / f"outputs/s16_{kind}"
        out.mkdir(parents=True, exist_ok=True)
        put(out / "clips.json", clips)
        link(out / "masks", ROOT / f"outputs/{kind}/masks")
        link(out / "cache", ROOT / "outputs/s16_cache/cache")
        for model in ("unidepth_v2", "dav2_metric", "da3_metric"):
            if model != "da3_metric" or kind == "val":
                link(out / f"recon/{model}", ROOT / f"outputs/{kind}/recon/{model}")
    assert not {c["scene"] for c in cohorts["traincal"]} & {c["scene"] for c in cohorts["val"]}
    (ROOT / "outputs/s16_cache/cache").mkdir(parents=True, exist_ok=True)
    put(RUN / "cohorts/smoke.json", cohorts["traincal"][:2])
    boot = ROOT / "outputs/s16_boot"
    boot.mkdir(parents=True, exist_ok=True)
    link(boot / "masks", ROOT / "outputs/traincal/masks")
    link(boot / "recon", ROOT / "outputs/s16_traincal/recon")
    link(boot / "cache", ROOT / "outputs/s16_cache/cache")
    put(boot / "clips.json", cohorts["traincal"])
    source = P / "runs/s10/priority/unidepth_v2/center_traincal.json"
    (RUN / "params").mkdir(exist_ok=True)
    shutil.copyfile(source, RUN / "params/base.json")
    provenance = RUN / "provenance"
    provenance.mkdir(exist_ok=True)
    for name, original in (("s1_manifest.json", P / "runs/s1/manifest.json"),
                           ("s5_source_record.json", P / "runs/s5/final_source_audit.json"),
                           ("s5_weight_records.json", P / "runs/s5/official_checkpoint_verification.json")):
        if original.exists():
            shutil.copyfile(original, provenance / name)
    # These small source files were fetched locally at fixed commits and verified by Git blob SHA1.
    if not (RUN / "sources/manifest.json").exists():
        with tarfile.open(RUN / "sources.tar.gz") as archive:
            for member in archive.getmembers():
                assert (RUN / member.name).resolve().is_relative_to(RUN.resolve())
            archive.extractall(RUN)
    versions = {}
    for package in ("torch", "torchvision", "numpy", "scipy", "scikit-learn", "nuscenes-devkit", "transformers"):
        try:
            versions[package] = importlib.metadata.version(package)
        except importlib.metadata.PackageNotFoundError:
            versions[package] = None
    put(RUN / "manifest.json", dict(revision=revision(),
        dirty=subprocess.check_output(["git", "status", "--porcelain"], cwd=W, text=True), seed=543,
        started=time.strftime("%FT%T%z"), python=sys.executable, dependencies=versions,
        config=json.loads((W / "setup/s16_models.json").read_text()),
        protocol_sha256=hashlib.sha256((W / "docs/results/s16/PROTOCOL.md").read_bytes()).hexdigest(),
        cohort_sha256={k: hashlib.sha256((RUN / f"cohorts/{k}.json").read_bytes()).hexdigest() for k in cohorts},
        baseline_manifest=str(P / "runs/s1/manifest.json"), unidepth_manifest=str(P / "runs/s5/final_full")))
    shutil.copyfile(W / "docs/results/s16/PROTOCOL.md", RUN / "PROTOCOL.md")


def runtime_dependencies(model, timeout=600):
    e = env("traincal")
    e.update(HF_HUB_OFFLINE="0", TRANSFORMERS_OFFLINE="0")
    e["MMCV_WITH_OPS"] = "0"
    overlay = RUN / f"overlays/{model}"
    uv = str(P.parent / ".tools/uv")
    lock = "s16_metric3d_requirements.lock" if model == "metric3d_v2" else "s16_requirements.lock"
    command(attempt_tag(f"{model}_deps"), [uv, "pip", "install", "--python", PY, "--target", str(overlay), "--no-deps",
            "--build-constraint", str(W / "setup/s16_build_constraints.txt"), "-r", str(W / f"setup/{lock}")],
            e, timeout=timeout)


def setup_model(model):
    spent = 0.
    for path in (RUN / "commands").glob("*.json"):
        previous = json.loads(path.read_text())
        tag = previous["tag"]
        if model+"_" in tag and tag.endswith(("_deps", "_fetch", "_fetch_large", "_smoke")):
            spent += previous["seconds"]
    budget = 3600-spent
    assert budget > 0, f"{model} exhausted its one-hour setup budget ({spent:.2f} s)"
    start = time.monotonic()
    runtime_dependencies(model, timeout=min(600, budget))
    e = env("traincal")
    e.update(HF_HUB_OFFLINE="0", TRANSFORMERS_OFFLINE="0")
    try:
        command(attempt_tag(f"{model}_fetch"), [PY, "setup/s16_fetch.py", model], e,
                timeout=max(1, (min(2700, budget) if model == "metric3d_v2" else budget)-(time.monotonic()-start)))
    except RuntimeError:
        if model != "metric3d_v2":
            raise
        command(attempt_tag(f"{model}_fetch_large"), [PY, "setup/s16_fetch.py", model, "--fallback"], e,
                timeout=max(1, budget-(time.monotonic()-start)))
    command(attempt_tag(f"{model}_smoke"), [PY, "geometry/recon_s16.py", model, "--clips", str(RUN / "cohorts/smoke.json"),
                              "--out", str(ROOT / "outputs/s16_smoke")], env("traincal"), gpu=True,
            timeout=max(1, budget-(time.monotonic()-start)))


def inference(model, kind):
    command(f"{model}_{kind}_inference", [PY, "geometry/recon_s16.py", model, "--clips", str(RUN / f"cohorts/{kind}.json"),
                                        "--out", str(ROOT / f"outputs/s16_{kind}")], env(kind), gpu=True)


def lift_features(model, kind, params):
    e = env(kind)
    e["FF3D_CENTER_PARAMS"] = str(params)
    command(f"{model}_{kind}_lift", [PY, "geometry/lift.py", model, "native", "oracle_gt"], e)
    # Four disjoint finite workers; parent waits for work completion, never polls their status.
    # Sequential shard execution bounds NAS and CPU load while preserving the S10 file schema.
    for shard in range(4):
        shard_env = dict(e, FF3D_SHARDS="4", FF3D_SHARD=str(shard))
        command(f"{model}_{kind}_features_{shard}", [PY, "training/lift_head_features.py", f"{model}/native",
                                                   "--src", f"s16_{kind}"], shard_env)


def train_model(model):
    params = RUN / f"params/{model}.json"
    if not params.exists():
        shutil.copyfile(RUN / "params/base.json", params)
    values = json.loads(params.read_text())
    if model not in values.get("depth_quantile", {}):
        e = env("traincal")
        e.update(FF3D_OUTPUT_SET="s16_boot", FF3D_CENTER_PARAMS=str(RUN / "params/base.json"))
        for m, scale in (("lidar_oracle", "native"), (model, "lidar")):
            command(f"boot_{m}_{scale}", [PY, "geometry/lift.py", m, scale, "oracle_gt"], e)
        command(f"{model}_quantiles", [PY, "geometry/fit_center.py", str(params), "--split", "train",
                                       "--quantiles", model], e)
    lift_features(model, "traincal", params)
    stage(f"{model}_head", "fit", [model])
    stage(f"{model}_traincal_rows", "rows", [model])


def recall(model):
    import numpy as np
    with np.load(RUN / f"rows/traincal/{model}__head.npz") as d:
        return float(np.mean(d["err"] < 2))


def freeze(singles):
    ranking = sorted(singles, key=lambda m: (json.loads((RUN / f"depth/traincal/{m}.json").read_text())["objects/20-50"]["abs_rel"], m))
    members, current = [ranking[0]], ranking[0]
    history = []
    for index, member in enumerate(ranking[1:], 1):
        trial = f"s16_e1_trial{index:02d}" if ATTEMPT == 1 else f"s16_a{ATTEMPT}_e1_trial{index:02d}"
        stage(f"{trial}_pixels", "pixel", [trial, *members, member])
        train_model(trial)
        old, new = recall(current), recall(trial)
        accepted = new > old
        history.append(dict(candidate=member, proposed=members+[member], e1_name=trial, old_r2=old, new_r2=new, accepted=accepted))
        if accepted:
            members.append(member)
            current = trial
    stage(attempt_tag("object_ensemble_traincal"), "objects", members)
    single = max(sorted(singles), key=recall)
    ensemble_scores = {"E1": recall(current), "E2": recall("E2"), "E3": recall("E3")}
    ensemble = max(ensemble_scores, key=ensemble_scores.get)
    selection = dict(singles=singles, order=ranking, members=members, e1=current, history=history,
                     best_single=single, best_ensemble=ensemble,
                     scores={**{m: recall(m) for m in singles}, **ensemble_scores},
                     chosen_from="traincal scene OOF only", frozen_before_val=time.strftime("%FT%T%z"), revision=revision())
    put(RUN / "selection.json", selection)
    return selection


def report(selection):
    docs = W / "docs/results/s16"
    docs.mkdir(parents=True, exist_ok=True)
    existing = []
    for name in ("final_tables.md", "val_table.md", "traincal_table.md", "kitti_table.md"):
        source = RUN / name
        if source.exists():
            shutil.copyfile(source, docs / name)
            existing.append(f"[{name}]({name})")
    for kind in ("traincal", "val"):
        depth = sorted((RUN / f"depth/{kind}").glob("*.md"))
        if depth:
            text = "\n\n".join(p.read_text() for p in depth)
            (docs / f"depth_{kind}.md").write_text(text)
            existing.append(f"[depth {kind}](depth_{kind}.md)")
    commands = [json.loads(p.read_text()) for p in sorted((RUN / "commands").glob("*.json"))]
    # Nested KITTI worker records are included once; the CPU controller itself has gpu_hours=0.
    gpu_hours = sum(c["gpu_hours"] for c in commands)
    put(RUN / "resources.json", dict(gpu_hours=gpu_hours, definition="wall hours of S16 single-GPU worker processes, includes load/cache IO",
                                     commands=len(commands), completed=time.strftime("%FT%T%z")))
    put(RUN / "execution.json", dict(commands=commands, skipped_models=SKIPS, failures=FAILURES, selection=selection))
    (RUN / "COMMANDS.md").write_text("\n\n".join("```json\n"+json.dumps(c, indent=1)+"\n```" for c in commands)+"\n")
    deviations = ("D1: shared ff3d is frozen; exact private --target dependency overlays and read-only S10 fallback dependencies are used; no shared packages changed. "
                  "D2: only S10's primary GBT is fitted; MLPs and feature ablations were not requested. "
                  "D3: new-backbone two-image smoke checks execute inside each one-hour setup gate before its complete traincal inference; initial unit development used two real KITTI RGB/calibration images with synthetic depth/masks. "
                  "D4: disclosed depth-training corpora cannot prove absence of image overlap in generic image/pseudo-label pretraining. "
                  "D5: detector error medians condition on 4-m matches, while oracle head medians include all finite errors. "
                  "D6: oracle-head rows use annotation correspondence; S4 detector rows use detection reassignment at each threshold. "
                  "D7: Metric3D follows official non-strict loading only for an exact allowlist of the unused mask token and final norm, "
                  "with the intermediate-feature path asserted; any other missing or unexpected checkpoint key is rejected.")
    facts = ["No S16 validation conclusion is available because the relevant stages did not complete.",
             "Setup and execution failures are recorded with exact commands and exit codes.",
             "Missing experiments do not provide evidence about model or ensemble accuracy.",
             "The protocol and training-data audit remain available for reproduction."]
    short = "No complete validation summary."
    if selection and (RUN / "val_metrics.json").exists():
        values = json.loads((RUN / "val_metrics.json").read_text())
        from s16_math import cell
        single, ensemble = selection["best_single"], selection["best_ensemble"]
        def value(name, cls, field):
            return cell(values[f"{name}__head/{cls}/0-inf"][field], field != "median")
        facts[0] = (f"The traincal-selected single {single} has val car/pedestrian R@2 of "
                    f"{value(single, 'car', 'r2')} / {value(single, 'pedestrian', 'r2')} percent, with 95% scene intervals.")
        facts[1] = (f"The traincal-selected ensemble {ensemble} changes R@2 relative to the UniDepth V2 head by "
                    f"{value(ensemble, 'car', 'delta2')} / {value(ensemble, 'pedestrian', 'delta2')} points for cars/pedestrians.")
        facts[2] = (f"The UniDepth V2 comparator has car/pedestrian R@2 of {value('unidepth_v2', 'car', 'r2')} / "
                    f"{value('unidepth_v2', 'pedestrian', 'r2')} percent on the same full eligible val cohort.")
        facts[3] = "KITTI transfer did not complete, so no zero-shot target improvement is claimed."
        if (RUN / "kitti_metrics.json").exists():
            k = json.loads((RUN / "kitti_metrics.json").read_text())
            facts[3] = (f"On KITTI val without target fitting, the source-selected single/ensemble M2 car R@2 is "
                f"{cell(k[f'{single}/m2/car/0-inf']['r2'], True)} / {cell(k[f'{ensemble}/m2/car/0-inf']['r2'], True)} percent.")
        car_n = values["unidepth_v2__head/car/0-inf"]["n"]
        ped_n = values["unidepth_v2__head/pedestrian/0-inf"]["n"]
        short = f"Val N={car_n} cars/{ped_n} pedestrians, 2887 clips/150 scenes. "+" ".join(facts[:3])
    body = ["# S16 metric models and range ensembles", "", "All rows use native metric depth and are LiDAR-free at inference; heads use traincal supervision. "
            "Oracle masks require box prompts. All selection is frozen before S16 validation evaluation.", "",
            " · ".join(existing), "", "[Training-data audit](AUDIT.md) · [Frozen protocol](PROTOCOL.md)", "",
            f"Code revision: `{revision()}`. Seed 543; bootstrap seed 0, 1000 draws. Run records: `{RUN}`. GPU worker hours: {gpu_hours:.6f}.", ""]
    if (RUN / "final_tables.md").exists():
        body += [(RUN / "final_tables.md").read_text(), ""]
    if selection:
        body += ["Frozen traincal choices: `"+selection["best_single"]+"` single; `"+selection["best_ensemble"]+
                 "` ensemble; members `"+", ".join(selection["members"])+"`.", ""]
        shutil.copyfile(RUN / "selection.json", docs / "selection.json")
    actual = {}
    for model in NEW:
        selected_path = RUN / f"weights/{model}/selected.json"
        if selected_path.exists():
            v = json.loads(selected_path.read_text())
            actual[model] = {k: v[k] for k in ("filename", "revision", "sha256", "bytes", "backbone") if k in v}
    put(docs / "checkpoints.json", actual)
    body += ["[Obtained checkpoint identities](checkpoints.json); the Metric3D entry identifies any giant-to-large fallback.", "",
             "Skipped setup gates: "+json.dumps(SKIPS)+". Failures: "+json.dumps(FAILURES)+".", "", deviations, "",
             " ".join(facts), ""]
    text = "\n".join(body)
    (docs / "README.md").write_text(text)
    (RUN / "README.md").write_text(text)
    hand = (f"S16 {'FAILED/PARTIAL' if FAILURES else 'complete'}; revision {revision()}, branch s/s16. {short} "
            f"Models skipped: {', '.join(SKIPS) or 'none'}. Failures: {len(FAILURES)}. "
            f"GPU worker-hours {gpu_hours:.6f}. Outputs {ROOT}/outputs/s16_{{traincal,val,kitti_val}}; records {RUN}. "
            "Traincal-only member selection and primary GBT; zero-shot KITTI transfer. See README for D1–D6, denominators and intervals. "
            "No shared scientific code modified; docs/interfaces.md has an isolated S16 schema addition.")
    (RUN / f"HANDBACK_{ATTEMPT}.md").write_text(hand[:1490]+"\n")


def main():
    selection = None
    try:
        prepare()
        singles = []
        for model in ("unidepth_v2", "dav2_metric", "da3_metric", *NEW):
            try:
                inferred = (RUN / f"commands/{model}_traincal_inference.done").exists()
                if model in NEW and not inferred:
                    setup_model(model)
                    inference(model, "traincal")
                elif model == "da3_metric" and not inferred:
                    runtime_dependencies(model)
                    command(attempt_tag("da3_metric_smoke"), [PY, "geometry/recon_s16.py", model, "--clips",
                        str(RUN / "cohorts/smoke.json"), "--out", str(ROOT / "outputs/s16_smoke")],
                        env("traincal"), gpu=True, timeout=600)
                    inference(model, "traincal")
                train_model(model)
                stage(f"{model}_traincal_depth", "depth", [model])
                singles.append(model)
            except Exception as exc:
                SKIPS[model] = str(exc)
                put(RUN / f"{model}_failed.json", dict(error=str(exc), traceback=traceback.format_exc()))
        assert "unidepth_v2" in singles, "UniDepth primary comparator failed"
        if not any(m in singles for m in NEW):
            FAILURES.append("No additional backbone passed setup/inference; cached-model and ensemble items continue independently")
        selection = freeze(singles)
        if selection["e1"] not in singles:
            stage(attempt_tag("final_e1_traincal_depth"), "depth", [selection["e1"]])
        # This point is the validation firewall: no S16 val model call/metric occurred above.
        for model in singles:
            try:
                if model in NEW:
                    inference(model, "val")
                lift_features(model, "val", RUN / f"params/{model}.json")
                stage(f"{model}_val_rows", "rows", [model], "val")
                stage(f"{model}_val_depth", "depth", [model], "val")
            except Exception as exc:
                FAILURES.append(f"val {model}: {exc}")
        e1 = selection["e1"]
        if e1 not in singles:
            stage(attempt_tag("final_e1_val_pixels"), "pixel", [e1, *selection["members"]], "val")
            lift_features(e1, "val", RUN / f"params/{e1}.json")
            stage(attempt_tag("final_e1_val_rows"), "rows", [e1], "val")
            stage(attempt_tag("final_e1_val_depth"), "depth", [e1], "val")
        stage(attempt_tag("object_ensemble_val"), "objects", selection["members"], "val")
        for kind in ("traincal", "val"):
            for key in ("head", "center", "center_prior"):
                source = RUN / f"rows/{kind}/{e1}__{key}.npz"
                if source.exists():
                    shutil.copyfile(source, RUN / f"rows/{kind}/E1__{key}.npz")
        stage("detector_reference_rows", "detectors", [], "val")
        stage(attempt_tag("traincal_tables"), "table", [], "traincal")
        stage(attempt_tag("val_tables"), "table", [], "val")
        try:
            command(attempt_tag("kitti_transfer"), [PY, "analysis/s16_kitti.py"], env("val"))
        except Exception as exc:
            FAILURES.append(f"KITTI: {exc}")
    except Exception as exc:
        FAILURES.append(str(exc))
        (RUN / "failure_traceback.txt").write_text(traceback.format_exc())
    finally:
        (P / "gpu/s16.txt").write_text(f"Released; S16 driver ended {time.strftime('%FT%T%z')}; no S16 CUDA worker\n")
        try:
            report(selection)
        except Exception as exc:
            FAILURES.append(f"Report generation: {exc}")
            (RUN / f"HANDBACK_{ATTEMPT}.md").write_text(f"S16 failed while writing final report: {exc}; see {RUN}/failure_traceback.txt\n")
            (RUN / "report_failure.txt").write_text(traceback.format_exc())
        marker = RUN / f"FAILED_{ATTEMPT}" if FAILURES else P / f"gates/s16_done_{ATTEMPT}"
        marker.write_text(time.strftime("%FT%T%z")+"\n"+"\n".join(FAILURES)+"\n")


if __name__ == "__main__":
    main()
