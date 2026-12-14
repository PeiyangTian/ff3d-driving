"""Resumable official downloads, bounded ranges and a recorded ETA before transfer."""
import argparse
import concurrent.futures
import os
import time
import urllib.request

from s4_r_common import HARD_STOP, SPECS, R, atomic_json, sha256, status


def request(url, start, end):
    # Each range gets a fresh redirect URL; never reuse an expiring asset URL.
    req = urllib.request.Request(url, headers={"Range": f"bytes={start}-{end}", "User-Agent": "S4-public-checkpoint-evaluation"})
    with urllib.request.urlopen(req, timeout=90) as response:
        header = response.headers.get("Content-Range", "")
        assert response.status == 206, (response.status, header)
        assert header.startswith(f"bytes {start}-{end}/"), header
        data = response.read(end - start + 2)
        assert len(data) == end - start + 1, (len(data), header)
        return data, int(header.rsplit("/", 1)[1])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", choices=("petr", "sparse4dv3"))
    args = parser.parse_args()
    spec = SPECS[args.model]
    target = spec["weights"]
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        digest = sha256(target)
        assert digest.startswith(spec["prefix"])
        return
    probe_start = time.time()
    _, total = request(spec["url"], 0, 0)
    probe_size = min(256 * 1024, total)
    probe_start = time.time()
    _, _ = request(spec["url"], 0, probe_size - 1)
    speed = probe_size / (time.time() - probe_start)
    workers = 4
    eta = total / speed / workers
    atomic_json(R / f"{args.model}_download_eta.json", {"url": spec["url"], "bytes": total,
                "probe_bytes": probe_size, "bytes_per_second_one_connection": speed,
                "connections": workers, "optimistic_eta_seconds": eta,
                "remaining_to_deadline_seconds": HARD_STOP - time.time(), "before_full_download": True})
    status(f"R {args.model} download: {total} bytes, probe {speed:.0f} B/s, four-connection ETA {eta / 3600:.2f} h.")
    assert eta * 1.5 < HARD_STOP - time.time(), "Download estimate leaves insufficient time before the hard stop."
    parts = target.with_suffix(".parts")
    parts.mkdir(exist_ok=True)
    block = 1024 * 1024

    def fetch(start):
        end = min(start + block, total) - 1
        part = parts / f"{start:012d}"
        if part.exists() and part.stat().st_size == end - start + 1:
            return
        for attempt in range(4):
            assert time.time() < HARD_STOP, "Deadline reached"
            try:
                data, size = request(spec["url"], start, end)
                assert size == total
                temporary = part.with_suffix(".tmp")
                temporary.write_bytes(data)
                temporary.replace(part)
                return
            except Exception:
                if attempt == 3:
                    raise
                time.sleep(10 * (attempt + 1))

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(fetch, range(0, total, block)))
    temporary = target.with_suffix(".tmp")
    with temporary.open("wb") as output:
        for start in range(0, total, block):
            output.write((parts / f"{start:012d}").read_bytes())
    assert temporary.stat().st_size == total
    digest = sha256(temporary)
    assert digest.startswith(spec["prefix"]), (digest, spec["prefix"])
    os.replace(temporary, target)
    atomic_json(R / f"{args.model}_download.json", {"path": str(target), "url": spec["url"], "sha256": digest, "bytes": total,
                "trust": "Downloaded from the official release over HTTPS; full SHA256 recorded. PETR filename hash checked where supplied."})
    # The exact published table is the predeclared reference. Keep its own log
    # as additional evidence when the asset exists; absence does not retune it.
    try:
        with urllib.request.urlopen(spec["reference_url"], timeout=60) as response:
            (R / f"{args.model}_reference.log").write_bytes(response.read())
    except (OSError, TimeoutError) as error:
        atomic_json(R / f"{args.model}_reference_log_unavailable.json", {"url": spec["reference_url"], "error": str(error)})


if __name__ == "__main__":
    main()
