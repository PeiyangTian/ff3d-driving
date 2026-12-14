"""Range-download an official checkpoint, requiring HTTP 206 for every part.

Usage: python setup/s4-fetch.py URL DEST --workers 16 --expected-prefix HASH8
Parts resume individually and are joined atomically; each Content-Range and
length is checked, then the published filename's SHA256 prefix is verified.
"""
import argparse
import concurrent.futures
import hashlib
import time
import urllib.request
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("destination", type=Path)
    parser.add_argument("--workers", type=int, default=16)
    parser.add_argument("--expected-prefix", default="", help="Published hash prefix, when the URL supplies one")
    args = parser.parse_args()
    with urllib.request.urlopen(urllib.request.Request(args.url, method="HEAD"), timeout=60) as response:
        size = int(response.headers["Content-Length"])
    parts = args.destination.with_suffix(args.destination.suffix + ".ranges")
    parts.mkdir(parents=True, exist_ok=True)
    block = 2 ** 20
    chunks = list(range(0, size, block))

    def fetch(start):
        end = min(start + block, size) - 1
        path = parts / str(start)
        if path.exists() and path.stat().st_size == end - start + 1:
            return
        for attempt in range(8):
            try:
                request = urllib.request.Request(args.url, headers={"Range": f"bytes={start}-{end}"})
                with urllib.request.urlopen(request, timeout=90) as response:
                    if response.status != 206 or response.headers.get("Content-Range") != f"bytes {start}-{end}/{size}":
                        raise OSError("Server did not honor exact range with HTTP 206")
                    content = response.read()
                if len(content) != end - start + 1:
                    raise OSError("Short range response")
                temporary = path.with_suffix(".tmp")
                temporary.write_bytes(content)
                temporary.replace(path)
                return
            except Exception:
                if attempt == 7:
                    raise
                time.sleep(min(2 ** attempt, 15))

    start_time = time.time()
    with concurrent.futures.ThreadPoolExecutor(args.workers) as executor:
        for i, _ in enumerate(executor.map(fetch, chunks), 1):
            if i % 16 == 0:
                print(i, "/", len(chunks), "parts; elapsed", time.time() - start_time, flush=True)
    temporary = args.destination.with_suffix(args.destination.suffix + ".joined")
    digest = hashlib.sha256()
    with temporary.open("wb") as stream:
        for start in chunks:
            content = (parts / str(start)).read_bytes()
            digest.update(content)
            stream.write(content)
    checksum = digest.hexdigest()
    assert checksum.startswith(args.expected_prefix), checksum
    assert temporary.stat().st_size == size
    temporary.replace(args.destination)
    print("sha256", checksum, "bytes", size, "seconds", time.time() - start_time, flush=True)


if __name__ == "__main__":
    main()
