"""Fetch pinned, hash-checked inference weights; ModelScope first, resumable HTTP-206 ranges second.

Usage: python setup/fetch_weights.py --manifest /path/to/runs/s1/manifest.json
Uses only the standard library and populates a private Hugging Face cache under weights/hf-cache.
HTTP concurrency is capped at eight across all repositories in this process by default.
"""
import argparse
import concurrent.futures
import hashlib
import http.client
import json
import os
from pathlib import Path
import threading
import time
import urllib.error
import urllib.request
import urllib.parse

ROOT = Path(os.environ.get("FF3D_ROOT", Path(__file__).resolve().parents[1]))
WEIGHTS = ROOT / "weights"
HUB = WEIGHTS / "hf-cache" / "hub"
CONNECTIONS = 8
HTTP_SLOTS = threading.BoundedSemaphore(CONNECTIONS)
REPOS = (
    ("facebook/VGGT-1B", "860abec7937da0a4c03c41d3c269c366e82abdf9"),
    ("facebook/sam2.1-hiera-large", "665f8e2ad61cf5f53d65644ff27c8ee525124610"),
    ("naver/MASt3R_ViTLarge_BaseDecoder_512_catmlpdpt_metric", "06e7259f34c3060f322df5cb0c7b9094f57e41fc"),
    ("Junyi42/MonST3R_PO-TA-S-W_ViTLarge_BaseDecoder_512_dpt", "1ea2a9eade23a10898ec73be3fd44b5aa4ea0255"),
    ("IDEA-Research/grounding-dino-base", "12bdfa3120f3e7ec7b434d90674b3396eccf88eb"),
    ("depth-anything/Depth-Anything-V2-Metric-Outdoor-Large-hf", "4eab4cf1983c2801c515804005214de56a4b67cc"),
    ("blanchon/CUT3R", "bdd24091fb5120b609e178aee1f71bd972aa7986"),
)


def get_json(url):
    for attempt in range(4):
        try:
            with HTTP_SLOTS, urllib.request.urlopen(url, timeout=60) as response:
                return json.load(response)
        except urllib.error.HTTPError as exc:
            if exc.code != 429 or attempt == 3:
                raise
            time.sleep(15)


def digest(path, git=False):
    h = hashlib.sha1() if git else hashlib.sha256()
    if git:
        h.update(f"blob {path.stat().st_size}\0".encode())
    with path.open("rb") as f:
        for block in iter(lambda: f.read(16 * 2**20), b""):
            h.update(block)
    return h.hexdigest()


def download(url, dest, size, expected, git=False):
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        if dest.stat().st_size == size and digest(dest, git) == expected:
            return
        raise ValueError(f"Existing file failed verification: {dest}")
    partial = dest.with_name(dest.name + ".partial")
    parts = dest.with_name(dest.name + ".parts.json")
    chunk = 4 * 2**20
    identity = dict(url=url, size=size, expected=expected, chunk=chunk)
    state = json.loads(parts.read_text()) if parts.exists() else dict(identity, done=[])
    if any(state[k] != v for k, v in identity.items()):
        raise ValueError(f"Partial download identity mismatch: {parts}")
    if not partial.exists():
        with partial.open("wb") as f:
            f.truncate(size)
    fd = os.open(partial, os.O_WRONLY)
    lock, started = threading.Lock(), time.monotonic()
    done = set(state["done"])
    count = (size + chunk - 1) // chunk
    remote = [url]

    def resolve():
        if urllib.parse.urlsplit(url).netloc != "hf-mirror.com":
            return url
        parsed = urllib.parse.urlsplit(url)
        with HTTP_SLOTS:
            c = http.client.HTTPSConnection(parsed.netloc, timeout=60)
            try:
                c.request("HEAD", parsed.path + ("?" + parsed.query if parsed.query else ""))
                r = c.getresponse()
                headers = {k.lower(): v for k, v in r.getheaders()}
                if r.status not in (200, 302, 307):
                    raise OSError(f"Resolve HTTP {r.status}")
                if headers.get("x-linked-size") and int(headers["x-linked-size"]) != size:
                    raise ValueError("Resolve size differs from pinned metadata")
                return urllib.parse.urljoin(url, headers.get("location", url))
            finally:
                c.close()

    remote[0] = resolve()

    def fetch(i):
        a, b = i * chunk, min((i + 1) * chunk, size) - 1
        for attempt in range(8):
            try:
                if attempt and attempt % 3 == 0:
                    with lock:
                        remote[0] = resolve()
                req = urllib.request.Request(remote[0], headers={"Range": f"bytes={a}-{b}"})
                with HTTP_SLOTS, urllib.request.urlopen(req, timeout=90) as r:
                    if r.status != 206 or r.headers.get("Content-Range") != f"bytes {a}-{b}/{size}":
                        raise ValueError(f"Invalid range response: {r.status}, {r.headers.get('Content-Range')}")
                    block = r.read(b - a + 2)
                if len(block) != b - a + 1:
                    raise ValueError("Incomplete range")
                os.pwrite(fd, block, a)
                with lock:
                    done.add(i)
                    tmp = parts.with_suffix(".tmp")
                    tmp.write_text(json.dumps(dict(identity, done=sorted(done))))
                    tmp.replace(parts)
                    if len(done) % 32 == 0 or len(done) == count:
                        elapsed = time.monotonic() - started
                        print(f"{dest.name}: {len(done)}/{count} chunks, {elapsed:.1f}s", flush=True)
                return
            except (OSError, ValueError) as exc:
                if attempt == 7:
                    raise RuntimeError(f"{url}: chunk {i}: {exc}") from exc
                time.sleep(min(2**attempt, 10))

    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=CONNECTIONS) as pool:
            list(pool.map(fetch, [i for i in range(count) if i not in done]))
    finally:
        os.close(fd)
    if digest(partial, git) != expected:
        raise ValueError(f"Hash mismatch: {partial}")
    partial.replace(dest)
    parts.unlink(missing_ok=True)


def fetch_repo(pair):
    repo, revision = pair
    metadata = WEIGHTS / "metadata" / (repo.replace("/", "--") + ".json")
    if metadata.exists():
        meta = json.loads(metadata.read_text())
    else:
        meta = get_json(f"https://hf-mirror.com/api/models/{repo}?blobs=true")
        metadata.parent.mkdir(parents=True, exist_ok=True)
        metadata.write_text(json.dumps(meta, indent=2) + "\n")
    sha = meta["sha"]
    if sha != revision:
        raise ValueError(f"Upstream revision changed for {repo}: {sha} != {revision}")
    base = HUB / ("models--" + repo.replace("/", "--"))
    snapshot = base / "snapshots" / sha
    try:
        ms = get_json(f"https://modelscope.cn/api/v1/models/{repo}/repo/files?Revision=master&Recursive=true")
        ms_files = {v["Path"]: v for v in ms["Data"]["Files"]}
    except (OSError, KeyError):
        ms_files = {}
    records = []
    for info in meta["siblings"]:
        name = info["rfilename"]
        if repo == "facebook/sam2.1-hiera-large":
            keep = name == "sam2.1_hiera_large.pt"
        elif repo == "blanchon/CUT3R":
            keep = name == "cut3r_512_dpt_4_64.pth"
        else:
            keep = name.endswith((".json", ".txt", ".safetensors"))
        if not keep:
            continue
        print("FETCH", repo, name, flush=True)
        lfs = info.get("lfs")
        expected = lfs["sha256"] if lfs else info["blobId"]
        size = info["size"]
        dest = snapshot / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        # Mirror ACLs reject some SHA resolve URLs; content hashes still pin every byte from main.
        url = f"https://hf-mirror.com/{repo}/resolve/main/{name}"
        if repo == "blanchon/CUT3R":
            url = f"https://hf-mirror.com/{repo}/resolve/{sha}/{name}"
        candidate = ms_files.get(name)
        if candidate and candidate["Size"] == size and (not lfs or candidate["Sha256"] == expected):
            url = f"https://modelscope.cn/models/{repo}/resolve/master/{name}"
        if repo == "facebook/VGGT-1B" and name == "model.safetensors" and not dest.exists():
            lab = Path("/mnt/workspace/shared/pretrained_models/VGGT-1B/model.safetensors")
            if lab.exists() and lab.stat().st_size == size and digest(lab) == expected:
                dest.symlink_to(lab)
        if size < 2**20 and not dest.exists():
            for attempt in range(5):
                try:
                    with HTTP_SLOTS, urllib.request.urlopen(url, timeout=30) as r:
                        data = r.read()
                    break
                except OSError:
                    if attempt == 4:
                        raise
                    time.sleep(3)
            temp = dest.with_name(dest.name + ".partial")
            temp.write_bytes(data)
            if len(data) != size or digest(temp, not bool(lfs)) != expected:
                raise ValueError(f"Metadata hash mismatch: {name}")
            temp.replace(dest)
        else:
            download(url, dest, size, expected, git=not bool(lfs))
        if name == "cut3r_512_dpt_4_64.pth" and size != 3173761006:
            raise ValueError(f"CUT3R release size mismatch: {size}")
        if name in ("sam2.1_hiera_large.pt", "cut3r_512_dpt_4_64.pth"):
            link = WEIGHTS / name
            if not link.exists():
                link.symlink_to(dest)
        records.append(dict(repo=repo, revision=sha, file=name, path=str(dest), resolved_path=str(dest.resolve()),
                            bytes=size, sha256=digest(dest), source=url))
        print("VERIFIED", repo, name, size, flush=True)
    (base / "refs").mkdir(exist_ok=True)
    (base / "refs" / "main").write_text(sha)
    return records


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--repos", nargs="+", help="fetch only these repository IDs (for independent resume jobs)")
    ap.add_argument("--connections", type=int, default=8, help="total HTTP connection cap for this process (default: 8)")
    args = ap.parse_args()
    if args.connections < 1:
        ap.error("--connections must be positive")
    CONNECTIONS = args.connections
    HTTP_SLOTS = threading.BoundedSemaphore(CONNECTIONS)
    selected = [pair for pair in REPOS if args.repos is None or pair[0] in args.repos]
    if args.repos and {pair[0] for pair in selected} != set(args.repos):
        ap.error("Unknown repository ID")
    all_records = []
    errors = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=7) as pool:
        futures = {pool.submit(fetch_repo, pair): pair[0] for pair in selected}
        for future in concurrent.futures.as_completed(futures):
            try:
                all_records.extend(future.result())
                Path(args.manifest).write_text(json.dumps(dict(weights=all_records), indent=2) + "\n")
            except Exception as exc:
                errors.append((futures[future], repr(exc)))
                print("FAILED", errors[-1], flush=True)
    if errors:
        raise RuntimeError(errors)
