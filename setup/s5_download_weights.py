"""Download pinned ModelScope mirrors, checking the provider's sha256 for every file.

Usage: python setup/s5_download_weights.py facebook/map-anything-apache DEST
       python setup/s5_download_weights.py facebook/VGGT-Omega DEST --file vggt_omega_1b_416_reproduce.pt
curl's --continue-at requires HTTP 206 when resuming; a server ignoring Range fails.
"""
import argparse
import hashlib
import json
import subprocess
import urllib.parse
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("repo")
    ap.add_argument("dest", type=Path)
    ap.add_argument("--file", action="append", dest="files")
    args = ap.parse_args()
    api = f"https://modelscope.cn/api/v1/models/{args.repo}/repo/files?Revision=master&Recursive=true"
    listing = json.loads(subprocess.check_output(
        ["curl", "--fail", "--silent", "--show-error", "--location", "--retry", "4",
         "--max-time", "90", api]))
    assert listing["Code"] == 200, listing
    args.dest.mkdir(parents=True, exist_ok=True)
    (args.dest / "modelscope_listing.json").write_text(json.dumps(listing, indent=2))
    names = args.files or ["config.json", "model.safetensors", "README.md"]
    records = []
    for name in names:
        entry = next(f for f in listing["Data"]["Files"] if f["Path"] == name)
        dest = args.dest / name
        revision = entry["Revision"]
        url = f"https://modelscope.cn/models/{args.repo}/resolve/{revision}/{urllib.parse.quote(name)}"
        print(f"{name}: {entry['Size']} bytes; revision={revision}; expected sha256={entry['Sha256']}", flush=True)
        if not dest.exists():
            partial = dest.with_suffix(dest.suffix + ".partial")
            subprocess.run(["curl", "--fail", "--location", "--retry", "4", "--continue-at", "-",
                            "--speed-limit", "1000", "--speed-time", "120", "--output", str(partial), url], check=True)
            partial.replace(dest)
        with dest.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        assert digest == entry["Sha256"], f"HASH MISMATCH {dest}: {digest}"
        assert dest.stat().st_size == entry["Size"]
        records.append({"path": str(dest.resolve()), "sha256": digest, "bytes": entry["Size"],
                            "source": url, "revision": revision, "repo": args.repo})
        print(f"verified {dest}: {digest}", flush=True)
    (args.dest / "verified_manifest.json").write_text(json.dumps(records, indent=2))


if __name__ == "__main__":
    main()
