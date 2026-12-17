<!-- s5-reporting-set -->
**Set:** val; FULL: 2887 / 2887 clips, 150 / 150 scenes.

S5 official val reporting, FULL cohort: 2887/2887 clips, 150/150 scenes. Code `3bcc7caa8c17454dbb6f008763ee72ffe094022e`; seed 0. Clip SHA256 `c1afa19643e55501f763bf055d861a07e4b599a8735f27f12e9b89618ddcbeed`. Weights `$ROOT/cs543/root/weights/s5_mapanything_apache`, SHA256 `fa06c0fdccefc5048e072c85935d5789b1e36b307f3859033c17f9dcb9fd5201`. Auditable command/dependency record: `$ROOT/cs543/runs/s5/progressive_batches/val_mapanything_kp_2887_20261211T234248_cpu/evaluation/run.json`.

# Localization, masks = oracle_gt, 2887 clips from 150 scenes

`lifted`: share of scored ground-truth objects with a matched 3D centre (within 4 m when masks come from the detector). R@t: share within t metres in the ground plane. Error statistics are over those objects only. Radial < 0 means nearer to the camera than the box centre.

## Surface median (`center`)

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_kp/lidar / car | 5767 | 100% | 6% | 18% | 44% | 69% | 2.33 | -1.86 | 0.18 |
| mapanything_kp/lidar / pedestrian | 2143 | 100% | 16% | 31% | 52% | 72% | 1.87 | +0.47 | 0.06 |
| mapanything_kp/ground_plane / car | 5767 | 100% | 4% | 12% | 30% | 57% | 3.30 | -2.85 | 0.17 |
| mapanything_kp/ground_plane / pedestrian | 2143 | 100% | 15% | 28% | 46% | 69% | 2.26 | -0.36 | 0.05 |
| mapanything_kp/ego_motion / car | 5767 | 80% | 4% | 10% | 24% | 46% | 3.36 | -3.00 | 0.17 |
| mapanything_kp/ego_motion / pedestrian | 2143 | 84% | 14% | 25% | 44% | 62% | 1.85 | -0.42 | 0.05 |
| mapanything_kp/ego_or_ground / car | 5767 | 100% | 5% | 13% | 30% | 58% | 3.29 | -2.91 | 0.17 |
| mapanything_kp/ego_or_ground / pedestrian | 2143 | 100% | 17% | 31% | 51% | 72% | 1.90 | -0.38 | 0.05 |
| mapanything_kp/mono_depth.unidepth_v2 / car | 5767 | 100% | 7% | 20% | 46% | 70% | 2.22 | -1.70 | 0.18 |
| mapanything_kp/mono_depth.unidepth_v2 / pedestrian | 2143 | 100% | 15% | 30% | 51% | 73% | 1.94 | +0.53 | 0.06 |
| mapanything_kp/native / car | 5767 | 100% | 4% | 11% | 27% | 54% | 3.68 | -3.29 | 0.17 |
| mapanything_kp/native / pedestrian | 2143 | 100% | 16% | 28% | 47% | 69% | 2.19 | -0.82 | 0.05 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| mapanything_kp/lidar / car | 18% [17%, 20%] | 44% [41%, 47%] | 69% [66%, 72%] | 2.33 [2.14, 2.51] |
| mapanything_kp/lidar / pedestrian | 31% [26%, 36%] | 52% [47%, 58%] | 72% [68%, 76%] | 1.87 [1.52, 2.26] |
| mapanything_kp/ground_plane / car | 12% [10%, 14%] | 30% [27%, 33%] | 57% [54%, 61%] | 3.30 [3.00, 3.63] |
| mapanything_kp/ground_plane / pedestrian | 28% [23%, 33%] | 46% [41%, 52%] | 69% [64%, 73%] | 2.26 [1.90, 2.64] |
| mapanything_kp/ego_motion / car | 10% [8%, 12%] | 24% [20%, 27%] | 46% [41%, 51%] | 3.36 [3.10, 3.66] |
| mapanything_kp/ego_motion / pedestrian | 25% [20%, 31%] | 44% [38%, 50%] | 62% [54%, 68%] | 1.85 [1.62, 2.18] |
| mapanything_kp/ego_or_ground / car | 13% [11%, 15%] | 30% [26%, 34%] | 58% [55%, 61%] | 3.29 [3.00, 3.59] |
| mapanything_kp/ego_or_ground / pedestrian | 31% [26%, 36%] | 51% [46%, 57%] | 72% [68%, 77%] | 1.90 [1.61, 2.33] |
| mapanything_kp/mono_depth.unidepth_v2 / car | 20% [18%, 22%] | 46% [43%, 49%] | 70% [67%, 72%] | 2.22 [2.05, 2.42] |
| mapanything_kp/mono_depth.unidepth_v2 / pedestrian | 30% [26%, 34%] | 51% [46%, 56%] | 73% [69%, 77%] | 1.94 [1.66, 2.27] |
| mapanything_kp/native / car | 11% [9%, 13%] | 27% [23%, 31%] | 54% [50%, 58%] | 3.68 [3.35, 4.00] |
| mapanything_kp/native / pedestrian | 28% [23%, 33%] | 47% [41%, 54%] | 69% [63%, 74%] | 2.19 [1.78, 2.64] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| mapanything_kp/lidar − mapanything_kp/ground_plane / car | +14 [+12, +16] | -0.97 [-1.17, -0.81] |
| mapanything_kp/lidar − mapanything_kp/ground_plane / pedestrian | +6 [+2, +10] | -0.40 [-0.66, -0.13] |
| mapanything_kp/lidar − mapanything_kp/ego_motion / car | +21 [+16, +25] | -1.04 [-1.31, -0.78] |
| mapanything_kp/lidar − mapanything_kp/ego_motion / pedestrian | +8 [+2, +15] | +0.02 [-0.27, +0.30] |
| mapanything_kp/lidar − mapanything_kp/ego_or_ground / car | +14 [+11, +17] | -0.96 [-1.18, -0.76] |
| mapanything_kp/lidar − mapanything_kp/ego_or_ground / pedestrian | +1 [-3, +4] | -0.04 [-0.25, +0.17] |
| mapanything_kp/lidar − mapanything_kp/mono_depth.unidepth_v2 / car | -2 [-3, -0] | +0.11 [+0.03, +0.19] |
| mapanything_kp/lidar − mapanything_kp/mono_depth.unidepth_v2 / pedestrian | +1 [-1, +3] | -0.07 [-0.21, +0.06] |
| mapanything_kp/lidar − mapanything_kp/native / car | +17 [+13, +22] | -1.36 [-1.67, -0.99] |
| mapanything_kp/lidar − mapanything_kp/native / pedestrian | +5 [+0, +9] | -0.32 [-0.62, -0.05] |
| mapanything_kp/ground_plane − mapanything_kp/ego_motion / car | +7 [+2, +11] | -0.07 [-0.37, +0.23] |
| mapanything_kp/ground_plane − mapanything_kp/ego_motion / pedestrian | +2 [-5, +9] | +0.42 [+0.06, +0.75] |
| mapanything_kp/ground_plane − mapanything_kp/ego_or_ground / car | -0 [-3, +3] | +0.01 [-0.22, +0.26] |
| mapanything_kp/ground_plane − mapanything_kp/ego_or_ground / pedestrian | -5 [-9, -2] | +0.36 [+0.13, +0.61] |
| mapanything_kp/ground_plane − mapanything_kp/mono_depth.unidepth_v2 / car | -16 [-18, -14] | +1.08 [+0.90, +1.29] |
| mapanything_kp/ground_plane − mapanything_kp/mono_depth.unidepth_v2 / pedestrian | -5 [-9, -2] | +0.32 [+0.10, +0.58] |
| mapanything_kp/ground_plane − mapanything_kp/native / car | +3 [-1, +7] | -0.39 [-0.74, -0.03] |
| mapanything_kp/ground_plane − mapanything_kp/native / pedestrian | -1 [-7, +4] | +0.08 [-0.26, +0.43] |
| mapanything_kp/ego_motion − mapanything_kp/ego_or_ground / car | -7 [-10, -4] | +0.08 [-0.07, +0.24] |
| mapanything_kp/ego_motion − mapanything_kp/ego_or_ground / pedestrian | -7 [-13, -3] | -0.06 [-0.30, +0.16] |
| mapanything_kp/ego_motion − mapanything_kp/mono_depth.unidepth_v2 / car | -22 [-27, -18] | +1.15 [+0.88, +1.44] |
| mapanything_kp/ego_motion − mapanything_kp/mono_depth.unidepth_v2 / pedestrian | -7 [-14, -1] | -0.09 [-0.32, +0.17] |
| mapanything_kp/ego_motion − mapanything_kp/native / car | -3 [-7, -1] | -0.32 [-0.55, -0.06] |
| mapanything_kp/ego_motion − mapanything_kp/native / pedestrian | -3 [-10, +2] | -0.34 [-0.66, -0.05] |
| mapanything_kp/ego_or_ground − mapanything_kp/mono_depth.unidepth_v2 / car | -16 [-19, -13] | +1.07 [+0.85, +1.31] |
| mapanything_kp/ego_or_ground − mapanything_kp/mono_depth.unidepth_v2 / pedestrian | +0 [-3, +3] | -0.04 [-0.20, +0.18] |
| mapanything_kp/ego_or_ground − mapanything_kp/native / car | +3 [-0, +7] | -0.40 [-0.65, -0.10] |
| mapanything_kp/ego_or_ground − mapanything_kp/native / pedestrian | +4 [+1, +7] | -0.28 [-0.49, -0.07] |
| mapanything_kp/mono_depth.unidepth_v2 − mapanything_kp/native / car | +19 [+14, +23] | -1.47 [-1.77, -1.13] |
| mapanything_kp/mono_depth.unidepth_v2 − mapanything_kp/native / pedestrian | +4 [-0, +7] | -0.25 [-0.51, +0.02] |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_kp/lidar / 0–10 | 273 | 100% | 15% | 55% | 94% | 100% | 0.87 | -0.57 | 0.08 |
| mapanything_kp/lidar / 10–20 | 1633 | 100% | 12% | 33% | 74% | 90% | 1.37 | -1.09 | 0.10 |
| mapanything_kp/lidar / 20–30 | 2218 | 100% | 11% | 24% | 51% | 78% | 1.98 | -1.10 | 0.11 |
| mapanything_kp/lidar / 30–50 | 3786 | 100% | 6% | 13% | 28% | 54% | 3.67 | -2.56 | 0.13 |
| mapanything_kp/ground_plane / 0–10 | 273 | 100% | 21% | 53% | 89% | 100% | 0.93 | -0.83 | 0.07 |
| mapanything_kp/ground_plane / 10–20 | 1633 | 100% | 11% | 25% | 57% | 88% | 1.75 | -1.55 | 0.10 |
| mapanything_kp/ground_plane / 20–30 | 2218 | 100% | 7% | 16% | 36% | 69% | 2.73 | -2.06 | 0.11 |
| mapanything_kp/ground_plane / 30–50 | 3786 | 100% | 4% | 10% | 20% | 40% | 5.01 | -4.19 | 0.13 |
| mapanything_kp/ego_motion / 0–10 | 273 | 39% | 8% | 19% | 33% | 38% | 0.99 | -0.84 | 0.11 |
| mapanything_kp/ego_motion / 10–20 | 1633 | 75% | 12% | 25% | 48% | 69% | 1.56 | -1.24 | 0.11 |
| mapanything_kp/ego_motion / 20–30 | 2218 | 88% | 8% | 17% | 35% | 65% | 2.52 | -1.93 | 0.11 |
| mapanything_kp/ego_motion / 30–50 | 3786 | 83% | 4% | 8% | 17% | 35% | 4.76 | -4.07 | 0.12 |
| mapanything_kp/ego_or_ground / 0–10 | 273 | 100% | 24% | 55% | 89% | 100% | 0.90 | -0.82 | 0.08 |
| mapanything_kp/ego_or_ground / 10–20 | 1633 | 100% | 15% | 29% | 59% | 88% | 1.68 | -1.47 | 0.10 |
| mapanything_kp/ego_or_ground / 20–30 | 2218 | 100% | 9% | 19% | 40% | 72% | 2.55 | -1.94 | 0.11 |
| mapanything_kp/ego_or_ground / 30–50 | 3786 | 100% | 4% | 10% | 20% | 42% | 4.79 | -4.08 | 0.13 |
| mapanything_kp/mono_depth.unidepth_v2 / 0–10 | 273 | 100% | 16% | 55% | 95% | 100% | 0.94 | -0.48 | 0.08 |
| mapanything_kp/mono_depth.unidepth_v2 / 10–20 | 1633 | 100% | 14% | 36% | 76% | 90% | 1.29 | -0.95 | 0.11 |
| mapanything_kp/mono_depth.unidepth_v2 / 20–30 | 2218 | 100% | 10% | 25% | 51% | 79% | 1.98 | -0.97 | 0.11 |
| mapanything_kp/mono_depth.unidepth_v2 / 30–50 | 3786 | 100% | 6% | 14% | 30% | 55% | 3.54 | -2.35 | 0.13 |
| mapanything_kp/native / 0–10 | 273 | 100% | 28% | 45% | 74% | 100% | 1.18 | -1.09 | 0.07 |
| mapanything_kp/native / 10–20 | 1633 | 100% | 11% | 24% | 54% | 85% | 1.87 | -1.64 | 0.10 |
| mapanything_kp/native / 20–30 | 2218 | 100% | 9% | 18% | 37% | 67% | 2.78 | -2.16 | 0.11 |
| mapanything_kp/native / 30–50 | 3786 | 100% | 4% | 8% | 18% | 38% | 5.27 | -4.70 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_kp/lidar / 0–40% | 1231 | 100% | 5% | 10% | 20% | 41% | 4.85 | -4.08 | 0.16 |
| mapanything_kp/lidar / 40–60% | 892 | 100% | 6% | 16% | 35% | 61% | 3.26 | -2.11 | 0.20 |
| mapanything_kp/lidar / 60–80% | 1166 | 100% | 7% | 20% | 48% | 71% | 2.15 | -1.31 | 0.17 |
| mapanything_kp/lidar / 80–100% | 4621 | 100% | 11% | 26% | 55% | 79% | 1.80 | -1.11 | 0.10 |
| mapanything_kp/ground_plane / 0–40% | 1231 | 100% | 3% | 7% | 16% | 32% | 6.08 | -5.22 | 0.16 |
| mapanything_kp/ground_plane / 40–60% | 892 | 100% | 4% | 10% | 25% | 48% | 4.19 | -3.29 | 0.20 |
| mapanything_kp/ground_plane / 60–80% | 1166 | 100% | 8% | 16% | 35% | 60% | 3.03 | -2.27 | 0.16 |
| mapanything_kp/ground_plane / 80–100% | 4621 | 100% | 8% | 20% | 41% | 70% | 2.41 | -1.87 | 0.09 |
| mapanything_kp/ego_motion / 0–40% | 1231 | 76% | 3% | 7% | 15% | 30% | 5.57 | -4.58 | 0.17 |
| mapanything_kp/ego_motion / 40–60% | 892 | 88% | 5% | 12% | 23% | 46% | 3.78 | -3.09 | 0.19 |
| mapanything_kp/ego_motion / 60–80% | 1166 | 85% | 5% | 12% | 30% | 53% | 2.95 | -2.36 | 0.15 |
| mapanything_kp/ego_motion / 80–100% | 4621 | 80% | 9% | 17% | 34% | 56% | 2.46 | -1.84 | 0.09 |
| mapanything_kp/ego_or_ground / 0–40% | 1231 | 100% | 4% | 8% | 17% | 35% | 5.82 | -5.03 | 0.16 |
| mapanything_kp/ego_or_ground / 40–60% | 892 | 100% | 5% | 13% | 25% | 51% | 3.92 | -3.29 | 0.20 |
| mapanything_kp/ego_or_ground / 60–80% | 1166 | 100% | 7% | 16% | 36% | 63% | 2.90 | -2.31 | 0.16 |
| mapanything_kp/ego_or_ground / 80–100% | 4621 | 100% | 11% | 22% | 43% | 71% | 2.39 | -1.81 | 0.09 |
| mapanything_kp/mono_depth.unidepth_v2 / 0–40% | 1231 | 100% | 4% | 9% | 21% | 41% | 4.82 | -4.05 | 0.16 |
| mapanything_kp/mono_depth.unidepth_v2 / 40–60% | 892 | 100% | 5% | 15% | 35% | 62% | 2.98 | -1.96 | 0.21 |
| mapanything_kp/mono_depth.unidepth_v2 / 60–80% | 1166 | 100% | 9% | 24% | 49% | 72% | 2.04 | -1.23 | 0.17 |
| mapanything_kp/mono_depth.unidepth_v2 / 80–100% | 4621 | 100% | 12% | 27% | 56% | 80% | 1.74 | -0.96 | 0.10 |
| mapanything_kp/native / 0–40% | 1231 | 100% | 3% | 7% | 16% | 32% | 6.19 | -5.43 | 0.15 |
| mapanything_kp/native / 40–60% | 892 | 100% | 4% | 12% | 24% | 49% | 4.14 | -3.59 | 0.20 |
| mapanything_kp/native / 60–80% | 1166 | 100% | 5% | 12% | 33% | 59% | 3.18 | -2.66 | 0.16 |
| mapanything_kp/native / 80–100% | 4621 | 100% | 10% | 20% | 39% | 66% | 2.64 | -2.11 | 0.09 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_kp/lidar / car, static | 3468 | 100% | 5% | 17% | 46% | 71% | 2.22 | -1.93 | 0.24 |
| mapanything_kp/lidar / car, moving | 2285 | 100% | 9% | 20% | 42% | 67% | 2.46 | -1.64 | 0.11 |
| mapanything_kp/lidar / pedestrian, static | 822 | 100% | 19% | 37% | 60% | 79% | 1.44 | +0.42 | 0.06 |
| mapanything_kp/lidar / pedestrian, moving | 1320 | 100% | 14% | 27% | 47% | 68% | 2.20 | +0.51 | 0.06 |
| mapanything_kp/ground_plane / car, static | 3468 | 100% | 3% | 10% | 29% | 57% | 3.24 | -2.95 | 0.23 |
| mapanything_kp/ground_plane / car, moving | 2285 | 100% | 5% | 14% | 32% | 57% | 3.39 | -2.60 | 0.11 |
| mapanything_kp/ground_plane / pedestrian, static | 822 | 100% | 18% | 31% | 51% | 75% | 1.95 | -0.23 | 0.05 |
| mapanything_kp/ground_plane / pedestrian, moving | 1320 | 100% | 13% | 26% | 43% | 65% | 2.47 | -0.48 | 0.05 |
| mapanything_kp/ego_motion / car, static | 3468 | 80% | 3% | 9% | 22% | 46% | 3.43 | -3.21 | 0.23 |
| mapanything_kp/ego_motion / car, moving | 2285 | 81% | 6% | 12% | 26% | 47% | 3.25 | -2.57 | 0.10 |
| mapanything_kp/ego_motion / pedestrian, static | 822 | 81% | 17% | 30% | 52% | 68% | 1.43 | -0.20 | 0.05 |
| mapanything_kp/ego_motion / pedestrian, moving | 1320 | 86% | 12% | 22% | 39% | 58% | 2.32 | -0.51 | 0.06 |
| mapanything_kp/ego_or_ground / car, static | 3468 | 100% | 4% | 11% | 29% | 58% | 3.30 | -3.07 | 0.23 |
| mapanything_kp/ego_or_ground / car, moving | 2285 | 100% | 7% | 15% | 32% | 58% | 3.24 | -2.57 | 0.11 |
| mapanything_kp/ego_or_ground / pedestrian, static | 822 | 100% | 19% | 35% | 59% | 79% | 1.58 | -0.31 | 0.05 |
| mapanything_kp/ego_or_ground / pedestrian, moving | 1320 | 100% | 16% | 28% | 47% | 68% | 2.26 | -0.43 | 0.06 |
| mapanything_kp/mono_depth.unidepth_v2 / car, static | 3468 | 100% | 6% | 19% | 47% | 71% | 2.13 | -1.80 | 0.24 |
| mapanything_kp/mono_depth.unidepth_v2 / car, moving | 2285 | 100% | 10% | 22% | 45% | 68% | 2.28 | -1.48 | 0.11 |
| mapanything_kp/mono_depth.unidepth_v2 / pedestrian, static | 822 | 100% | 19% | 37% | 59% | 80% | 1.54 | +0.46 | 0.06 |
| mapanything_kp/mono_depth.unidepth_v2 / pedestrian, moving | 1320 | 100% | 12% | 25% | 47% | 68% | 2.23 | +0.60 | 0.06 |
| mapanything_kp/native / car, static | 3468 | 100% | 4% | 10% | 27% | 56% | 3.57 | -3.33 | 0.23 |
| mapanything_kp/native / car, moving | 2285 | 100% | 6% | 13% | 28% | 51% | 3.88 | -3.22 | 0.11 |
| mapanything_kp/native / pedestrian, static | 822 | 100% | 17% | 32% | 55% | 76% | 1.78 | -0.78 | 0.05 |
| mapanything_kp/native / pedestrian, moving | 1320 | 100% | 16% | 26% | 43% | 65% | 2.50 | -0.85 | 0.05 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_kp/lidar / under 0.5 m/s | 1338 | 100% | 8% | 21% | 50% | 71% | 2.01 | -1.61 | 0.11 |
| mapanything_kp/lidar / 0.5–5 m/s | 2076 | 100% | 10% | 24% | 51% | 73% | 1.94 | -1.07 | 0.12 |
| mapanything_kp/lidar / 5 m/s and more | 4496 | 100% | 9% | 21% | 43% | 68% | 2.42 | -1.51 | 0.12 |
| mapanything_kp/ground_plane / under 0.5 m/s | 1338 | 100% | 8% | 18% | 37% | 62% | 2.67 | -2.35 | 0.11 |
| mapanything_kp/ground_plane / 0.5–5 m/s | 2076 | 100% | 8% | 19% | 39% | 64% | 2.55 | -1.84 | 0.11 |
| mapanything_kp/ground_plane / 5 m/s and more | 4496 | 100% | 6% | 14% | 32% | 58% | 3.26 | -2.56 | 0.11 |
| mapanything_kp/ego_motion / under 0.5 m/s | 1338 | 0% | 0% | 0% | 0% | 0% | – | – | – |
| mapanything_kp/ego_motion / 0.5–5 m/s | 2076 | 93% | 10% | 20% | 39% | 61% | 2.53 | -1.91 | 0.11 |
| mapanything_kp/ego_motion / 5 m/s and more | 4496 | 100% | 8% | 16% | 33% | 60% | 3.13 | -2.45 | 0.12 |
| mapanything_kp/ego_or_ground / under 0.5 m/s | 1338 | 100% | 8% | 18% | 37% | 62% | 2.67 | -2.35 | 0.11 |
| mapanything_kp/ego_or_ground / 0.5–5 m/s | 2076 | 100% | 10% | 21% | 42% | 65% | 2.57 | -1.91 | 0.11 |
| mapanything_kp/ego_or_ground / 5 m/s and more | 4496 | 100% | 8% | 16% | 33% | 60% | 3.13 | -2.45 | 0.12 |
| mapanything_kp/mono_depth.unidepth_v2 / under 0.5 m/s | 1338 | 100% | 8% | 22% | 51% | 70% | 1.97 | -1.45 | 0.11 |
| mapanything_kp/mono_depth.unidepth_v2 / 0.5–5 m/s | 2076 | 100% | 12% | 26% | 51% | 74% | 1.97 | -0.95 | 0.12 |
| mapanything_kp/mono_depth.unidepth_v2 / 5 m/s and more | 4496 | 100% | 9% | 22% | 45% | 69% | 2.29 | -1.37 | 0.12 |
| mapanything_kp/native / under 0.5 m/s | 1338 | 100% | 6% | 10% | 24% | 50% | 3.95 | -3.72 | 0.10 |
| mapanything_kp/native / 0.5–5 m/s | 2076 | 100% | 8% | 16% | 33% | 57% | 3.24 | -2.78 | 0.10 |
| mapanything_kp/native / 5 m/s and more | 4496 | 100% | 8% | 17% | 35% | 61% | 3.05 | -2.24 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_kp/lidar / none | 749 | 100% | 5% | 18% | 43% | 68% | 2.44 | -1.99 | 0.27 |
| mapanything_kp/lidar / up to 2% | 3149 | 100% | 8% | 20% | 45% | 70% | 2.27 | -1.36 | 0.11 |
| mapanything_kp/lidar / over 2% | 4012 | 100% | 10% | 23% | 48% | 70% | 2.10 | -1.38 | 0.11 |
| mapanything_kp/ground_plane / none | 749 | 100% | 3% | 11% | 29% | 55% | 3.47 | -3.07 | 0.27 |
| mapanything_kp/ground_plane / up to 2% | 3149 | 100% | 6% | 14% | 32% | 60% | 3.08 | -2.30 | 0.10 |
| mapanything_kp/ground_plane / over 2% | 4012 | 100% | 8% | 18% | 38% | 61% | 2.85 | -2.17 | 0.11 |
| mapanything_kp/ego_motion / none | 749 | 82% | 4% | 11% | 26% | 46% | 3.49 | -3.14 | 0.31 |
| mapanything_kp/ego_motion / up to 2% | 3149 | 87% | 7% | 14% | 30% | 53% | 3.09 | -2.35 | 0.11 |
| mapanything_kp/ego_motion / over 2% | 4012 | 77% | 7% | 15% | 29% | 49% | 2.73 | -2.10 | 0.10 |
| mapanything_kp/ego_or_ground / none | 749 | 100% | 5% | 12% | 29% | 56% | 3.52 | -3.16 | 0.26 |
| mapanything_kp/ego_or_ground / up to 2% | 3149 | 100% | 8% | 16% | 34% | 61% | 3.07 | -2.36 | 0.10 |
| mapanything_kp/ego_or_ground / over 2% | 4012 | 100% | 9% | 20% | 39% | 63% | 2.69 | -2.11 | 0.11 |
| mapanything_kp/mono_depth.unidepth_v2 / none | 749 | 100% | 6% | 20% | 42% | 67% | 2.52 | -2.03 | 0.28 |
| mapanything_kp/mono_depth.unidepth_v2 / up to 2% | 3149 | 100% | 9% | 22% | 47% | 71% | 2.17 | -1.19 | 0.11 |
| mapanything_kp/mono_depth.unidepth_v2 / over 2% | 4012 | 100% | 10% | 24% | 49% | 71% | 2.06 | -1.25 | 0.11 |
| mapanything_kp/native / none | 749 | 100% | 5% | 12% | 31% | 52% | 3.77 | -3.39 | 0.27 |
| mapanything_kp/native / up to 2% | 3149 | 100% | 7% | 15% | 32% | 59% | 3.21 | -2.45 | 0.10 |
| mapanything_kp/native / over 2% | 4012 | 100% | 9% | 17% | 33% | 58% | 3.26 | -2.67 | 0.11 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_kp/lidar / day | 7402 | 100% | 9% | 22% | 46% | 70% | 2.20 | -1.40 | 0.12 |
| mapanything_kp/lidar / night | 508 | 100% | 6% | 18% | 45% | 64% | 2.34 | -1.62 | 0.12 |
| mapanything_kp/ground_plane / day | 7402 | 100% | 7% | 16% | 34% | 60% | 3.02 | -2.32 | 0.11 |
| mapanything_kp/ground_plane / night | 508 | 100% | 5% | 14% | 35% | 58% | 2.84 | -2.09 | 0.12 |
| mapanything_kp/ego_motion / day | 7402 | 81% | 7% | 14% | 29% | 50% | 2.96 | -2.33 | 0.11 |
| mapanything_kp/ego_motion / night | 508 | 80% | 5% | 13% | 31% | 50% | 2.58 | -1.97 | 0.14 |
| mapanything_kp/ego_or_ground / day | 7402 | 100% | 9% | 18% | 36% | 62% | 2.93 | -2.34 | 0.11 |
| mapanything_kp/ego_or_ground / night | 508 | 100% | 6% | 17% | 38% | 61% | 2.57 | -1.97 | 0.12 |
| mapanything_kp/mono_depth.unidepth_v2 / day | 7402 | 100% | 9% | 23% | 48% | 71% | 2.13 | -1.29 | 0.12 |
| mapanything_kp/mono_depth.unidepth_v2 / night | 508 | 100% | 9% | 22% | 45% | 64% | 2.34 | -1.24 | 0.13 |
| mapanything_kp/native / day | 7402 | 100% | 8% | 16% | 32% | 58% | 3.32 | -2.70 | 0.11 |
| mapanything_kp/native / night | 508 | 100% | 8% | 16% | 39% | 62% | 2.50 | -1.98 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_kp/lidar / day_clear | 6102 | 100% | 10% | 23% | 49% | 72% | 2.06 | -1.19 | 0.11 |
| mapanything_kp/lidar / night | 508 | 100% | 6% | 18% | 45% | 64% | 2.34 | -1.62 | 0.12 |
| mapanything_kp/lidar / rain | 1300 | 100% | 5% | 15% | 35% | 63% | 2.83 | -2.39 | 0.17 |
| mapanything_kp/ground_plane / day_clear | 6102 | 100% | 8% | 18% | 37% | 62% | 2.86 | -2.14 | 0.11 |
| mapanything_kp/ground_plane / night | 508 | 100% | 5% | 14% | 35% | 58% | 2.84 | -2.09 | 0.12 |
| mapanything_kp/ground_plane / rain | 1300 | 100% | 4% | 10% | 25% | 52% | 3.73 | -3.25 | 0.17 |
| mapanything_kp/ego_motion / day_clear | 6102 | 78% | 8% | 16% | 32% | 51% | 2.63 | -1.81 | 0.10 |
| mapanything_kp/ego_motion / night | 508 | 80% | 5% | 13% | 31% | 50% | 2.58 | -1.97 | 0.14 |
| mapanything_kp/ego_motion / rain | 1300 | 97% | 3% | 6% | 17% | 47% | 4.12 | -4.00 | 0.17 |
| mapanything_kp/ego_or_ground / day_clear | 6102 | 100% | 10% | 20% | 40% | 65% | 2.65 | -1.93 | 0.11 |
| mapanything_kp/ego_or_ground / night | 508 | 100% | 6% | 17% | 38% | 61% | 2.57 | -1.97 | 0.12 |
| mapanything_kp/ego_or_ground / rain | 1300 | 100% | 3% | 7% | 18% | 49% | 4.07 | -3.89 | 0.16 |
| mapanything_kp/mono_depth.unidepth_v2 / day_clear | 6102 | 100% | 10% | 24% | 49% | 72% | 2.05 | -1.13 | 0.11 |
| mapanything_kp/mono_depth.unidepth_v2 / night | 508 | 100% | 9% | 22% | 45% | 64% | 2.34 | -1.24 | 0.13 |
| mapanything_kp/mono_depth.unidepth_v2 / rain | 1300 | 100% | 6% | 17% | 41% | 66% | 2.53 | -1.97 | 0.18 |
| mapanything_kp/native / day_clear | 6102 | 100% | 8% | 17% | 33% | 58% | 3.26 | -2.54 | 0.10 |
| mapanything_kp/native / night | 508 | 100% | 8% | 16% | 39% | 62% | 2.50 | -1.98 | 0.12 |
| mapanything_kp/native / rain | 1300 | 100% | 5% | 11% | 26% | 54% | 3.61 | -3.26 | 0.17 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_kp/lidar / boston-seaport | 4564 | 100% | 7% | 19% | 43% | 68% | 2.39 | -1.67 | 0.14 |
| mapanything_kp/lidar / singapore-hollandvillage | 508 | 100% | 6% | 18% | 45% | 64% | 2.34 | -1.62 | 0.12 |
| mapanything_kp/lidar / singapore-onenorth | 1768 | 100% | 14% | 27% | 52% | 74% | 1.90 | -0.76 | 0.08 |
| mapanything_kp/lidar / singapore-queenstown | 1070 | 100% | 10% | 25% | 51% | 73% | 1.92 | -1.05 | 0.11 |
| mapanything_kp/ground_plane / boston-seaport | 4564 | 100% | 5% | 13% | 30% | 57% | 3.33 | -2.71 | 0.14 |
| mapanything_kp/ground_plane / singapore-hollandvillage | 508 | 100% | 5% | 14% | 35% | 58% | 2.84 | -2.09 | 0.12 |
| mapanything_kp/ground_plane / singapore-onenorth | 1768 | 100% | 11% | 24% | 45% | 68% | 2.35 | -1.38 | 0.08 |
| mapanything_kp/ground_plane / singapore-queenstown | 1070 | 100% | 6% | 17% | 38% | 62% | 2.76 | -1.95 | 0.11 |
| mapanything_kp/ego_motion / boston-seaport | 4564 | 81% | 4% | 9% | 21% | 45% | 3.58 | -3.14 | 0.14 |
| mapanything_kp/ego_motion / singapore-hollandvillage | 508 | 80% | 5% | 13% | 31% | 50% | 2.58 | -1.97 | 0.14 |
| mapanything_kp/ego_motion / singapore-onenorth | 1768 | 84% | 11% | 22% | 42% | 61% | 1.98 | -1.03 | 0.08 |
| mapanything_kp/ego_motion / singapore-queenstown | 1070 | 78% | 14% | 23% | 40% | 56% | 1.90 | -1.02 | 0.10 |
| mapanything_kp/ego_or_ground / boston-seaport | 4564 | 100% | 6% | 13% | 28% | 57% | 3.41 | -2.93 | 0.14 |
| mapanything_kp/ego_or_ground / singapore-hollandvillage | 508 | 100% | 6% | 17% | 38% | 61% | 2.57 | -1.97 | 0.12 |
| mapanything_kp/ego_or_ground / singapore-onenorth | 1768 | 100% | 12% | 26% | 49% | 71% | 2.07 | -1.15 | 0.08 |
| mapanything_kp/ego_or_ground / singapore-queenstown | 1070 | 100% | 14% | 26% | 47% | 68% | 2.17 | -1.54 | 0.11 |
| mapanything_kp/mono_depth.unidepth_v2 / boston-seaport | 4564 | 100% | 7% | 20% | 45% | 69% | 2.26 | -1.56 | 0.14 |
| mapanything_kp/mono_depth.unidepth_v2 / singapore-hollandvillage | 508 | 100% | 9% | 22% | 45% | 64% | 2.34 | -1.24 | 0.13 |
| mapanything_kp/mono_depth.unidepth_v2 / singapore-onenorth | 1768 | 100% | 13% | 28% | 51% | 74% | 1.93 | -0.53 | 0.08 |
| mapanything_kp/mono_depth.unidepth_v2 / singapore-queenstown | 1070 | 100% | 11% | 26% | 51% | 73% | 1.96 | -1.01 | 0.11 |
| mapanything_kp/native / boston-seaport | 4564 | 100% | 5% | 11% | 24% | 51% | 3.91 | -3.49 | 0.13 |
| mapanything_kp/native / singapore-hollandvillage | 508 | 100% | 8% | 16% | 39% | 62% | 2.50 | -1.98 | 0.12 |
| mapanything_kp/native / singapore-onenorth | 1768 | 100% | 11% | 22% | 44% | 68% | 2.33 | -1.69 | 0.08 |
| mapanything_kp/native / singapore-queenstown | 1070 | 100% | 12% | 24% | 47% | 68% | 2.19 | -1.52 | 0.11 |

## Surface median pushed along the ray by the class prior (`center_prior`)

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_kp/lidar / car | 5767 | 100% | 13% | 32% | 52% | 73% | 1.85 | -0.89 | 0.19 |
| mapanything_kp/lidar / pedestrian | 2143 | 100% | 14% | 29% | 51% | 72% | 1.93 | +0.81 | 0.06 |
| mapanything_kp/ground_plane / car | 5767 | 100% | 9% | 21% | 42% | 64% | 2.64 | -1.87 | 0.18 |
| mapanything_kp/ground_plane / pedestrian | 2143 | 100% | 13% | 27% | 47% | 69% | 2.22 | -0.02 | 0.06 |
| mapanything_kp/ego_motion / car | 5767 | 80% | 7% | 17% | 32% | 52% | 2.63 | -2.02 | 0.18 |
| mapanything_kp/ego_motion / pedestrian | 2143 | 84% | 14% | 26% | 44% | 62% | 1.88 | -0.08 | 0.06 |
| mapanything_kp/ego_or_ground / car | 5767 | 100% | 9% | 22% | 42% | 65% | 2.58 | -1.93 | 0.18 |
| mapanything_kp/ego_or_ground / pedestrian | 2143 | 100% | 16% | 31% | 52% | 72% | 1.89 | -0.04 | 0.06 |
| mapanything_kp/mono_depth.unidepth_v2 / car | 5767 | 100% | 14% | 32% | 53% | 74% | 1.79 | -0.72 | 0.19 |
| mapanything_kp/mono_depth.unidepth_v2 / pedestrian | 2143 | 100% | 13% | 26% | 50% | 72% | 2.00 | +0.86 | 0.06 |
| mapanything_kp/native / car | 5767 | 100% | 7% | 19% | 38% | 61% | 2.91 | -2.32 | 0.18 |
| mapanything_kp/native / pedestrian | 2143 | 100% | 16% | 30% | 48% | 70% | 2.11 | -0.48 | 0.05 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| mapanything_kp/lidar / car | 32% [29%, 35%] | 52% [49%, 55%] | 73% [71%, 76%] | 1.85 [1.69, 2.07] |
| mapanything_kp/lidar / pedestrian | 29% [24%, 33%] | 51% [45%, 56%] | 72% [68%, 76%] | 1.93 [1.65, 2.36] |
| mapanything_kp/ground_plane / car | 21% [19%, 24%] | 42% [38%, 45%] | 64% [60%, 67%] | 2.64 [2.35, 2.95] |
| mapanything_kp/ground_plane / pedestrian | 27% [23%, 32%] | 47% [41%, 52%] | 69% [64%, 73%] | 2.22 [1.85, 2.59] |
| mapanything_kp/ego_motion / car | 17% [14%, 20%] | 32% [28%, 36%] | 52% [46%, 57%] | 2.63 [2.40, 2.88] |
| mapanything_kp/ego_motion / pedestrian | 26% [22%, 31%] | 44% [38%, 51%] | 62% [54%, 68%] | 1.88 [1.59, 2.09] |
| mapanything_kp/ego_or_ground / car | 22% [19%, 24%] | 42% [38%, 45%] | 65% [63%, 68%] | 2.58 [2.35, 2.81] |
| mapanything_kp/ego_or_ground / pedestrian | 31% [27%, 36%] | 52% [47%, 58%] | 72% [68%, 76%] | 1.89 [1.58, 2.17] |
| mapanything_kp/mono_depth.unidepth_v2 / car | 32% [30%, 35%] | 53% [50%, 56%] | 74% [71%, 77%] | 1.79 [1.65, 1.97] |
| mapanything_kp/mono_depth.unidepth_v2 / pedestrian | 26% [23%, 30%] | 50% [45%, 55%] | 72% [67%, 76%] | 2.00 [1.74, 2.36] |
| mapanything_kp/native / car | 19% [16%, 22%] | 38% [34%, 41%] | 61% [58%, 64%] | 2.91 [2.67, 3.19] |
| mapanything_kp/native / pedestrian | 30% [25%, 35%] | 48% [42%, 55%] | 70% [64%, 75%] | 2.11 [1.70, 2.60] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| mapanything_kp/lidar − mapanything_kp/ground_plane / car | +10 [+8, +12] | -0.79 [-0.96, -0.61] |
| mapanything_kp/lidar − mapanything_kp/ground_plane / pedestrian | +4 [+1, +8] | -0.29 [-0.47, -0.02] |
| mapanything_kp/lidar − mapanything_kp/ego_motion / car | +19 [+15, +23] | -0.78 [-1.01, -0.56] |
| mapanything_kp/lidar − mapanything_kp/ego_motion / pedestrian | +6 [+0, +14] | +0.05 [-0.15, +0.37] |
| mapanything_kp/lidar − mapanything_kp/ego_or_ground / car | +10 [+7, +13] | -0.73 [-0.91, -0.53] |
| mapanything_kp/lidar − mapanything_kp/ego_or_ground / pedestrian | -1 [-5, +2] | +0.04 [-0.11, +0.27] |
| mapanything_kp/lidar − mapanything_kp/mono_depth.unidepth_v2 / car | -2 [-3, -0] | +0.06 [-0.02, +0.16] |
| mapanything_kp/lidar − mapanything_kp/mono_depth.unidepth_v2 / pedestrian | +1 [-1, +2] | -0.07 [-0.17, +0.08] |
| mapanything_kp/lidar − mapanything_kp/native / car | +14 [+10, +19] | -1.06 [-1.33, -0.79] |
| mapanything_kp/lidar − mapanything_kp/native / pedestrian | +2 [-2, +6] | -0.18 [-0.46, +0.12] |
| mapanything_kp/ground_plane − mapanything_kp/ego_motion / car | +9 [+5, +14] | +0.01 [-0.26, +0.27] |
| mapanything_kp/ground_plane − mapanything_kp/ego_motion / pedestrian | +2 [-5, +10] | +0.34 [+0.03, +0.69] |
| mapanything_kp/ground_plane − mapanything_kp/ego_or_ground / car | +0 [-2, +2] | +0.06 [-0.14, +0.27] |
| mapanything_kp/ground_plane − mapanything_kp/ego_or_ground / pedestrian | -6 [-10, -2] | +0.33 [+0.13, +0.57] |
| mapanything_kp/ground_plane − mapanything_kp/mono_depth.unidepth_v2 / car | -12 [-14, -9] | +0.85 [+0.66, +1.03] |
| mapanything_kp/ground_plane − mapanything_kp/mono_depth.unidepth_v2 / pedestrian | -3 [-7, -0] | +0.22 [-0.02, +0.42] |
| mapanything_kp/ground_plane − mapanything_kp/native / car | +4 [+0, +8] | -0.27 [-0.56, +0.00] |
| mapanything_kp/ground_plane − mapanything_kp/native / pedestrian | -2 [-7, +3] | +0.11 [-0.24, +0.44] |
| mapanything_kp/ego_motion − mapanything_kp/ego_or_ground / car | -9 [-13, -6] | +0.05 [-0.07, +0.19] |
| mapanything_kp/ego_motion − mapanything_kp/ego_or_ground / pedestrian | -8 [-14, -3] | -0.01 [-0.18, +0.18] |
| mapanything_kp/ego_motion − mapanything_kp/mono_depth.unidepth_v2 / car | -21 [-25, -16] | +0.84 [+0.61, +1.08] |
| mapanything_kp/ego_motion − mapanything_kp/mono_depth.unidepth_v2 / pedestrian | -6 [-13, +1] | -0.12 [-0.40, +0.10] |
| mapanything_kp/ego_motion − mapanything_kp/native / car | -5 [-9, -2] | -0.28 [-0.50, -0.09] |
| mapanything_kp/ego_motion − mapanything_kp/native / pedestrian | -4 [-11, +1] | -0.23 [-0.60, +0.03] |
| mapanything_kp/ego_or_ground − mapanything_kp/mono_depth.unidepth_v2 / car | -12 [-15, -9] | +0.79 [+0.59, +0.97] |
| mapanything_kp/ego_or_ground − mapanything_kp/mono_depth.unidepth_v2 / pedestrian | +2 [-1, +5] | -0.11 [-0.31, +0.03] |
| mapanything_kp/ego_or_ground − mapanything_kp/native / car | +4 [+0, +7] | -0.33 [-0.54, -0.13] |
| mapanything_kp/ego_or_ground − mapanything_kp/native / pedestrian | +4 [+1, +7] | -0.23 [-0.50, -0.00] |
| mapanything_kp/mono_depth.unidepth_v2 − mapanything_kp/native / car | +16 [+12, +20] | -1.12 [-1.39, -0.86] |
| mapanything_kp/mono_depth.unidepth_v2 − mapanything_kp/native / pedestrian | +2 [-3, +6] | -0.11 [-0.40, +0.17] |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_kp/lidar / 0–10 | 273 | 100% | 27% | 73% | 98% | 99% | 0.70 | +0.34 | 0.09 |
| mapanything_kp/lidar / 10–20 | 1633 | 100% | 25% | 57% | 81% | 92% | 0.90 | -0.18 | 0.11 |
| mapanything_kp/lidar / 20–30 | 2218 | 100% | 14% | 33% | 58% | 80% | 1.59 | -0.23 | 0.12 |
| mapanything_kp/lidar / 30–50 | 3786 | 100% | 7% | 16% | 32% | 59% | 3.18 | -1.67 | 0.13 |
| mapanything_kp/ground_plane / 0–10 | 273 | 100% | 35% | 82% | 97% | 100% | 0.65 | -0.01 | 0.08 |
| mapanything_kp/ground_plane / 10–20 | 1633 | 100% | 18% | 43% | 75% | 91% | 1.17 | -0.70 | 0.11 |
| mapanything_kp/ground_plane / 20–30 | 2218 | 100% | 9% | 22% | 46% | 75% | 2.20 | -1.22 | 0.11 |
| mapanything_kp/ground_plane / 30–50 | 3786 | 100% | 5% | 11% | 24% | 46% | 4.35 | -3.30 | 0.13 |
| mapanything_kp/ego_motion / 0–10 | 273 | 39% | 13% | 29% | 37% | 38% | 0.69 | -0.09 | 0.12 |
| mapanything_kp/ego_motion / 10–20 | 1633 | 75% | 17% | 36% | 60% | 70% | 1.03 | -0.46 | 0.11 |
| mapanything_kp/ego_motion / 20–30 | 2218 | 88% | 10% | 22% | 44% | 70% | 1.97 | -1.13 | 0.11 |
| mapanything_kp/ego_motion / 30–50 | 3786 | 83% | 4% | 10% | 20% | 40% | 4.18 | -3.13 | 0.12 |
| mapanything_kp/ego_or_ground / 0–10 | 273 | 100% | 36% | 81% | 98% | 100% | 0.66 | +0.04 | 0.08 |
| mapanything_kp/ego_or_ground / 10–20 | 1633 | 100% | 20% | 45% | 77% | 91% | 1.12 | -0.62 | 0.11 |
| mapanything_kp/ego_or_ground / 20–30 | 2218 | 100% | 11% | 24% | 49% | 78% | 2.04 | -1.14 | 0.11 |
| mapanything_kp/ego_or_ground / 30–50 | 3786 | 100% | 5% | 11% | 24% | 48% | 4.21 | -3.15 | 0.13 |
| mapanything_kp/mono_depth.unidepth_v2 / 0–10 | 273 | 100% | 30% | 69% | 98% | 99% | 0.70 | +0.40 | 0.09 |
| mapanything_kp/mono_depth.unidepth_v2 / 10–20 | 1633 | 100% | 27% | 56% | 80% | 92% | 0.86 | -0.04 | 0.11 |
| mapanything_kp/mono_depth.unidepth_v2 / 20–30 | 2218 | 100% | 13% | 32% | 59% | 80% | 1.60 | -0.15 | 0.12 |
| mapanything_kp/mono_depth.unidepth_v2 / 30–50 | 3786 | 100% | 7% | 16% | 34% | 60% | 3.09 | -1.51 | 0.14 |
| mapanything_kp/native / 0–10 | 273 | 100% | 30% | 66% | 97% | 100% | 0.71 | -0.38 | 0.08 |
| mapanything_kp/native / 10–20 | 1633 | 100% | 18% | 40% | 67% | 89% | 1.29 | -0.80 | 0.11 |
| mapanything_kp/native / 20–30 | 2218 | 100% | 10% | 24% | 46% | 73% | 2.22 | -1.33 | 0.11 |
| mapanything_kp/native / 30–50 | 3786 | 100% | 4% | 9% | 22% | 44% | 4.62 | -3.84 | 0.13 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_kp/lidar / 0–40% | 1231 | 100% | 5% | 12% | 24% | 48% | 4.30 | -3.22 | 0.17 |
| mapanything_kp/lidar / 40–60% | 892 | 100% | 7% | 22% | 40% | 65% | 2.62 | -1.18 | 0.21 |
| mapanything_kp/lidar / 60–80% | 1166 | 100% | 15% | 31% | 51% | 74% | 1.93 | -0.44 | 0.17 |
| mapanything_kp/lidar / 80–100% | 4621 | 100% | 16% | 38% | 61% | 81% | 1.43 | -0.20 | 0.10 |
| mapanything_kp/ground_plane / 0–40% | 1231 | 100% | 4% | 8% | 19% | 39% | 5.38 | -4.49 | 0.16 |
| mapanything_kp/ground_plane / 40–60% | 892 | 100% | 5% | 13% | 31% | 54% | 3.61 | -2.40 | 0.21 |
| mapanything_kp/ground_plane / 60–80% | 1166 | 100% | 10% | 23% | 44% | 65% | 2.52 | -1.41 | 0.17 |
| mapanything_kp/ground_plane / 80–100% | 4621 | 100% | 13% | 29% | 51% | 74% | 1.91 | -0.97 | 0.10 |
| mapanything_kp/ego_motion / 0–40% | 1231 | 76% | 4% | 8% | 18% | 33% | 4.89 | -3.76 | 0.18 |
| mapanything_kp/ego_motion / 40–60% | 892 | 88% | 5% | 14% | 29% | 52% | 3.15 | -2.35 | 0.19 |
| mapanything_kp/ego_motion / 60–80% | 1166 | 85% | 8% | 18% | 37% | 57% | 2.39 | -1.48 | 0.16 |
| mapanything_kp/ego_motion / 80–100% | 4621 | 80% | 11% | 24% | 41% | 60% | 1.93 | -0.99 | 0.10 |
| mapanything_kp/ego_or_ground / 0–40% | 1231 | 100% | 5% | 10% | 21% | 41% | 5.18 | -4.35 | 0.16 |
| mapanything_kp/ego_or_ground / 40–60% | 892 | 100% | 6% | 15% | 31% | 58% | 3.28 | -2.45 | 0.21 |
| mapanything_kp/ego_or_ground / 60–80% | 1166 | 100% | 9% | 23% | 45% | 67% | 2.35 | -1.43 | 0.17 |
| mapanything_kp/ego_or_ground / 80–100% | 4621 | 100% | 14% | 30% | 53% | 76% | 1.81 | -0.95 | 0.10 |
| mapanything_kp/mono_depth.unidepth_v2 / 0–40% | 1231 | 100% | 5% | 11% | 24% | 48% | 4.26 | -3.15 | 0.17 |
| mapanything_kp/mono_depth.unidepth_v2 / 40–60% | 892 | 100% | 7% | 19% | 42% | 67% | 2.45 | -1.19 | 0.22 |
| mapanything_kp/mono_depth.unidepth_v2 / 60–80% | 1166 | 100% | 14% | 31% | 53% | 76% | 1.83 | -0.37 | 0.18 |
| mapanything_kp/mono_depth.unidepth_v2 / 80–100% | 4621 | 100% | 17% | 38% | 62% | 81% | 1.40 | -0.08 | 0.10 |
| mapanything_kp/native / 0–40% | 1231 | 100% | 3% | 9% | 19% | 38% | 5.50 | -4.59 | 0.16 |
| mapanything_kp/native / 40–60% | 892 | 100% | 5% | 14% | 30% | 55% | 3.56 | -2.78 | 0.21 |
| mapanything_kp/native / 60–80% | 1166 | 100% | 8% | 20% | 39% | 64% | 2.63 | -1.87 | 0.16 |
| mapanything_kp/native / 80–100% | 4621 | 100% | 12% | 27% | 49% | 72% | 2.11 | -1.24 | 0.09 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_kp/lidar / car, static | 3468 | 100% | 13% | 34% | 54% | 76% | 1.71 | -0.95 | 0.25 |
| mapanything_kp/lidar / car, moving | 2285 | 100% | 14% | 30% | 48% | 69% | 2.12 | -0.66 | 0.12 |
| mapanything_kp/lidar / pedestrian, static | 822 | 100% | 17% | 34% | 59% | 78% | 1.55 | +0.76 | 0.06 |
| mapanything_kp/lidar / pedestrian, moving | 1320 | 100% | 12% | 25% | 46% | 69% | 2.33 | +0.85 | 0.06 |
| mapanything_kp/ground_plane / car, static | 3468 | 100% | 8% | 21% | 43% | 65% | 2.50 | -1.97 | 0.24 |
| mapanything_kp/ground_plane / car, moving | 2285 | 100% | 10% | 22% | 39% | 62% | 2.78 | -1.62 | 0.11 |
| mapanything_kp/ground_plane / pedestrian, static | 822 | 100% | 16% | 31% | 51% | 74% | 1.93 | +0.11 | 0.05 |
| mapanything_kp/ground_plane / pedestrian, moving | 1320 | 100% | 12% | 25% | 44% | 65% | 2.42 | -0.14 | 0.06 |
| mapanything_kp/ego_motion / car, static | 3468 | 80% | 6% | 16% | 33% | 52% | 2.61 | -2.23 | 0.24 |
| mapanything_kp/ego_motion / car, moving | 2285 | 81% | 8% | 18% | 33% | 52% | 2.65 | -1.59 | 0.11 |
| mapanything_kp/ego_motion / pedestrian, static | 822 | 81% | 15% | 31% | 52% | 67% | 1.39 | +0.14 | 0.05 |
| mapanything_kp/ego_motion / pedestrian, moving | 1320 | 86% | 12% | 23% | 40% | 58% | 2.20 | -0.17 | 0.06 |
| mapanything_kp/ego_or_ground / car, static | 3468 | 100% | 8% | 21% | 43% | 66% | 2.52 | -2.09 | 0.24 |
| mapanything_kp/ego_or_ground / car, moving | 2285 | 100% | 10% | 23% | 40% | 64% | 2.66 | -1.59 | 0.11 |
| mapanything_kp/ego_or_ground / pedestrian, static | 822 | 100% | 18% | 36% | 59% | 79% | 1.54 | +0.03 | 0.05 |
| mapanything_kp/ego_or_ground / pedestrian, moving | 1320 | 100% | 14% | 28% | 48% | 68% | 2.13 | -0.09 | 0.06 |
| mapanything_kp/mono_depth.unidepth_v2 / car, static | 3468 | 100% | 14% | 34% | 55% | 78% | 1.70 | -0.82 | 0.25 |
| mapanything_kp/mono_depth.unidepth_v2 / car, moving | 2285 | 100% | 14% | 31% | 51% | 69% | 1.95 | -0.50 | 0.12 |
| mapanything_kp/mono_depth.unidepth_v2 / pedestrian, static | 822 | 100% | 16% | 32% | 57% | 78% | 1.62 | +0.80 | 0.06 |
| mapanything_kp/mono_depth.unidepth_v2 / pedestrian, moving | 1320 | 100% | 10% | 23% | 45% | 68% | 2.35 | +0.94 | 0.06 |
| mapanything_kp/native / car, static | 3468 | 100% | 7% | 19% | 39% | 63% | 2.76 | -2.35 | 0.24 |
| mapanything_kp/native / car, moving | 2285 | 100% | 8% | 19% | 35% | 58% | 3.16 | -2.24 | 0.11 |
| mapanything_kp/native / pedestrian, static | 822 | 100% | 17% | 33% | 56% | 76% | 1.72 | -0.44 | 0.05 |
| mapanything_kp/native / pedestrian, moving | 1320 | 100% | 15% | 28% | 44% | 66% | 2.52 | -0.51 | 0.06 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_kp/lidar / under 0.5 m/s | 1338 | 100% | 12% | 33% | 54% | 75% | 1.71 | -0.73 | 0.12 |
| mapanything_kp/lidar / 0.5–5 m/s | 2076 | 100% | 15% | 34% | 53% | 75% | 1.74 | -0.22 | 0.12 |
| mapanything_kp/lidar / 5 m/s and more | 4496 | 100% | 13% | 29% | 50% | 72% | 2.01 | -0.62 | 0.12 |
| mapanything_kp/ground_plane / under 0.5 m/s | 1338 | 100% | 11% | 26% | 47% | 67% | 2.19 | -1.41 | 0.11 |
| mapanything_kp/ground_plane / 0.5–5 m/s | 2076 | 100% | 12% | 26% | 47% | 68% | 2.22 | -1.01 | 0.12 |
| mapanything_kp/ground_plane / 5 m/s and more | 4496 | 100% | 9% | 20% | 40% | 63% | 2.72 | -1.70 | 0.12 |
| mapanything_kp/ego_motion / under 0.5 m/s | 1338 | 0% | 0% | 0% | 0% | 0% | – | – | – |
| mapanything_kp/ego_motion / 0.5–5 m/s | 2076 | 93% | 13% | 26% | 45% | 65% | 2.09 | -1.12 | 0.11 |
| mapanything_kp/ego_motion / 5 m/s and more | 4496 | 100% | 9% | 22% | 42% | 66% | 2.54 | -1.58 | 0.12 |
| mapanything_kp/ego_or_ground / under 0.5 m/s | 1338 | 100% | 11% | 26% | 47% | 67% | 2.19 | -1.41 | 0.11 |
| mapanything_kp/ego_or_ground / 0.5–5 m/s | 2076 | 100% | 13% | 28% | 48% | 69% | 2.11 | -1.13 | 0.11 |
| mapanything_kp/ego_or_ground / 5 m/s and more | 4496 | 100% | 9% | 22% | 42% | 66% | 2.54 | -1.58 | 0.12 |
| mapanything_kp/mono_depth.unidepth_v2 / under 0.5 m/s | 1338 | 100% | 14% | 33% | 56% | 74% | 1.66 | -0.55 | 0.12 |
| mapanything_kp/mono_depth.unidepth_v2 / 0.5–5 m/s | 2076 | 100% | 16% | 33% | 54% | 75% | 1.77 | -0.10 | 0.12 |
| mapanything_kp/mono_depth.unidepth_v2 / 5 m/s and more | 4496 | 100% | 13% | 29% | 51% | 73% | 1.96 | -0.48 | 0.13 |
| mapanything_kp/native / under 0.5 m/s | 1338 | 100% | 7% | 18% | 33% | 57% | 3.15 | -2.83 | 0.11 |
| mapanything_kp/native / 0.5–5 m/s | 2076 | 100% | 11% | 23% | 41% | 63% | 2.70 | -1.99 | 0.11 |
| mapanything_kp/native / 5 m/s and more | 4496 | 100% | 10% | 23% | 42% | 65% | 2.56 | -1.39 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_kp/lidar / none | 749 | 100% | 11% | 28% | 49% | 74% | 2.03 | -1.04 | 0.28 |
| mapanything_kp/lidar / up to 2% | 3149 | 100% | 14% | 30% | 50% | 73% | 1.97 | -0.49 | 0.11 |
| mapanything_kp/lidar / over 2% | 4012 | 100% | 13% | 33% | 53% | 73% | 1.80 | -0.49 | 0.12 |
| mapanything_kp/ground_plane / none | 749 | 100% | 8% | 20% | 40% | 62% | 2.84 | -2.19 | 0.28 |
| mapanything_kp/ground_plane / up to 2% | 3149 | 100% | 9% | 21% | 41% | 65% | 2.58 | -1.45 | 0.11 |
| mapanything_kp/ground_plane / over 2% | 4012 | 100% | 11% | 25% | 45% | 66% | 2.38 | -1.30 | 0.11 |
| mapanything_kp/ego_motion / none | 749 | 82% | 7% | 17% | 34% | 53% | 2.68 | -2.18 | 0.32 |
| mapanything_kp/ego_motion / up to 2% | 3149 | 87% | 8% | 19% | 36% | 58% | 2.50 | -1.52 | 0.11 |
| mapanything_kp/ego_motion / over 2% | 4012 | 77% | 9% | 20% | 36% | 52% | 2.22 | -1.29 | 0.11 |
| mapanything_kp/ego_or_ground / none | 749 | 100% | 8% | 21% | 40% | 64% | 2.77 | -2.24 | 0.27 |
| mapanything_kp/ego_or_ground / up to 2% | 3149 | 100% | 10% | 22% | 42% | 67% | 2.49 | -1.50 | 0.11 |
| mapanything_kp/ego_or_ground / over 2% | 4012 | 100% | 12% | 27% | 47% | 68% | 2.19 | -1.28 | 0.11 |
| mapanything_kp/mono_depth.unidepth_v2 / none | 749 | 100% | 11% | 26% | 50% | 75% | 1.97 | -1.10 | 0.30 |
| mapanything_kp/mono_depth.unidepth_v2 / up to 2% | 3149 | 100% | 14% | 30% | 51% | 74% | 1.91 | -0.35 | 0.11 |
| mapanything_kp/mono_depth.unidepth_v2 / over 2% | 4012 | 100% | 14% | 32% | 54% | 73% | 1.78 | -0.37 | 0.12 |
| mapanything_kp/native / none | 749 | 100% | 7% | 21% | 39% | 59% | 3.07 | -2.41 | 0.28 |
| mapanything_kp/native / up to 2% | 3149 | 100% | 9% | 20% | 41% | 64% | 2.65 | -1.63 | 0.10 |
| mapanything_kp/native / over 2% | 4012 | 100% | 10% | 23% | 41% | 64% | 2.70 | -1.81 | 0.11 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_kp/lidar / day | 7402 | 100% | 13% | 31% | 51% | 74% | 1.88 | -0.53 | 0.12 |
| mapanything_kp/lidar / night | 508 | 100% | 18% | 34% | 52% | 65% | 1.83 | -0.65 | 0.13 |
| mapanything_kp/ground_plane / day | 7402 | 100% | 10% | 23% | 43% | 65% | 2.52 | -1.44 | 0.12 |
| mapanything_kp/ground_plane / night | 508 | 100% | 12% | 28% | 47% | 61% | 2.37 | -1.13 | 0.12 |
| mapanything_kp/ego_motion / day | 7402 | 81% | 9% | 19% | 35% | 55% | 2.42 | -1.49 | 0.12 |
| mapanything_kp/ego_motion / night | 508 | 80% | 11% | 24% | 40% | 54% | 2.04 | -0.99 | 0.14 |
| mapanything_kp/ego_or_ground / day | 7402 | 100% | 11% | 24% | 44% | 67% | 2.38 | -1.47 | 0.12 |
| mapanything_kp/ego_or_ground / night | 508 | 100% | 13% | 29% | 49% | 64% | 2.07 | -0.99 | 0.13 |
| mapanything_kp/mono_depth.unidepth_v2 / day | 7402 | 100% | 13% | 31% | 53% | 74% | 1.85 | -0.41 | 0.12 |
| mapanything_kp/mono_depth.unidepth_v2 / night | 508 | 100% | 19% | 31% | 49% | 63% | 2.12 | -0.26 | 0.13 |
| mapanything_kp/native / day | 7402 | 100% | 9% | 21% | 40% | 63% | 2.75 | -1.86 | 0.11 |
| mapanything_kp/native / night | 508 | 100% | 12% | 28% | 50% | 65% | 2.00 | -1.00 | 0.13 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_kp/lidar / day_clear | 6102 | 100% | 14% | 32% | 53% | 74% | 1.81 | -0.33 | 0.11 |
| mapanything_kp/lidar / night | 508 | 100% | 18% | 34% | 52% | 65% | 1.83 | -0.65 | 0.13 |
| mapanything_kp/lidar / rain | 1300 | 100% | 9% | 25% | 46% | 69% | 2.29 | -1.42 | 0.18 |
| mapanything_kp/ground_plane / day_clear | 6102 | 100% | 11% | 24% | 44% | 67% | 2.41 | -1.30 | 0.11 |
| mapanything_kp/ground_plane / night | 508 | 100% | 12% | 28% | 47% | 61% | 2.37 | -1.13 | 0.12 |
| mapanything_kp/ground_plane / rain | 1300 | 100% | 6% | 17% | 37% | 59% | 3.07 | -2.28 | 0.17 |
| mapanything_kp/ego_motion / day_clear | 6102 | 78% | 9% | 21% | 36% | 54% | 2.19 | -1.03 | 0.11 |
| mapanything_kp/ego_motion / night | 508 | 80% | 11% | 24% | 40% | 54% | 2.04 | -0.99 | 0.14 |
| mapanything_kp/ego_motion / rain | 1300 | 97% | 4% | 12% | 30% | 55% | 3.29 | -3.04 | 0.17 |
| mapanything_kp/ego_or_ground / day_clear | 6102 | 100% | 12% | 26% | 47% | 69% | 2.20 | -1.15 | 0.11 |
| mapanything_kp/ego_or_ground / night | 508 | 100% | 13% | 29% | 49% | 64% | 2.07 | -0.99 | 0.13 |
| mapanything_kp/ego_or_ground / rain | 1300 | 100% | 4% | 13% | 32% | 57% | 3.26 | -2.92 | 0.17 |
| mapanything_kp/mono_depth.unidepth_v2 / day_clear | 6102 | 100% | 14% | 31% | 53% | 75% | 1.81 | -0.28 | 0.11 |
| mapanything_kp/mono_depth.unidepth_v2 / night | 508 | 100% | 19% | 31% | 49% | 63% | 2.12 | -0.26 | 0.13 |
| mapanything_kp/mono_depth.unidepth_v2 / rain | 1300 | 100% | 10% | 28% | 49% | 72% | 2.05 | -1.01 | 0.18 |
| mapanything_kp/native / day_clear | 6102 | 100% | 10% | 22% | 40% | 64% | 2.71 | -1.77 | 0.11 |
| mapanything_kp/native / night | 508 | 100% | 12% | 28% | 50% | 65% | 2.00 | -1.00 | 0.13 |
| mapanything_kp/native / rain | 1300 | 100% | 6% | 19% | 39% | 61% | 2.89 | -2.32 | 0.17 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_kp/ego_motion`, `mapanything_kp/ego_or_ground`, `mapanything_kp/ground_plane`, `mapanything_kp/mono_depth.unidepth_v2`, `mapanything_kp/native`; LiDAR: `mapanything_kp/lidar`. Dataset ego poses are also inference inputs to `mapanything_kp`.

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_kp/lidar / boston-seaport | 4564 | 100% | 12% | 30% | 50% | 72% | 2.00 | -0.73 | 0.15 |
| mapanything_kp/lidar / singapore-hollandvillage | 508 | 100% | 18% | 34% | 52% | 65% | 1.83 | -0.65 | 0.13 |
| mapanything_kp/lidar / singapore-onenorth | 1768 | 100% | 16% | 32% | 53% | 76% | 1.79 | -0.07 | 0.08 |
| mapanything_kp/lidar / singapore-queenstown | 1070 | 100% | 14% | 34% | 54% | 74% | 1.77 | -0.20 | 0.12 |
| mapanything_kp/ground_plane / boston-seaport | 4564 | 100% | 8% | 19% | 40% | 64% | 2.75 | -1.81 | 0.14 |
| mapanything_kp/ground_plane / singapore-hollandvillage | 508 | 100% | 12% | 28% | 47% | 61% | 2.37 | -1.13 | 0.12 |
| mapanything_kp/ground_plane / singapore-onenorth | 1768 | 100% | 14% | 29% | 47% | 71% | 2.12 | -0.71 | 0.08 |
| mapanything_kp/ground_plane / singapore-queenstown | 1070 | 100% | 11% | 25% | 45% | 65% | 2.39 | -1.17 | 0.11 |
| mapanything_kp/ego_motion / boston-seaport | 4564 | 81% | 6% | 15% | 30% | 51% | 2.86 | -2.22 | 0.14 |
| mapanything_kp/ego_motion / singapore-hollandvillage | 508 | 80% | 11% | 24% | 40% | 54% | 2.04 | -0.99 | 0.14 |
| mapanything_kp/ego_motion / singapore-onenorth | 1768 | 84% | 13% | 26% | 44% | 63% | 1.85 | -0.37 | 0.08 |
| mapanything_kp/ego_motion / singapore-queenstown | 1070 | 78% | 13% | 26% | 43% | 57% | 1.69 | -0.25 | 0.10 |
| mapanything_kp/ego_or_ground / boston-seaport | 4564 | 100% | 8% | 20% | 39% | 64% | 2.75 | -2.03 | 0.14 |
| mapanything_kp/ego_or_ground / singapore-hollandvillage | 508 | 100% | 13% | 29% | 49% | 64% | 2.07 | -0.99 | 0.13 |
| mapanything_kp/ego_or_ground / singapore-onenorth | 1768 | 100% | 15% | 30% | 51% | 73% | 1.92 | -0.52 | 0.08 |
| mapanything_kp/ego_or_ground / singapore-queenstown | 1070 | 100% | 15% | 33% | 53% | 71% | 1.75 | -0.65 | 0.11 |
| mapanything_kp/mono_depth.unidepth_v2 / boston-seaport | 4564 | 100% | 13% | 31% | 52% | 74% | 1.90 | -0.64 | 0.15 |
| mapanything_kp/mono_depth.unidepth_v2 / singapore-hollandvillage | 508 | 100% | 19% | 31% | 49% | 63% | 2.12 | -0.26 | 0.13 |
| mapanything_kp/mono_depth.unidepth_v2 / singapore-onenorth | 1768 | 100% | 15% | 30% | 54% | 76% | 1.79 | +0.10 | 0.08 |
| mapanything_kp/mono_depth.unidepth_v2 / singapore-queenstown | 1070 | 100% | 16% | 33% | 55% | 74% | 1.77 | -0.16 | 0.12 |
| mapanything_kp/native / boston-seaport | 4564 | 100% | 7% | 17% | 34% | 58% | 3.17 | -2.58 | 0.14 |
| mapanything_kp/native / singapore-hollandvillage | 508 | 100% | 12% | 28% | 50% | 65% | 2.00 | -1.00 | 0.13 |
| mapanything_kp/native / singapore-onenorth | 1768 | 100% | 13% | 28% | 49% | 71% | 2.08 | -1.04 | 0.08 |
| mapanything_kp/native / singapore-queenstown | 1070 | 100% | 16% | 32% | 51% | 71% | 1.90 | -0.63 | 0.11 |
