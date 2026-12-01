"""Write outputs/clips.json (see docs/interfaces.md): clips of N consecutive camera frames that end at a keyframe.
The last frame is the reference frame, so a clip only uses the past (causal).
Usage: python datasets/make_clips.py [--scenes scene-0061 ...] [--camera CAM_FRONT] [--frames 8] [--every 4]"""
import argparse
import json
import os

from nuscenes.nuscenes import NuScenes

ROOT = os.environ.get("FF3D_ROOT", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ap = argparse.ArgumentParser()
# two mini_val scenes, one with turns and a lead vehicle, one waiting at an intersection, one at night after rain
ap.add_argument("--scenes", nargs="+", default=["scene-0103", "scene-0916", "scene-0061", "scene-0553", "scene-1094"])
ap.add_argument("--camera", default="CAM_FRONT")
ap.add_argument("--frames", type=int, default=8, help="frames per clip, consecutive at the camera rate (12 Hz)")
ap.add_argument("--every", type=int, default=4, help="use every k-th keyframe as a reference frame")
ap.add_argument("--out", default=f"{ROOT}/outputs/clips.json")
args = ap.parse_args()

nusc = NuScenes("v1.0-mini", dataroot=f"{ROOT}/data/nuscenes", verbose=False)
clips = []
for scene in nusc.scene:
    if scene["name"] not in args.scenes:
        continue
    tok, k = scene["first_sample_token"], 0
    while tok:
        sample = nusc.get("sample", tok)
        if k % args.every == 0:
            tokens = [sample["data"][args.camera]]
            while len(tokens) < args.frames and nusc.get("sample_data", tokens[0])["prev"]:
                tokens.insert(0, nusc.get("sample_data", tokens[0])["prev"])
            if len(tokens) == args.frames:  # skip keyframes too close to the start of the scene
                clips.append(dict(clip_id=f"{scene['name']}_{args.camera}_{k:03d}", dataset="nuscenes",
                                  scene=scene["name"], camera=args.camera,
                                  sample_data_tokens=tokens, ref_index=args.frames - 1))
        tok, k = sample["next"], k + 1
    print(scene["name"], "|", scene["description"])

os.makedirs(os.path.dirname(args.out), exist_ok=True)
with open(args.out, "w") as f:
    json.dump(clips, f, indent=1)
print(len(clips), "clips ->", args.out)
