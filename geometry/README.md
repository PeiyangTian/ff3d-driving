# geometry/

Owner: Jun. Reconstruction (VGGT, MASt3R, CUT3R, MonST3R), coordinate alignment to the
reference ego frame, scale recovery (LiDAR fit, ground plane, metric mono depth), lifting masks
to 3D centers, and the masking / track-fusion / fine-tuning experiments.

Reads `clips.json` and `masks/`, writes `recon/` and `lifted/` (see `docs/interfaces.md`).
nuScenes access (calibration, LiDAR projection, boxes) is in `datasets/nuscenes_io.py`; scoring is in
`eval/`. First results: `docs/baseline_results.md`.

| file | what it does |
|---|---|
| `recon_vggt.py` | VGGT on every clip, caches the reference frame's depth (`N_FRAMES=n` to use fewer frames) |
| `recon_pairs.py` | MASt3R or MonST3R in pair mode, median over the pairs, no global alignment; poses by PnP with the intrinsics the point map implies |
| `recon_monodepth.py` | Depth Anything V2 Metric on the reference frame: the single-image baseline, and the source of the `mono_depth` scales |
| `recon_cut3r.py` | CUT3R, self-view point map of the reference frame |
| `lift.py` | scale (`lidar`, `ego_motion`, `ego_or_ground`, `mono_depth`, `mono_depth_focal`, `ground_plane`, `native`) and lifting; `lidar_oracle` is the ceiling of the lifting rule. Checked by `tests/test_lift.py` |
| `vis_clip.py` | one clip as image + depth + bird's-eye view |

Run from the repo root. Each model runs in its own process and writes one file per clip, so an
interrupted run resumes where it stopped. `VRAM_FRACTION` (default 0.6) caps GPU memory per process.

Not done yet: a box-centre estimate to replace the surface median, MonST3R's full pipeline (window of
pairs plus optimisation), a depth model that takes intrinsics, tracks (only the reference frame is
lifted), other cameras.
