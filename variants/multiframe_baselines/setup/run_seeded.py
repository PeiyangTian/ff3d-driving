"""Run one pipeline stage with explicit seeds, without adding torch to CPU-only workers.

Usage: python setup/run_seeded.py path/to/stage.py [stage arguments...]
"""
import os
import random
import runpy
import sys

import cv2
import numpy as np

seed = int(os.environ.get("FF3D_SEED", 543))
random.seed(seed)
np.random.seed(seed)
cv2.setRNGSeed(seed)
cv2.setNumThreads(int(os.environ.get("FF3D_CV_THREADS", "1")))
stage, sys.argv = sys.argv[1], sys.argv[1:]
# run_path does not give scripts their normal sibling-import search path.
sys.path.insert(0, os.path.dirname(os.path.abspath(stage)))
if os.path.basename(stage).startswith("recon_") or "perception" in stage:
    import torch
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)
runpy.run_path(stage, run_name="__main__")
