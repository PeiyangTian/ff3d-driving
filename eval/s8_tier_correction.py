"""Correct the debias pose tier in existing S8 reports, with a source/numeric equivalence proof.

Usage: .venv/bin/python eval/s8_tier_correction.py --project /.../cs543
Run only between experiment phases. Original output reports remain unchanged; corrected copies live
under runs/s8/batches/<tag>/tier_v2. No centres, noise parameters, metrics or intervals are recomputed.
"""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

from s8_batches import CODE, digest, now, save
from tracks import method_tier

SOURCES = ("geometry/track_fusion.py", "eval/tracks.py", "eval/track_stats.py", "datasets/nuscenes_io.py",
           "eval/localization.py", "eval/metrics.py", "eval/gt_filter.py", "setup/audit_s1.py")
OLD = b'return tier if method in ("single", "debias") or tier == "LiDAR" else "odometry upper bound"'
NEW = b'return tier if method == "single" or tier == "LiDAR" else "odometry upper bound"'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def signature(blobs):
    return digest({name: sha(raw) for name, raw in blobs.items()})


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    args = ap.parse_args()
    run = args.project / "runs/s8"
    assert (run / "STOP_BATCHES").exists(), "pause the driver at an idle phase boundary first"
    pid_path = run / "e5_progressive.pid"
    if pid_path.exists():
        children = subprocess.run(["ps", "--no-headers", "--ppid", pid_path.read_text().strip(), "-o", "pid"],
                                  check=False, text=True, capture_output=True).stdout
        assert not children.strip(), "active S8 workers; do not change reports during execution"
    subprocess.run(["git", "-C", str(CODE), "diff", "--exit-code", "HEAD", "--", *SOURCES], check=True)
    current = {name: (CODE / name).read_bytes() for name in SOURCES}
    code = signature(current)
    revision = subprocess.check_output(["git", "-C", str(CODE), "rev-parse", "HEAD"], text=True).strip()
    records = [p for p in (run / "batches").glob("*/completed.json") if not json.loads(p.read_text())["smoke"]]
    verified, prior_codes, changed, numeric_rows = {}, set(), [], 0
    # Validate every historical source before changing any report. No broad or transitive cache bypass.
    for path in records:
        b = json.loads(path.read_text())
        if b["code"] == code:
            continue
        old_revision = b["revision"]
        if old_revision not in verified:
            old = {name: subprocess.check_output(["git", "-C", str(CODE), "show", f"{old_revision}:{name}"])
                   for name in SOURCES}
            assert old["eval/tracks.py"].count(OLD) == 1
            for name in SOURCES:
                expected = old[name].replace(OLD, NEW) if name == "eval/tracks.py" else old[name]
                assert current[name] == expected, f"not a tier-only source change: {old_revision} {name}"
            verified[old_revision] = signature(old)
        assert b["code"] == verified[old_revision], "stored source hash does not match its recorded revision"
        prior_codes.add(b["code"])
    for path in records:
        b = json.loads(path.read_text())
        if b["code"] == code or b.get("tier_correction", {}).get("code") == code:
            continue
        original = json.loads(Path(b["summary"]).read_text())
        fixed = json.loads(json.dumps(original))
        for row in fixed["rows"]:
            tier = method_tier(row["run"], row["method"])
            if tier != row["tier"]:
                assert row["method"] == "debias" and row["tier"] == "LiDAR-free"
                assert tier == "odometry upper bound"
            row["tier"] = tier
        assert [{k: v for k, v in row.items() if k != "tier"} for row in original["rows"]] == [
            {k: v for k, v in row.items() if k != "tier"} for row in fixed["rows"]]
        numeric_rows += len(fixed["rows"])
        correction = {"rule": "dataset_pose_tier_v2", "code": code, "report_revision": revision, "updated": now(),
                      "original_summary": b["summary"], "original_summary_sha256": sha(Path(b["summary"]).read_bytes()),
                      "original_table": b["table"], "original_table_sha256": sha(Path(b["table"]).read_bytes()),
                      "metrics_unchanged": True, "n_rows": len(fixed["rows"])}
        fixed["provenance"]["tier_correction"] = correction
        folder = path.parent / "tier_v2"
        folder.mkdir(exist_ok=True)
        save(folder / "e5_summary.json", fixed)
        table = Path(b["table"]).read_text().replace("single frame, debiased | LiDAR-free |",
                                                    "single frame, debiased | odometry upper bound |")
        table += "\nTier correction: single-frame debias also uses dataset ego poses via global BEV. " \
                 "Its free-scale tier is an odometry upper bound. Numeric metrics/intervals are unchanged.\n"
        (folder / "e5.md").write_text(table)
        save(path.parent / "completed_before_tier_fix.json", b)
        b.update(tier_correction=correction, summary=str(folder / "e5_summary.json"), table=str(folder / "e5.md"))
        save(path, b)
        save(path.parent / "batch.json", b)
        dest = CODE / "docs/results/s8/val" / b["tag"]
        if dest.exists():
            save(dest / "e5_summary.json", fixed)
            (dest / "e5.md").write_text(table)
            save(dest / "provenance.json", b)
            with (dest / "README.md").open("a") as fh:
                fh.write("\n[Tier correction](../../TIER_NOTE.md): debias uses dataset poses; "
                         "numeric results unchanged.\n")
        changed.append(b["tag"])
    previous = run / "tier_equivalence.json"
    previous = json.loads(previous.read_text()).get(code, {}) if previous.exists() else {}
    proof = {"prior_codes": sorted(prior_codes), "old_revisions": verified, "report_revision": revision,
             "updated": now(), "source_hashes": {name: sha(raw) for name, raw in current.items()},
             "only_change": {"old": OLD.decode(), "new": NEW.decode()},
             "corrected_batches": sorted(set(previous.get("corrected_batches", [])) | set(changed)),
             "numeric_rows_checked": previous.get("numeric_rows_checked", 0) + numeric_rows}
    save(run / "tier_equivalence.json", {code: proof})
    save(CODE / "docs/results/s8/tier_equivalence.json", {code: proof})
    note = ("# S8 tier correction\n\n`debias` is a single-frame calibration, but this implementation uses global "
            "BEV and dataset ego poses. Its free-scale results are **odometry upper bound**. Only raw `single` "
            "keeps the LiDAR-free input tier; LiDAR inputs remain LiDAR.\n\nThe source correction changes only "
            "one tier-classification line. Exact full-source hashes bind cache equivalence; centres, noise "
            "parameters, numeric metrics and bootstrap intervals are unchanged. All numeric rows were checked "
            "for equality. Original raw reports remain at their recorded output paths; corrected copies are "
            "under `runs/s8/batches/<tag>/tier_v2/`. Each corrected JSON links both report hashes and revisions. "
            "The complete proof is [tier_equivalence.json](tier_equivalence.json), also saved under "
            "`runs/s8/tier_equivalence.json`. Historical mini tables have the same tier "
            "interpretation.\n")
    (CODE / "docs/results/s8/TIER_NOTE.md").write_text(note)
    root = CODE / "docs/results/s8/README.md"
    if "[Tier correction](TIER_NOTE.md)" not in root.read_text():
        with root.open("a") as fh:
            fh.write("\n[Tier correction](TIER_NOTE.md): debias also uses dataset poses; "
                     "all numeric results unchanged.\n")
    (run / "README.md").write_text(root.read_text())
    print(json.dumps({"code": code, "batches": changed, "numeric_rows_checked": numeric_rows}, indent=1))


if __name__ == "__main__":
    main()
