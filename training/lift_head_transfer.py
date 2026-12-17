"""Final S3 detector-mask E6: oracle-trained transfer and detector-trained lifting heads.

Read-only S3 outputs must cover the complete frozen traincal/val cohorts. Never
substitute the legacy detector or a partial cohort while waiting for final masks.
"""
import argparse
import json
import shutil
import sys
import time
from pathlib import Path

from lift_head_priority import MODELS
from lift_head_workflow import Workflow, sha, write

SOURCE = "gdino2_sam2"
SCORE_KEYS = ("center", "center_prior", "center_prior_fit", "center_bbox_ray", "center_extent", "center_q", "center_core",
              "center_head", "center_head_mlp", "center_head_no_ground", "center_head_median_only", "center_head_no_ring",
              "center_head_no_s2", "center_head_no_scale", "center_head_no_depth_shape", "center_head_class_only",
              "center_head_shuffled")


def configured_models(project, secondary=False):
    if not secondary:
        return MODELS
    models = {}
    for run in json.loads((project / "runs/s10/secondary/cohort.json").read_text())["runs"]:
        models.setdefault(run.split("/")[0], []).append(run)
    return models


def dependencies(run):
    model, scale = run.split("/")
    base = scale.removesuffix("_rc")
    rule, _, mono = base.partition(".")
    required = []
    if rule.startswith("fused_"):
        ego = "ego_motion_can" if rule.endswith("_can") else "ego_motion"
        required = [ego, "mono_depth." + mono if mono else "mono_depth_focal", "ground_plane", "class_size"]
    if base != scale:
        required.append(base)
    return [f"{model}/{item}" for item in required]


def ready(flow, cohorts):
    config = flow.p / "runs/s3/p23/detector_config.json"
    if not config.exists():
        return False
    pinned = flow.r / "pinned_mask_inputs.json"
    if pinned.exists():
        inputs = json.loads(pinned.read_text())
        assert inputs["config_sha256"] == sha(config)
        roots = inputs["roots"]
    else:
        roots = {kind: str(flow.p / f"root/outputs/{kind}/masks/{SOURCE}") for kind in cohorts}
        direct = all((Path(roots[kind]) / f"{c['clip_id']}.npz").exists() for kind, clips in cohorts.items() for c in clips)
        replay = flow.p / "runs/s10/producer_replay/ready.json"
        if not direct:
            if not replay.exists():
                return False
            checked = json.loads(replay.read_text())
            assert checked["config_sha256"] == sha(config)
            assert checked["official_parity_sha256"] == sha(replay.parent / "official_parity.json")
            roots = {kind: checked[kind] for kind in cohorts}
            assert roots["traincal"] == str(flow.p / f"root/outputs/traincal/masks/{SOURCE}")
            assert roots["val"] == str(flow.p / f"root/outputs/s10_s3_recipe_val/masks/{SOURCE}")
        inputs = {"roots": roots, "config_sha256": sha(config), "source": "S3 producer" if direct else "D8 frozen S3 recipe replay"}
    for kind, clips in cohorts.items():
        masks = Path(roots[kind])
        if any(not (masks / f"{c['clip_id']}.npz").exists() for c in clips):
            return False
    if not pinned.exists():
        write(pinned, inputs)
    return True


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    ap.add_argument("--models", nargs="+", choices=[*MODELS, "cut3r"])
    ap.add_argument("--secondary", action="store_true", help="original CUT3R/scale tiers, only after all priority transfers")
    ap.add_argument("--primary-only", action="store_true", help="coordinator worker: stop after requested source transfers")
    ap.add_argument("--skip-primary", action="store_true", help="coordinator: all source workers already published")
    args = ap.parse_args()
    record = "detector_transfer_secondary" if args.secondary else "detector_transfer"
    flow = Workflow(args.project, record)
    p, w, r = flow.p, flow.w, flow.r
    if args.secondary:
        while not all((p / f"runs/s10/{name}/complete.done").exists() for name in ("secondary", "detector_transfer")):
            flow.status("Secondary detector heads queued behind all priority/native-curve transfers; no CPU/GPU held")
            time.sleep(600)
    models = configured_models(p, args.secondary)
    args.models = args.models or list(models)
    assert all(model in models for model in args.models), "CUT3R is in the secondary profile"
    if args.primary_only and all((r / f"{model}_primary_transfer.done").exists() for model in args.models):
        return
    flow.wait_p1()
    cohorts = {s: json.loads((p / f"runs/s1/lists/{s}.json").read_text()) for s in ("traincal", "val")}
    while not ready(flow, cohorts):
        flow.status("E6 end-to-end waits for all final gdino2_sam2 masks on traincal and val; no CPU/GPU held")
        time.sleep(600)
    config = p / "runs/s3/p23/detector_config.json"
    cfg = json.loads(config.read_text())
    assert sha(Path(cfg["fit_clip_list"])) == cfg["fit_clip_sha256"]
    from nuscenes.utils.splits import train
    assert set(cfg["fit_scenes"]) <= set(train)
    inputs = json.loads((r / "pinned_mask_inputs.json").read_text())
    write(r / "provenance.json", {"detector_config": cfg, "config_sha256": sha(config),
          "mask_inputs": inputs,
          "source": SOURCE, "readiness": "every expected final per-clip mask exists; complete-cohort audit, not a partial gate",
          "training_target_association": "score-ordered stable greedy same-class 2D IoU>=0.3, mask-derived bbox; train only",
          "split_sha256": {s: sha(p / f"runs/s1/lists/{s}.json") for s in cohorts}})
    for model in ([] if args.skip_primary else args.models):
        # The already frozen oracle-trained native head can run on complete val
        # before detector-mask training inputs finish. Reuse its standard phase
        # records afterwards, while avoiding concurrent writes to the same set.
        while model == "unidepth_v2" and (r / "native_oracle_preparation.running").exists():
            flow.status("Native transfer waits for its independent oracle-trained val preparation; no resources held")
            time.sleep(60)
        runs = models[model]
        target = w / f"docs/results/s10/{record}/{model}"
        target.mkdir(parents=True, exist_ok=True)
        sets = {s: f"s10_s3_{'secondary_' if args.secondary else ''}{model}_{s}" for s in cohorts}
        center = p / ("runs/s10/secondary/center_traincal.json" if args.secondary else f"runs/s10/priority/{model}/center_traincal.json")

        def environment(output_set, clips, params=center):
            env = flow.env(output_set, clips, params)
            if args.secondary:
                env.update(FF3D_DEPTH_PARAMS=str(p / "runs/s10/secondary/depth_traincal.json"),
                           FF3D_FUSION_PARAMS=str(p / "runs/s10/secondary/scale_fusion_traincal.json"))
            return env

        for kind in cohorts:
            out = p / "root/outputs" / sets[kind]
            for sub in ("recon", "cache"):
                flow.link(p / f"root/outputs/{kind}/{sub}", out / sub)
            (out / "masks").mkdir(parents=True, exist_ok=True)
            flow.link(Path(inputs["roots"][kind]), out / "masks" / SOURCE)
            clips = p / f"runs/s1/lists/{kind}.json"
            for run in runs:
                env = environment(sets[kind], clips)
                tag = f"{model}_{run.split('/')[1]}_{kind}"
                for dependency in dependencies(run):
                    jobs = [([flow.python, "geometry/lift.py", *dependency.split("/"), SOURCE],
                             dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(i))) for i in range(4)]
                    flow.command(tag + "_pre_" + dependency.split("/")[1], [], env, parallel=jobs)
                jobs = [([flow.python, "geometry/lift.py", *run.split("/"), SOURCE],
                         dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(i))) for i in range(4)]
                flow.command(tag + "_lift", [], env, parallel=jobs)
                argv = [flow.python, "training/lift_head_features.py", run, "--src", sets[kind], "--mask-source", SOURCE]
                if kind == "traincal":
                    argv += ["--match-detector"]
                else:
                    argv += ["--inference-only"]
                jobs = [(argv, dict(env, FF3D_SHARDS="4", FF3D_SHARD=str(i))) for i in range(4)]
                flow.command(tag + "_features", [], env, parallel=jobs)
        training_metadata = {}
        for run in runs:
            env = environment(sets["traincal"], p / "runs/s1/lists/traincal.json")
            tag = f"{model}_{run.split('/')[1]}"
            flow.command(tag + "_train", [flow.python, "training/lift_head_train.py", run, "--split", "train",
                         "--mask-source", SOURCE], env)
            env = environment(sets["val"], p / "runs/s1/lists/val.json")
            oracle_heads = "s10_secondary_traincal" if args.secondary else f"s10_p1_{model}_traincal"
            for variant, heads, training_source in (("oracle", oracle_heads, "oracle_gt"),
                                                     ("detector", sets["traincal"], SOURCE)):
                flow.command(tag + f"_{variant}_apply", [flow.python, "training/lift_head_apply.py", run,
                             "--src", sets["val"], "--heads", heads, "--mask-source", SOURCE,
                             "--head-mask-source", training_source, "--output-suffix", f"head_{variant}"], env)
                folder = r / tag / variant
                flow.command(tag + f"_{variant}_score", [flow.python, "training/lift_head_compare.py", run, "--project", str(p),
                             "--out", str(folder), "--mask-source", SOURCE, "--head-suffix", f"head_{variant}", "--keys", *SCORE_KEYS], env)
                for name in ("s4_comparison.md", "s4_metrics.json"):
                    shutil.copy2(folder / name, target / f"{run.split('/')[1]}_{variant}_{name}")
                head = p / f"root/outputs/{heads}/heads/{training_source}/{run.replace('/', '__')}"
                training_metadata[f"{run}/{variant}"] = dict(json.loads((head / "cv.json").read_text())["meta"],
                                                            heads_sha256=sha(head / "heads.pkl"))
        provenance = json.loads((r / "provenance.json").read_text())
        provenance["center_params"] = {"path": str(center), "sha256": sha(center)}
        if args.secondary:
            provenance["scale_params"] = {name: sha(p / f"runs/s10/secondary/{name}_traincal.json") for name in ("depth", "scale_fusion")}
        write(target / "provenance.json", provenance)
        if "D8" in inputs["source"]:
            for name in ("provenance.json", "environment.freeze.txt", "cpu_import_check.json",
                         "procedural_parity.json", "official_parity.json"):
                shutil.copy2(p / "runs/s10/producer_replay" / name, target / f"producer_replay_{name}")
        write(target / "training_metadata.json", training_metadata)
        body = [f"# {model}: final detector-mask lifting", "",
                ("Final S3 gdino2_sam2 masks, frozen traincal-selected configuration. Both oracle-mask-trained "
                "transfer and detector-mask-trained heads are reported. Detector training matches only official "
                "traincal targets with fixed same-class mask-bbox IoU>=0.3; no GT is used for inference association. "
                "S4's frozen detection scoring retains all 5,767 cars and 2,143 pedestrians in denominators, "
                "including missed detections. Matched medians condition on 4 m matches. All choices use train only. "
                 "D6: head CV conditions on upstream S2/S3 traincal priors and detector calibration, not nested refitting. "
                 f"Mask producer: {inputs['source']}; exact roots and parity provenance are in provenance.json."), ""]
        body += ["## Head-training support", "",
                 "All variants select from the same 150 traincal scenes. Counts below are the objects with a matched target and usable depth; unmatched training detections do not fit the head. Val retains all GT objects.", "",
                 "| source / training masks | tier | supervised scenes | nonempty train clips | training objects | cars | pedestrians | GBT | MLP |",
                 "|---|---|---|---|---|---|---|---|---|"]
        for name, meta in training_metadata.items():
            body.append(f"| {name} | {meta['tier']} | {meta['n_scenes']} | {meta['n_clips']} | {meta['n_objects']} | "
                        f"{meta['n_by_class'].get('car', 0)} | {meta['n_by_class'].get('pedestrian', 0)} | "
                        f"{json.dumps(meta['gbt'], sort_keys=True)} | {json.dumps(meta['mlp'], sort_keys=True)} |")
        body.append("")
        for run in runs:
            for variant in ("oracle", "detector"):
                body += [f"## {run}, head trained with {variant} masks", "",
                         (target / f"{run.split('/')[1]}_{variant}_s4_comparison.md").read_text()]
        (target / "README.md").write_text("\n".join(body))
        readme = w / "docs/results/s10/README.md"
        line = f"[End-to-end {model}{' scale-tier' if args.secondary else ''} heads]({record}/{model}/README.md)"
        if not args.primary_only and line not in readme.read_text():
            with readme.open("a") as f:
                f.write(f"\n{line}: final detector masks; all GT objects in recall denominators.\n")
        flow.publish(str(target.relative_to(w)), f"Report end-to-end {model} lifting on final S3 detections", "\n".join(body))
        (r / f"{model}_primary_transfer.done").write_text("Both training-mask variants published\n")
    if args.primary_only:
        return
    if args.skip_primary:
        assert all((r / f"{model}_primary_transfer.done").exists() for model in models)
        readme = w / "docs/results/s10/README.md"
        for model in models:
            line = f"[End-to-end {model}{' scale-tier' if args.secondary else ''} heads]({record}/{model}/README.md)"
            if line not in readme.read_text():
                with readme.open("a") as f:
                    f.write(f"\n{line}: final S3 masks, all GT denominators.\n")
    flow.status("Final detector-mask transfer and detector-trained heads complete for all configured depth sources")
    (r / "primary_transfer.done").write_text("All primary source transfers published\n")
    if args.secondary:
        sys.path.insert(0, str(w / "geometry"))
        from s2_stats import cell
        target = w / f"docs/results/s10/{record}"
        body = ["# Original E6 variants on final detector masks", "", "Full val: 2,887 clips / 150 scenes. S4 matching, all GT denominators; 1,000 scene draws, seed0. No selection on val.", "",
                "| depth / scale | tier | training masks | class | N GT | R@2 [95%] | matched median BEV m [95%] |",
                "|---|---|---|---|---|---|---|"]
        for model, runs in models.items():
            for run in runs:
                for variant in ("oracle", "detector"):
                    summary = json.loads((target / model / f"{run.split('/')[1]}_{variant}_s4_metrics.json").read_text())
                    for label in ("car", "pedestrian"):
                        row = summary["rows"][run+"/center_head:S4 detection"][label]
                        body.append(f"| {run} | {row['tier']} | {variant} | {label} | {row['n']} | "
                                    f"{cell(row['metrics']['R@2'], True)} | {cell(row['metrics']['median_error'])} |")
        text = "\n".join(body)+"\n\nFull tables, fitted metadata and controls: cut3r/README.md and vggt/README.md. GPU hours0.\n"
        (target / "README.md").write_text(text)
        flow.publish(str(target.relative_to(w)), "Report original E6 detector-mask variants and explicit scale tiers", text)
        (r / "complete.done").write_text("Secondary detector transfers published\n")
        return
    # Report both scene budgets under the same no-S2 recipe; do not attribute a
    # feature-policy change between the full-feature P1 head and the curve to data.
    while not (p / "runs/s10/learning_curve/n700_score.done").exists():
        flow.status("Native end-to-end 150/700-scene curve transfer waits for extended oracle-trained head; no resources held")
        time.sleep(600)
    target = w / "docs/results/s10/detector_transfer/unidepth_curve"
    target.mkdir(parents=True, exist_ok=True)
    val_set = "s10_s3_unidepth_v2_val"
    env = flow.env(val_set, p / "runs/s1/lists/val.json")
    body = ["# Native UniDepth scene-budget heads on final S3 detections", "",
            ("Both heads exclude every fitted S2 input and retain CAN speed. They use the same frozen nested "
             "scene order and independently selected grouped training-CV settings. Only training-scene count "
             "differs in the declared recipe. Final S3 scores/masks and S4 matching are unchanged; all GT "
             "objects remain in recall denominators. Oracle masks supply training supervision only. "
             "S3's detector configuration is calibrated on traincal, and is common to both variants."), ""]
    for n in (150, 700):
        heads = f"s10_curve_unidepth_n{n:03d}"
        suffix = f"head_curve{n}"
        flow.command(f"native_curve{n}_apply", [flow.python, "training/lift_head_apply.py", "unidepth_v2/native",
                     "--src", val_set, "--heads", heads, "--mask-source", SOURCE, "--head-mask-source", "oracle_gt",
                     "--output-suffix", suffix], env)
        folder = r / f"native_curve{n}"
        flow.command(f"native_curve{n}_score", [flow.python, "training/lift_head_compare.py", "unidepth_v2/native",
                     "--project", str(p), "--out", str(folder), "--mask-source", SOURCE, "--head-suffix", suffix,
                     "--keys", "center_head", "center_head_mlp", "center_head_shuffled"], env)
        for name in ("s4_comparison.md", "s4_metrics.json"):
            shutil.copy2(folder / name, target / f"n{n}_{name}")
        body += [f"## {n} selected training scenes", "", (folder / "s4_comparison.md").read_text()]
    (target / "README.md").write_text("\n".join(body))
    with (w / "docs/results/s10/README.md").open("a") as f:
        f.write("\n[Native 150/700-scene heads on final detections](detector_transfer/unidepth_curve/README.md).\n")
    flow.publish(str(target.relative_to(w)), "Report extended native UniDepth heads on final detector masks", "\n".join(body))
    (r / "complete.done").write_text("Primary and extended native transfers published\n")


if __name__ == "__main__":
    main()
