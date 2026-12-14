"""Close E6 only after every requested follow-up publishes; consolidate measured results and GPU costs."""
import argparse
import json
import sys
import time
from pathlib import Path

from lift_head_priority import MODELS
from lift_head_workflow import Workflow, now, write


def read(path):
    return json.loads(path.read_text())


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    args = ap.parse_args()
    flow = Workflow(args.project, "completion")
    p, w, r = flow.p, flow.w, flow.r
    if (r / "complete.done").exists():
        return
    required = [p / f"runs/s10/{name}/complete.done" for name in
                ("primary_summary", "learning_curve", "learning_curves_more", "detector_transfer", "source_matrix", "secondary",
                 "controls_audit", "producer_replay", "producer_replay_audit", "deployment_probe", "source_matrix_all", "detector_transfer_secondary")]
    required += [p / "runs/s10/extended/inference_complete.json"]
    while True:
        pending = [str(f.relative_to(p / "runs/s10")) for f in required if not f.exists()]
        if not pending:
            break
        flow.status(f"E6 completion pending: {pending}; no resources held by this monitor")
        time.sleep(600)
    flow.sync()
    env = flow.env("s10_p1_unidepth_v2_val", p / "runs/s1/lists/val.json")
    flow.command("final_lint", [str(w / ".venv/bin/ruff"), "check", *[str(f.relative_to(w)) for f in
                 sorted((w / "training").glob("lift_head*.py"))], "geometry/lift_head.py",
                 *[str(f.relative_to(w)) for f in sorted((w / "tests").glob("test_lift_head*.py"))]], env)
    for test in ("test_eval.py", "test_lift.py", "test_lift_head.py", "test_lift_head_transfer.py", "test_lift_head_replay.py"):
        flow.command(test.removesuffix(".py"), [flow.python, f"tests/{test}"], env)
    sys.path.insert(0, str(w / "geometry"))
    from s2_stats import cell
    extended = p / "runs/s10/extended"
    attempts = {str(f): read(f) for folder in ("batches", "smoke_batches", "parity_batches")
                for f in sorted((extended / folder).glob("*/process*.json"))}
    replay = p / "runs/s10/producer_replay"
    attempts.update({str(f): read(f) for f in sorted((replay / "batches").glob("*/process*.json"))})
    gpu = {"definition": "GPU process-wall time including startup and I/O; not utilization hours",
           "head_training_gpu_hours": 0,
           "full_training_input_gpu_process_wall_hours": sum(v["gpu_process_wall_hours"] for k, v in attempts.items() if "/extended/batches/" in k),
           "full_val_replay_gpu_process_wall_hours": sum(v["gpu_process_wall_hours"] for k, v in attempts.items() if "/producer_replay/batches/val_" in k),
           "smoke_parity_gpu_process_wall_hours": sum(v["gpu_process_wall_hours"] for k, v in attempts.items()
               if "/extended/batches/" not in k and "/producer_replay/batches/val_" not in k),
           "attempts": attempts}
    gpu["total_gpu_process_wall_hours"] = sum(v["gpu_process_wall_hours"] for v in attempts.values())
    groups = {str(f): read(f) for f in (replay / "batches").glob("*/device_group*.json")}
    gpu["replay_device_groups"] = groups
    gpu["replay_gpu_device_wall_hours"] = sum(v["gpu_device_wall_hours"] for v in groups.values())
    gpu["total_gpu_device_wall_hours"] = sum(v["gpu_process_wall_hours"] for k, v in attempts.items()
                                             if "/extended/" in k) + gpu["replay_gpu_device_wall_hours"]
    peaks = [read(f) for folder in ("batches", "smoke_batches", "parity_batches")
             for f in (extended / folder).glob("*/gpu_record*.json")]
    peaks += [read(f) for f in (replay / "batches").glob("*/gpu_record*.json")]
    gpu["max_torch_allocated_decimal_gb"] = max(v["max_allocated_gb"] for v in peaks)
    gpu["max_torch_reserved_decimal_gb"] = max(v["max_reserved_gb"] for v in peaks)
    write(w / "docs/results/s10/gpu_usage.json", gpu)
    md = ["# E6 completed results", "",
          ("All requested primary sources, learning curves, detector-mask transfers, feature ablations, controls "
           "and source matrices are published. Official val: 2,887 clips / 150 scenes, 5,767 cars and 2,143 "
           "pedestrians. All fitting/selection uses official training scenes. The tables below call S4's frozen "
           "score-ordered matching independently at each threshold; every eligible GT object stays in the recall "
           "denominator. Medians condition on 4 m matches. Intervals use 1,000 paired val-scene draws, seed 0. "
           "LiDAR-free heads use CAN speed; detector references use camera/calibration inputs."), "",
          "## Native UniDepth on final detector masks", "",
          ("Final S3 gdino2_sam2 masks and scores are fixed across these head variants. Oracle masks are used "
           "only during the indicated head training. Both pure 150/700-scene curve heads exclude all fitted S2 "
           "inputs. This keeps their feature policy constant when increasing data. Each curve conditions on "
           "one frozen nested training order; its val intervals do not measure variation over training subsets."), "",
          "| method / head training | tier | selected train scenes | class | N GT | R@2 [95%] | matched median BEV m [95%] |",
          "|---|---|---|---|---|---|---|"]
    native = read(p / "runs/s10/detector_transfer/native_curve700/s4_metrics.json")
    for model in ("pgd", "fcos3d"):
        for label in ("car", "pedestrian"):
            row = native["rows"][f"{model}:S4 detection"][label]
            md.append(f"| {model} | lidar_free | 700 | {label} | {row['n']} | {cell(row['metrics']['R@2'], True)} | "
                      f"{cell(row['metrics']['median_error'])} |")
    variants = [("oracle masks, full features", 150, p / "runs/s10/detector_transfer/unidepth_v2_native/oracle/s4_metrics.json"),
                ("detector masks, full features", 150, p / "runs/s10/detector_transfer/unidepth_v2_native/detector/s4_metrics.json"),
                *[("oracle masks, no S2", n, p / f"runs/s10/detector_transfer/native_curve{n}/s4_metrics.json") for n in (150, 700)]]
    end_to_end = {}
    for name, scenes, path in variants:
        result = read(path)
        end_to_end[f"{name}/{scenes}"] = result
        for label in ("car", "pedestrian"):
            row = result["rows"]["unidepth_v2/native/center_head:S4 detection"][label]
            md.append(f"| GBT: {name} | {row['tier']} | {scenes} | {label} | {row['n']} | "
                      f"{cell(row['metrics']['R@2'], True)} | {cell(row['metrics']['median_error'])} |")
    md += ["", ("GBT is the predeclared primary head; MLPs, shuffled targets, fitted rules and paired differences "
                "against both trained detectors are retained in the full tables. No model is chosen from val. "
                "Training scenes count supervised head exposure; the frozen depth/segmentation models have "
                "their own pretraining, and detector image exposure differs."), "",
           "## Tables, figures and reproducibility", "",
           "- [Primary oracle-mask results and controls](primary_tables.md), [numerical summaries and input audit](primary_metrics.json).",
          "- [Shuffled-target expectation audit](controls/README.md): the fixed-push inequality fails for VGGT cars; paired head-minus-shuffle intervals are retained.",
           "- [Native UniDepth 10/30/75/150/300/700-scene curve](learning_curve/README.md) and [figure](learning_curve/learning_curve.png).",
           "- [Native 150/700-scene heads on final detections](detector_transfer/unidepth_curve/README.md).",
           "- [Train-source by test-source matrices](source_matrix/tables.md), both classes and three feature policies.",
          "- [Combined eleven-source matrices including CUT3R and all scale tiers](source_matrix_all/tables.md), frozen traincal fits only.",
           "- [Original CUT3R and train-selected free/odometry scale variants](secondary/tables.md), [S4 comparison](secondary/s4_comparison.md)."]
    md += ["- [Original CUT3R and extra scale tiers on final detector masks](detector_transfer_secondary/README.md)."]
    for model, runs in MODELS.items():
        md += [(f"- {model}: [primary tables](priority/{model}/tables.md), [final detector-mask heads](detector_transfer/{model}/README.md), "
                f"[importance](priority/{model}/importance.png), [calibration](priority/{model}/calibration.png).")]
        for run in runs:
            if run != "unidepth_v2/native":
                md += [f"- [{run} 10/30/75/150-scene curve](learning_curves/{run.replace('/', '_')}/README.md)."]
    md += ["", "All plots also have PDF versions. [Frozen checkpoint/environment/split provenance](provenance/README.md).", "",
           "[Full-val replay versus final S3 array audit](provenance/s3_replay_full_val_parity.json), including whether replay was needed.", "",
           ("D1: sklearn histogram GBT. D2: legacy mini exceptions are smoke only. D3: real reports use complete "
            "cohorts. D4: strict depth-shape ablations remove indirect S2 cues. D5: real targets use exact ego-BEV "
            "projection at anchor height, closing the mini residual. D6: head CV conditions on upstream training "
            "calibration rather than nesting it. D7: complete per-model cache audits can precede aggregate gates. "
            "D8: a private replay of the identical frozen S3 detector recipe may supply val masks after exact "
            "producer parity; each transfer's provenance identifies whether it used this path. "
            "Oracle-mask reports remain conditional diagnostics; final detector-mask rows include missed detections."), "",
           (f"Head training used 0 GPU-hours. All new input inference used {gpu['total_gpu_device_wall_hours']:.9f} "
            f"GPU device-wall hours including startup/I/O. Extra training-input inference used "
            f"{gpu['full_training_input_gpu_process_wall_hours']:.9f} GPU process-wall hours; procedural smoke/parity "
            f"used {gpu['smoke_parity_gpu_process_wall_hours']:.9f}; frozen-recipe val replay used "
            f"{gpu['full_val_replay_gpu_process_wall_hours']:.9f}. Replay's single shared GPU claim used "
            f"{gpu['replay_gpu_device_wall_hours']:.9f} device-wall hours; summed process time can count overlapping "
            "workers twice. [Every measured attempt](gpu_usage.json), "
            f"including failures, is retained. Peak Torch reservation: {gpu['max_torch_reserved_decimal_gb']:.6f} decimal GB. "
            "Extension inference had a 12 GB allocator cap; each of up to two replay workers had a 5 GB cap. "
            "Both phases stayed within a 15 GB total share. Reused S1/S5 cache inference is excluded from S10's new cost."), ""]
    old = (w / "docs/results/s10/README.md").read_text()
    primary = old.replace("Learning curves, extended train inference, final detector-mask heads and source matrices continue independently. Their published results are linked here as they finish.",
                          "Follow-up experiments are complete; see README.md for the current overview.")
    if not (w / "docs/results/s10/primary_tables.md").exists():
        (w / "docs/results/s10/primary_tables.md").write_text(primary)
    body = "\n".join(md)
    (w / "docs/results/s10/README.md").write_text(body)
    write(w / "docs/results/s10/completion.json", {"time": now(), "required_outputs": [str(f) for f in required],
          "native_end_to_end": end_to_end, "gpu": {k:v for k,v in gpu.items() if k != "attempts"}, "seed": 543})
    (p / "gpu/s10.txt").write_text(f"S10 RELEASED; all requested E6 inference and CPU heads complete; {now()}\n")
    (p / "runs/s10/README.md").write_text(body + "\nReproduction commands: COMMANDS.md. Timeline: STATUS.md.\n")
    flow.publish("docs/results/s10", "Complete E6 primary, data-scaling and end-to-end experiments", body +
                 "\nDone: every requested item. Not run: optional point-network head. Shared files: "
                 "docs/interfaces.md additive contracts; geometry/lift.py one-line non-target zero-prior fallback "
                 "identical to S3 71a1e0f. Branch s/s10, no GitHub push. GPU share released.\n")
    (r / "complete.done").write_text(now())
    flow.status("E6 all requested experiments complete; final hand-back and integrator request published")


if __name__ == "__main__":
    main()
