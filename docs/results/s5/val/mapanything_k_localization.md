<!-- s5-reporting-set -->
**Set:** val; FULL: 2887 / 2887 clips, 150 / 150 scenes.

S5 official val reporting, FULL cohort: 2887/2887 clips, 150/150 scenes. Code `3bcc7caa8c17454dbb6f008763ee72ffe094022e`; seed 0. Clip SHA256 `c1afa19643e55501f763bf055d861a07e4b599a8735f27f12e9b89618ddcbeed`. Weights `$ROOT/cs543/root/weights/s5_mapanything_apache`, SHA256 `fa06c0fdccefc5048e072c85935d5789b1e36b307f3859033c17f9dcb9fd5201`. Auditable command/dependency record: `$ROOT/cs543/runs/s5/progressive_batches/val_mapanything_k_2887_20261211T230536_cpu/evaluation/run.json`.

# Localization, masks = oracle_gt, 2887 clips from 150 scenes

`lifted`: share of scored ground-truth objects with a matched 3D centre (within 4 m when masks come from the detector). R@t: share within t metres in the ground plane. Error statistics are over those objects only. Radial < 0 means nearer to the camera than the box centre.

## Surface median (`center`)

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_k/lidar / car | 5767 | 100% | 7% | 22% | 48% | 71% | 2.13 | -1.56 | 0.18 |
| mapanything_k/lidar / pedestrian | 2143 | 100% | 15% | 30% | 49% | 71% | 2.03 | +0.67 | 0.06 |
| mapanything_k/ground_plane / car | 5767 | 100% | 5% | 14% | 35% | 62% | 2.94 | -2.35 | 0.18 |
| mapanything_k/ground_plane / pedestrian | 2143 | 100% | 15% | 27% | 45% | 66% | 2.43 | -0.03 | 0.06 |
| mapanything_k/ego_motion / car | 5767 | 80% | 6% | 17% | 36% | 55% | 2.35 | -1.47 | 0.18 |
| mapanything_k/ego_motion / pedestrian | 2143 | 84% | 12% | 22% | 39% | 57% | 2.28 | +0.93 | 0.06 |
| mapanything_k/ego_or_ground / car | 5767 | 100% | 7% | 19% | 42% | 67% | 2.47 | -1.75 | 0.18 |
| mapanything_k/ego_or_ground / pedestrian | 2143 | 100% | 16% | 27% | 46% | 67% | 2.29 | +0.59 | 0.06 |
| mapanything_k/mono_depth.unidepth_v2 / car | 5767 | 100% | 8% | 23% | 48% | 72% | 2.08 | -1.47 | 0.18 |
| mapanything_k/mono_depth.unidepth_v2 / pedestrian | 2143 | 100% | 16% | 29% | 49% | 71% | 2.12 | +0.65 | 0.06 |
| mapanything_k/native / car | 5767 | 100% | 3% | 8% | 18% | 39% | 5.26 | -4.83 | 0.16 |
| mapanything_k/native / pedestrian | 2143 | 100% | 9% | 18% | 33% | 55% | 3.41 | -2.66 | 0.05 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| mapanything_k/lidar / car | 22% [19%, 24%] | 48% [45%, 51%] | 71% [68%, 74%] | 2.13 [1.97, 2.32] |
| mapanything_k/lidar / pedestrian | 30% [25%, 36%] | 49% [43%, 56%] | 71% [67%, 76%] | 2.03 [1.63, 2.44] |
| mapanything_k/ground_plane / car | 14% [13%, 16%] | 35% [32%, 38%] | 62% [58%, 65%] | 2.94 [2.67, 3.24] |
| mapanything_k/ground_plane / pedestrian | 27% [23%, 32%] | 45% [39%, 50%] | 66% [61%, 72%] | 2.43 [1.95, 2.99] |
| mapanything_k/ego_motion / car | 17% [14%, 19%] | 36% [32%, 40%] | 55% [50%, 61%] | 2.35 [2.19, 2.55] |
| mapanything_k/ego_motion / pedestrian | 22% [18%, 26%] | 39% [33%, 45%] | 57% [49%, 64%] | 2.28 [1.89, 2.84] |
| mapanything_k/ego_or_ground / car | 19% [17%, 21%] | 42% [39%, 45%] | 67% [64%, 69%] | 2.47 [2.33, 2.67] |
| mapanything_k/ego_or_ground / pedestrian | 27% [23%, 33%] | 46% [40%, 52%] | 67% [62%, 73%] | 2.29 [1.87, 2.96] |
| mapanything_k/mono_depth.unidepth_v2 / car | 23% [21%, 25%] | 48% [45%, 51%] | 72% [69%, 74%] | 2.08 [1.94, 2.25] |
| mapanything_k/mono_depth.unidepth_v2 / pedestrian | 29% [24%, 33%] | 49% [43%, 54%] | 71% [66%, 76%] | 2.12 [1.74, 2.50] |
| mapanything_k/native / car | 8% [6%, 9%] | 18% [15%, 22%] | 39% [34%, 44%] | 5.26 [4.58, 5.86] |
| mapanything_k/native / pedestrian | 18% [14%, 23%] | 33% [27%, 39%] | 55% [48%, 62%] | 3.41 [2.85, 4.12] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| mapanything_k/lidar − mapanything_k/ground_plane / car | +13 [+11, +15] | -0.81 [-0.96, -0.68] |
| mapanything_k/lidar − mapanything_k/ground_plane / pedestrian | +5 [+2, +8] | -0.39 [-0.68, -0.15] |
| mapanything_k/lidar − mapanything_k/ego_motion / car | +12 [+8, +16] | -0.22 [-0.37, -0.09] |
| mapanything_k/lidar − mapanything_k/ego_motion / pedestrian | +10 [+5, +17] | -0.24 [-0.62, -0.00] |
| mapanything_k/lidar − mapanything_k/ego_or_ground / car | +6 [+4, +8] | -0.34 [-0.44, -0.24] |
| mapanything_k/lidar − mapanything_k/ego_or_ground / pedestrian | +3 [+1, +5] | -0.25 [-0.58, -0.11] |
| mapanything_k/lidar − mapanything_k/mono_depth.unidepth_v2 / car | -0 [-2, +1] | +0.05 [-0.04, +0.13] |
| mapanything_k/lidar − mapanything_k/mono_depth.unidepth_v2 / pedestrian | +1 [-1, +2] | -0.08 [-0.19, +0.02] |
| mapanything_k/lidar − mapanything_k/native / car | +30 [+25, +34] | -3.12 [-3.75, -2.45] |
| mapanything_k/lidar − mapanything_k/native / pedestrian | +17 [+11, +22] | -1.38 [-1.98, -0.90] |
| mapanything_k/ground_plane − mapanything_k/ego_motion / car | -1 [-5, +4] | +0.59 [+0.37, +0.82] |
| mapanything_k/ground_plane − mapanything_k/ego_motion / pedestrian | +6 [-0, +13] | +0.15 [-0.30, +0.50] |
| mapanything_k/ground_plane − mapanything_k/ego_or_ground / car | -7 [-9, -5] | +0.47 [+0.29, +0.65] |
| mapanything_k/ground_plane − mapanything_k/ego_or_ground / pedestrian | -1 [-5, +1] | +0.14 [-0.15, +0.35] |
| mapanything_k/ground_plane − mapanything_k/mono_depth.unidepth_v2 / car | -14 [-16, -11] | +0.86 [+0.69, +1.03] |
| mapanything_k/ground_plane − mapanything_k/mono_depth.unidepth_v2 / pedestrian | -4 [-7, -1] | +0.31 [+0.08, +0.57] |
| mapanything_k/ground_plane − mapanything_k/native / car | +17 [+12, +21] | -2.32 [-2.93, -1.64] |
| mapanything_k/ground_plane − mapanything_k/native / pedestrian | +12 [+5, +18] | -0.99 [-1.62, -0.44] |
| mapanything_k/ego_motion − mapanything_k/ego_or_ground / car | -6 [-9, -3] | -0.12 [-0.26, +0.00] |
| mapanything_k/ego_motion − mapanything_k/ego_or_ground / pedestrian | -7 [-13, -3] | -0.01 [-0.30, +0.28] |
| mapanything_k/ego_motion − mapanything_k/mono_depth.unidepth_v2 / car | -13 [-17, -9] | +0.27 [+0.13, +0.42] |
| mapanything_k/ego_motion − mapanything_k/mono_depth.unidepth_v2 / pedestrian | -10 [-16, -5] | +0.16 [-0.08, +0.54] |
| mapanything_k/ego_motion − mapanything_k/native / car | +18 [+11, +24] | -2.91 [-3.53, -2.23] |
| mapanything_k/ego_motion − mapanything_k/native / pedestrian | +6 [-2, +14] | -1.14 [-1.77, -0.47] |
| mapanything_k/ego_or_ground − mapanything_k/mono_depth.unidepth_v2 / car | -7 [-9, -5] | +0.39 [+0.30, +0.49] |
| mapanything_k/ego_or_ground − mapanything_k/mono_depth.unidepth_v2 / pedestrian | -3 [-5, -1] | +0.17 [+0.03, +0.47] |
| mapanything_k/ego_or_ground − mapanything_k/native / car | +23 [+18, +28] | -2.79 [-3.43, -2.08] |
| mapanything_k/ego_or_ground − mapanything_k/native / pedestrian | +13 [+7, +19] | -1.13 [-1.72, -0.57] |
| mapanything_k/mono_depth.unidepth_v2 − mapanything_k/native / car | +30 [+25, +35] | -3.18 [-3.81, -2.49] |
| mapanything_k/mono_depth.unidepth_v2 − mapanything_k/native / pedestrian | +16 [+10, +21] | -1.30 [-1.92, -0.80] |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_k/lidar / 0–10 | 273 | 100% | 21% | 56% | 95% | 100% | 0.78 | -0.53 | 0.08 |
| mapanything_k/lidar / 10–20 | 1633 | 100% | 13% | 36% | 76% | 91% | 1.34 | -0.96 | 0.11 |
| mapanything_k/lidar / 20–30 | 2218 | 100% | 11% | 26% | 53% | 79% | 1.87 | -0.73 | 0.12 |
| mapanything_k/lidar / 30–50 | 3786 | 100% | 6% | 15% | 30% | 56% | 3.48 | -1.99 | 0.13 |
| mapanything_k/ground_plane / 0–10 | 273 | 100% | 26% | 57% | 92% | 100% | 0.91 | -0.82 | 0.07 |
| mapanything_k/ground_plane / 10–20 | 1633 | 100% | 10% | 27% | 61% | 89% | 1.65 | -1.32 | 0.10 |
| mapanything_k/ground_plane / 20–30 | 2218 | 100% | 8% | 19% | 39% | 71% | 2.55 | -1.57 | 0.11 |
| mapanything_k/ground_plane / 30–50 | 3786 | 100% | 5% | 11% | 23% | 44% | 4.55 | -3.46 | 0.13 |
| mapanything_k/ego_motion / 0–10 | 273 | 39% | 10% | 20% | 36% | 37% | 0.98 | -0.21 | 0.11 |
| mapanything_k/ego_motion / 10–20 | 1633 | 75% | 13% | 29% | 56% | 70% | 1.25 | -0.55 | 0.11 |
| mapanything_k/ego_motion / 20–30 | 2218 | 88% | 9% | 22% | 45% | 68% | 1.97 | -0.71 | 0.12 |
| mapanything_k/ego_motion / 30–50 | 3786 | 83% | 5% | 11% | 24% | 44% | 3.72 | -1.73 | 0.13 |
| mapanything_k/ego_or_ground / 0–10 | 273 | 100% | 29% | 59% | 92% | 99% | 0.89 | -0.63 | 0.07 |
| mapanything_k/ego_or_ground / 10–20 | 1633 | 100% | 15% | 33% | 66% | 89% | 1.42 | -0.99 | 0.11 |
| mapanything_k/ego_or_ground / 20–30 | 2218 | 100% | 10% | 23% | 48% | 75% | 2.14 | -0.84 | 0.12 |
| mapanything_k/ego_or_ground / 30–50 | 3786 | 100% | 5% | 12% | 26% | 51% | 3.95 | -2.29 | 0.13 |
| mapanything_k/mono_depth.unidepth_v2 / 0–10 | 273 | 100% | 23% | 58% | 97% | 100% | 0.82 | -0.45 | 0.08 |
| mapanything_k/mono_depth.unidepth_v2 / 10–20 | 1633 | 100% | 15% | 38% | 77% | 91% | 1.26 | -0.87 | 0.11 |
| mapanything_k/mono_depth.unidepth_v2 / 20–30 | 2218 | 100% | 12% | 26% | 52% | 79% | 1.91 | -0.72 | 0.12 |
| mapanything_k/mono_depth.unidepth_v2 / 30–50 | 3786 | 100% | 7% | 15% | 30% | 57% | 3.35 | -1.93 | 0.13 |
| mapanything_k/native / 0–10 | 273 | 100% | 25% | 42% | 81% | 100% | 1.19 | -1.18 | 0.07 |
| mapanything_k/native / 10–20 | 1633 | 100% | 5% | 16% | 38% | 77% | 2.51 | -2.30 | 0.09 |
| mapanything_k/native / 20–30 | 2218 | 100% | 4% | 11% | 21% | 45% | 4.35 | -3.96 | 0.10 |
| mapanything_k/native / 30–50 | 3786 | 100% | 3% | 6% | 12% | 24% | 7.62 | -7.21 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_k/lidar / 0–40% | 1231 | 100% | 4% | 11% | 23% | 43% | 4.66 | -3.68 | 0.16 |
| mapanything_k/lidar / 40–60% | 892 | 100% | 5% | 17% | 36% | 62% | 2.96 | -1.69 | 0.22 |
| mapanything_k/lidar / 60–80% | 1166 | 100% | 10% | 25% | 52% | 73% | 1.90 | -1.00 | 0.17 |
| mapanything_k/lidar / 80–100% | 4621 | 100% | 12% | 29% | 57% | 80% | 1.75 | -0.80 | 0.10 |
| mapanything_k/ground_plane / 0–40% | 1231 | 100% | 3% | 8% | 18% | 35% | 5.60 | -4.74 | 0.16 |
| mapanything_k/ground_plane / 40–60% | 892 | 100% | 4% | 12% | 29% | 52% | 3.78 | -2.65 | 0.21 |
| mapanything_k/ground_plane / 60–80% | 1166 | 100% | 6% | 17% | 39% | 63% | 2.80 | -1.79 | 0.17 |
| mapanything_k/ground_plane / 80–100% | 4621 | 100% | 9% | 22% | 44% | 72% | 2.29 | -1.52 | 0.09 |
| mapanything_k/ego_motion / 0–40% | 1231 | 76% | 4% | 8% | 19% | 35% | 4.47 | -2.92 | 0.18 |
| mapanything_k/ego_motion / 40–60% | 892 | 88% | 3% | 13% | 32% | 54% | 3.06 | -1.52 | 0.20 |
| mapanything_k/ego_motion / 60–80% | 1166 | 85% | 7% | 19% | 40% | 61% | 2.23 | -0.90 | 0.17 |
| mapanything_k/ego_motion / 80–100% | 4621 | 80% | 10% | 21% | 42% | 61% | 1.92 | -0.65 | 0.10 |
| mapanything_k/ego_or_ground / 0–40% | 1231 | 100% | 4% | 10% | 21% | 40% | 5.09 | -3.92 | 0.16 |
| mapanything_k/ego_or_ground / 40–60% | 892 | 100% | 4% | 14% | 34% | 59% | 3.27 | -1.79 | 0.21 |
| mapanything_k/ego_or_ground / 60–80% | 1166 | 100% | 8% | 21% | 45% | 70% | 2.27 | -1.13 | 0.18 |
| mapanything_k/ego_or_ground / 80–100% | 4621 | 100% | 12% | 25% | 50% | 75% | 2.01 | -0.90 | 0.10 |
| mapanything_k/mono_depth.unidepth_v2 / 0–40% | 1231 | 100% | 5% | 10% | 21% | 43% | 4.71 | -3.60 | 0.16 |
| mapanything_k/mono_depth.unidepth_v2 / 40–60% | 892 | 100% | 6% | 16% | 37% | 64% | 2.89 | -1.57 | 0.22 |
| mapanything_k/mono_depth.unidepth_v2 / 60–80% | 1166 | 100% | 9% | 25% | 50% | 74% | 1.99 | -0.98 | 0.18 |
| mapanything_k/mono_depth.unidepth_v2 / 80–100% | 4621 | 100% | 13% | 29% | 57% | 80% | 1.70 | -0.76 | 0.10 |
| mapanything_k/native / 0–40% | 1231 | 100% | 1% | 5% | 10% | 24% | 7.56 | -7.06 | 0.15 |
| mapanything_k/native / 40–60% | 892 | 100% | 2% | 7% | 17% | 33% | 5.83 | -5.42 | 0.19 |
| mapanything_k/native / 60–80% | 1166 | 100% | 3% | 8% | 19% | 41% | 4.92 | -4.49 | 0.15 |
| mapanything_k/native / 80–100% | 4621 | 100% | 6% | 13% | 27% | 51% | 3.90 | -3.53 | 0.08 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_k/lidar / car, static | 3468 | 100% | 7% | 22% | 50% | 73% | 2.01 | -1.60 | 0.24 |
| mapanything_k/lidar / car, moving | 2285 | 100% | 9% | 22% | 46% | 68% | 2.34 | -1.47 | 0.11 |
| mapanything_k/lidar / pedestrian, static | 822 | 100% | 16% | 34% | 56% | 79% | 1.59 | +0.73 | 0.06 |
| mapanything_k/lidar / pedestrian, moving | 1320 | 100% | 15% | 28% | 45% | 66% | 2.31 | +0.62 | 0.06 |
| mapanything_k/ground_plane / car, static | 3468 | 100% | 4% | 14% | 36% | 63% | 2.83 | -2.38 | 0.23 |
| mapanything_k/ground_plane / car, moving | 2285 | 100% | 5% | 15% | 34% | 60% | 3.09 | -2.26 | 0.11 |
| mapanything_k/ground_plane / pedestrian, static | 822 | 100% | 16% | 31% | 51% | 74% | 1.94 | +0.07 | 0.05 |
| mapanything_k/ground_plane / pedestrian, moving | 1320 | 100% | 14% | 25% | 41% | 62% | 2.77 | -0.13 | 0.06 |
| mapanything_k/ego_motion / car, static | 3468 | 80% | 6% | 16% | 37% | 57% | 2.23 | -1.50 | 0.25 |
| mapanything_k/ego_motion / car, moving | 2285 | 81% | 8% | 17% | 34% | 53% | 2.55 | -1.38 | 0.11 |
| mapanything_k/ego_motion / pedestrian, static | 822 | 81% | 15% | 26% | 45% | 63% | 1.67 | +0.93 | 0.06 |
| mapanything_k/ego_motion / pedestrian, moving | 1320 | 86% | 10% | 20% | 35% | 53% | 2.77 | +0.93 | 0.06 |
| mapanything_k/ego_or_ground / car, static | 3468 | 100% | 6% | 19% | 43% | 69% | 2.35 | -1.78 | 0.24 |
| mapanything_k/ego_or_ground / car, moving | 2285 | 100% | 8% | 19% | 39% | 63% | 2.71 | -1.72 | 0.11 |
| mapanything_k/ego_or_ground / pedestrian, static | 822 | 100% | 18% | 31% | 52% | 75% | 1.84 | +0.63 | 0.06 |
| mapanything_k/ego_or_ground / pedestrian, moving | 1320 | 100% | 14% | 25% | 42% | 63% | 2.66 | +0.58 | 0.06 |
| mapanything_k/mono_depth.unidepth_v2 / car, static | 3468 | 100% | 7% | 22% | 50% | 73% | 2.00 | -1.52 | 0.24 |
| mapanything_k/mono_depth.unidepth_v2 / car, moving | 2285 | 100% | 10% | 23% | 46% | 69% | 2.20 | -1.34 | 0.11 |
| mapanything_k/mono_depth.unidepth_v2 / pedestrian, static | 822 | 100% | 17% | 32% | 55% | 79% | 1.71 | +0.65 | 0.06 |
| mapanything_k/mono_depth.unidepth_v2 / pedestrian, moving | 1320 | 100% | 15% | 27% | 45% | 66% | 2.45 | +0.66 | 0.06 |
| mapanything_k/native / car, static | 3468 | 100% | 2% | 6% | 17% | 38% | 5.35 | -5.08 | 0.21 |
| mapanything_k/native / car, moving | 2285 | 100% | 4% | 9% | 21% | 42% | 5.05 | -4.38 | 0.10 |
| mapanything_k/native / pedestrian, static | 822 | 100% | 9% | 19% | 35% | 59% | 3.17 | -2.65 | 0.05 |
| mapanything_k/native / pedestrian, moving | 1320 | 100% | 9% | 18% | 32% | 52% | 3.72 | -2.65 | 0.05 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_k/lidar / under 0.5 m/s | 1338 | 100% | 8% | 19% | 47% | 69% | 2.15 | -1.85 | 0.11 |
| mapanything_k/lidar / 0.5–5 m/s | 2076 | 100% | 11% | 27% | 52% | 74% | 1.90 | -0.78 | 0.11 |
| mapanything_k/lidar / 5 m/s and more | 4496 | 100% | 9% | 24% | 47% | 70% | 2.18 | -1.02 | 0.13 |
| mapanything_k/ground_plane / under 0.5 m/s | 1338 | 100% | 8% | 16% | 33% | 60% | 2.95 | -2.39 | 0.11 |
| mapanything_k/ground_plane / 0.5–5 m/s | 2076 | 100% | 8% | 20% | 41% | 66% | 2.57 | -1.59 | 0.11 |
| mapanything_k/ground_plane / 5 m/s and more | 4496 | 100% | 7% | 18% | 37% | 63% | 2.89 | -1.77 | 0.12 |
| mapanything_k/ego_motion / under 0.5 m/s | 1338 | 0% | 0% | 0% | 0% | 0% | – | – | – |
| mapanything_k/ego_motion / 0.5–5 m/s | 2076 | 93% | 9% | 21% | 44% | 64% | 2.23 | -0.32 | 0.12 |
| mapanything_k/ego_motion / 5 m/s and more | 4496 | 100% | 9% | 22% | 44% | 69% | 2.38 | -1.13 | 0.12 |
| mapanything_k/ego_or_ground / under 0.5 m/s | 1338 | 100% | 8% | 16% | 33% | 60% | 2.95 | -2.39 | 0.11 |
| mapanything_k/ego_or_ground / 0.5–5 m/s | 2076 | 100% | 10% | 23% | 46% | 68% | 2.26 | -0.47 | 0.12 |
| mapanything_k/ego_or_ground / 5 m/s and more | 4496 | 100% | 9% | 22% | 44% | 69% | 2.38 | -1.13 | 0.12 |
| mapanything_k/mono_depth.unidepth_v2 / under 0.5 m/s | 1338 | 100% | 8% | 19% | 48% | 69% | 2.13 | -1.63 | 0.12 |
| mapanything_k/mono_depth.unidepth_v2 / 0.5–5 m/s | 2076 | 100% | 12% | 28% | 52% | 74% | 1.92 | -0.74 | 0.11 |
| mapanything_k/mono_depth.unidepth_v2 / 5 m/s and more | 4496 | 100% | 10% | 24% | 47% | 71% | 2.16 | -0.93 | 0.13 |
| mapanything_k/native / under 0.5 m/s | 1338 | 100% | 5% | 12% | 26% | 50% | 4.01 | -3.66 | 0.10 |
| mapanything_k/native / 0.5–5 m/s | 2076 | 100% | 5% | 12% | 26% | 50% | 3.95 | -3.59 | 0.10 |
| mapanything_k/native / 5 m/s and more | 4496 | 100% | 4% | 9% | 19% | 38% | 5.32 | -4.74 | 0.11 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_k/lidar / none | 749 | 100% | 7% | 21% | 45% | 71% | 2.28 | -1.58 | 0.29 |
| mapanything_k/lidar / up to 2% | 3149 | 100% | 10% | 24% | 47% | 72% | 2.14 | -0.95 | 0.11 |
| mapanything_k/lidar / over 2% | 4012 | 100% | 10% | 24% | 50% | 70% | 2.01 | -1.15 | 0.11 |
| mapanything_k/ground_plane / none | 749 | 100% | 5% | 13% | 34% | 59% | 3.26 | -2.45 | 0.28 |
| mapanything_k/ground_plane / up to 2% | 3149 | 100% | 7% | 17% | 36% | 63% | 2.83 | -1.74 | 0.11 |
| mapanything_k/ground_plane / over 2% | 4012 | 100% | 8% | 19% | 39% | 63% | 2.69 | -1.84 | 0.11 |
| mapanything_k/ego_motion / none | 749 | 82% | 5% | 15% | 37% | 58% | 2.24 | -1.25 | 0.34 |
| mapanything_k/ego_motion / up to 2% | 3149 | 87% | 8% | 19% | 38% | 60% | 2.42 | -0.81 | 0.11 |
| mapanything_k/ego_motion / over 2% | 4012 | 77% | 8% | 18% | 36% | 52% | 2.27 | -0.97 | 0.11 |
| mapanything_k/ego_or_ground / none | 749 | 100% | 6% | 16% | 41% | 67% | 2.48 | -1.77 | 0.29 |
| mapanything_k/ego_or_ground / up to 2% | 3149 | 100% | 9% | 21% | 42% | 68% | 2.49 | -1.06 | 0.11 |
| mapanything_k/ego_or_ground / over 2% | 4012 | 100% | 10% | 22% | 44% | 66% | 2.37 | -1.28 | 0.11 |
| mapanything_k/mono_depth.unidepth_v2 / none | 749 | 100% | 6% | 20% | 43% | 70% | 2.47 | -1.69 | 0.29 |
| mapanything_k/mono_depth.unidepth_v2 / up to 2% | 3149 | 100% | 11% | 24% | 48% | 72% | 2.12 | -0.87 | 0.11 |
| mapanything_k/mono_depth.unidepth_v2 / over 2% | 4012 | 100% | 11% | 25% | 50% | 71% | 2.01 | -1.10 | 0.12 |
| mapanything_k/native / none | 749 | 100% | 3% | 8% | 19% | 39% | 5.32 | -5.08 | 0.26 |
| mapanything_k/native / up to 2% | 3149 | 100% | 4% | 10% | 20% | 39% | 5.15 | -4.63 | 0.09 |
| mapanything_k/native / over 2% | 4012 | 100% | 5% | 11% | 25% | 48% | 4.21 | -3.74 | 0.10 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_k/lidar / day | 7402 | 100% | 10% | 24% | 48% | 71% | 2.09 | -1.07 | 0.12 |
| mapanything_k/lidar / night | 508 | 100% | 6% | 20% | 49% | 66% | 2.13 | -1.50 | 0.12 |
| mapanything_k/ground_plane / day | 7402 | 100% | 7% | 18% | 37% | 63% | 2.81 | -1.87 | 0.12 |
| mapanything_k/ground_plane / night | 508 | 100% | 5% | 16% | 40% | 61% | 2.54 | -1.78 | 0.12 |
| mapanything_k/ego_motion / day | 7402 | 81% | 8% | 18% | 37% | 56% | 2.31 | -0.87 | 0.12 |
| mapanything_k/ego_motion / night | 508 | 80% | 6% | 14% | 34% | 52% | 2.53 | -1.62 | 0.14 |
| mapanything_k/ego_or_ground / day | 7402 | 100% | 9% | 21% | 43% | 67% | 2.42 | -1.19 | 0.12 |
| mapanything_k/ego_or_ground / night | 508 | 100% | 7% | 18% | 40% | 63% | 2.55 | -1.71 | 0.12 |
| mapanything_k/mono_depth.unidepth_v2 / day | 7402 | 100% | 10% | 24% | 48% | 72% | 2.08 | -1.06 | 0.12 |
| mapanything_k/mono_depth.unidepth_v2 / night | 508 | 100% | 13% | 25% | 49% | 64% | 2.08 | -1.03 | 0.12 |
| mapanything_k/native / day | 7402 | 100% | 4% | 10% | 22% | 42% | 4.79 | -4.33 | 0.10 |
| mapanything_k/native / night | 508 | 100% | 4% | 11% | 29% | 58% | 3.11 | -2.42 | 0.11 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_k/lidar / day_clear | 6102 | 100% | 10% | 25% | 50% | 72% | 2.02 | -0.95 | 0.11 |
| mapanything_k/lidar / night | 508 | 100% | 6% | 20% | 49% | 66% | 2.13 | -1.50 | 0.12 |
| mapanything_k/lidar / rain | 1300 | 100% | 7% | 21% | 42% | 69% | 2.41 | -1.71 | 0.17 |
| mapanything_k/ground_plane / day_clear | 6102 | 100% | 8% | 19% | 38% | 63% | 2.76 | -1.78 | 0.11 |
| mapanything_k/ground_plane / night | 508 | 100% | 5% | 16% | 40% | 61% | 2.54 | -1.78 | 0.12 |
| mapanything_k/ground_plane / rain | 1300 | 100% | 5% | 15% | 34% | 61% | 3.04 | -2.25 | 0.17 |
| mapanything_k/ego_motion / day_clear | 6102 | 78% | 8% | 18% | 36% | 54% | 2.25 | -0.72 | 0.11 |
| mapanything_k/ego_motion / night | 508 | 80% | 6% | 14% | 34% | 52% | 2.53 | -1.62 | 0.14 |
| mapanything_k/ego_motion / rain | 1300 | 97% | 8% | 20% | 40% | 66% | 2.55 | -1.53 | 0.18 |
| mapanything_k/ego_or_ground / day_clear | 6102 | 100% | 10% | 21% | 44% | 67% | 2.40 | -1.13 | 0.11 |
| mapanything_k/ego_or_ground / night | 508 | 100% | 7% | 18% | 40% | 63% | 2.55 | -1.71 | 0.12 |
| mapanything_k/ego_or_ground / rain | 1300 | 100% | 8% | 21% | 41% | 68% | 2.55 | -1.56 | 0.18 |
| mapanything_k/mono_depth.unidepth_v2 / day_clear | 6102 | 100% | 11% | 25% | 49% | 72% | 2.05 | -0.97 | 0.11 |
| mapanything_k/mono_depth.unidepth_v2 / night | 508 | 100% | 13% | 25% | 49% | 64% | 2.08 | -1.03 | 0.12 |
| mapanything_k/mono_depth.unidepth_v2 / rain | 1300 | 100% | 8% | 22% | 45% | 71% | 2.26 | -1.39 | 0.18 |
| mapanything_k/native / day_clear | 6102 | 100% | 5% | 12% | 25% | 47% | 4.30 | -3.80 | 0.10 |
| mapanything_k/native / night | 508 | 100% | 4% | 11% | 29% | 58% | 3.11 | -2.42 | 0.11 |
| mapanything_k/native / rain | 1300 | 100% | 1% | 3% | 8% | 22% | 7.05 | -6.92 | 0.14 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_k/lidar / boston-seaport | 4564 | 100% | 8% | 23% | 47% | 70% | 2.19 | -1.28 | 0.15 |
| mapanything_k/lidar / singapore-hollandvillage | 508 | 100% | 6% | 20% | 49% | 66% | 2.13 | -1.50 | 0.12 |
| mapanything_k/lidar / singapore-onenorth | 1768 | 100% | 12% | 27% | 50% | 74% | 2.03 | -0.53 | 0.08 |
| mapanything_k/lidar / singapore-queenstown | 1070 | 100% | 11% | 25% | 51% | 72% | 1.94 | -0.99 | 0.11 |
| mapanything_k/ground_plane / boston-seaport | 4564 | 100% | 6% | 16% | 34% | 61% | 3.03 | -2.19 | 0.14 |
| mapanything_k/ground_plane / singapore-hollandvillage | 508 | 100% | 5% | 16% | 40% | 61% | 2.54 | -1.78 | 0.12 |
| mapanything_k/ground_plane / singapore-onenorth | 1768 | 100% | 10% | 23% | 44% | 68% | 2.40 | -1.12 | 0.08 |
| mapanything_k/ground_plane / singapore-queenstown | 1070 | 100% | 7% | 18% | 40% | 63% | 2.57 | -1.73 | 0.11 |
| mapanything_k/ego_motion / boston-seaport | 4564 | 81% | 7% | 17% | 35% | 54% | 2.49 | -1.17 | 0.15 |
| mapanything_k/ego_motion / singapore-hollandvillage | 508 | 80% | 6% | 14% | 34% | 52% | 2.53 | -1.62 | 0.14 |
| mapanything_k/ego_motion / singapore-onenorth | 1768 | 84% | 10% | 21% | 40% | 60% | 2.13 | -0.14 | 0.09 |
| mapanything_k/ego_motion / singapore-queenstown | 1070 | 78% | 10% | 21% | 40% | 57% | 1.96 | -0.58 | 0.10 |
| mapanything_k/ego_or_ground / boston-seaport | 4564 | 100% | 8% | 20% | 41% | 66% | 2.55 | -1.42 | 0.15 |
| mapanything_k/ego_or_ground / singapore-hollandvillage | 508 | 100% | 7% | 18% | 40% | 63% | 2.55 | -1.71 | 0.12 |
| mapanything_k/ego_or_ground / singapore-onenorth | 1768 | 100% | 11% | 24% | 46% | 70% | 2.24 | -0.51 | 0.08 |
| mapanything_k/ego_or_ground / singapore-queenstown | 1070 | 100% | 11% | 23% | 47% | 70% | 2.24 | -1.17 | 0.11 |
| mapanything_k/mono_depth.unidepth_v2 / boston-seaport | 4564 | 100% | 9% | 23% | 48% | 71% | 2.13 | -1.27 | 0.15 |
| mapanything_k/mono_depth.unidepth_v2 / singapore-hollandvillage | 508 | 100% | 13% | 25% | 49% | 64% | 2.08 | -1.03 | 0.12 |
| mapanything_k/mono_depth.unidepth_v2 / singapore-onenorth | 1768 | 100% | 14% | 28% | 50% | 74% | 2.02 | -0.35 | 0.08 |
| mapanything_k/mono_depth.unidepth_v2 / singapore-queenstown | 1070 | 100% | 11% | 24% | 49% | 72% | 2.03 | -1.09 | 0.11 |
| mapanything_k/native / boston-seaport | 4564 | 100% | 3% | 6% | 14% | 33% | 5.89 | -5.56 | 0.12 |
| mapanything_k/native / singapore-hollandvillage | 508 | 100% | 4% | 11% | 29% | 58% | 3.11 | -2.42 | 0.11 |
| mapanything_k/native / singapore-onenorth | 1768 | 100% | 7% | 16% | 32% | 56% | 3.31 | -2.86 | 0.07 |
| mapanything_k/native / singapore-queenstown | 1070 | 100% | 9% | 20% | 39% | 62% | 2.75 | -1.92 | 0.10 |

## Surface median pushed along the ray by the class prior (`center_prior`)

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_k/lidar / car | 5767 | 100% | 14% | 33% | 54% | 74% | 1.76 | -0.58 | 0.19 |
| mapanything_k/lidar / pedestrian | 2143 | 100% | 12% | 26% | 48% | 70% | 2.13 | +1.01 | 0.06 |
| mapanything_k/ground_plane / car | 5767 | 100% | 10% | 24% | 45% | 67% | 2.38 | -1.37 | 0.18 |
| mapanything_k/ground_plane / pedestrian | 2143 | 100% | 13% | 27% | 44% | 67% | 2.41 | +0.31 | 0.06 |
| mapanything_k/ego_motion / car | 5767 | 80% | 10% | 23% | 40% | 58% | 2.02 | -0.49 | 0.19 |
| mapanything_k/ego_motion / pedestrian | 2143 | 84% | 10% | 20% | 37% | 56% | 2.47 | +1.27 | 0.06 |
| mapanything_k/ego_or_ground / car | 5767 | 100% | 12% | 27% | 49% | 71% | 2.09 | -0.78 | 0.19 |
| mapanything_k/ego_or_ground / pedestrian | 2143 | 100% | 13% | 26% | 45% | 66% | 2.45 | +0.93 | 0.06 |
| mapanything_k/mono_depth.unidepth_v2 / car | 5767 | 100% | 14% | 33% | 55% | 75% | 1.71 | -0.49 | 0.19 |
| mapanything_k/mono_depth.unidepth_v2 / pedestrian | 2143 | 100% | 13% | 26% | 47% | 70% | 2.20 | +0.99 | 0.06 |
| mapanything_k/native / car | 5767 | 100% | 5% | 13% | 26% | 46% | 4.42 | -3.85 | 0.17 |
| mapanything_k/native / pedestrian | 2143 | 100% | 11% | 20% | 37% | 58% | 3.22 | -2.32 | 0.05 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| mapanything_k/lidar / car | 33% [31%, 36%] | 54% [52%, 57%] | 74% [72%, 77%] | 1.76 [1.60, 1.89] |
| mapanything_k/lidar / pedestrian | 26% [22%, 31%] | 48% [43%, 54%] | 70% [65%, 75%] | 2.13 [1.79, 2.53] |
| mapanything_k/ground_plane / car | 24% [22%, 27%] | 45% [42%, 48%] | 67% [64%, 70%] | 2.38 [2.15, 2.64] |
| mapanything_k/ground_plane / pedestrian | 27% [22%, 32%] | 44% [39%, 50%] | 67% [61%, 72%] | 2.41 [1.99, 2.99] |
| mapanything_k/ego_motion / car | 23% [20%, 26%] | 40% [35%, 44%] | 58% [52%, 64%] | 2.02 [1.87, 2.18] |
| mapanything_k/ego_motion / pedestrian | 20% [17%, 24%] | 37% [31%, 43%] | 56% [48%, 63%] | 2.47 [2.07, 2.94] |
| mapanything_k/ego_or_ground / car | 27% [25%, 29%] | 49% [46%, 51%] | 71% [68%, 73%] | 2.09 [1.93, 2.27] |
| mapanything_k/ego_or_ground / pedestrian | 26% [22%, 31%] | 45% [38%, 51%] | 66% [60%, 72%] | 2.45 [1.95, 3.04] |
| mapanything_k/mono_depth.unidepth_v2 / car | 33% [30%, 35%] | 55% [52%, 57%] | 75% [72%, 77%] | 1.71 [1.58, 1.87] |
| mapanything_k/mono_depth.unidepth_v2 / pedestrian | 26% [22%, 30%] | 47% [42%, 53%] | 70% [65%, 75%] | 2.20 [1.85, 2.59] |
| mapanything_k/native / car | 13% [10%, 16%] | 26% [22%, 31%] | 46% [41%, 51%] | 4.42 [3.85, 5.00] |
| mapanything_k/native / pedestrian | 20% [15%, 25%] | 37% [30%, 43%] | 58% [52%, 64%] | 3.22 [2.61, 3.87] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| mapanything_k/lidar − mapanything_k/ground_plane / car | +10 [+8, +12] | -0.63 [-0.80, -0.50] |
| mapanything_k/lidar − mapanything_k/ground_plane / pedestrian | +4 [+1, +7] | -0.28 [-0.59, -0.05] |
| mapanything_k/lidar − mapanything_k/ego_motion / car | +15 [+11, +19] | -0.27 [-0.40, -0.16] |
| mapanything_k/lidar − mapanything_k/ego_motion / pedestrian | +11 [+6, +18] | -0.34 [-0.64, -0.07] |
| mapanything_k/lidar − mapanything_k/ego_or_ground / car | +6 [+4, +7] | -0.33 [-0.45, -0.24] |
| mapanything_k/lidar − mapanything_k/ego_or_ground / pedestrian | +4 [+2, +6] | -0.32 [-0.55, -0.12] |
| mapanything_k/lidar − mapanything_k/mono_depth.unidepth_v2 / car | -0 [-1, +1] | +0.04 [-0.03, +0.10] |
| mapanything_k/lidar − mapanything_k/mono_depth.unidepth_v2 / pedestrian | +1 [-1, +3] | -0.07 [-0.20, +0.05] |
| mapanything_k/lidar − mapanything_k/native / car | +28 [+23, +33] | -2.67 [-3.26, -2.08] |
| mapanything_k/lidar − mapanything_k/native / pedestrian | +12 [+5, +17] | -1.09 [-1.64, -0.53] |
| mapanything_k/ground_plane − mapanything_k/ego_motion / car | +5 [+0, +9] | +0.36 [+0.19, +0.57] |
| mapanything_k/ground_plane − mapanything_k/ego_motion / pedestrian | +7 [+1, +14] | -0.06 [-0.43, +0.36] |
| mapanything_k/ground_plane − mapanything_k/ego_or_ground / car | -4 [-6, -2] | +0.30 [+0.16, +0.46] |
| mapanything_k/ground_plane − mapanything_k/ego_or_ground / pedestrian | -0 [-3, +3] | -0.04 [-0.26, +0.25] |
| mapanything_k/ground_plane − mapanything_k/mono_depth.unidepth_v2 / car | -10 [-12, -8] | +0.67 [+0.53, +0.83] |
| mapanything_k/ground_plane − mapanything_k/mono_depth.unidepth_v2 / pedestrian | -3 [-6, +0] | +0.21 [+0.00, +0.49] |
| mapanything_k/ground_plane − mapanything_k/native / car | +19 [+13, +24] | -2.04 [-2.64, -1.45] |
| mapanything_k/ground_plane − mapanything_k/native / pedestrian | +8 [+1, +14] | -0.81 [-1.37, -0.18] |
| mapanything_k/ego_motion − mapanything_k/ego_or_ground / car | -9 [-12, -5] | -0.07 [-0.18, +0.03] |
| mapanything_k/ego_motion − mapanything_k/ego_or_ground / pedestrian | -8 [-14, -3] | +0.02 [-0.26, +0.31] |
| mapanything_k/ego_motion − mapanything_k/mono_depth.unidepth_v2 / car | -15 [-19, -11] | +0.31 [+0.19, +0.43] |
| mapanything_k/ego_motion − mapanything_k/mono_depth.unidepth_v2 / pedestrian | -10 [-17, -5] | +0.27 [-0.01, +0.59] |
| mapanything_k/ego_motion − mapanything_k/native / car | +14 [+7, +21] | -2.40 [-2.97, -1.83] |
| mapanything_k/ego_motion − mapanything_k/native / pedestrian | +0 [-8, +8] | -0.75 [-1.36, -0.10] |
| mapanything_k/ego_or_ground − mapanything_k/mono_depth.unidepth_v2 / car | -6 [-8, -4] | +0.38 [+0.28, +0.48] |
| mapanything_k/ego_or_ground − mapanything_k/mono_depth.unidepth_v2 / pedestrian | -3 [-5, -0] | +0.25 [+0.05, +0.46] |
| mapanything_k/ego_or_ground − mapanything_k/native / car | +23 [+17, +28] | -2.34 [-2.94, -1.75] |
| mapanything_k/ego_or_ground − mapanything_k/native / pedestrian | +8 [+2, +14] | -0.77 [-1.35, -0.19] |
| mapanything_k/mono_depth.unidepth_v2 − mapanything_k/native / car | +28 [+23, +34] | -2.71 [-3.30, -2.12] |
| mapanything_k/mono_depth.unidepth_v2 − mapanything_k/native / pedestrian | +11 [+5, +16] | -1.02 [-1.58, -0.47] |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_k/lidar / 0–10 | 273 | 100% | 27% | 80% | 99% | 100% | 0.66 | +0.35 | 0.09 |
| mapanything_k/lidar / 10–20 | 1633 | 100% | 26% | 57% | 81% | 92% | 0.90 | -0.07 | 0.11 |
| mapanything_k/lidar / 20–30 | 2218 | 100% | 14% | 34% | 58% | 79% | 1.64 | +0.14 | 0.12 |
| mapanything_k/lidar / 30–50 | 3786 | 100% | 6% | 16% | 34% | 60% | 3.13 | -1.10 | 0.14 |
| mapanything_k/ground_plane / 0–10 | 273 | 100% | 38% | 82% | 99% | 100% | 0.61 | +0.00 | 0.08 |
| mapanything_k/ground_plane / 10–20 | 1633 | 100% | 20% | 44% | 76% | 92% | 1.12 | -0.51 | 0.11 |
| mapanything_k/ground_plane / 20–30 | 2218 | 100% | 11% | 25% | 48% | 74% | 2.13 | -0.72 | 0.12 |
| mapanything_k/ground_plane / 30–50 | 3786 | 100% | 5% | 12% | 25% | 49% | 4.05 | -2.62 | 0.13 |
| mapanything_k/ego_motion / 0–10 | 273 | 39% | 12% | 26% | 36% | 37% | 0.78 | +0.48 | 0.11 |
| mapanything_k/ego_motion / 10–20 | 1633 | 75% | 18% | 38% | 59% | 70% | 0.99 | +0.25 | 0.12 |
| mapanything_k/ego_motion / 20–30 | 2218 | 88% | 12% | 27% | 49% | 69% | 1.76 | +0.14 | 0.12 |
| mapanything_k/ego_motion / 30–50 | 3786 | 83% | 5% | 12% | 25% | 47% | 3.38 | -0.88 | 0.13 |
| mapanything_k/ego_or_ground / 0–10 | 273 | 100% | 37% | 79% | 97% | 99% | 0.64 | +0.14 | 0.09 |
| mapanything_k/ego_or_ground / 10–20 | 1633 | 100% | 22% | 46% | 76% | 91% | 1.10 | -0.10 | 0.11 |
| mapanything_k/ego_or_ground / 20–30 | 2218 | 100% | 12% | 29% | 53% | 76% | 1.88 | +0.03 | 0.12 |
| mapanything_k/ego_or_ground / 30–50 | 3786 | 100% | 6% | 14% | 28% | 54% | 3.59 | -1.36 | 0.14 |
| mapanything_k/mono_depth.unidepth_v2 / 0–10 | 273 | 100% | 30% | 75% | 100% | 100% | 0.67 | +0.43 | 0.09 |
| mapanything_k/mono_depth.unidepth_v2 / 10–20 | 1633 | 100% | 28% | 57% | 81% | 92% | 0.84 | +0.00 | 0.11 |
| mapanything_k/mono_depth.unidepth_v2 / 20–30 | 2218 | 100% | 14% | 32% | 58% | 79% | 1.63 | +0.14 | 0.12 |
| mapanything_k/mono_depth.unidepth_v2 / 30–50 | 3786 | 100% | 6% | 15% | 34% | 60% | 3.06 | -1.03 | 0.14 |
| mapanything_k/native / 0–10 | 273 | 100% | 35% | 70% | 97% | 100% | 0.72 | -0.41 | 0.08 |
| mapanything_k/native / 10–20 | 1633 | 100% | 12% | 27% | 53% | 86% | 1.84 | -1.51 | 0.10 |
| mapanything_k/native / 20–30 | 2218 | 100% | 6% | 14% | 29% | 53% | 3.72 | -3.19 | 0.10 |
| mapanything_k/native / 30–50 | 3786 | 100% | 3% | 6% | 14% | 28% | 6.89 | -6.33 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_k/lidar / 0–40% | 1231 | 100% | 4% | 12% | 25% | 49% | 4.04 | -2.86 | 0.17 |
| mapanything_k/lidar / 40–60% | 892 | 100% | 7% | 21% | 43% | 66% | 2.42 | -0.78 | 0.22 |
| mapanything_k/lidar / 60–80% | 1166 | 100% | 16% | 31% | 54% | 75% | 1.79 | -0.12 | 0.18 |
| mapanything_k/lidar / 80–100% | 4621 | 100% | 17% | 39% | 62% | 80% | 1.42 | +0.08 | 0.10 |
| mapanything_k/ground_plane / 0–40% | 1231 | 100% | 5% | 10% | 19% | 41% | 4.94 | -3.88 | 0.16 |
| mapanything_k/ground_plane / 40–60% | 892 | 100% | 5% | 16% | 34% | 57% | 3.27 | -1.72 | 0.21 |
| mapanything_k/ground_plane / 60–80% | 1166 | 100% | 11% | 26% | 46% | 69% | 2.24 | -0.89 | 0.18 |
| mapanything_k/ground_plane / 80–100% | 4621 | 100% | 14% | 30% | 53% | 75% | 1.79 | -0.65 | 0.10 |
| mapanything_k/ego_motion / 0–40% | 1231 | 76% | 3% | 9% | 20% | 37% | 4.24 | -2.02 | 0.18 |
| mapanything_k/ego_motion / 40–60% | 892 | 88% | 5% | 16% | 34% | 57% | 2.73 | -0.68 | 0.21 |
| mapanything_k/ego_motion / 60–80% | 1166 | 85% | 10% | 24% | 42% | 62% | 2.04 | +0.00 | 0.17 |
| mapanything_k/ego_motion / 80–100% | 4621 | 80% | 12% | 26% | 44% | 62% | 1.73 | +0.21 | 0.10 |
| mapanything_k/ego_or_ground / 0–40% | 1231 | 100% | 4% | 11% | 23% | 44% | 4.66 | -3.04 | 0.17 |
| mapanything_k/ego_or_ground / 40–60% | 892 | 100% | 5% | 17% | 37% | 63% | 2.84 | -0.89 | 0.22 |
| mapanything_k/ego_or_ground / 60–80% | 1166 | 100% | 12% | 28% | 50% | 72% | 2.03 | -0.30 | 0.18 |
| mapanything_k/ego_or_ground / 80–100% | 4621 | 100% | 15% | 33% | 55% | 77% | 1.68 | -0.01 | 0.10 |
| mapanything_k/mono_depth.unidepth_v2 / 0–40% | 1231 | 100% | 5% | 11% | 23% | 49% | 4.13 | -2.75 | 0.17 |
| mapanything_k/mono_depth.unidepth_v2 / 40–60% | 892 | 100% | 7% | 21% | 43% | 67% | 2.36 | -0.70 | 0.22 |
| mapanything_k/mono_depth.unidepth_v2 / 60–80% | 1166 | 100% | 16% | 32% | 55% | 76% | 1.75 | -0.10 | 0.18 |
| mapanything_k/mono_depth.unidepth_v2 / 80–100% | 4621 | 100% | 17% | 38% | 62% | 81% | 1.41 | +0.13 | 0.10 |
| mapanything_k/native / 0–40% | 1231 | 100% | 3% | 5% | 12% | 28% | 6.82 | -6.20 | 0.15 |
| mapanything_k/native / 40–60% | 892 | 100% | 4% | 10% | 21% | 39% | 5.15 | -4.63 | 0.19 |
| mapanything_k/native / 60–80% | 1166 | 100% | 5% | 11% | 27% | 46% | 4.37 | -3.68 | 0.16 |
| mapanything_k/native / 80–100% | 4621 | 100% | 9% | 19% | 35% | 58% | 3.20 | -2.67 | 0.09 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_k/lidar / car, static | 3468 | 100% | 13% | 34% | 56% | 77% | 1.65 | -0.62 | 0.25 |
| mapanything_k/lidar / car, moving | 2285 | 100% | 15% | 32% | 52% | 70% | 1.89 | -0.49 | 0.12 |
| mapanything_k/lidar / pedestrian, static | 822 | 100% | 14% | 28% | 55% | 77% | 1.79 | +1.07 | 0.06 |
| mapanything_k/lidar / pedestrian, moving | 1320 | 100% | 12% | 25% | 44% | 66% | 2.49 | +0.96 | 0.06 |
| mapanything_k/ground_plane / car, static | 3468 | 100% | 10% | 25% | 46% | 69% | 2.26 | -1.40 | 0.24 |
| mapanything_k/ground_plane / car, moving | 2285 | 100% | 11% | 24% | 43% | 64% | 2.57 | -1.28 | 0.11 |
| mapanything_k/ground_plane / pedestrian, static | 822 | 100% | 15% | 29% | 50% | 73% | 1.98 | +0.41 | 0.06 |
| mapanything_k/ground_plane / pedestrian, moving | 1320 | 100% | 12% | 25% | 41% | 62% | 2.75 | +0.21 | 0.06 |
| mapanything_k/ego_motion / car, static | 3468 | 80% | 9% | 23% | 41% | 60% | 1.92 | -0.52 | 0.26 |
| mapanything_k/ego_motion / car, moving | 2285 | 81% | 10% | 23% | 38% | 55% | 2.22 | -0.40 | 0.11 |
| mapanything_k/ego_motion / pedestrian, static | 822 | 81% | 11% | 23% | 43% | 61% | 1.85 | +1.27 | 0.06 |
| mapanything_k/ego_motion / pedestrian, moving | 1320 | 86% | 9% | 18% | 33% | 52% | 2.87 | +1.27 | 0.06 |
| mapanything_k/ego_or_ground / car, static | 3468 | 100% | 12% | 28% | 51% | 73% | 1.94 | -0.80 | 0.25 |
| mapanything_k/ego_or_ground / car, moving | 2285 | 100% | 12% | 26% | 45% | 67% | 2.36 | -0.74 | 0.12 |
| mapanything_k/ego_or_ground / pedestrian, static | 822 | 100% | 15% | 29% | 51% | 73% | 1.93 | +0.97 | 0.06 |
| mapanything_k/ego_or_ground / pedestrian, moving | 1320 | 100% | 12% | 24% | 40% | 62% | 2.76 | +0.92 | 0.06 |
| mapanything_k/mono_depth.unidepth_v2 / car, static | 3468 | 100% | 14% | 34% | 56% | 78% | 1.61 | -0.55 | 0.25 |
| mapanything_k/mono_depth.unidepth_v2 / car, moving | 2285 | 100% | 15% | 31% | 52% | 70% | 1.83 | -0.36 | 0.12 |
| mapanything_k/mono_depth.unidepth_v2 / pedestrian, static | 822 | 100% | 14% | 29% | 53% | 78% | 1.84 | +0.99 | 0.06 |
| mapanything_k/mono_depth.unidepth_v2 / pedestrian, moving | 1320 | 100% | 12% | 24% | 43% | 65% | 2.51 | +1.00 | 0.06 |
| mapanything_k/native / car, static | 3468 | 100% | 5% | 12% | 24% | 46% | 4.53 | -4.10 | 0.22 |
| mapanything_k/native / car, moving | 2285 | 100% | 7% | 15% | 29% | 47% | 4.30 | -3.40 | 0.11 |
| mapanything_k/native / pedestrian, static | 822 | 100% | 10% | 21% | 38% | 63% | 2.92 | -2.31 | 0.05 |
| mapanything_k/native / pedestrian, moving | 1320 | 100% | 12% | 19% | 35% | 55% | 3.51 | -2.31 | 0.05 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_k/lidar / under 0.5 m/s | 1338 | 100% | 12% | 33% | 53% | 73% | 1.82 | -0.89 | 0.12 |
| mapanything_k/lidar / 0.5–5 m/s | 2076 | 100% | 14% | 33% | 55% | 75% | 1.74 | +0.05 | 0.12 |
| mapanything_k/lidar / 5 m/s and more | 4496 | 100% | 13% | 30% | 52% | 72% | 1.91 | -0.12 | 0.13 |
| mapanything_k/ground_plane / under 0.5 m/s | 1338 | 100% | 12% | 25% | 45% | 65% | 2.52 | -1.44 | 0.11 |
| mapanything_k/ground_plane / 0.5–5 m/s | 2076 | 100% | 11% | 26% | 47% | 69% | 2.25 | -0.77 | 0.11 |
| mapanything_k/ground_plane / 5 m/s and more | 4496 | 100% | 11% | 24% | 44% | 66% | 2.45 | -0.90 | 0.12 |
| mapanything_k/ego_motion / under 0.5 m/s | 1338 | 0% | 0% | 0% | 0% | 0% | – | – | – |
| mapanything_k/ego_motion / 0.5–5 m/s | 2076 | 93% | 11% | 25% | 43% | 64% | 2.21 | +0.40 | 0.12 |
| mapanything_k/ego_motion / 5 m/s and more | 4496 | 100% | 12% | 27% | 49% | 71% | 2.10 | -0.26 | 0.13 |
| mapanything_k/ego_or_ground / under 0.5 m/s | 1338 | 100% | 12% | 25% | 45% | 65% | 2.52 | -1.44 | 0.11 |
| mapanything_k/ego_or_ground / 0.5–5 m/s | 2076 | 100% | 12% | 27% | 46% | 68% | 2.24 | +0.29 | 0.12 |
| mapanything_k/ego_or_ground / 5 m/s and more | 4496 | 100% | 12% | 27% | 49% | 71% | 2.10 | -0.26 | 0.13 |
| mapanything_k/mono_depth.unidepth_v2 / under 0.5 m/s | 1338 | 100% | 15% | 34% | 54% | 73% | 1.77 | -0.72 | 0.12 |
| mapanything_k/mono_depth.unidepth_v2 / 0.5–5 m/s | 2076 | 100% | 15% | 32% | 55% | 75% | 1.73 | +0.08 | 0.12 |
| mapanything_k/mono_depth.unidepth_v2 / 5 m/s and more | 4496 | 100% | 13% | 29% | 51% | 73% | 1.91 | -0.05 | 0.13 |
| mapanything_k/native / under 0.5 m/s | 1338 | 100% | 9% | 21% | 34% | 57% | 3.27 | -2.74 | 0.11 |
| mapanything_k/native / 0.5–5 m/s | 2076 | 100% | 8% | 17% | 35% | 56% | 3.29 | -2.89 | 0.10 |
| mapanything_k/native / 5 m/s and more | 4496 | 100% | 6% | 12% | 25% | 44% | 4.62 | -3.94 | 0.11 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_k/lidar / none | 749 | 100% | 10% | 27% | 50% | 76% | 1.99 | -0.62 | 0.30 |
| mapanything_k/lidar / up to 2% | 3149 | 100% | 14% | 30% | 51% | 74% | 1.90 | -0.09 | 0.11 |
| mapanything_k/lidar / over 2% | 4012 | 100% | 14% | 33% | 54% | 72% | 1.76 | -0.29 | 0.12 |
| mapanything_k/ground_plane / none | 749 | 100% | 7% | 20% | 39% | 66% | 2.86 | -1.48 | 0.29 |
| mapanything_k/ground_plane / up to 2% | 3149 | 100% | 11% | 24% | 44% | 67% | 2.41 | -0.88 | 0.11 |
| mapanything_k/ground_plane / over 2% | 4012 | 100% | 12% | 27% | 46% | 67% | 2.28 | -1.00 | 0.11 |
| mapanything_k/ego_motion / none | 749 | 82% | 7% | 18% | 36% | 61% | 2.23 | -0.28 | 0.36 |
| mapanything_k/ego_motion / up to 2% | 3149 | 87% | 10% | 23% | 41% | 61% | 2.18 | +0.06 | 0.12 |
| mapanything_k/ego_motion / over 2% | 4012 | 77% | 10% | 22% | 38% | 54% | 2.04 | -0.11 | 0.11 |
| mapanything_k/ego_or_ground / none | 749 | 100% | 8% | 21% | 43% | 71% | 2.41 | -0.80 | 0.30 |
| mapanything_k/ego_or_ground / up to 2% | 3149 | 100% | 12% | 26% | 46% | 70% | 2.23 | -0.20 | 0.11 |
| mapanything_k/ego_or_ground / over 2% | 4012 | 100% | 13% | 29% | 49% | 69% | 2.07 | -0.41 | 0.12 |
| mapanything_k/mono_depth.unidepth_v2 / none | 749 | 100% | 10% | 27% | 48% | 74% | 2.12 | -0.72 | 0.31 |
| mapanything_k/mono_depth.unidepth_v2 / up to 2% | 3149 | 100% | 14% | 29% | 51% | 74% | 1.88 | -0.01 | 0.11 |
| mapanything_k/mono_depth.unidepth_v2 / over 2% | 4012 | 100% | 15% | 33% | 54% | 73% | 1.75 | -0.21 | 0.12 |
| mapanything_k/native / none | 749 | 100% | 4% | 14% | 27% | 46% | 4.51 | -4.10 | 0.27 |
| mapanything_k/native / up to 2% | 3149 | 100% | 6% | 12% | 25% | 46% | 4.51 | -3.86 | 0.10 |
| mapanything_k/native / over 2% | 4012 | 100% | 8% | 17% | 32% | 53% | 3.59 | -2.92 | 0.10 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_k/lidar / day | 7402 | 100% | 13% | 31% | 53% | 74% | 1.86 | -0.20 | 0.12 |
| mapanything_k/lidar / night | 508 | 100% | 20% | 37% | 56% | 66% | 1.62 | -0.53 | 0.13 |
| mapanything_k/ground_plane / day | 7402 | 100% | 11% | 24% | 44% | 67% | 2.41 | -1.01 | 0.12 |
| mapanything_k/ground_plane / night | 508 | 100% | 16% | 31% | 49% | 64% | 2.09 | -0.80 | 0.13 |
| mapanything_k/ego_motion / day | 7402 | 81% | 9% | 22% | 39% | 58% | 2.13 | +0.00 | 0.13 |
| mapanything_k/ego_motion / night | 508 | 80% | 13% | 24% | 40% | 54% | 2.06 | -0.65 | 0.15 |
| mapanything_k/ego_or_ground / day | 7402 | 100% | 12% | 27% | 47% | 70% | 2.18 | -0.34 | 0.12 |
| mapanything_k/ego_or_ground / night | 508 | 100% | 16% | 28% | 48% | 65% | 2.12 | -0.74 | 0.13 |
| mapanything_k/mono_depth.unidepth_v2 / day | 7402 | 100% | 14% | 30% | 53% | 74% | 1.82 | -0.18 | 0.12 |
| mapanything_k/mono_depth.unidepth_v2 / night | 508 | 100% | 17% | 34% | 52% | 64% | 1.81 | -0.06 | 0.13 |
| mapanything_k/native / day | 7402 | 100% | 7% | 14% | 28% | 49% | 4.17 | -3.53 | 0.11 |
| mapanything_k/native / night | 508 | 100% | 10% | 22% | 46% | 62% | 2.37 | -1.45 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_k/lidar / day_clear | 6102 | 100% | 13% | 32% | 53% | 74% | 1.82 | -0.10 | 0.11 |
| mapanything_k/lidar / night | 508 | 100% | 20% | 37% | 56% | 66% | 1.62 | -0.53 | 0.13 |
| mapanything_k/lidar / rain | 1300 | 100% | 11% | 28% | 50% | 73% | 2.02 | -0.74 | 0.18 |
| mapanything_k/ground_plane / day_clear | 6102 | 100% | 11% | 25% | 45% | 67% | 2.36 | -0.94 | 0.11 |
| mapanything_k/ground_plane / night | 508 | 100% | 16% | 31% | 49% | 64% | 2.09 | -0.80 | 0.13 |
| mapanything_k/ground_plane / rain | 1300 | 100% | 8% | 22% | 42% | 65% | 2.60 | -1.27 | 0.18 |
| mapanything_k/ego_motion / day_clear | 6102 | 78% | 10% | 21% | 38% | 55% | 2.10 | +0.11 | 0.11 |
| mapanything_k/ego_motion / night | 508 | 80% | 13% | 24% | 40% | 54% | 2.06 | -0.65 | 0.15 |
| mapanything_k/ego_motion / rain | 1300 | 97% | 9% | 25% | 45% | 69% | 2.27 | -0.56 | 0.19 |
| mapanything_k/ego_or_ground / day_clear | 6102 | 100% | 12% | 27% | 48% | 70% | 2.16 | -0.28 | 0.11 |
| mapanything_k/ego_or_ground / night | 508 | 100% | 16% | 28% | 48% | 65% | 2.12 | -0.74 | 0.13 |
| mapanything_k/ego_or_ground / rain | 1300 | 100% | 9% | 26% | 46% | 71% | 2.26 | -0.60 | 0.18 |
| mapanything_k/mono_depth.unidepth_v2 / day_clear | 6102 | 100% | 14% | 31% | 53% | 74% | 1.81 | -0.12 | 0.11 |
| mapanything_k/mono_depth.unidepth_v2 / night | 508 | 100% | 17% | 34% | 52% | 64% | 1.81 | -0.06 | 0.13 |
| mapanything_k/mono_depth.unidepth_v2 / rain | 1300 | 100% | 12% | 28% | 51% | 73% | 1.91 | -0.43 | 0.19 |
| mapanything_k/native / day_clear | 6102 | 100% | 8% | 16% | 31% | 53% | 3.74 | -3.02 | 0.10 |
| mapanything_k/native / night | 508 | 100% | 10% | 22% | 46% | 62% | 2.37 | -1.45 | 0.12 |
| mapanything_k/native / rain | 1300 | 100% | 2% | 5% | 12% | 30% | 6.10 | -5.95 | 0.15 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything_k/ego_motion`, `mapanything_k/ego_or_ground`; LiDAR-free: `mapanything_k/ground_plane`, `mapanything_k/mono_depth.unidepth_v2`, `mapanything_k/native`; LiDAR: `mapanything_k/lidar`.

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything_k/lidar / boston-seaport | 4564 | 100% | 12% | 31% | 52% | 73% | 1.87 | -0.35 | 0.15 |
| mapanything_k/lidar / singapore-hollandvillage | 508 | 100% | 20% | 37% | 56% | 66% | 1.62 | -0.53 | 0.13 |
| mapanything_k/lidar / singapore-onenorth | 1768 | 100% | 14% | 30% | 52% | 75% | 1.87 | +0.18 | 0.09 |
| mapanything_k/lidar / singapore-queenstown | 1070 | 100% | 14% | 33% | 55% | 73% | 1.74 | -0.07 | 0.12 |
| mapanything_k/ground_plane / boston-seaport | 4564 | 100% | 10% | 24% | 43% | 66% | 2.54 | -1.25 | 0.15 |
| mapanything_k/ground_plane / singapore-hollandvillage | 508 | 100% | 16% | 31% | 49% | 64% | 2.09 | -0.80 | 0.13 |
| mapanything_k/ground_plane / singapore-onenorth | 1768 | 100% | 13% | 27% | 47% | 70% | 2.21 | -0.46 | 0.08 |
| mapanything_k/ground_plane / singapore-queenstown | 1070 | 100% | 9% | 24% | 44% | 65% | 2.30 | -0.88 | 0.11 |
| mapanything_k/ego_motion / boston-seaport | 4564 | 81% | 9% | 21% | 38% | 56% | 2.23 | -0.23 | 0.15 |
| mapanything_k/ego_motion / singapore-hollandvillage | 508 | 80% | 13% | 24% | 40% | 54% | 2.06 | -0.65 | 0.15 |
| mapanything_k/ego_motion / singapore-onenorth | 1768 | 84% | 10% | 22% | 41% | 61% | 2.13 | +0.45 | 0.09 |
| mapanything_k/ego_motion / singapore-queenstown | 1070 | 78% | 12% | 24% | 41% | 58% | 1.84 | +0.16 | 0.10 |
| mapanything_k/ego_or_ground / boston-seaport | 4564 | 100% | 11% | 26% | 47% | 69% | 2.25 | -0.48 | 0.15 |
| mapanything_k/ego_or_ground / singapore-hollandvillage | 508 | 100% | 16% | 28% | 48% | 65% | 2.12 | -0.74 | 0.13 |
| mapanything_k/ego_or_ground / singapore-onenorth | 1768 | 100% | 12% | 27% | 47% | 71% | 2.22 | +0.10 | 0.08 |
| mapanything_k/ego_or_ground / singapore-queenstown | 1070 | 100% | 14% | 30% | 51% | 71% | 1.93 | -0.31 | 0.11 |
| mapanything_k/mono_depth.unidepth_v2 / boston-seaport | 4564 | 100% | 13% | 31% | 53% | 74% | 1.81 | -0.33 | 0.15 |
| mapanything_k/mono_depth.unidepth_v2 / singapore-hollandvillage | 508 | 100% | 17% | 34% | 52% | 64% | 1.81 | -0.06 | 0.13 |
| mapanything_k/mono_depth.unidepth_v2 / singapore-onenorth | 1768 | 100% | 14% | 28% | 52% | 75% | 1.90 | +0.29 | 0.09 |
| mapanything_k/mono_depth.unidepth_v2 / singapore-queenstown | 1070 | 100% | 16% | 32% | 53% | 73% | 1.82 | -0.18 | 0.11 |
| mapanything_k/native / boston-seaport | 4564 | 100% | 4% | 9% | 19% | 40% | 5.15 | -4.68 | 0.13 |
| mapanything_k/native / singapore-hollandvillage | 508 | 100% | 10% | 22% | 46% | 62% | 2.37 | -1.45 | 0.12 |
| mapanything_k/native / singapore-onenorth | 1768 | 100% | 9% | 20% | 40% | 61% | 2.92 | -2.24 | 0.07 |
| mapanything_k/native / singapore-queenstown | 1070 | 100% | 12% | 28% | 46% | 66% | 2.47 | -1.11 | 0.11 |
