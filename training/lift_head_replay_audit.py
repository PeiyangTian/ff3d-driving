"""Verify every replayed val mask against final S3 arrays when the producer catches up.

SHA256 of compressed NPY entries proves identical array bytes without expanding
large zero-padded mask tensors. Different encodings fall back to exact typed values.
Usage: python training/lift_head_replay_audit.py --project /.../cs543
"""
import argparse
import hashlib
import json
import struct
import time
import zipfile
from pathlib import Path

import numpy as np
from lift_head_workflow import Workflow, now, sha, write

FIELDS = ("masks", "scores", "boxes", "labels", "track_ids")


def fingerprint(path, field):
    with zipfile.ZipFile(path) as archive:
        info = archive.getinfo(field + ".npy")
        assert not info.flag_bits & 1
        stream = archive.fp
        stream.seek(info.header_offset)
        header = stream.read(30)
        assert header[:4] == b"PK\x03\x04"
        name, extra = struct.unpack_from("<HH", header, 26)
        stream.seek(name + extra, 1)
        digest, remaining = hashlib.sha256(), info.compress_size
        while remaining:
            block = stream.read(min(remaining, 1024**2))
            assert block, (path, field, "truncated entry")
            digest.update(block)
            remaining -= len(block)
        return {"sha256": digest.hexdigest(), "bytes": info.file_size, "compression": info.compress_type}


def compare_arrays(a, b, fields=FIELDS):
    result = {}
    for field in fields:
        left, right = fingerprint(a, field), fingerprint(b, field)
        identical = left == right
        if identical:
            exact = True
        else:
            with np.load(a) as x, np.load(b) as y:
                exact = x[field].dtype == y[field].dtype and np.array_equal(x[field], y[field])
        result[field] = {"compressed_identical": identical, "array_exact": bool(exact), "source": left, "replay": right}
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    ap.add_argument("--shard", type=int, choices=range(4))
    args = ap.parse_args()
    flow = Workflow(args.project, "producer_replay_audit")
    p, r = flow.p, flow.r
    clips_path = p / "runs/s1/lists/val.json"
    clips = json.loads(clips_path.read_text())
    assert len(clips) == 2887 and len({c["scene"] for c in clips}) == 150
    source = p / "root/outputs/val/masks/gdino2_sam2"
    replay = p / "root/outputs/s10_s3_recipe_val/masks/gdino2_sam2"
    if args.shard is not None:
        records = []
        for clip in clips[args.shard::4]:
            name = clip["clip_id"] + ".npz"
            records.append({"clip": clip["clip_id"], "fields": compare_arrays(source / name, replay / name)})
        write(r / f"val_shard_{args.shard}.json", records)
        assert all(v["array_exact"] for rec in records for v in rec["fields"].values()), "D8 final producer mismatch"
        return
    if (r / "complete.done").exists():
        return
    while not (p / "runs/s10/producer_replay/complete.done").exists():
        flow.status("Full-val replay audit waits for the input replay controller; no resources held")
        time.sleep(600)
    used = (p / "runs/s10/producer_replay/ready.json").exists()
    summary = {"time": now(), "replay_ready": used, "clip_sha256": sha(clips_path), "GPU_hours": 0}
    if used:
        while any(not (source / f"{c['clip_id']}.npz").exists() for c in clips):
            flow.status("Full-val exact replay audit waits for complete official S3 val masks; no resources held")
            time.sleep(600)
        env = flow.env("s10_s3_recipe_val", clips_path)
        jobs = [([flow.python, "training/lift_head_replay_audit.py", "--project", str(p), "--shard", str(i)], env) for i in range(4)]
        try:
            flow.command("full_val_parity", [], env, parallel=jobs)
        except Exception as error:
            write(r / "FAILED.json", {"time": now(), "error": str(error)})
            with (p / "runs/s10/BLOCKED.md").open("a") as block:
                block.write(f"\nD8 full-val producer parity failed at {now()}: {error}. Do not declare E6 complete; inspect replay audit before retaining affected detector tables.\n")
            raise
        records = [rec for i in range(4) for rec in json.loads((r / f"val_shard_{i}.json").read_text())]
        assert len(records) == len({rec["clip"] for rec in records}) == 2887
        summary.update(clips_checked=2887, arrays_checked=len(records)*len(FIELDS),
            exact_arrays=sum(v["array_exact"] for rec in records for v in rec["fields"].values()),
            equal_compressed_entries=sum(v["compressed_identical"] for rec in records for v in rec["fields"].values()),
            fields=list(FIELDS), shard_sha256={f"val_shard_{i}.json": sha(r / f"val_shard_{i}.json") for i in range(4)})
        assert summary["exact_arrays"] == summary["arrays_checked"]
    target = flow.w / "docs/results/s10/provenance/s3_replay_full_val_parity.json"
    write(target, summary)
    body = (f"D8 final producer-array audit: {json.dumps(summary, indent=1)}\n"
            "This is an input-integrity check, not an accuracy estimate or a model choice. No fitting; GPU hours0. "
            "Full array-entry fingerprints are in runs/s10/producer_replay_audit.\n")
    flow.publish("docs/results/s10/provenance", "Audit frozen S3 replay against final producer arrays on full val", body)
    (r / "complete.done").write_text(now())


if __name__ == "__main__":
    main()
