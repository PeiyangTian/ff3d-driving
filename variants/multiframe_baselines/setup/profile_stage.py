"""Record Linux child peak RSS and wall time without requiring the system `time` package.

Usage: python setup/profile_stage.py --out resources.json -- datasets/make_clips.py [arguments...]
"""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import resource
import subprocess
import sys
import time

ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument("--out", required=True)
ap.add_argument("command", nargs=argparse.REMAINDER)
args = ap.parse_args()
command = args.command[1:] if args.command[:1] == ["--"] else args.command
if not command:
    ap.error("Provide a Python stage and its arguments")
started = datetime.now(timezone.utc).isoformat()
tick = time.monotonic()
result = subprocess.run([sys.executable, *command])
usage = resource.getrusage(resource.RUSAGE_CHILDREN)
record = dict(command=[sys.executable, *command], cwd=str(Path.cwd()), start_utc=started,
              end_utc=datetime.now(timezone.utc).isoformat(), seconds=time.monotonic() - tick,
              peak_rss_bytes=usage.ru_maxrss * 1024, user_seconds=usage.ru_utime,
              system_seconds=usage.ru_stime, returncode=result.returncode)
Path(args.out).write_text(json.dumps(record, indent=2) + "\n")
raise SystemExit(result.returncode)
