"""Deadline M drivers: present threshold, then H's frozen threshold; read-only masks."""

import argparse
import json
import os
import subprocess
import sys
import time
import traceback
from pathlib import Path

import lift_head_metric3d as m
from lift_head_workflow import cpu_slot, lock

P, O, W, D = m.P, m.O, m.W, m.D
R9 = P / "runs/s10/budget_9"
R10 = P / "runs/s10/budget_10"
STAGE = "setup"
SHARDS = 16


def feature_set(split, tag):
    # Preserve the finished four-shard present training set without mixing shard counts.
    if split == "train" and tag == "present":
        return "s10_m_present_train"
    return f"s10_m16_{tag}_{split}"


def configure(mode):
    r = R9 if mode == "fast" else R10
    r.mkdir(parents=True, exist_ok=True)
    m.configure()
    m.R = m.scaled.R = r
    m.scaled.feature_set = feature_set
    return r


def wait_file(path, hours=12):
    deadline = time.monotonic() + hours * 3600
    while not path.exists():
        if time.monotonic() >= deadline:
            raise TimeoutError(f"Waited {hours} h for {path}")
        time.sleep(300)


def parallel_phase(r, split, tag, kind, argv, env):
    marker = r / f"parallel16_{split}_{tag}_{kind}.done"
    if marker.exists():
        return
    # One M group of 16 at a time, while the unchanged H driver may run alongside.
    with lock(P / "runs/s10/metric3d_16workers.lock"):
        children, logs = [], []
        try:
            for shard in range(SHARDS):
                worker_env = dict(
                    env,
                    FF3D_SHARDS=str(SHARDS),
                    FF3D_SHARD=str(shard),
                    OMP_NUM_THREADS="1",
                    OPENBLAS_NUM_THREADS="1",
                    MKL_NUM_THREADS="1",
                    OPENCV_FOR_THREADS_NUM="1",
                )
                log = (r / f"{split}_{tag}_{kind}_{shard:02d}.log").open("a")
                logs.append(log)
                children.append(
                    subprocess.Popen(
                        argv,
                        cwd=W,
                        env=worker_env,
                        stdout=log,
                        stderr=subprocess.STDOUT,
                    )
                )
            codes = [child.wait() for child in children]
            if any(codes):
                raise RuntimeError(
                    f"{split}/{tag}/{kind}: worker return codes {codes}; see {r}"
                )
            marker.write_text(time.strftime("%Y-%m-%dT%H:%M:%S%z") + "\n")
        finally:
            for child in children:
                if child.poll() is None:
                    child.terminate()
            for log in logs:
                log.close()


def detector_features(r, split, tag):
    source = m.scaled.SOURCE
    # H's lift marker implies every corresponding mask subset has been written.
    hmarker = P / f"runs/s10/budget_8/{split}_{tag}_lift.done"
    wait_file(hmarker)
    masks = O / f"s10_h_{tag}_{split}/masks/{source}"
    assert masks.is_dir(), f"H mask subset directory absent: {masks}"
    output = feature_set(split, tag)
    root = O / output
    flow = m.fair.NoPullWorkflow(P, r.name)
    flow.link(O / f"s10_m_oracle_{split}/recon", root / "recon")
    flow.link(masks, root / f"masks/{source}")
    clips = R9 / f"{split}.json"
    env = flow.env(output, clips)
    python = flow.python
    parallel_phase(
        r,
        split,
        tag,
        "lift",
        [python, "geometry/lift.py", m.MODEL, "native", source],
        env,
    )
    args = [
        python,
        "training/lift_head_features.py",
        m.RUN,
        "--src",
        output,
        "--mask-source",
        source,
        "--match-detector" if split == "train" else "--inference-only",
    ]
    parallel_phase(r, split, tag, "features", args, env)


def choice_present():
    cv = json.loads((R9 / "cv_present.json").read_text())
    assert (R9 / "model_700_present.pkl").exists()
    value = dict(
        threshold="present",
        radius=cv["best"]["radius"],
        rule="Present box threshold fixed by planner; duplicate radius from completed scene-grouped joint OOF AP at 2 m, probability score fixed from G.",
        fixed_at=time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    )
    m.put(R9 / "M_FAST_CHOICE_BEFORE_VAL.json", value)
    m.put(R9 / "CHOICE_BEFORE_VAL.json", value)
    return value


def fit(r, tag):
    for n in (150, 700):
        destination = r / f"model_{n}_{tag}.pkl"
        if not destination.exists():
            with cpu_slot(P):
                m.scaled.full_fit(m.scaled.template("train", tag, n), destination)


def apply(r, tag, radius):
    for n in (150, 700):
        destination = r / f"val_{n}_{tag}.pkl"
        if destination.exists():
            continue
        with cpu_slot(P):
            bundle = m.read(r / f"model_{n}_{tag}.pkl")
            data = m.scaled.placed(m.scaled.template("val", tag), bundle["local"])
            probability = m.confidence.probability(bundle["classifier"], data["X"])
            m.dump(destination, m.confidence.evaluate(data, probability, radius))


def oracle_section():
    b = m.read(R9 / "B1.pkl")
    body = "\n## B1. Scene-budget curve and strict camera-only variants\n\n"
    body += (
        "Nested 150/300/700 official train scenes match the UniDepth learning curve. "
        "Same four GBT settings, five scene-grouped training folds, pooled median BEV error; S2-fitted inputs excluded. "
        "CAN variants use wheel speed; strict camera-only variants also exclude CAN. Native scale, LiDAR-free inference. "
        "Each frozen fit was evaluated once on full val; paired 1000-scene draws, seed 0.\n\n"
    )
    body += m.md_table(
        [
            "method",
            "class",
            "range",
            "N GT",
            "finite N",
            "R@0.5",
            "R@1",
            "R@2",
            "R@4",
            "median m",
            "missing share",
        ],
        m.metric_rows(b["summary"]),
    )
    body += "\n\n" + m.md_table(
        [
            "Metric3D",
            "UniDepth",
            "class",
            "range",
            "N",
            "delta R@2 [95%]",
            "both",
            "M only",
            "U only",
            "neither",
        ],
        [
            [
                v["a"],
                v["b"],
                v["label"],
                v["range"],
                v["n"],
                m.cell(v["delta"], True),
                *v["counts"],
            ]
            for v in b["paired"]
        ],
    )
    m.put(D / "M_curve.json", dict(summary=b["summary"], paired=b["paired"]))
    return body


def report_fast():
    with lock(P / "runs/s10/metric3d_report.lock"), cpu_slot(P):
        m.render_a()
        body = m.TABLE.read_text().replace(
            "Stage A complete; extended training and detector-mask stages are pending.",
            "Stage A, B1 and M-fast B2 at the present threshold are complete. The H-threshold follow-up is a separate fixed comparison.",
        )
        body += oracle_section() + "\n\n"
        body += m.detection_report().replace(
            "## B2. Detector masks, lifting head and learned confidence",
            "## B2 M-fast. Present box threshold",
        )
        body += (
            "\nMask reuse: all new M val masks are directory links to H's present-threshold subsets; "
            "no masks or depth were rewritten. Sixteen single-threaded workers generated only missing Metric3D lifts/features. "
            "The completed present-threshold training features, CV and 700-scene model were preserved.\n"
        )
        m.TABLE.write_text(body)
        readme = W / "docs/results/s10/README.md"
        label = "[Metric3D v2 full recipe](budget/M_metric3d_backbone.md)"
        if label not in readme.read_text():
            with readme.open("a") as stream:
                stream.write("\n" + label + ".\n")


def report_threshold(tag):
    wait_file(P / "gates/s10_done_9")
    with lock(P / "runs/s10/metric3d_report.lock"), cpu_slot(P):
        if tag == "present":
            section = "\n## M-threshold follow-up: H selected the present threshold\n\nH's frozen threshold is present; M-fast above already supplies this row. No fit or val prediction was repeated.\n"
        else:
            section = m.detection_report(prefix="M_H_threshold").replace(
                "## B2. Detector masks, lifting head and learned confidence",
                f"## B2 M-threshold. H-frozen box threshold {tag}",
            )
            section = (
                "\n"
                + section
                + "\nMasks are read-only links to H's chosen-threshold subsets; no subsets were rewritten. H chose the threshold on training scenes; M chose its duplicate radius on scene-grouped training OOF AP only. This section is a fixed follow-up, with no comparison selected on val.\n"
            )
        with m.TABLE.open("a") as stream:
            stream.write(section)


def finish(number, detail):
    with (P / "runs/s10/STATUS.md").open("a") as stream:
        stream.write(f"\n- {time.strftime('%Y-%m-%dT%H:%M:%S%z')} Finished {detail}.\n")
    m.put(
        P / f"gates/s10_done_{number}",
        dict(
            table=str(m.TABLE),
            finished=time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            detail=detail,
        ),
    )


def main(mode):
    global STAGE
    r = configure(mode)
    if mode == "fast":
        STAGE = "preserved_present_choice"
        assert (R9 / "A.pkl").exists() and (R9 / "B1.pkl").exists()
        choice = choice_present()
        STAGE = "fit_present"
        fit(r, "present")
        STAGE = "present_val_features_16"
        detector_features(r, "val", "present")
        STAGE = "present_val"
        apply(r, "present", choice["radius"])
        STAGE = "present_report"
        report_fast()
        finish(9, "M-fast present-threshold tables, B1 and PR figure")
    else:
        STAGE = "wait_H_frozen_choice"
        hpath = P / "runs/s10/budget_8/CHOICE_BEFORE_VAL.json"
        wait_file(hpath, 12)
        hchoice = json.loads(hpath.read_text())
        tag = hchoice["threshold"]
        m.put(
            r / "H_THRESHOLD_FROZEN.json",
            dict(
                threshold=tag,
                H_choice=hchoice,
                read_at=time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            ),
        )
        if tag != "present":
            STAGE = f"{tag}_train_features_16"
            detector_features(r, "train", tag)
            STAGE = f"{tag}_train_radius"
            with cpu_slot(P):
                m.scaled.cv700(tag)
            cv = json.loads((r / f"cv_{tag}.json").read_text())
            choice = dict(
                threshold=tag,
                radius=cv["best"]["radius"],
                rule="Threshold fixed by H's frozen train-only choice; M radius from joint scene-grouped OOF AP at 2 m; probability fixed from G.",
                fixed_at=time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            )
            m.put(r / "CHOICE_BEFORE_VAL.json", choice)
            STAGE = f"{tag}_fit"
            fit(r, tag)
            STAGE = f"{tag}_val_features_16"
            detector_features(r, "val", tag)
            STAGE = f"{tag}_val"
            apply(r, tag, choice["radius"])
        STAGE = "threshold_report"
        report_threshold(tag)
        finish(10, f"M-threshold fixed H-threshold {tag} follow-up")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("fast", "threshold"))
    args = parser.parse_args()
    failure = "FAILED_9c" if args.mode == "fast" else "FAILED_10"
    try:
        main(args.mode)
    except Exception as exc:
        m.put(
            P / "runs/s10" / failure,
            dict(
                step=STAGE,
                error=str(exc),
                traceback=traceback.format_exc(),
                time=time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            ),
        )
        raise
