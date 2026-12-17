"""Render S7 held-out training curves and exact dataset/runtime accounting, without reading val metrics.
Usage: python training/s7_curves.py --runs /path/runs/s7 --out docs/results/s7
Legacy smoke runs belong in a separate --out directory and never enter the scientific curves.
"""
import argparse
import json
from datetime import datetime
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt

matplotlib.use("Agg")


def records(path):
    return [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--runs", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 2, figsize=(11, 8), constrained_layout=True)
    summary = {}
    for name in ("ft_metric", "ft_shape"):
        run = args.runs / name
        ev = {r["step"]: r for r in records(run / "eval.jsonl")}
        ev = [ev[k] for k in sorted(ev)]
        train = {r["step"]: r for r in records(run / "train_log.jsonl") if "loss" in r}
        train = [train[k] for k in sorted(train)]
        if train:
            axes[0, 0].plot([r["step"] for r in train], [r["loss_ema"] for r in train], label=name)
        for mode, ax in (("raw", axes[0, 1]), ("aligned", axes[1, 0])):
            if mode == "raw" and name == "ft_shape":
                continue  # its native VGGT units are not metric and cannot be compared on this axis
            if ev:
                ax.plot([r["step"] for r in ev], [r["metrics"][f"{mode}/all/abs_rel"] for r in ev],
                        marker=".", label=name)
        if ev:
            axes[1, 1].plot([r["step"] for r in ev], [r["metrics"]["aligned/all/ratio_30-50"] for r in ev],
                            marker=".", label=name)
        item = {}
        for key in ("manifest", "exposure"):
            path = run / f"{key}.json"
            if path.exists():
                data = json.loads(path.read_text())
                item[key] = ({k: data[k] for k in ("revision", "dirty", "base_sha256", "train", "heldout")}
                             if key == "manifest" else data)
        attempts = records(run / "attempts.jsonl")
        started = [r for r in attempts if r["event"] == "start"]
        ended = [r for r in attempts if r["event"] == "end"]
        updates = records(run / "updates.jsonl")
        unique_updates = {r["step"] for r in updates}
        first_start = started[0]["time"] if started else None
        last_end = ended[-1]["time"] if ended and started and ended[-1]["start"] == started[-1]["time"] else None
        item.update(process_wall_seconds=sum(r["elapsed_seconds"] for r in ended),
                    allocated_gpu_hours=sum(r["allocated_gpu_hours"] for r in ended),
                    first_attempt_start=first_start, last_attempt_end=last_end,
                    calendar_elapsed_seconds=(datetime.fromisoformat(last_end) - datetime.fromisoformat(first_start)).total_seconds()
                    if first_start and last_end else None,
                    completed_optimizer_updates_including_replay=len(updates),
                    replayed_optimizer_updates=len(updates) - len(unique_updates),
                    image_presentations_including_replay=sum(r["batch"] * r["n_frames"] for r in updates),
                    clip_presentations_including_replay=sum(r["batch"] for r in updates),
                    n_attempts=sum(r["event"] == "start" for r in attempts),
                    n_finished_attempts=len(ended), last_heldout=ev[-1] if ev else None)
        summary[name] = item
    for ax, title in zip(axes.flat, ("Training log-depth L1 (EMA)", "Held-out raw AbsRel (metric model)",
                                     "Held-out median-aligned AbsRel", "Held-out aligned ratio, 30–50 m")):
        ax.set(title=title, xlabel="Optimizer step")
        ax.grid(alpha=0.2)
        if ax.lines:
            ax.legend()
    axes[1, 1].axhline(1, color="grey", linestyle="--", linewidth=1)
    fig.suptitle("S7: model selection uses 30 official train scenes; val is excluded")
    fig.savefig(args.out / "training_curves.png", dpi=160)
    plt.close(fig)
    (args.out / "training_accounting.json").write_text(json.dumps(summary, indent=1) + "\n")


if __name__ == "__main__":
    main()
