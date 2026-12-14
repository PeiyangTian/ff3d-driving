"""Travelled distance from wheel odometry (nuScenes CAN bus expansion), for the ego-motion scale without the
dataset's ego poses (lift.py, `ego_motion_can`). `zoe_veh_info` has the four wheel speeds in rpm at 100 Hz.
We use the mean of the two rear wheels to reduce sensitivity to driven-wheel traction slip. This does not
guarantee slip-free odometry. Speed is integrated between camera timestamps (trapezoids on the 100 Hz series).
The wheel radius is the one in the devkit's CAN bus tutorial (0.305 m); lift.py's sanity check compares the
result with the ego-pose distance on train scenes. The CAN timestamps are message-receipt timestamps; no
additional timing offset is fitted. Integrated path length approximates camera-translation chord distance.
Scenes in the devkit's `can_blacklist` (and any scene without the file) have no CAN data and give None."""
import functools
import os

import numpy as np

WHEEL_RADIUS = 0.305  # m
MAX_GAP_US = 50_000   # a hole longer than this in the 100 Hz series around a frame makes its distance unknown
CAN_ROOT = os.environ.get("FF3D_CAN_ROOT")  # folder that holds can_bus/; default: the nuScenes data root


def speed_from_rpm(rpm):
    return np.asarray(rpm, float) * 2 * np.pi * WHEEL_RADIUS / 60


def travelled(utime, speed, t0, t1, max_gap=MAX_GAP_US):
    """Distance (m) covered between microsecond timestamps t0 and t1 (either order) by a vehicle with the
    given speed samples. None when the samples do not cover the interval without a long gap."""
    utime, speed = np.asarray(utime, np.int64), np.asarray(speed, float)
    lo, hi = min(t0, t1), max(t0, t1)
    if len(utime) < 2 or utime[0] > lo or utime[-1] < hi:
        return None
    inside = (utime > lo) & (utime < hi)
    t = np.r_[lo, utime[inside], hi]
    if np.max(np.diff(t)) > max_gap:
        return None
    v = np.interp(t, utime, speed)
    return float(np.sum((v[1:] + v[:-1]) / 2 * np.diff(t)) / 1e6)


@functools.lru_cache(maxsize=4)
def can_bus(dataroot):
    from nuscenes.can_bus.can_bus_api import NuScenesCanBus
    return NuScenesCanBus(dataroot=dataroot)


@functools.lru_cache(maxsize=256)
def wheel_series(scene, dataroot):
    """(utime, rear-wheel speed in m/s) of a scene, or None without CAN data."""
    bus = can_bus(CAN_ROOT or dataroot)
    if int(scene.split("-")[1]) in bus.can_blacklist:
        return None
    try:
        msgs = bus.get_messages(scene, "zoe_veh_info")
    except Exception:  # the devkit raises a bare Exception for a missing file
        return None
    if not msgs:
        return None
    utime = np.array([m["utime"] for m in msgs], np.int64)
    speed = speed_from_rpm([(m["RL_wheel_speed"] + m["RR_wheel_speed"]) / 2 for m in msgs])
    order = np.argsort(utime)
    return utime[order], speed[order]


def distances_to_reference(scene, timestamps, ref, dataroot):
    """Travelled distance from every frame to the reference frame (array, NaN where unknown), or None for a
    scene without CAN data."""
    series = wheel_series(scene, dataroot)
    if series is None:
        return None
    out = [travelled(*series, timestamps[i], timestamps[ref]) for i in range(len(timestamps))]
    return np.array([np.nan if d is None else d for d in out])
