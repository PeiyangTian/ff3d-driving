"""Download selected members of a remote KITTI zip with HTTP range requests.

The official KITTI odometry archives are single 70-80 GB zips and the mirrors that hold them
throttle each connection, so we read the central directory remotely and fetch only the members we
need, many at a time. Every range response must be HTTP 206 with the requested Content-Range, and
every extracted member is checked against the CRC-32 in the central directory.

Usage:
    python datasets/kitti_fetch.py URL --list [--depth 4]
    python datasets/kitti_fetch.py URL --prefix dataset/sequences/08/image_2/ --out DIR [--conn 128]
    python datasets/kitti_fetch.py URL --whole DEST.zip --size BYTES [--conn 8]

`URL` may be a ModelScope API URL that answers with a 302 to a signed CDN link; `--resolve` makes
the script re-resolve it every few minutes and after an error. Members already present with the
right size are skipped, so an interrupted run resumes by running the same command again.
"""

import argparse
import collections
import http.client
import json
import os
import random
import struct
import sys
import threading
import time
import urllib.parse
import urllib.request
import zlib

UA = {"User-Agent": "kitti-fetch/1.0"}


class Remote:
    def __init__(self, url, resolve):
        self.url, self.resolve = url, resolve
        self.signed, self.t_signed = None, 0.0
        self.lock = threading.Lock()

    def target(self, refresh=False):
        if not self.resolve:
            return self.url
        with self.lock:
            if refresh or self.signed is None or time.time() - self.t_signed > 600:
                u = urllib.parse.urlsplit(self.url)
                c = http.client.HTTPSConnection(u.netloc, timeout=60)
                c.request("GET", u.path + ("?" + u.query if u.query else ""), headers=UA)
                r = c.getresponse()
                loc = r.getheader("location")
                c.close()
                if not loc:
                    raise IOError(f"no redirect from resolver ({r.status})")
                self.signed, self.t_signed = loc, time.time()
            return self.signed

    def get(self, start, end, tries=60):
        """Bytes [start, end] inclusive; retries until the server returns exactly that range."""
        for attempt in range(tries):
            try:
                req = urllib.request.Request(self.target(refresh=attempt > 0 and self.resolve),
                                             headers={**UA, "Range": f"bytes={start}-{end}"})
                # a connection that trickles never hits the socket timeout: give up below ~10 KB/s
                deadline = time.time() + 30 + (end - start + 1) / 10240
                with urllib.request.urlopen(req, timeout=60) as r:
                    cr = r.headers.get("Content-Range", "")
                    if r.status != 206 or not cr.startswith(f"bytes {start}-{end}/"):
                        raise IOError(f"bad range response {r.status} {cr!r}")
                    pieces = []
                    while True:
                        piece = r.read(1 << 16)
                        if not piece:
                            break
                        pieces.append(piece)
                        if time.time() > deadline:
                            raise IOError("too slow")
                    data = b"".join(pieces)
                if len(data) != end - start + 1:
                    raise IOError(f"short read {len(data)} of {end - start + 1}")
                return data
            except Exception as ex:  # noqa: BLE001 - network errors of every kind are retried
                if attempt == tries - 1:
                    raise
                if attempt >= 3:
                    print(f"retry {attempt} bytes={start}-{end}: {ex}", flush=True)
                time.sleep(min(30, 1 + attempt) * (0.5 + random.random()))

    def size(self):
        req = urllib.request.Request(self.target(), headers={**UA, "Range": "bytes=0-0"})
        with urllib.request.urlopen(req, timeout=120) as r:
            return int(r.headers["Content-Range"].split("/")[1])


def parallel(jobs, fn, n_conn, label, hedge_after=60, max_copies=3):
    """Run fn(job) on n_conn threads; prints progress, returns the number of failed jobs.
    Some connections stall at a few hundred bytes per second, so once the queue is empty an idle thread
    starts a second (and third) copy of a job that has been running for `hedge_after` seconds and the
    first copy to finish counts. fn must therefore be safe to run twice on the same job."""
    todo = list(jobs)
    random.shuffle(todo)  # spread requests over the archive so one slow region does not stall all
    n = len(todo)
    lock = threading.Lock()
    started, finished = {}, set()  # job -> [start time, copies]
    stat = {"done": 0, "bytes": 0, "fail": 0, "hedged": 0}
    t0 = time.time()

    def next_job():
        with lock:
            if todo:
                job = todo.pop()
                started[job] = [time.time(), 1]
                return job
            if len(finished) == n:
                return None
            slow = [j for j, (t, c) in started.items()
                    if j not in finished and c < max_copies and time.time() - t > hedge_after * c]
            if not slow:
                return "wait"
            job = min(slow, key=lambda j: started[j][0])
            started[job][1] += 1
            stat["hedged"] += 1
            return job

    def worker():
        while True:
            job = next_job()
            if job is None:
                return
            if isinstance(job, str) and job == "wait":
                time.sleep(2)
                continue
            try:
                nbytes = fn(job)
                with lock:
                    if job not in finished:
                        finished.add(job)
                        stat["done"] += 1
                        stat["bytes"] += nbytes
            except Exception as ex:  # noqa: BLE001
                print(f"FAILED {job!r}: {ex}", flush=True)
                with lock:
                    if job not in finished:
                        finished.add(job)
                        stat["fail"] += 1

    threads = [threading.Thread(target=worker, daemon=True) for _ in range(min(n_conn, n))]
    for t in threads:
        t.start()
    while True:  # stalled duplicate copies may outlive the job; do not wait for their threads
        with lock:
            complete = len(finished) == n
        if complete or not any(t.is_alive() for t in threads):
            break
        time.sleep(5)
        if int(time.time() - t0) % 30 >= 5:
            continue
        dt = time.time() - t0
        rate = stat["bytes"] / max(dt, 1e-9)
        left = n - stat["done"] - stat["fail"]
        eta = left * dt / max(stat["done"], 1)
        print(f"[{time.strftime('%H:%M:%S')}] {label}: {stat['done']}/{n} done, {stat['fail']} failed,"
              f" {stat['hedged']} hedged, {stat['bytes'] / 2**20:.0f} MiB at {rate / 2**20:.2f} MiB/s,"
              f" eta {eta / 60:.1f} min", flush=True)
    return stat["fail"]


def central_directory(remote, cache, n_conn):
    """Return (entries, cd_offset). Entries: dict name -> (lho, csize, usize, crc, method)."""
    if os.path.exists(cache + ".json"):
        meta = json.load(open(cache + ".json"))
        return {k: tuple(v) for k, v in meta["entries"].items()}, meta["cd_offset"]
    size = remote.size()
    tail_start = max(0, size - (1 << 17))
    tail = remote.get(tail_start, size - 1)
    i = tail.rfind(b"PK\x05\x06")
    if i < 0:
        raise IOError("no end-of-central-directory record")
    n_ent, cd_size, cd_off = struct.unpack("<10xHLL", tail[i:i + 20])
    if cd_off == 0xFFFFFFFF or cd_size == 0xFFFFFFFF or n_ent == 0xFFFF:
        j = tail.rfind(b"PK\x06\x07", 0, i)
        (z64_off,) = struct.unpack("<8xQ", tail[j:j + 16])
        z64 = remote.get(z64_off, z64_off + 55)
        assert z64[:4] == b"PK\x06\x06", "bad zip64 end record"
        n_ent, cd_size, cd_off = struct.unpack("<32xQQQ", z64[:56])
    print(f"archive {size} bytes, {n_ent} entries, central directory {cd_size} bytes at {cd_off}",
          flush=True)
    step = 1 << 19
    parts = {}

    def fetch(s):
        parts[s] = remote.get(s, min(s + step, cd_off + cd_size) - 1)
        return len(parts[s])

    if parallel(range(cd_off, cd_off + cd_size, step), fetch, n_conn, "central directory"):
        raise IOError("central directory incomplete")
    cd = b"".join(parts[s] for s in sorted(parts))
    entries, p = {}, 0
    while p < len(cd):
        (sig, method, crc, csize, usize, nlen, xlen, clen, lho) = struct.unpack(
            "<4s6xH4xLLLHHH8xL", cd[p:p + 46])
        assert sig == b"PK\x01\x02", f"bad central entry at {p}"
        name = cd[p + 46:p + 46 + nlen].decode("utf-8")
        extra = cd[p + 46 + nlen:p + 46 + nlen + xlen]
        q = 0
        while q + 4 <= len(extra):
            hid, hlen = struct.unpack("<HH", extra[q:q + 4])
            if hid == 1:  # zip64: only the fields that overflowed are present, in this order
                vals = list(struct.unpack(f"<{hlen // 8}Q", extra[q + 4:q + 4 + hlen // 8 * 8]))
                if usize == 0xFFFFFFFF:
                    usize = vals.pop(0)
                if csize == 0xFFFFFFFF:
                    csize = vals.pop(0)
                if lho == 0xFFFFFFFF:
                    lho = vals.pop(0)
            q += 4 + hlen
        entries[name] = (lho, csize, usize, crc, method)
        p += 46 + nlen + xlen + clen
    assert len(entries) == n_ent, (len(entries), n_ent)
    os.makedirs(os.path.dirname(cache) or ".", exist_ok=True)
    json.dump({"size": size, "cd_offset": cd_off, "entries": entries}, open(cache + ".json", "w"))
    return entries, cd_off


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("url")
    ap.add_argument("--resolve", action="store_true", help="URL redirects to a short-lived link")
    ap.add_argument("--cache", help="central directory cache (default: OUT/.zipcache/<zip name>)")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--depth", type=int, default=4)
    ap.add_argument("--prefix", action="append", default=[])
    ap.add_argument("--out")
    ap.add_argument("--conn", type=int, default=64)
    ap.add_argument("--whole", help="download the whole file to this path instead")
    ap.add_argument("--chunk-mb", type=float, default=4)
    args = ap.parse_args()
    remote = Remote(args.url, args.resolve)

    if args.whole:
        size = remote.size()
        step = int(args.chunk_mb * 2**20)
        fd = os.open(args.whole + ".part", os.O_RDWR | os.O_CREAT)
        os.ftruncate(fd, size)

        def fetch(s):
            data = remote.get(s, min(s + step, size) - 1)
            os.pwrite(fd, data, s)
            return len(data)

        if parallel(range(0, size, step), fetch, args.conn, os.path.basename(args.whole)):
            sys.exit("download incomplete; run again")
        os.replace(args.whole + ".part", args.whole)  # fd stays open: a stalled duplicate may still write
        print(f"wrote {args.whole} ({size} bytes)")
        return

    zipname = os.path.basename(urllib.parse.urlsplit(args.url).path) or "archive"
    if "FilePath=" in args.url:
        zipname = os.path.basename(urllib.parse.parse_qs(urllib.parse.urlsplit(args.url).query)["FilePath"][0])
    cache = args.cache or os.path.join(args.out or ".", ".zipcache", zipname)
    entries, cd_off = central_directory(remote, cache, args.conn)

    if args.list:
        agg, cnt = collections.Counter(), collections.Counter()
        for name, e in entries.items():
            k = "/".join(name.split("/")[:args.depth])
            agg[k] += e[2]
            cnt[k] += 1
        for k in sorted(agg):
            print(f"{agg[k] / 2**20:12.1f} MiB {cnt[k]:7d}  {k}")
        return

    # A member's record runs from its local header to the next member's local header.
    starts = sorted(e[0] for e in entries.values()) + [cd_off]
    nxt = {s: starts[i + 1] for i, s in enumerate(starts[:-1])}
    want = [n for n in entries if any(n.startswith(p) for p in args.prefix) and not n.endswith("/")]
    todo = [n for n in want if not (os.path.exists(os.path.join(args.out, n))
                                    and os.path.getsize(os.path.join(args.out, n)) == entries[n][2])]
    total = sum(entries[n][1] for n in todo)
    print(f"{len(want)} members match, {len(todo)} to fetch, {total / 2**30:.2f} GiB compressed",
          flush=True)

    def fetch(name):
        lho, csize, usize, crc, method = entries[name]
        rec = remote.get(lho, nxt[lho] - 1)
        sig, lmethod, nlen, xlen = struct.unpack("<4s4xH16xHH", rec[:30])
        assert sig == b"PK\x03\x04" and lmethod == method, f"bad local header for {name}"
        raw = rec[30 + nlen + xlen:30 + nlen + xlen + csize]
        if method == 0:
            data = raw
        elif method == 8:
            data = zlib.decompressobj(-15).decompress(raw)
        else:
            raise IOError(f"compression method {method}")
        if len(data) != usize or zlib.crc32(data) & 0xFFFFFFFF != crc:
            raise IOError(f"size or CRC mismatch for {name}")
        dest = os.path.join(args.out, name)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        tmp = f"{dest}.tmp{threading.get_ident()}"  # two copies of a hedged job may finish together
        with open(tmp, "wb") as f:
            f.write(data)
        os.replace(tmp, dest)
        return len(rec)

    fails = parallel(todo, fetch, args.conn, ",".join(args.prefix))
    print(f"finished: {len(todo) - fails} fetched, {fails} failed", flush=True)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
