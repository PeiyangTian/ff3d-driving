"""Two-class input adapter for the unchanged frozen S4 evaluator.

S4 indexes each requested key before it filters unsupported detection classes.
Other S3 classes remain available during feature extraction; only this scoring
view removes them. Scores, target-class ordering and coordinates are preserved.
"""
import hashlib
import json
from collections import Counter
from pathlib import Path

from lift_head_workflow import write


def target_objects(objects, classes, keys):
    kept = []
    dropped = Counter()
    for obj in objects:
        if obj["label"] not in classes:
            dropped[obj["label"]] += 1
            continue
        # A missing target estimate must be handled explicitly, never hidden by
        # dropping a target-class detection together with unsupported classes.
        missing = [key for key in keys if key not in obj]
        assert not missing, (obj["label"], obj.get("track_id"), missing)
        kept.append(obj)
    return kept, dropped


def prepare(output, source, run, clips, classes, keys, manifest_path):
    output = Path(output)
    folder = output / "lifted/s10_s4_detector" / run
    folder.mkdir(parents=True, exist_ok=True)
    manifest_path = Path(manifest_path)
    record = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    previous = record.get("files", {}) if record.get("classes") == sorted(classes) else {}
    files, dropped, kept = {}, Counter(), Counter()
    for clip in clips:
        name = clip["clip_id"] + ".json"
        raw = (output / "lifted" / source / run / name).read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        data = json.loads(raw)
        objects, removed = target_objects(data["objects"], classes, keys)
        dropped.update(removed)
        kept.update(o["label"] for o in objects)
        dest = folder / name
        if previous.get(name) != digest or not dest.exists():
            data["objects"] = objects
            write(dest, data)
        files[name] = digest
    result = {"source": source, "view": "s10_s4_detector", "classes": sorted(classes), "keys": list(keys),
              "clips": len(clips), "kept_by_class": dict(kept), "excluded_by_class": dict(dropped),
              "policy": "Only unsupported prediction classes are removed after feature extraction. Target scores/order/coordinates and all GT rows are unchanged.",
              "files": files}
    write(manifest_path, result)
    return {k: v for k, v in result.items() if k != "files"} | {
        "manifest": str(manifest_path), "manifest_sha256": hashlib.sha256(manifest_path.read_bytes()).hexdigest()}
