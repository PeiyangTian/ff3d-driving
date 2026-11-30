"""Link the first N CAM_FRONT keyframes of a nuScenes scene into data/clips/<scene>_front/. Usage: python nuscenes_clips.py [scene_idx] [N]"""
import os, sys
from nuscenes.nuscenes import NuScenes

ROOT = os.environ.get("FF3D_ROOT", os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + "/data"
idx = int(sys.argv[1]) if len(sys.argv) > 1 else 0
n = int(sys.argv[2]) if len(sys.argv) > 2 else 8

nusc = NuScenes("v1.0-mini", dataroot=f"{ROOT}/nuscenes", verbose=False)
scene = nusc.scene[idx]
out = f"{ROOT}/clips/{scene['name']}_front"
os.makedirs(out, exist_ok=True)

tok = scene["first_sample_token"]
for i in range(n):
    sample = nusc.get("sample", tok)
    path = nusc.get_sample_data_path(sample["data"]["CAM_FRONT"])
    dst = f"{out}/{i:02d}.jpg"
    if not os.path.exists(dst):
        os.symlink(path, dst)
    tok = sample["next"]
    if not tok:
        break
print(scene["name"], "|", scene["description"], "->", out)
