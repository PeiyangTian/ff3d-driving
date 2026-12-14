"""Finish only KITTI after run 1's blocked raw.githubusercontent.com split fetch.

Uses the unchanged run-1 source heads and configuration. No nuScenes rerun,
source refit, target choice, or status polling. Split bytes are transported from
the control plane at the exact original URLs and checked against recorded hashes.
"""
import json
import pickle
import subprocess
import time
import traceback

import g1_generalization as g


def publish(completed, differences):
    previous = (g.DOC / "README.md").read_text()
    text = previous.split("# CAM_FRONT_reference", 1)[0]
    text += ("D6: run 1 finished both transfer cameras but GitHub reset the KITTI split connection; "
             "run 2 transports the exact upstream split bytes via Windows, verifies SHA-256, and "
             "reuses all run-1 heads/settings. Original run records remain preserved.\n\n")
    record = json.loads((g.RUN / "kitti_data.json").read_text())
    text += f"KITTI bootstrap unit: {record['bootstrap']['unit']}; split URLs/hashes: `runs/g1/kitti_data.json`.\n\n"
    for target in completed:
        text += (g.DOC / f"{target}.md").read_text() + "\n"
        text += (f"[By range]({target}_range.md), [truth controls]({target}_truth.md), "
                 f"[miss decomposition]({target}_misses.md).\n\n")
    text += "## Three-sentence findings\n\n"
    for target in ("KITTI", "CAM_BACK", "CAM_FRONT_LEFT"):
        rows = [r for r in differences[target] if r[0] == "M3 minus M2" and r[1] != "overall"]
        data = json.loads((g.RUN / f"tables/{target}.json").read_text())
        a = next(r for r in data["anatomy"] if r[0] == "M2" and r[1] == "overall")
        repeats = "yes" if a[7] + a[9] == a[5] - a[6] else "no"
        text += (f"{target} M3−M2 R@2 transfer costs (points, 95% interval) are "
                 + "; ".join(f"{r[1]} {r[-1]}" for r in rows)
                 + f", with {a[7]+a[9]} of {a[5]} M2 misses rescued by true range and {a[6]} missing inputs "
                 + f"(all finite misses explained by range: {repeats}). ")
    text += ("\n\nIntervals condition on fitted heads; camera-plane scoring and visibility mapping "
             "are documented deviations. All inference is LiDAR-free; no target validation selects anything. "
             "Run provenance and object rows: `$P/runs/g1/`; features/masks: `$P/root/outputs/g1_1/`.\n")
    (g.DOC / "README.md").write_text(text)
    (g.RUN / "README.md").write_text(text)


def main():
    start = time.monotonic()
    run = g.RUN / "continuation_2"
    run.mkdir(parents=True, exist_ok=True)
    previous = json.loads((g.RUN / "final.json").read_text())
    assert previous["completed"] == ["CAM_FRONT_reference", "CAM_BACK", "CAM_FRONT_LEFT"]
    assert set(previous["failures"]) == {"KITTI"}
    heads = {"M2": pickle.loads((g.RUN / "heads/M2_traincal150.pkl").read_bytes())}
    path700 = g.RUN / "heads/M2_train700.pkl"
    if path700.exists():
        heads["M2_700"] = pickle.loads(path700.read_bytes())
    g.put(run / "manifest.json", {
        "revision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=g.W, text=True).strip(),
        "dirty": subprocess.check_output(["git", "status", "--porcelain"], cwd=g.W, text=True),
        "original_manifest_sha256": g.sha(g.RUN / "manifest.json"),
        "original_final_sha256": g.sha(g.RUN / "final.json"),
        "source_heads": {str(p): g.sha(p) for p in (g.RUN / "heads").glob("M2*.pkl")},
        "source_parameters_sha256": g.sha(g.RUN / "source_cv.json"),
        "configuration": "unchanged run 1; KITTI only; 12 GB GPU allocation cap; seeds 543/0",
        "command": "bash scripts/g1_run_2.sh"})
    model = None
    try:
        root = g.R / "shared/data/kitti_object"
        expected = {"train": "b6417a1d9b18c8fdb085128e633d28ff321b7674a6d1b3841b8f43d865b281cb",
                    "val": "657ac4bcc1e156e5b106a4ca18e1f88e012787ea1d2b5d0adeea97fee903fa86"}
        assert all(g.sha(root / f"ImageSets/{k}.txt") == v for k, v in expected.items())
        root, splits, drives = g.prepare_kitti()
        model = g.Inference()
        tr, _, _ = g.collect(model, g.kitti_items(root, splits["train"], drives), "KITTI", "train")
        va, images, units = g.collect(model, g.kitti_items(root, splits["val"], drives), "KITTI", "val")
        params = json.loads((g.RUN / "source_cv.json").read_text())["chosen"]
        target_head = g.fit(tr, "M3_KITTI", params)
        differences = previous["paired_differences"]
        differences["KITTI"] = g.report("KITTI", va, images, units, heads, target_head)
        completed = previous["completed"] + ["KITTI"]
        publish(completed, differences)
        g.put(g.RUN / "final_2.json", {"completed": completed, "failures": {},
              "paired_differences": differences, "continuation_elapsed_seconds": time.monotonic()-start,
              "continuation_inference_GPU_hours": model.seconds/3600,
              "total_inference_GPU_hours": previous["inference_GPU_hours"]+model.seconds/3600})
        g.event("Run 2 completed KITTI; all G1 targets finished")
    except Exception:
        g.put(g.RUN / "final_2.json", {"completed": previous["completed"],
              "failures": {"KITTI": traceback.format_exc()}, "elapsed_seconds": time.monotonic()-start,
              "inference_GPU_hours": model.seconds/3600 if model else 0})
        raise


if __name__ == "__main__":
    main()
