"""Checks of the parallax and static-scene functions in analysis/parallax.py on synthetic geometry. No dataset or GPU.
Usage: python tests/test_parallax.py   (or pytest tests/test_parallax.py)"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "analysis"))
from parallax import (
    RATIO_CLIP,
    angle_to_direction,
    bin_index,
    camera_centres,
    clipped_log_ratio,
    combined_log_ratio,
    interpolate_pose,
    max_parallax_px,
    parallax_angle,
    quat_to_matrix,
    rigid_displacement,
    static_scene_depth_ratio,
)

F = 1266.4  # nuScenes CAM_FRONT focal length (px)


def test_parallax_of_a_known_point_and_camera_pair():
    # a camera 1 m to the left of the reference camera sees a point 10 m straight ahead under atan(1/10)
    angle = parallax_angle(np.array([[0.0, 0, 10]]), np.array([[-1.0, 0, 0]]))
    assert np.isclose(angle[0, 0], np.arctan2(1, 10))
    assert np.isclose(max_parallax_px(np.array([[0.0, 0, 10]]), np.array([[-1.0, 0, 0]]), F)[0], F * np.arctan2(1, 10))


def test_forward_motion_has_no_parallax_at_the_focus_of_expansion():
    centres = np.array([[0, 0, -b] for b in (0.5, 1.0, 2.0)])   # the camera drove 2 m forward
    on_axis, off_axis = np.array([[0, 0, 20.0]]), np.array([[5.0, 0, 20.0]])
    assert max_parallax_px(on_axis, centres, F)[0] < 1e-9
    # off the axis: the angle between the rays to (5, 0, 20) from the origin and from (0, 0, -2)
    expected = np.arctan2(5, 20) - np.arctan2(5, 22)
    assert np.isclose(max_parallax_px(off_axis, centres, F)[0], F * expected)
    assert np.isclose(angle_to_direction(off_axis, [0, 0, 1])[0], np.degrees(np.arctan2(5, 20)))
    assert max_parallax_px(off_axis, np.zeros((0, 3)), F)[0] == 0


def test_camera_centres_in_the_reference_frame():
    ref = np.eye(4)
    ref[:3, 3] = [10, 0, 0]                    # reference camera at x = 10 in the world, axes aligned
    ctx = np.tile(np.eye(4), (2, 1, 1))
    ctx[:, :3, 3] = [[10, 0, -1], [10, 0, -2]]  # earlier cameras behind it
    assert np.allclose(camera_centres(ref, ctx), [[0, 0, -1], [0, 0, -2]])


def forward_case(B, D, x=3.0, z=20.0):
    """Camera moved B forward over the clip, the object D forward (both along the optical axis): the predicted
    ratio of every context frame (constant speeds give the same ratio in each)."""
    steps = np.linspace(0.25, 1.0, 4)
    centres = np.array([[0, 0, -B * s] for s in steps])
    displacements = np.array([[0, 0, D * s] for s in steps])
    return static_scene_depth_ratio(np.array([[x, 1.0, z]]), centres, displacements)[0]


def huge(ratio):
    """Infinite, or a finite ratio far beyond the clip (rounding can leave parallel rays a hair apart)."""
    return np.all(~(ratio < 1e6))


def test_static_point_has_ratio_one():
    assert np.allclose(forward_case(B=3.0, D=0.0), 1.0)
    rng = np.random.default_rng(0)
    pts = rng.uniform([-10, -2, 5], [10, 2, 50], (100, 3))
    centres = rng.normal(0, 1, (7, 3))
    ratios = static_scene_depth_ratio(pts, centres, np.zeros((7, 3)))
    short = np.linalg.norm(centres, axis=1) < 0.5       # frames too near the reference camera give no prediction
    assert np.isnan(ratios[:, short]).all() and np.allclose(ratios[:, ~short], 1.0)
    assert np.allclose(combined_log_ratio(ratios), 0.0)
    assert np.isnan(combined_log_ratio(static_scene_depth_ratio(pts[:2], 0.1 * centres, np.zeros((7, 3))))).all()


def test_lead_vehicle_looks_farther_and_infinitely_far_at_ego_speed():
    assert np.allclose(forward_case(B=4.0, D=2.0), 4.0 / (4.0 - 2.0))    # B / (B - D) = 2
    assert huge(forward_case(B=4.0, D=4.0))                              # no image motion at all
    assert np.isinf(forward_case(B=4.0, D=5.0)).all()                    # moves away faster: rays diverge
    assert np.allclose(clipped_log_ratio(forward_case(B=4.0, D=4.0)), np.log(RATIO_CLIP[1]))
    # a small sideways drift must not turn "beyond infinity" into a near depth (the 3D closest point of the
    # skew rays did: it put this case at 0.36 of the true depth)
    steps = np.linspace(0.25, 1.0, 4)
    d = np.array([[0.02 * s, 0.01 * s, 5.0 * s] for s in steps])
    r = static_scene_depth_ratio(np.array([[1.0, 0.5, 25.0]]), np.array([[0, 0, -4.0 * s] for s in steps]), d)
    assert np.allclose(combined_log_ratio(r), np.log(RATIO_CLIP[1]))


def test_oncoming_vehicle_looks_too_near():
    assert np.allclose(forward_case(B=4.0, D=-4.0), 4.0 / 8.0)           # B / (B - D) = 0.5


def test_crossing_object_needs_the_general_triangulation():
    # the camera moved 1 m to the right (it was at x = -1); the object moved 0.5 m to the right as well, so its
    # disparity halves and it looks twice as far; moving the other way it looks 2/3 as far
    p, c = np.array([[0.0, 0, 10]]), np.array([[-1.0, 0, 0]])
    assert np.isclose(static_scene_depth_ratio(p, c, np.array([[0.5, 0, 0]]))[0, 0], 2.0)
    assert np.isclose(static_scene_depth_ratio(p, c, np.array([[-0.5, 0, 0]]))[0, 0], 1.0 / 1.5)
    # moving vertically, out of the epipolar plane, it shows no parallax change a static model could use
    assert np.isclose(static_scene_depth_ratio(p, c, np.array([[0, 0.5, 0]]))[0, 0], 1.0)
    # moving twice as far sideways as the camera: the rays meet behind the cameras
    assert np.isinf(static_scene_depth_ratio(p, c, np.array([[2.0, 0, 0]]))[0, 0])


def test_rigid_displacement_and_pose_interpolation():
    c, q = interpolate_pose(0.25, 0.0, [0, 0, 0], [1, 0, 0, 0], 1.0, [4, 0, 0], [np.cos(np.pi / 4), 0, 0, np.sin(np.pi / 4)])
    assert np.allclose(c, [1, 0, 0])
    assert np.isclose(2 * np.degrees(np.arccos(q[0])), 22.5)             # a quarter of the 90-degree turn
    c2, _ = interpolate_pose(-1.0, 0.0, [0, 0, 0], [1, 0, 0, 0], 1.0, [4, 0, 0], [1, 0, 0, 0])
    assert np.allclose(c2, [-4, 0, 0])                                    # extrapolates the same motion
    R = quat_to_matrix([np.cos(np.pi / 4), 0, 0, np.sin(np.pi / 4)])      # 90 degrees about z
    assert np.allclose(R @ [1, 0, 0], [0, 1, 0])
    # a box that only translated: every point moved by the same vector
    d = rigid_displacement(np.array([[1.0, 2, 3], [0, 0, 0]]), np.array([1.0, 0, 0]), np.eye(3), np.array([3.0, 0, 0]), np.eye(3))
    assert np.allclose(d, [[2, 0, 0], [2, 0, 0]])
    # a box that turned 90 degrees about its centre: the point in front of it came from its side
    d = rigid_displacement(np.array([[1.0, 0, 0]]), np.zeros(3), quat_to_matrix([np.cos(-np.pi / 4), 0, 0, np.sin(-np.pi / 4)]),
                           np.zeros(3), np.eye(3))
    assert np.allclose(d, [[1, 1, 0]])


def test_bins():
    assert list(bin_index([0, 0.49, 0.5, 17, np.nan, -1], (0, 0.5, 1, 2, 4, 8, 16, np.inf))) == [0, 0, 1, 6, -1, -1]


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f)]
    for name, fn in tests:
        fn()
        print("ok  ", name)
    print(f"{len(tests)} tests passed")
