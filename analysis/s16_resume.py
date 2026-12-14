"""Preserve the previous hand-back, then resume only remaining S16 work.

Usage: python analysis/s16_resume.py. No polling or Git operations occur here.
"""
import os
import shutil
from pathlib import Path

P = Path("/mnt/workspace/users/tianjun/research/cs543")
run = P / "runs/s16"
attempt = int(os.environ.get("S16_ATTEMPT", "2"))
assert attempt >= 2
previous = attempt-1
snapshot = run / f"attempt{previous}"
snapshot.mkdir(exist_ok=True)
for name in ("README.md", "STATUS.md", "COMMANDS.md", "PROTOCOL.md", f"HANDBACK_{previous}.md", f"FAILED_{previous}",
             "manifest.json", "selection.json", "execution.json", "resources.json", "final_tables.md",
             "val_table.md", "traincal_table.md", "val_metrics.json", "traincal_metrics.json"):
    source = run / name
    if source.exists() and not (snapshot / name).exists():
        shutil.copyfile(source, snapshot / name)
for name in ("commands", "heads", "params", "rows", "depth", "kitti_heads"):
    source = run / name
    if source.exists() and not (snapshot / name).exists():
        shutil.copytree(source, snapshot / name)
terminal = P / f"gates/s16_done_{previous}"
if terminal.exists() and not (snapshot / terminal.name).exists():
    shutil.copyfile(terminal, snapshot / terminal.name)
os.environ["S16_ATTEMPT"] = str(attempt)
from s16_driver import main

main()
