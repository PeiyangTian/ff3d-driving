"""SemanticKITTI / KITTI odometry access: frames with calibration and poses, and the labelled Velodyne scan
projected into camera 2 (the left colour camera, `image_2`).

Layout under KITTI_ROOT (default $FF3D_ROOT/data/kitti_odometry), as in the official archives:
  dataset/sequences/<seq>/calib.txt, times.txt    data_odometry_calib.zip
  dataset/sequences/<seq>/velodyne/<idx>.bin      data_odometry_velodyne.zip
  dataset/sequences/<seq>/labels/<idx>.label      data_odometry_labels.zip (SemanticKITTI)
  dataset/poses/<seq>.txt                         data_odometry_poses.zip (ground-truth camera-0 poses)
  dataset/sequences/<seq>/image_2/<idx>.png       data_odometry_color.zip, or links into the raw recordings
                                                  (`python datasets/kitti_io.py link <seq>`, see RAW)
Frame tokens are "<seq>/<idx>" (for example "08/000107"), so clips.json keeps its nuScenes format.
Camera frames are KITTI's rectified camera frames: x right, y down, z forward (OpenCV), metres. 10 Hz.
The camera is triggered when the rotating Velodyne faces forward, so the scan and the image of a frame see
moving objects at the same instant (to a few ms); no motion compensation is needed in the camera's view.

Usage: python datasets/kitti_io.py link <seq> [--offset k]   link image_2/ into the raw recording
       python datasets/kitti_io.py overlay <seq> <idx> <out.png>   scan on the image, coloured by depth/label
       python datasets/kitti_io.py check_offset <seq>   which raw frame matches odometry frame 0 (timestamps, edges)
"""
import functools
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nuscenes_io import DATA, visible  # noqa: E402

KITTI_ROOT = os.environ.get("KITTI_ROOT", f"{DATA}/kitti_odometry")

# Odometry sequence -> raw recording and the raw frame index of odometry frame 0 (odometry devkit
# readme). Sequence 03 (2011_09_26_drive_0067) is not in the public raw release.
RAW = {"00": ("2011_10_03", "2011_10_03_drive_0027_sync", 0), "01": ("2011_10_03", "2011_10_03_drive_0042_sync", 0),
       "02": ("2011_10_03", "2011_10_03_drive_0034_sync", 0), "04": ("2011_09_30", "2011_09_30_drive_0016_sync", 0),
       "05": ("2011_09_30", "2011_09_30_drive_0018_sync", 0), "06": ("2011_09_30", "2011_09_30_drive_0020_sync", 0),
       "07": ("2011_09_30", "2011_09_30_drive_0027_sync", 0), "08": ("2011_09_30", "2011_09_30_drive_0028_sync", 1100),
       "09": ("2011_09_30", "2011_09_30_drive_0033_sync", 0), "10": ("2011_09_30", "2011_09_30_drive_0034_sync", 0)}

# SemanticKITTI label ids (semantic-kitti.yaml). The ids from 252 up are the moving versions of the classes
# that can move; MOVING_BASE maps them to the static id of the same class.
MOVABLE = {10: "car", 11: "bicycle", 13: "bus", 15: "motorcycle", 16: "on-rails", 18: "truck",
           20: "other-vehicle", 30: "person", 31: "bicyclist", 32: "motorcyclist"}
MOVING_BASE = {252: 10, 253: 31, 254: 30, 255: 32, 256: 16, 257: 13, 258: 18, 259: 20}
BACKGROUND = {40: "road", 44: "parking", 48: "sidewalk", 49: "other-ground", 50: "building", 51: "fence",
              52: "other-structure", 60: "lane-marking", 70: "vegetation", 71: "trunk", 72: "terrain",
              80: "pole", 81: "traffic-sign", 99: "other-object"}
# Coarse groups for comparing moving and static objects of the same kind.
GROUP = {10: "car", 30: "person", 11: "two-wheeler", 15: "two-wheeler", 31: "two-wheeler", 32: "two-wheeler",
         13: "large-vehicle", 16: "large-vehicle", 18: "large-vehicle", 20: "large-vehicle"}
# Occlusion splat for the HDL-64E seen from camera 2: neighbouring returns are about 0.17 deg apart in
# azimuth and 0.33-0.5 deg in elevation, i.e. ~2 px and 4-6 px at f = 707 px (nuscenes_io uses (6, 20) px
# for the 32-beam nuScenes LiDAR at f = 1266 px).
SPLAT_HALF = (2, 4)


def seq_dir(seq):
    return f"{KITTI_ROOT}/dataset/sequences/{seq}"


@functools.lru_cache(maxsize=None)
def calib(seq):
    """K (3x3) of camera 2 and the Velodyne -> camera-2 transform (4x4); also camera 2 -> camera 0."""
    rows = {}
    with open(f"{seq_dir(seq)}/calib.txt") as f:
        for line in f:
            if ":" in line:
                key, vals = line.split(":", 1)
                rows[key.strip()] = np.array([float(x) for x in vals.split()])
    P2 = rows["P2"].reshape(3, 4)
    K = P2[:, :3].copy()
    # The rectified cameras differ only by a translation: P2 = K [I | b], with b in camera-0 coordinates.
    b = np.linalg.solve(K, P2[:, 3])
    T_cam0_velo = np.eye(4)
    T_cam0_velo[:3] = rows["Tr"].reshape(3, 4)
    T_cam2_cam0 = np.eye(4)
    T_cam2_cam0[:3, 3] = b
    return dict(K=K, T_cam_velo=T_cam2_cam0 @ T_cam0_velo, T_cam0_cam=np.linalg.inv(T_cam2_cam0))


@functools.lru_cache(maxsize=None)
def poses(seq):
    """Ground-truth camera-2 -> world poses (N, 4, 4); the world is camera 0 of the first frame."""
    p = np.loadtxt(f"{KITTI_ROOT}/dataset/poses/{seq}.txt").reshape(-1, 3, 4)
    T = np.tile(np.eye(4), (len(p), 1, 1))
    T[:, :3] = p
    return T @ calib(seq)["T_cam0_cam"]


@functools.lru_cache(maxsize=None)
def times(seq):
    return np.atleast_1d(np.loadtxt(f"{seq_dir(seq)}/times.txt"))


@functools.lru_cache(maxsize=None)
def image_size(seq):
    from PIL import Image
    with Image.open(f"{seq_dir(seq)}/image_2/000000.png") as im:
        return im.size


def frame(token):
    """Path, timestamp (s from the start of the sequence), size, K, Velodyne -> camera and camera -> world."""
    seq, idx = token.split("/")
    i, c = int(idx), calib(seq)
    return dict(token=token, seq=seq, idx=i, path=f"{seq_dir(seq)}/image_2/{idx}.png", timestamp=float(times(seq)[i]),
                size=image_size(seq), K=c["K"], T_cam_velo=c["T_cam_velo"], T_world_cam=poses(seq)[i])


def scan(token):
    """Velodyne points (N, 3) in the Velodyne frame and their SemanticKITTI label (N,) as (semantic, instance)."""
    seq, idx = token.split("/")
    pts = np.fromfile(f"{seq_dir(seq)}/velodyne/{idx}.bin", np.float32).reshape(-1, 4)[:, :3]
    lab = np.fromfile(f"{seq_dir(seq)}/labels/{idx}.label", np.uint32)
    assert len(lab) == len(pts), f"{token}: {len(lab)} labels for {len(pts)} points"
    return pts, (lab & 0xFFFF).astype(np.int32), (lab >> 16).astype(np.int32)


def project(xyz_velo, T_cam_velo, K, size, min_depth=1.0):
    """Camera-frame points, pixels and the index of the kept points, for points in front of the camera
    (z > min_depth) that land inside the image."""
    xyz = xyz_velo @ T_cam_velo[:3, :3].T + T_cam_velo[:3, 3]
    keep = np.nonzero(xyz[:, 2] > min_depth)[0]
    uv = xyz[keep] @ K.T
    uv = uv[:, :2] / uv[:, 2:3]
    W, H = size
    inside = (uv[:, 0] >= 0) & (uv[:, 0] <= W - 1) & (uv[:, 1] >= 0) & (uv[:, 1] <= H - 1)
    keep = keep[inside]
    return xyz[keep], uv[inside], keep


def lidar_in_camera(token, occlusion_filter=True):
    """The labelled scan in camera 2: pixels (N, 2), camera-frame points (N, 3), semantic id (N,), instance id
    (N,). The Velodyne sits 0.27 m behind and 0.08 m above camera 2 and sees some background the camera cannot;
    the occlusion filter of nuscenes_io.visible removes those points (splat size SPLAT_HALF)."""
    f = frame(token)
    pts, sem, inst = scan(token)
    xyz, uv, keep = project(pts, f["T_cam_velo"], f["K"], f["size"])
    sem, inst = sem[keep], inst[keep]
    if occlusion_filter:
        W, H = f["size"]
        ok = visible(uv, xyz[:, 2], (H, W), half=SPLAT_HALF)
        uv, xyz, sem, inst = uv[ok], xyz[ok], sem[ok], inst[ok]
    return uv, xyz, sem, inst


def category(sem):
    """'background', 'static_object' (a class that can move, standing still), 'moving', or '' (unlabeled,
    outlier) per point."""
    sem = np.asarray(sem)
    out = np.full(sem.shape, "", dtype=object)
    out[np.isin(sem, list(BACKGROUND))] = "background"
    out[np.isin(sem, list(MOVABLE))] = "static_object"
    out[sem >= 252] = "moving"
    return out.astype(str)


def base_class(sem):
    """Static class id of a moving label, otherwise the label itself."""
    sem = np.asarray(sem)
    out = sem.copy()
    for m, b in MOVING_BASE.items():
        out[sem == m] = b
    return out


def link_raw_images(seq, offset=None):
    """Fill dataset/sequences/<seq>/image_2/ with symlinks into raw_rgb/<date>/<drive>/image_02/data/."""
    date, drive, start = RAW[seq]
    start = start if offset is None else offset
    src = f"{KITTI_ROOT}/raw_rgb/{date}/{drive}/image_02/data"
    dst = f"{seq_dir(seq)}/image_2"
    os.makedirs(dst, exist_ok=True)
    n = len(times(seq))
    missing = 0
    for i in range(n):
        target = f"{src}/{start + i:010d}.png"
        if not os.path.exists(target):
            missing += 1
            continue
        link = f"{dst}/{i:06d}.png"
        if os.path.lexists(link):
            os.remove(link)
        os.symlink(target, link)
    print(f"{seq}: linked {n - missing} of {n} frames to {src} (raw index = odometry index + {start}); {missing} missing")


def overlay(token, out, max_depth=60.0):
    """Image with the projected scan on top: left half coloured by depth, right half by category."""
    import cv2
    f = frame(token)
    img = cv2.imread(f["path"])
    uv, xyz, sem, _ = lidar_in_camera(token)
    cat = category(sem)
    a, b = img.copy(), img.copy()
    d = np.clip(xyz[:, 2] / max_depth, 0, 1)
    colors = cv2.applyColorMap((255 * (1 - d)).astype(np.uint8)[:, None], cv2.COLORMAP_JET)[:, 0]
    palette = {"background": (160, 160, 160), "static_object": (255, 128, 0), "moving": (0, 0, 255), "": (0, 255, 255)}
    for (u, v), c, k in zip(np.round(uv).astype(int), colors, cat):
        cv2.circle(a, (u, v), 1, tuple(int(x) for x in c), -1)
        cv2.circle(b, (u, v), 1, palette[k], -1)
    cv2.putText(a, f"{token} depth 0-{max_depth:.0f} m (red near)", (8, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    cv2.putText(b, "grey background, blue static movable, red moving, yellow unlabeled", (8, 20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    cv2.imwrite(out, np.concatenate([a, b], 0))
    print("wrote", out)


def check_offset(seq, n_frames=40, offsets=range(-3, 4)):
    """Which raw frame belongs to odometry frame i? Two independent checks of RAW[seq]:
    1. timestamps: odometry times.txt against the raw image_02/timestamps.txt, for every candidate offset;
    2. geometry: image gradient at the scan's depth edges (near side of a >1 m jump between neighbouring
       projected points), relative to the gradient at all scan pixels. The right image peaks.
    Prints one line per offset."""
    import datetime

    import cv2
    date, drive, start = RAW[seq]
    src = f"{KITTI_ROOT}/raw_rgb/{date}/{drive}/image_02"
    t_odo = times(seq)
    if os.path.exists(f"{src}/timestamps.txt"):
        raw = [datetime.datetime.strptime(s.strip()[:26], "%Y-%m-%d %H:%M:%S.%f") for s in open(f"{src}/timestamps.txt") if s.strip()]
        t_raw = np.array([(t - raw[0]).total_seconds() for t in raw])
        for k in offsets:
            a = start + k
            m = min(len(t_odo), len(t_raw) - a)
            if a < 0 or m <= 0:
                continue
            d = (t_raw[a:a + m] - t_raw[a]) - (t_odo[:m] - t_odo[0])
            print(f"timestamps offset {k:+d}: max |odometry - raw| over {m} frames = {np.abs(d).max() * 1e3:.2f} ms")
    else:
        print("no raw timestamps.txt; geometry check only")
    c = calib(seq)
    idx = np.linspace(0, len(t_odo) - 1, n_frames).astype(int)
    for k in offsets:
        ratios = []
        for i in idx:
            path = f"{src}/data/{start + i + k:010d}.png"
            if not os.path.exists(path):
                continue
            img = cv2.imread(path, cv2.IMREAD_GRAYSCALE).astype(np.float32)
            g = np.hypot(cv2.Sobel(img, cv2.CV_32F, 1, 0), cv2.Sobel(img, cv2.CV_32F, 0, 1))
            pts, _, _ = scan(f"{seq}/{i:06d}")
            xyz, uv, _ = project(pts, c["T_cam_velo"], c["K"], (img.shape[1], img.shape[0]))
            u, v = np.round(uv).astype(int).T
            zbuf = np.full(img.shape, np.inf, np.float32)
            np.minimum.at(zbuf, (v, u), xyz[:, 2].astype(np.float32))
            # depth edge: a point at least 1 m nearer than a projected point within 3 px to its left or right
            near_edge = np.zeros(len(u), bool)
            for du in (-3, -2, 2, 3):
                uu = np.clip(u + du, 0, img.shape[1] - 1)
                zn = zbuf[v, uu]
                near_edge |= np.isfinite(zn) & (zn > xyz[:, 2] + 1.0)
            if near_edge.sum() >= 20:
                ratios.append(g[v[near_edge], u[near_edge]].mean() / g[v, u].mean())
        print(f"geometry offset {k:+d}: edge/all gradient ratio {np.mean(ratios):.3f} over {len(ratios)} frames"
              if ratios else f"geometry offset {k:+d}: no frames")


if __name__ == "__main__":
    if sys.argv[1] == "link":
        link_raw_images(sys.argv[2], int(sys.argv[4]) if len(sys.argv) > 4 else None)
    elif sys.argv[1] == "overlay":
        overlay(f"{sys.argv[2]}/{int(sys.argv[3]):06d}", sys.argv[4])
    elif sys.argv[1] == "check_offset":
        check_offset(sys.argv[2])
    else:
        sys.exit(__doc__)
