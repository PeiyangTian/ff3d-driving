# Interfaces between perception, geometry and eval

Agree on these before changing either side. If a format has to change, update this file in the same commit.

## Conventions

- Units: meters. Timestamps: nuScenes microseconds.
- Each clip has one **reference frame** (the last keyframe by default). All 3D outputs are in the
  **ego frame of the reference frame**: x forward, y left, z up (nuScenes ego convention).
  This is the ego pose of the reference **camera** `sample_data` (image timestamp), not the sample's
  LiDAR pose. The image is taken about 35 ms before the sample timestamp, and the two poses were 0.2 m
  apart in the first clip we checked. Ground truth goes global -> this ego frame with the same pose
  (`nusc.get_sample_data(camera_token)` already does that).
- Images keep their original resolution (1600x900 for nuScenes). Models that resize must map
  their outputs back.

## 1. `clips.json`: datasets → everyone

```json
[{"clip_id": "scene-0061_CAM_FRONT_000",
  "dataset": "nuscenes", "scene": "scene-0061", "camera": "CAM_FRONT",
  "sample_data_tokens": ["...", "..."],
  "ref_index": 7}]
```

Everything below lives under `outputs/`. `clips.json` is written by `datasets/make_clips.py`; its
`sample_data_tokens` may be non-keyframe sweeps, only the reference frame has to be a keyframe.

## 2. `masks/<source>/<clip_id>.npz`: perception → geometry

`<source>` is `gdino_sam2` (the detector) or `oracle_gt` (ground-truth 3D boxes projected to 2D and
used as SAM 2 prompts, to measure localization without the detector's misses).

| key | shape | meaning |
|---|---|---|
| `masks` | (T, K, H, W) bool | instance masks per frame; K is the number of tracks |
| `track_ids` | (K,) int | stable ids across the clip |
| `labels` | (K,) str | nuScenes detection class names (`car`, `pedestrian`, ...) |
| `scores` | (T, K) float | detector score, 0 where the track is absent |
| `boxes` | (K, 4) float | optional: xyxy prompt boxes in the reference frame |
| `gt_ann_tokens`, `gt_instance_tokens` | (K,) str | `oracle_gt` only: the ground-truth box behind each mask |

Until tracking exists, only the reference frame is filled; the other frames are empty with score 0.

## 3. `lifted/<source>/<model>/<scale_method>/<clip_id>.json`: geometry → eval

```json
{"clip_id": "...", "model": "vggt",
 "scale_method": "lidar | ego_motion | ego_or_ground | mono_depth | mono_depth_focal | ground_plane | native",
 "scale": 12.3, "scale_source": "ego_motion",
 "objects": [{"track_id": 3, "label": "car", "center": [x, y, z], "n_points": 812,
              "center_prior": [x, y, z], "score": 0.61, "depth_iqr": 0.4, "gt_ann_token": "..."}]}
```

`center` is the robust 3D center in the reference ego frame: the median of the points in the mask, so
it lies on the **visible surface**, not at the box center (for cars it is about 1.6 m short even with
LiDAR depth). `center_prior` moves it along the viewing ray by a fixed per-class offset. `native`
means the model's own units without scaling. `score`, `depth_iqr` and `gt_ann_token` (`oracle_gt`
only) are optional. Eval matches centers to ground-truth boxes and reports BEV center error and recall
at 0.5, 1, 2 and 4 m. `scale` is null, with no objects, when the scale method does not apply to the
clip (for example `ego_motion` while the car stands still). `scale_source` (optional) names the method
that produced the scale, which matters for `ego_or_ground`.

## 4. `recon/<model>/<clip_id>.npz`: geometry → eval

The reconstruction cache, which eval needs for depth and pose error.

| key | shape | meaning |
|---|---|---|
| `depth` | (h, w) float | camera z-depth of the reference frame at the model's resolution, in the model's own units; multiply by `scale` from `lifted/` to get meters |
| `cam_to_world` | (T, 4, 4) float | optional: predicted camera poses per clip frame, OpenCV camera axes (x right, y down, z forward), any world frame, model units; NaN rows for frames the model did not use |
| `conf`, `K_pred`, `seconds`, `vram_mb` | | optional: confidence map, predicted intrinsics at model resolution, forward time, peak GPU memory |
