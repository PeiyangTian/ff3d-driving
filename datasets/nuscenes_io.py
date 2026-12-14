"""nuScenes access shared by perception, geometry and eval: frames with calibration, annotated boxes and
LiDAR in the reference camera.

The reference ego frame is the ego pose of the reference *camera* sample_data (image timestamp), not the
sample's LiDAR pose. The camera fires up to ~50 ms before the sweep ends; at 15 m/s that is about 0.5 m.
"""
import functools
import hashlib
import json
import os
import re
import uuid

import numpy as np
from pyquaternion import Quaternion

ROOT = os.environ.get("FF3D_ROOT", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = f"{ROOT}/data"
VERSION = os.environ.get("FF3D_NUSC_VERSION", "v1.0-mini")
DATAROOT = os.environ.get("FF3D_DATAROOT", f"{DATA}/nuscenes")
OUTPUT_SET = os.environ.get("FF3D_OUTPUT_SET", "")
if OUTPUT_SET and (OUTPUT_SET in (".", "..") or "/" in OUTPUT_SET or "\\" in OUTPUT_SET):
    raise ValueError("FF3D_OUTPUT_SET must be a single directory name")
OUT = f"{ROOT}/outputs" + (f"/{OUTPUT_SET}" if OUTPUT_SET else "")
# The version tag pins the projection/visibility recipe; inputs remain isolated by metadata and dataroot.
CACHE = f"{OUT}/cache/nusc_v1_{VERSION}_{hashlib.sha256(DATAROOT.encode()).hexdigest()[:12]}"
NIGHT_PATTERN = r"\bnight(?:time)?\b"
RAIN_PATTERN = r"\brain(?:y|ing|fall|s)?\b"


def scene_conditions(description):
    """Metadata-only conditions; whole words avoid labelling a train crossing as rain."""
    night = bool(re.search(NIGHT_PATTERN, description, re.IGNORECASE))
    rain = bool(re.search(RAIN_PATTERN, description, re.IGNORECASE))
    return dict(night=night, rain=rain, condition="night" if night else "rain" if rain else "day_clear")


@functools.lru_cache(maxsize=1)
def nusc(version=None):
    from nuscenes.nuscenes import NuScenes
    return NuScenes(version or VERSION, dataroot=DATAROOT, verbose=False)


def load_clips(path=None):
    with open(path or os.environ.get("FF3D_CLIPS", f"{OUT}/clips.json")) as f:
        clips = json.load(f)
    count, index = int(os.environ.get("FF3D_SHARDS", "1")), int(os.environ.get("FF3D_SHARD", "0"))
    if count < 1 or not 0 <= index < count:
        raise ValueError("Require FF3D_SHARDS >= 1 and 0 <= FF3D_SHARD < FF3D_SHARDS")
    return clips[index::count]


def _mat(rec):
    T = np.eye(4)
    T[:3, :3] = Quaternion(rec["rotation"]).rotation_matrix
    T[:3, 3] = rec["translation"]
    return T


@functools.lru_cache(maxsize=32768)
def frame(token):
    """Path, timestamp, intrinsics, sensor-to-ego and ego-to-global (at this frame's own timestamp)."""
    n = nusc()
    sd = n.get("sample_data", token)
    cs = n.get("calibrated_sensor", sd["calibrated_sensor_token"])
    return dict(token=token, path=n.get_sample_data_path(token), timestamp=sd["timestamp"],
                sample_token=sd["sample_token"], size=(sd["width"], sd["height"]),
                K=np.array(cs["camera_intrinsic"]) if cs["camera_intrinsic"] else None,
                T_ego_sensor=_mat(cs), T_global_ego=_mat(n.get("ego_pose", sd["ego_pose_token"])))


def cam_to_ego(f, xyz):
    """Points (..., 3) from the camera frame of `f` to its ego frame (x forward, y left, z up)."""
    return np.asarray(xyz) @ f["T_ego_sensor"][:3, :3].T + f["T_ego_sensor"][:3, 3]


def _ground_truth(ref_token):
    """Annotated boxes the reference camera sees, with centres in the camera frame and the reference ego frame.
    `label` is the nuScenes detection class, or None for categories the benchmark does not score."""
    from nuscenes.eval.detection.utils import category_to_detection_name
    from nuscenes.utils.geometry_utils import BoxVisibility, view_points
    n = nusc()
    f = frame(ref_token)
    W, H = f["size"]
    # get_sample_data moves the boxes with this camera's own ego pose, which is what we want
    _, boxes, K = n.get_sample_data(ref_token, box_vis_level=BoxVisibility.ANY)
    out = []
    for b in boxes:
        ann = n.get("sample_annotation", b.token)
        label = category_to_detection_name(ann["category_name"])
        uv = view_points(b.corners(), K, normalize=True)[:2]
        cu, cv = view_points(b.center[:, None], K, normalize=True)[:2, 0]
        c_ego = cam_to_ego(f, b.center)
        heading = f["T_ego_sensor"][:3, :3] @ b.rotation_matrix[:, 0]  # the box x axis points forward
        vel = n.box_velocity(b.token)[:2]
        out.append(dict(
            ann_token=b.token, instance_token=ann["instance_token"], label=label, category=ann["category_name"],
            center=c_ego.tolist(), center_cam=b.center.tolist(), wlh=b.wlh.tolist(),
            yaw=float(np.arctan2(heading[1], heading[0])),
            box2d=[float(np.clip(uv[0].min(), 0, W - 1)), float(np.clip(uv[1].min(), 0, H - 1)),
                   float(np.clip(uv[0].max(), 0, W - 1)), float(np.clip(uv[1].max(), 0, H - 1))],
            center_in_image=bool(0 <= cu < W and 0 <= cv < H),
            visibility=int(ann["visibility_token"]), num_pts=ann["num_lidar_pts"] + ann["num_radar_pts"],
            attributes=[n.get("attribute", t)["name"] for t in ann["attribute_tokens"]],
            speed=None if np.isnan(vel).any() else float(np.hypot(*vel)),
            range=float(np.hypot(c_ego[0], c_ego[1]))))
    return out


def ground_truth(ref_token):
    """Cache the unchanged camera-timestamp box conversion across model/scale runs."""
    path = f"{CACHE}/gt/{ref_token}.json"
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    result = _ground_truth(ref_token)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    temp = f"{path}.{uuid.uuid4().hex}.tmp"
    with open(temp, "w") as f:
        json.dump(result, f)
    os.replace(temp, path)
    return result


def visible(uv, z, hw, half=(6, 20), tol=(1.1, 0.3)):
    """Occlusion test for projected LiDAR. The LiDAR sits above the camera and sees background the camera
    cannot; those points land on foreground pixels. Splat every point as a small rectangle (about the gap
    between neighbouring returns) into a z-buffer and keep the points that are not behind it."""
    H, W = hw
    buf = np.full((H, W), np.inf, np.float32)
    u, v = np.round(uv[:, 0]).astype(int), np.round(uv[:, 1]).astype(int)
    for i in np.argsort(-z):  # far to near, so the nearest point wins
        buf[max(v[i] - half[1], 0):v[i] + half[1] + 1, max(u[i] - half[0], 0):u[i] + half[0] + 1] = z[i]
    return z <= buf[v, u] * tol[0] + tol[1]


def _lidar_in_camera(ref_token, occlusion_filter=True):
    """The keyframe LiDAR sweep in the reference camera: pixels (N, 2) and camera-frame points (N, 3).
    Chain: lidar -> ego at sweep time -> global -> ego at image time -> camera (same as the devkit)."""
    from nuscenes.utils.data_classes import LidarPointCloud
    f = frame(ref_token)
    lidar = frame(nusc().get("sample", f["sample_token"])["data"]["LIDAR_TOP"])
    pts = LidarPointCloud.from_file(lidar["path"]).points[:3]
    T = np.linalg.inv(f["T_ego_sensor"]) @ np.linalg.inv(f["T_global_ego"]) @ lidar["T_global_ego"] @ lidar["T_ego_sensor"]
    xyz = (T[:3, :3] @ pts + T[:3, 3:4]).T
    xyz = xyz[xyz[:, 2] > 1.0]
    uv = (f["K"] @ xyz.T).T
    uv = uv[:, :2] / uv[:, 2:3]
    W, H = f["size"]
    keep = (uv[:, 0] >= 0) & (uv[:, 0] <= W - 1) & (uv[:, 1] >= 0) & (uv[:, 1] <= H - 1)
    uv, xyz = uv[keep], xyz[keep]
    if occlusion_filter:
        keep = visible(uv, xyz[:, 2], (H, W))
        uv, xyz = uv[keep], xyz[keep]
    return uv, xyz


def lidar_in_camera(ref_token, occlusion_filter=True):
    """Cache projected LiDAR once; occlusion-filtered and raw projections have separate keys."""
    path = f"{CACHE}/lidar/{ref_token}_{int(occlusion_filter)}.npz"
    if os.path.exists(path):
        with np.load(path) as data:
            return data["uv"], data["xyz"]
    uv, xyz = _lidar_in_camera(ref_token, occlusion_filter)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    temp = f"{path}.{uuid.uuid4().hex}.tmp.npz"
    np.savez_compressed(temp, uv=uv, xyz=xyz)
    os.replace(temp, path)
    return uv, xyz


def clip_info(clip):
    """Per-clip context for error breakdowns: ego speed over the clip (m/s) and night / rain from the scene text."""
    first, last = frame(clip["sample_data_tokens"][0]), frame(clip["sample_data_tokens"][-1])
    seconds = (last["timestamp"] - first["timestamp"]) / 1e6
    moved = np.linalg.norm(last["T_global_ego"][:3, 3] - first["T_global_ego"][:3, 3])
    scene = next(sc for sc in nusc().scene if sc["name"] == clip["scene"])
    return dict(ego_speed=float(moved / seconds) if seconds > 0 else 0.0,
                location=nusc().get("log", scene["log_token"])["location"], **scene_conditions(scene["description"]))


def clip_image_paths(clip):
    """Image paths of a clip's frames for any dataset (clips.json `dataset`: nuscenes, kitti). The only
    place where the reconstruction scripts depend on the dataset."""
    if clip.get("dataset", "nuscenes") == "kitti":
        from kitti_io import frame as kitti_frame
        return [kitti_frame(t)["path"] for t in clip["sample_data_tokens"]]
    return [frame(t)["path"] for t in clip["sample_data_tokens"]]


def clip_frames(clip):
    """Frame dicts of a clip's frames for any dataset. Both have path, size and K; nuScenes frames carry
    T_global_ego / T_ego_sensor, KITTI frames T_world_cam (camera 2 to world)."""
    if clip.get("dataset", "nuscenes") == "kitti":
        from kitti_io import frame as kitti_frame
        return [kitti_frame(t) for t in clip["sample_data_tokens"]]
    return [frame(t) for t in clip["sample_data_tokens"]]
