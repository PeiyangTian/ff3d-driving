"""Fetch one S16 checkpoint: pinned hash, ModelScope first, eight HTTP-206 ranges.

Usage: python setup/s16_fetch.py MODEL. The parent enforces a one-hour setup limit.
No polling or retries. A failed provider is recorded, then the next provider is tried.
"""
import concurrent.futures
import hashlib
import json
import os
import sys
from pathlib import Path

import requests

W = Path(__file__).resolve().parents[1]
P = Path(os.environ.get("S16_PROJECT", "/mnt/workspace/users/tianjun/research/cs543"))


def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(8*1024**2), b""):
            h.update(block)
    return h.hexdigest()


def main():
    name = sys.argv[1]
    cfg = json.loads((W / "setup/s16_models.json").read_text())[name]
    if len(sys.argv) > 2 and sys.argv[2] == "--fallback":
        cfg.update(cfg["fallback"])
    folder = P / f"runs/s16/weights/{name}"
    folder.mkdir(parents=True, exist_ok=True)
    dest = folder / cfg["filename"]
    if dest.exists():
        assert dest.stat().st_size == cfg["bytes"] and sha(dest) == cfg["sha256"]
        (folder / "selected.json").write_text(json.dumps(cfg, indent=1))
        return
    partial = dest.with_suffix(dest.suffix + ".partial")
    attempts = []
    for hub_id in cfg["modelscope_ids"]:
        url = f"https://modelscope.cn/models/{hub_id}/resolve/master/{cfg['filename']}"
        try:
            with requests.get(url, stream=True, timeout=(15, 60)) as response:
                response.raise_for_status()
                size = int(response.headers.get("Content-Length", "0"))
                assert size in (0, cfg["bytes"]), f"unexpected ModelScope object size {size}"
                with partial.open("wb") as f:
                    for block in response.iter_content(8*1024**2):
                        f.write(block)
            assert partial.stat().st_size == cfg["bytes"], "ModelScope actual size mismatch"
            assert sha(partial) == cfg["sha256"], "ModelScope checkpoint hash mismatch"
            partial.replace(dest)
            (folder / "selected.json").write_text(json.dumps(cfg, indent=1))
            attempts.append(dict(url=url, success=True))
            (folder / "download.json").write_text(json.dumps(dict(config=cfg, attempts=attempts), indent=1))
            return
        except (requests.RequestException, AssertionError) as exc:
            attempts.append(dict(url=url, error=str(exc)))
    url = f"https://hf-mirror.com/{cfg['hub_id']}/resolve/{cfg['revision']}/{cfg['filename']}"
    # A range probe is also the first data chunk; never accept a 200 for a resumed/range request.
    chunk = 16*1024**2
    with partial.open("wb") as f:
        f.truncate(cfg["bytes"])
    fd = os.open(partial, os.O_WRONLY)

    def download(index):
        begin, end = index*chunk, min((index+1)*chunk, cfg["bytes"])-1
        with requests.get(url, headers={"Range": f"bytes={begin}-{end}"}, timeout=(20, 120), stream=True) as response:
            assert response.status_code == 206, f"range HTTP {response.status_code}"
            assert response.headers.get("Content-Range") == f"bytes {begin}-{end}/{cfg['bytes']}"
            offset = begin
            for block in response.iter_content(1024**2):
                os.pwrite(fd, block, offset)
                offset += len(block)
            assert offset == end+1

    try:
        with concurrent.futures.ThreadPoolExecutor(8) as pool:
            list(pool.map(download, range((cfg["bytes"]+chunk-1)//chunk)))
    finally:
        os.close(fd)
        (folder / "download.json").write_text(json.dumps(dict(config=cfg, attempts=attempts, fallback=url), indent=1))
    assert sha(partial) == cfg["sha256"], "pinned checkpoint hash mismatch"
    partial.replace(dest)
    (folder / "selected.json").write_text(json.dumps(cfg, indent=1))


if __name__ == "__main__":
    main()
