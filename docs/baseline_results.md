# Baseline results on nuScenes-mini (2026-11-30)

First end-to-end run of the lifting pipeline, scored with `eval/`. The numbers are preliminary: 5 scenes,
47 clips and 293 scored objects (175 cars, 118 pedestrians), all from CAM_FRONT. Full tables are in
[results/2026-11-30/](results/2026-11-30/).

## What was run

| stage | setting |
|---|---|
| Data | nuScenes-mini, CAM_FRONT. Scenes 0103 and 0916 (mini_val), 0061 (turns, lead vehicle), 0553 (ego waits at an intersection), 1094 (night, after rain). Every 4th keyframe is a reference frame. A clip is the 8 consecutive 12 Hz frames that end at the reference frame, so only past frames are used. |
| Scored objects | car and pedestrian, inside the nuScenes range limits (50 m and 40 m), with at least one LiDAR or radar return, box centre inside the image. |
| Masks | `oracle_gt`: the ground-truth 3D box projected to a 2D box, used as a SAM 2 prompt. `gdino_sam2`: Grounding DINO boxes ("car. pedestrian.", thresholds 0.35 / 0.25) as SAM 2 prompts. Reference frame only, no tracking yet. |
| Models | VGGT (8 frames, depth head). CUT3R (8 frames in time order, self-view point map). MASt3R and MonST3R in pair mode: the reference frame paired with each other frame, per-pixel median over the 7 pairs, no global alignment, poses by PnP on each pair. All weights as released, zero-shot. |
| Baseline | Depth Anything V2 Metric (outdoor, large) on the reference frame alone: the proposal's "per-frame lifting with a metric monocular depth model". |
| Upper bound | `lidar_oracle`: the LiDAR returns inside each mask go through the same lifting. This is the best any depth source can do with "median of the points in the mask". |
| Scale | `lidar`: one scalar per clip, median of LiDAR depth over predicted depth, fitted outside the object masks. The rest use no LiDAR. `ego_motion`: distance the camera really moved over the distance it moved in the predicted poses; needs odometry (here the dataset's ego poses) and gives nothing when the car stands still, so `ego_or_ground` falls back to the ground plane there. `mono_depth`: median ratio to the metric depth map of the baseline model; `mono_depth_focal` multiplies it by the ratio of the camera's focal length to the one the depth model was trained with (0.72 here). `ground_plane`: calibrated camera height over the camera height above a RANSAC ground plane in the predicted geometry. `native`: the model's own units. |
| Lifting | Mask eroded by 5 px, depth unprojected with the calibrated intrinsics, per-axis median after dropping depth outliers, moved to the reference ego frame with the calibrated extrinsics. `center` is that surface median. `center_prior` pushes it along the viewing ray by half the mean nuScenes box width of the class (0.98 m for cars, 0.34 m for pedestrians). |
| Scoring | `eval/localization.py`, nuScenes detection rules: BEV centre distance, recall at 0.5 / 1 / 2 / 4 m, greedy matching by score, class range limits. With `oracle_gt` each mask knows its box. 95% intervals resample clips. |

## Results

### Localization with oracle masks (`center_prior`)

Each cell: recall at 2 m in % [95% interval], median BEV error in metres. "Ego motion" is `ego_or_ground`.
Intervals come from 1000 bootstrap resamples of the 47 clips; clips of one scene still count as
independent, so they are too narrow.

**Cars** (175). Upper bound, LiDAR in the mask: 74 [68, 80], 1.01 m.

| depth from | LiDAR fit | ego motion | metric depth, focal-corrected | ground plane | metric depth, as released | none |
|---|---|---|---|---|---|---|
| VGGT | 49 [41, 56], 2.11 | 36 [28, 44], 2.82 | 33 [24, 42], 3.23 | 23 [15, 31], 5.08 | 9 [3, 17], 5.94 | – |
| MASt3R (pairs) | 49 [41, 58], 2.12 | 46 [37, 57], 2.38 | 34 [25, 43], 3.22 | 34 [25, 45], 3.47 | 7 [2, 13], 7.18 | 3 [0, 6], 13.22 |
| CUT3R | 38 [31, 46], 2.93 | 34 [27, 43], 3.34 | 37 [29, 45], 3.13 | 18 [11, 27], 5.37 | 14 [9, 21], 4.97 | 8 [3, 13], 8.09 |
| MonST3R (pairs) | 50 [43, 57], 2.01 | 41 [34, 48], 2.53 | 43 [36, 51], 2.38 | 38 [29, 48], 3.22 | 7 [3, 11], 6.61 | – |
| Single-image metric depth | 47 [39, 56], 2.26 | – | 45 [36, 54], 2.45 | – | – | 11 [5, 17], 5.26 |

**Pedestrians** (118). Upper bound, LiDAR in the mask: 85 [76, 92], 0.32 m.

| depth from | LiDAR fit | ego motion | metric depth, focal-corrected | ground plane | metric depth, as released | none |
|---|---|---|---|---|---|---|
| VGGT | 56 [41, 71], 1.49 | 49 [35, 63], 2.01 | 47 [36, 61], 2.28 | 42 [31, 57], 2.47 | 13 [5, 21], 5.80 | – |
| MASt3R (pairs) | 41 [27, 52], 2.56 | 40 [30, 50], 2.89 | 28 [11, 42], 3.99 | 32 [20, 43], 3.35 | 7 [3, 12], 8.11 | 13 [5, 24], 9.01 |
| CUT3R | 56 [44, 71], 1.70 | 59 [45, 73], 1.42 | 45 [31, 64], 2.65 | 49 [34, 64], 2.03 | 7 [0, 17], 4.88 | 22 [12, 36], 3.71 |
| MonST3R (pairs) | 47 [36, 63], 2.08 | 43 [32, 56], 2.22 | 37 [23, 54], 2.87 | 42 [28, 56], 2.57 | 11 [2, 22], 6.90 | – |
| Single-image metric depth | 24 [17, 30], 2.70 | – | 20 [8, 34], 3.49 | – | – | 4 [1, 8], 8.33 |

![scale choice](results/2026-11-30/figures/scale_choice.png)

### Scale methods compared on the same objects

On the 36 clips where the car moves (162 cars, 86 pedestrians), so that ego-motion scale exists for every
clip. Difference in car recall at 2 m, in points, with 95% intervals.

| model | ego motion − ground plane | metric depth (focal-corrected) − ground plane | ego motion − metric depth (focal-corrected) | LiDAR fit − ego motion |
|---|---|---|---|---|
| VGGT | +14 [+5, +24] | +12 [+5, +19] | +2 [−8, +12] | +12 [+5, +20] |
| MASt3R (pairs) | +12 [+5, +20] | +1 [−7, +10] | +11 [+4, +17] | +2 [−5, +10] |
| CUT3R | +18 [+7, +28] | +22 [+13, +31] | −4 [−11, +4] | +5 [−3, +12] |
| MonST3R (pairs) | +4 [−6, +12] | +7 [−3, +15] | −3 [−10, +4] | +9 [+3, +16] |

For pedestrians the same differences are mostly inside their intervals; the full list is in
[results/2026-11-30/localization_scales_moving.md](results/2026-11-30/localization_scales_moving.md).

### End to end with Grounding DINO + SAM 2 (`center_prior`)

Recall at 2 m in % [95% interval] over the same 293 objects; an object the detector misses counts as a
miss.

**Cars.** Upper bound: 53 [45, 63].

| depth from | LiDAR fit | ego motion | metric depth, focal-corrected | ground plane | none |
|---|---|---|---|---|---|
| VGGT | 39 [31, 47] | 30 [23, 37] | 30 [21, 39] | 22 [14, 31] | – |
| MASt3R (pairs) | 37 [29, 45] | 37 [29, 45] | 27 [19, 35] | 28 [20, 37] | 3 [1, 6] |
| CUT3R | 30 [22, 38] | 28 [20, 37] | 28 [20, 37] | 16 [9, 24] | 9 [5, 14] |
| MonST3R (pairs) | 39 [31, 49] | 31 [24, 39] | 34 [26, 44] | 27 [20, 37] | – |
| Single-image metric depth | 40 [32, 49] | – | 37 [29, 47] | – | 6 [2, 11] |

**Pedestrians.** Upper bound: 70 [64, 77].

| depth from | LiDAR fit | ego motion | metric depth, focal-corrected | ground plane | none |
|---|---|---|---|---|---|
| VGGT | 47 [36, 57] | 45 [35, 54] | 41 [33, 49] | 42 [32, 52] | – |
| MASt3R (pairs) | 35 [25, 43] | 36 [27, 44] | 32 [23, 41] | 35 [26, 42] | 14 [6, 27] |
| CUT3R | 54 [45, 65] | 53 [41, 67] | 42 [32, 57] | 51 [40, 63] | 25 [15, 35] |
| MonST3R (pairs) | 47 [39, 58] | 44 [34, 56] | 42 [34, 54] | 46 [37, 56] | – |
| Single-image metric depth | 33 [26, 41] | – | 27 [16, 39] | – | 8 [3, 12] |

Precision at 2 m is 90% with LiDAR depth and 35–61% with the models' depth and the LiDAR-fitted scale:
a detection lifted to the wrong place is both a miss and a false positive. Precision, AP and the
breakdowns are in [results/2026-11-30/localization_gdino_sam2.md](results/2026-11-30/localization_gdino_sam2.md).

### Scale

Each LiDAR-free scale as a ratio to the LiDAR-fitted scale of the same clip: median, and the share of clips
within 10%. Ego motion is over the 36 clips where the car moves, the others over all 47.

| model | LiDAR-fitted scale, median (IQR) | ego motion | metric depth, focal-corrected | ground plane | metric depth, as released |
|---|---|---|---|---|---|
| VGGT | 15.96 (14.25–27.72) | 0.949, 75% | 1.047, 68% | 0.876, 32% | 1.439, 4% |
| MASt3R (pairs) | 2.66 (1.76–3.20) | 0.992, 81% | 1.030, 83% | 0.960, 74% | 1.415, 2% |
| CUT3R | 1.29 (1.15–1.44) | 0.973, 75% | 1.044, 77% | 0.887, 30% | 1.450, 4% |
| MonST3R (pairs) | 25.91 (24.76–29.92) | 0.988, 86% | 1.010, 85% | 0.935, 72% | 1.387, 2% |
| Single-image metric depth | 0.70 (0.66–0.74) | – | 1.039, 83% | – | – |

A model whose output is in metres would have a LiDAR-fitted scale of 1.

### Depth against LiDAR on background pixels

| model | scale | AbsRel | δ<1.25 | pred / LiDAR at 0–10 m | 10–20 m | 20–30 m | 30–50 m |
|---|---|---|---|---|---|---|---|
| VGGT | LiDAR fit | 0.099 | 88.0% | 1.038 | 0.969 | 0.918 | 0.826 |
| MASt3R (pairs) | LiDAR fit | 0.086 | 90.1% | 1.010 | 0.989 | 0.975 | 0.964 |
| CUT3R | LiDAR fit | 0.116 | 84.6% | 1.042 | 0.975 | 0.904 | 0.810 |
| MonST3R (pairs) | LiDAR fit | 0.099 | 88.4% | 1.017 | 0.983 | 0.949 | 0.905 |
| Single-image metric depth | LiDAR fit | 0.111 | 84.6% | 1.017 | 0.991 | 0.931 | 0.833 |
| MASt3R (pairs) | native | 0.557 | 1.7% | 0.376 | 0.379 | 0.485 | 0.379 |
| CUT3R | native | 0.277 | 39.1% | 0.829 | 0.752 | 0.675 | 0.555 |
| Single-image metric depth | native | 0.405 | 21.3% | 1.460 | 1.412 | 1.267 | 1.083 |

![depth](results/2026-11-30/figures/depth.png)

### Camera pose against ego poses

Frame pairs within a clip. Direction and AUC use the 796 pairs with a true baseline of at least 0.5 m
(36 clips); rotation uses all pairs. Medians. nuScenes ego poses have translation z fixed at 0, so height
changes of the car are missing from the ground truth and count as error here.

| model | rotation (deg) | translation direction (deg) | AUC@5 | AUC@15 | AUC@30 | ATE after Sim(3) (m) |
|---|---|---|---|---|---|---|
| VGGT | 0.08 | 1.71 | 0.693 | 0.897 | 0.948 | 0.020 |
| CUT3R | 0.19 | 1.93 | 0.655 | 0.874 | 0.937 | 0.032 |
| MASt3R (pairs, PnP) | 0.22 | 2.90 | 0.480 | 0.815 | 0.905 | 0.045 |
| MonST3R (pairs, PnP) | 0.35 | 3.60 | 0.395 | 0.724 | 0.848 | 0.045 |

The pair models' poses come from PnP on each pair's point map with the intrinsics that point map implies.
The implied focal length is 0.75 of the calibrated one for MASt3R (IQR 0.71–0.82) and 0.66 for MonST3R.
With the calibrated intrinsics the same PnP gave MASt3R 3.2 degrees of rotation error, 11 degrees of
direction error and a baseline scale 15% off: the translation absorbs the intrinsics mismatch. All models
place the principal point at the image centre, while the calibrated one is 41 px lower (about 1.9 degrees);
this may account for part of the direction error and has not been tested.

### Number of input frames (VGGT, LiDAR-fitted scale, `center`)

| frames | car median error (m) | pedestrian median error (m) | background AbsRel |
|---|---|---|---|
| 1 | 3.77 | 2.39 | 0.120 |
| 2 | 3.54 | 2.17 | 0.118 |
| 4 | 3.33 | 1.55 | 0.109 |
| 8 | 2.96 | 1.43 | 0.099 |

### Speed and memory

RTX 5080 under WSL2, at the model's native resolution, median over 47 clips, one process per model. Peak
allocated memory includes the weights. This is not a controlled benchmark.

| model | input | seconds per clip | peak memory |
|---|---|---|---|
| VGGT (bf16) | 8 × 518×294 | 0.35 | 7.8 GB |
| MASt3R, 7 pairs (fp32) | 512×288 | 0.57 | 4.9 GB |
| MonST3R, 7 pairs (fp32) | 512×288 | 0.45 | 4.4 GB |
| CUT3R (fp32, PyTorch RoPE fallback) | 8 × 512×288 | 0.84 | 3.5 GB |
| Depth Anything V2 Metric | 1 × 924×518 | 0.14 | 2.1 GB |

## Findings

1. **The lifting rule has a low upper bound for cars.** With LiDAR depth inside the mask, the surface median is
   1.62 m nearer than the box centre for cars (median), so recall is 0% at 0.5 m and 11% at 1 m. The class
   prior raises car recall at 1 m to 45%. For pedestrians the surface median is already within 0.14 m. Any
   model's car numbers at 0.5 m and 1 m say more about this rule than about the model.
2. **Nothing is metric out of the box.** MASt3R in pair mode predicts depths about 2.7 times too small, and
   the factor varies from 1.3 to 5.2 between clips. CUT3R is about 23% too small, and worse with range.
   Depth Anything V2 Metric is about 43% too large. With native scale, 3–11% of cars are within 2 m.
3. **The metric depth model's error is a focal-length error.** It takes no intrinsics and was fine-tuned
   on Virtual KITTI 2 only, whose focal length at the training size is about 1001 px; a nuScenes image
   at the model's input size has 729 px. Multiplying its depth by that ratio (0.72) brings its scale
   within 10% of the LiDAR fit in 83% of clips, and car recall at 2 m from 11% to 45%.
4. **Two LiDAR-free scales beat the ground plane.** Ego motion and focal-corrected metric depth are within
   10% of the LiDAR fit in 68–86% of clips. The ground plane is within 10% in 30–32% of clips for VGGT and
   CUT3R (11–12% too small) and in 72–74% for the two pair models. On the same objects, both put 12–22
   more points of cars within 2 m than the ground plane for VGGT and CUT3R; for MASt3R only ego motion does
   (+12); for MonST3R neither difference clears its interval. Ego motion needs odometry and does not
   exist when the car stands still (11 of 47 clips). Metric depth needs only the image and the focal length.
5. **With ego motion, MASt3R and CUT3R are within the interval of the LiDAR fit** on cars (+2 [−5, +10]
   and +5 [−3, +12] points). VGGT and MonST3R stay 9–12 points behind.
6. **One scale per clip is not enough.** After the LiDAR fit, VGGT and CUT3R still compress far depth:
   predicted / LiDAR falls from 1.04 at 0–10 m to 0.83 and 0.81 at 30–50 m. MonST3R falls to 0.91, MASt3R
   stays within 4%. This is why car error grows with range (VGGT: 0.78 m median at 10–20 m, 4.41 m at
   30–50 m).
7. **The single-image depth model matches the multi-frame models on cars, not on pedestrians.** With the LiDAR
   fit, the single-image depth model puts 47% of cars within 2 m, the same as VGGT, MASt3R and MonST3R
   (49–50%). For pedestrians it reaches 24% against 41–56%, and the difference from every multi-frame
   model clears its interval (+17 to +32 points).
8. **The models cannot be ranked yet.** With the LiDAR fit, the only differences between the four
   multi-frame models that clear their intervals are on cars: VGGT, MASt3R and MonST3R are each 11–12 points
   ahead of CUT3R. On pedestrians only VGGT against MASt3R does (+15 [+1, +31]).
9. **Moving pedestrians separate the models.** In scene 0553 the ego waits while pedestrians cross at about
   10 m. VGGT places several of them 6–25 m too far: its depth map shows background depth where a clearly
   visible pedestrian stands (figure below). It does this even with a single input frame, so it is not
   only a multi-view effect. Over all objects within 10 m (n = 23), the median error is 0.57 m for CUT3R,
   0.94 m for MonST3R, 1.09 m for VGGT, 2.22 m for the single-image model and 4.92 m for MASt3R. The two
   models built for dynamic scenes do better on moving pedestrians than on static ones (CUT3R 1.06 m
   against 2.20 m, MonST3R 1.55 m against 2.60 m); MASt3R and VGGT are the other way round (3.79 m against
   1.32 m, and 1.88 m against 1.12 m). Only VGGT's depth maps have been inspected by eye.
10. **More frames help VGGT**, from 3.77 m to 2.96 m (cars) and 2.39 m to 1.43 m (pedestrians) between 1
    and 8 frames.
11. **The 2D detector bounds end-to-end recall.** With LiDAR depth, Grounding DINO + SAM 2 masks reach 55%
    of cars and 72% of pedestrians within 4 m, against 78% and 91% with oracle masks.
12. **Occlusion.** Objects with visibility below 60% are where both the upper bound and the models fail most
    (upper bound recall at 2 m: 44% at 0–40% visibility, 91% at 80–100%).
13. **Predicted intrinsics are off.** VGGT's predicted focal length is 6% short of the calibrated one;
    the focal lengths implied by MASt3R's and MonST3R's point maps are 25% and 34% short. Lifting uses the
    calibrated intrinsics with the models' depth, so this does not enter the localization numbers, but it
    broke pose estimation until we used the implied intrinsics.

![scene-0553](results/2026-11-30/figures/zoom_scene-0553_036_vggt.png)

Scene 0553, pedestrians crossing in front of the stationary ego. Left: image and oracle masks. Middle: VGGT
depth after the LiDAR scale, with the LiDAR depth as dots on the same colour scale. The woman on the left
(10.9 m) has background depth (about 40 m) in the depth map. Right: VGGT's depth confidence.

## Caveats

- Small sample: 5 scenes. The intervals resample clips, not scenes, and are too narrow.
- The breakdowns by ego speed, moving-object share and time of day in the full tables are confounded with
  object range and class on this sample (one night scene, one scene with a stationary ego).
- `oracle_gt` masks come from loose projected boxes. For heavily occluded objects SAM 2 can segment the
  occluder, which hurts the upper bound too.
- The class-prior offset is one constant per class. It is not fitted to this data.
- The ego-motion scale uses the dataset's ego poses as odometry. Wheel odometry on a real car is noisier.
- The focal correction for the metric depth model uses Virtual KITTI 2's focal length (725 px at
  1242×375) from memory of its intrinsics files; the training resize was checked in the model's code.
- The LiDAR scale is fitted on the same sweep that provides the depth error. It has one degree of freedom
  per clip and excludes the scored objects.
- MASt3R and MonST3R are run on pairs without their global alignment. MonST3R's full pipeline (a window of
  pairs plus an optimisation with optical flow) is not run. CUT3R uses the PyTorch RoPE fallback, which is
  slower than the compiled one.
- mini has no daytime rain scene, and mini_val has no night scene, so weather cannot be analysed on it.

## Reproduce

```bash
python datasets/make_clips.py                       # outputs/clips.json
python perception/export_masks.py oracle_gt         # and gdino_sam2
python geometry/recon_vggt.py                       # also recon_cut3r.py, recon_pairs.py mast3r|monst3r
python geometry/recon_monodepth.py                  # metric depth baseline, also the source of mono_depth scale
python geometry/lift.py lidar_oracle native oracle_gt
python geometry/lift.py vggt lidar oracle_gt        # scale: lidar | ego_motion | ego_or_ground | mono_depth |
                                                    #        mono_depth_focal | ground_plane | native
python eval/localization.py oracle_gt lidar_oracle/native vggt/lidar
python eval/localization.py oracle_gt vggt/lidar vggt/ground_plane vggt/ego_motion --common --pairs scale
python eval/summary_table.py oracle_gt              # the model x scale tables above
python eval/depth.py oracle_gt vggt/lidar
python eval/pose.py vggt cut3r mast3r monst3r
python eval/plot_summary.py
python geometry/vis_clip.py scene-0553_CAM_FRONT_036 vggt/lidar oracle_gt
python tests/test_eval.py && python tests/test_lift.py   # metric, scale and lifting code on synthetic input
```
