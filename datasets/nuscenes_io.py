"""nuScenes access shared by perception, geometry and eval: frames with calibration, annotated boxes and
LiDAR in the reference camera.

The reference ego frame is the ego pose of the reference *camera* sample_data (image timestamp), not the
sample's LiDAR pose. The camera fires up to ~50 ms before the sweep ends; at 15 m/s that is about 0.5 m.
"""
import functools
import json
import os

import numpy as np
from pyquaternion import Quaternion

ROOT = os.environ.get("FF3D_ROOT", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = f"{ROOT}/data"
OUT = f"{ROOT}/outputs"


@functools.lru_cache(maxsize=1)
def nusc(version="v1.0-mini"):
    from nuscenes.nuscenes import NuScenes
    return NuScenes(version, dataroot=f"{DATA}/nuscenes", verbose=False)


def load_clips(path=None):
    with open(path or f"{OUT}/clips.json") as f:
        return json.load(f)


def _mat(rec):
    T = np.eye(4)
    T[:3, :3] = Quaternion(rec["rotation"]).rotation_matrix
    T[:3, 3] = rec["translation"]
    return T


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


def ground_truth(ref_token):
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


def lidar_in_camera(ref_token, occlusion_filter=True):
    """The keyframe LiDAR sweep in the reference camera: pixels (N, 2) and camera-frame points (N, 3).
    Chain: lidar -> ego at sweep time -> global -> ego at image time -> camera (same as the devkit)."""
    from nuscenes.utils.data_classes import LidarPointCloud
    f = frame(ref_token)
    l = frame(nusc().get("sample", f["sample_token"])["data"]["LIDAR_TOP"])
    pts = LidarPointCloud.from_file(l["path"]).points[:3]
    T = np.linalg.inv(f["T_ego_sensor"]) @ np.linalg.inv(f["T_global_ego"]) @ l["T_global_ego"] @ l["T_ego_sensor"]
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


def clip_info(clip):
    """Per-clip context for error breakdowns: ego speed over the clip (m/s) and night / rain from the scene text."""
    first, last = frame(clip["sample_data_tokens"][0]), frame(clip["sample_data_tokens"][-1])
    seconds = (last["timestamp"] - first["timestamp"]) / 1e6
    moved = np.linalg.norm(last["T_global_ego"][:3, 3] - first["T_global_ego"][:3, 3])
    text = next(sc["description"] for sc in nusc().scene if sc["name"] == clip["scene"]).lower()
    return dict(ego_speed=float(moved / seconds) if seconds > 0 else 0.0, night="night" in text, rain="rain" in text)
