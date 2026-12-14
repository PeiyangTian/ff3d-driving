"""Render the pipeline stages for one clip (no inference).

python viz/stages.py mini scene-0061_CAM_FRONT_004 \
  --method 'lidar_oracle/native:center=LiDAR surface' \
  --method 'vggt/lidar:center=VGGT surface' \
  --method 'vggt/lidar:center_prior=VGGT prior' --smoke --out /path/stages
PDF/PNG plus an auditable JSON sidecar. All figure widths are exactly 6.5 inches.
"""
import argparse
import math
import textwrap

import matplotlib.pyplot as plt
from common import (
    add_arguments,
    draw_row,
    json_write,
    legend,
    load_clip,
    provenance,
    save_figure,
    setup,
)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_arguments(ap)
    ap.add_argument("clip_id")
    args = ap.parse_args()
    if args.out.with_suffix(".json").exists() and not args.overwrite:
        print("skip", args.out)
        return
    data, methods, depth = setup(args)
    clips = data.load_clips()
    clip = next(c for c in clips if c["clip_id"] == args.clip_id)
    extra = max(0, math.ceil((len(methods) + 2) / 2) - 3)
    height = 3.9 if args.title_note else 3.2 + .22 * extra
    fig = plt.figure(figsize=(6.5, height))
    gs = fig.add_gridspec(1, 4, width_ratios=[1, 1, 1, .85], left=.015, right=.975,
                          top=.76 if args.title_note else .81,
                          bottom=.43 if args.title_note else (1.28 + .22 * extra) / height, wspace=.3)
    record, inputs = draw_row(fig, [gs[0, i] for i in range(4)],
                              load_clip(data, clip, args.mask_source), methods, depth, args)
    fig.suptitle(f"{'MINI SMOKE ONLY | ' if args.smoke else ''}{args.clip_id}", y=.98, fontsize=8)
    if args.title_note:
        fig.text(.02, .91, "\n".join(textwrap.wrap(args.title_note, 110)), va="top", fontsize=7)
    fig.legend(handles=legend(methods), loc="lower center", bbox_to_anchor=(.5, .025), ncol=2, frameon=False)
    record["provenance"] = provenance(args, inputs)
    save_figure(fig, args.out)
    json_write(str(args.out) + ".json", record)
    print("saved", args.out)


if __name__ == "__main__":
    main()
