# Interfaces between perception, geometry and eval

Agree on these before changing either side. If a format has to change, update this file in the same commit.

## Conventions

- Units: meters. Timestamps: nuScenes microseconds.
- Each clip has one **reference frame** (the last keyframe by default). All 3D outputs are in the
  **ego frame of the reference frame**: x forward, y left, z up (nuScenes ego convention).
- Images keep their original resolution (1600x900 for nuScenes). Models that resize must map
  their outputs back.

## 1. `clips.json`: datasets → everyone

```json
[{"clip_id": "scene-0061_CAM_FRONT_000",
  "dataset": "nuscenes", "scene": "scene-0061", "camera": "CAM_FRONT",
  "sample_data_tokens": ["...", "..."],
  "ref_index": 7}]
```

## 2. `masks/<clip_id>.npz`: perception → geometry

| key | shape | meaning |
|---|---|---|
| `masks` | (T, K, H, W) bool | instance masks per frame; K is the number of tracks |
| `track_ids` | (K,) int | stable ids across the clip |
| `labels` | (K,) str | nuScenes detection class names (`car`, `pedestrian`, ...) |
| `scores` | (T, K) float | detector score, 0 where the track is absent |

## 3. `lifted/<model>/<scale_method>/<clip_id>.json`: geometry → eval

```json
{"clip_id": "...", "model": "vggt", "scale_method": "lidar | ground_plane | mono_depth",
 "scale": 12.3,
 "objects": [{"track_id": 3, "label": "car", "center": [x, y, z], "n_points": 812}]}
```

`center` is the robust 3D center in the reference ego frame. Eval matches it to ground-truth
boxes and reports BEV center error and recall at 0.5, 1, 2 and 4 m.
