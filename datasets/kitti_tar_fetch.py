"""Download one directory of a remote, uncompressed tar with HTTP range requests.

The only fast copy of the KITTI colour images we found is the raw-data tar per recording day on
hf-mirror (`oceanfish/kitti`, rgb/<date>.tar, about 20 GB each), and hf-mirror throttles every
connection to some tens of KB/s. A tar has no index, but every member starts on a 512-byte boundary
with a header that carries its name and size. So: probe evenly spaced windows of the tar for
headers, find the probes on either side of the wanted directory (tar writes a directory's members
contiguously), download only that byte span with many connections, and walk its headers locally.

Usage:
    python datasets/kitti_tar_fetch.py URL --dir 2011_09_30/2011_09_30_drive_0028_sync/image_02/ \
        --out DIR [--conn 256] [--probes 512] [--resolve]

Files are written to DIR/<member path>. The span is kept as DIR/.tarcache/<...>.part with a list of
finished chunks, so an interrupted run resumes; delete it after extraction with --clean.
"""

import argparse
import json
import os
import sys
import threading

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kitti_fetch import Remote, parallel  # noqa: E402

BLOCK = 512


def parse_header(b):
    """(name, size, type) of a valid ustar header block, else None."""
    if len(b) < BLOCK or b[257:262] != b"ustar":
        return None
    try:
        stored = int(b[148:156].replace(b"\0", b" ").strip() or b"0", 8)
        size = int(b[124:136].replace(b"\0", b" ").strip() or b"0", 8)
    except ValueError:
        return None
    if stored != sum(b[:148]) + 8 * 32 + sum(b[156:BLOCK]):
        return None
    name = b[:100].split(b"\0")[0].decode("utf-8", "replace")
    prefix = b[345:500].split(b"\0")[0].decode("utf-8", "replace")
    return (f"{prefix}/{name}" if prefix else name), size, chr(b[156]) if b[156] else "0"


def first_header(data, base):
    """First valid header in `data`, which starts at absolute offset `base` (a multiple of 512)."""
    for p in range(0, len(data) - BLOCK + 1, BLOCK):
        h = parse_header(data[p:p + BLOCK])
        if h:
            return base + p, h
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("url")
    ap.add_argument("--dir", required=True, help="member prefix to extract")
    ap.add_argument("--out", required=True)
    ap.add_argument("--resolve", action="store_true")
    ap.add_argument("--conn", type=int, default=256)
    ap.add_argument("--probes", type=int, default=256)
    ap.add_argument("--window-kb", type=int, default=1024, help="probe size; members are ~0.8 MB")
    ap.add_argument("--chunk-mb", type=float, default=1)
    ap.add_argument("--clean", action="store_true", help="delete the span file after extraction")
    args = ap.parse_args()
    remote = Remote(args.url, args.resolve)
    cache_dir = os.path.join(args.out, ".tarcache")
    os.makedirs(cache_dir, exist_ok=True)
    tag = os.path.basename(args.url.split("?")[0]) + "." + args.dir.strip("/").replace("/", "_")
    span_f = os.path.join(cache_dir, tag + ".span.json")

    if os.path.exists(span_f):
        span = json.load(open(span_f))
    else:
        size = remote.size()
        win = args.window_kb * 1024
        offsets = sorted({(size * k // args.probes) // BLOCK * BLOCK for k in range(args.probes)})
        probe_f = os.path.join(cache_dir, tag + ".probes.json")
        found = {}  # probe offset -> (header offset, (name, size, type)); kept so that a rerun resumes
        if os.path.exists(probe_f):
            found = {int(k): (v[0], tuple(v[1])) for k, v in json.load(open(probe_f)).items()}
        done_probes = set(found)

        def probe(off):
            data = remote.get(off, min(off + win, size) - 1)
            h = first_header(data, off)
            if h:
                found[off] = h
            return len(data)

        try:
            parallel([o for o in offsets if o not in done_probes], probe, args.conn, "probes")
        finally:
            json.dump({str(k): [v[0], list(v[1])] for k, v in found.items()}, open(probe_f, "w"))
        hs = sorted(found.values())  # (abs offset, (name, size, type))
        inside = [i for i, (_, (n, _, _)) in enumerate(hs) if n.startswith(args.dir)]
        if not inside:
            sys.exit(f"no probe landed in {args.dir}; use more probes. Names seen: "
                     + ", ".join(sorted({os.path.dirname(n) for _, (n, _, _) in hs})))
        lo = hs[inside[0] - 1][0] if inside[0] > 0 else 0
        # the members after the last inside probe may still belong to the directory: stop at the next probe
        hi = hs[inside[-1] + 1][0] if inside[-1] + 1 < len(hs) else size
        if any(not hs[i][1][0].startswith(args.dir) for i in range(inside[0], inside[-1] + 1)):
            sys.exit("the directory is not contiguous in this tar; refusing to guess")
        span = dict(size=size, lo=lo, hi=hi, probes=len(offsets), headers_found=len(hs))
        json.dump(span, open(span_f, "w"))
    lo, hi = span["lo"], span["hi"]
    print(f"span {lo}-{hi} ({(hi - lo) / 2**30:.2f} GiB of {span['size'] / 2**30:.2f} GiB)", flush=True)

    part = os.path.join(cache_dir, tag + ".part")
    state_f = part + ".done.json"
    step = int(args.chunk_mb * 2**20)
    starts = list(range(lo, hi, step))
    done = set(json.load(open(state_f))) if os.path.exists(state_f) else set()
    fd = os.open(part, os.O_RDWR | os.O_CREAT)
    os.ftruncate(fd, hi - lo)

    lock = threading.Lock()

    def fetch(s):
        data = remote.get(s, min(s + step, hi) - 1)
        os.pwrite(fd, data, s - lo)
        with lock:
            done.add(s)
            if len(done) % 50 == 0:
                json.dump(sorted(done), open(state_f, "w"))
        return len(data)

    fails = parallel([s for s in starts if s not in done], fetch, args.conn, "span")
    json.dump(sorted(done), open(state_f, "w"))
    if fails:
        sys.exit(f"{fails} chunks failed; run again to resume")

    # walk the headers from the first one (the probe before the directory) to the end of the span
    n_out, p, longname = 0, 0, None
    with open(part, "rb") as f:
        while p + BLOCK <= hi - lo:
            f.seek(p)
            hdr = f.read(BLOCK)
            if hdr == b"\0" * BLOCK:
                break
            h = parse_header(hdr)
            if h is None:
                sys.exit(f"broken header at {lo + p}")
            name, size, typ = h
            data_len = (size + BLOCK - 1) // BLOCK * BLOCK
            if p + BLOCK + size > hi - lo:
                break  # this member runs past the span: it starts in the next probe's region
            if typ == "L":  # GNU long name: the data block holds the next member's name
                longname = f.read(size).split(b"\0")[0].decode()
            elif typ in "0\0":
                name, longname = longname or name, None
                if name.startswith(args.dir):
                    dest = os.path.join(args.out, name)
                    if not (os.path.exists(dest) and os.path.getsize(dest) == size):
                        os.makedirs(os.path.dirname(dest), exist_ok=True)
                        with open(dest + ".tmp", "wb") as g:
                            g.write(f.read(size))
                        os.replace(dest + ".tmp", dest)
                    n_out += 1
            else:
                longname = None
            p += BLOCK + data_len
    print(f"extracted {n_out} members of {args.dir}", flush=True)
    if args.clean:
        os.remove(part)


if __name__ == "__main__":
    main()
