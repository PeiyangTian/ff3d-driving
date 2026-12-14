<!-- s5-reporting-set -->
**Set:** val; FULL: 2887 / 2887 clips, 150 / 150 scenes.

S5 official val reporting, FULL cohort: 2887/2887 clips, 150/150 scenes. Code `3bcc7caa8c17454dbb6f008763ee72ffe094022e`; seed 0. Clip SHA256 `c1afa19643e55501f763bf055d861a07e4b599a8735f27f12e9b89618ddcbeed`. Weights `$ROOT/cs543/root/weights/s5_mapanything_apache`, SHA256 `fa06c0fdccefc5048e072c85935d5789b1e36b307f3859033c17f9dcb9fd5201`. Auditable command/dependency record: `$ROOT/cs543/runs/s5/progressive_batches/val_mapanything_2887_20261211T221314_cpu/evaluation/run.json`.

# Localization, masks = oracle_gt, 2887 clips from 150 scenes

`lifted`: share of scored ground-truth objects with a matched 3D centre (within 4 m when masks come from the detector). R@t: share within t metres in the ground plane. Error statistics are over those objects only. Radial < 0 means nearer to the camera than the box centre.

## Surface median (`center`)

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything/lidar / car | 5767 | 100% | 6% | 19% | 45% | 69% | 2.28 | -1.77 | 0.18 |
| mapanything/lidar / pedestrian | 2143 | 100% | 17% | 31% | 50% | 71% | 2.00 | +0.54 | 0.06 |
| mapanything/ground_plane / car | 5767 | 100% | 4% | 11% | 30% | 57% | 3.33 | -2.76 | 0.17 |
| mapanything/ground_plane / pedestrian | 2143 | 100% | 15% | 27% | 45% | 67% | 2.34 | -0.31 | 0.06 |
| mapanything/ego_motion / car | 5767 | 80% | 5% | 14% | 31% | 52% | 2.69 | -1.85 | 0.18 |
| mapanything/ego_motion / pedestrian | 2143 | 84% | 11% | 21% | 38% | 56% | 2.39 | +0.93 | 0.06 |
| mapanything/ego_or_ground / car | 5767 | 100% | 6% | 16% | 37% | 63% | 2.76 | -2.06 | 0.18 |
| mapanything/ego_or_ground / pedestrian | 2143 | 100% | 15% | 26% | 45% | 66% | 2.40 | +0.54 | 0.06 |
| mapanything/mono_depth.unidepth_v2 / car | 5767 | 100% | 7% | 20% | 46% | 70% | 2.24 | -1.64 | 0.18 |
| mapanything/mono_depth.unidepth_v2 / pedestrian | 2143 | 100% | 16% | 29% | 49% | 71% | 2.05 | +0.56 | 0.06 |
| mapanything/native / car | 5767 | 100% | 2% | 5% | 12% | 27% | 7.33 | -7.08 | 0.14 |
| mapanything/native / pedestrian | 2143 | 100% | 4% | 9% | 21% | 44% | 4.63 | -4.07 | 0.04 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| mapanything/lidar / car | 19% [17%, 21%] | 45% [42%, 48%] | 69% [67%, 72%] | 2.28 [2.10, 2.48] |
| mapanything/lidar / pedestrian | 31% [25%, 36%] | 50% [44%, 56%] | 71% [66%, 76%] | 2.00 [1.63, 2.39] |
| mapanything/ground_plane / car | 11% [10%, 13%] | 30% [27%, 34%] | 57% [54%, 61%] | 3.33 [3.03, 3.61] |
| mapanything/ground_plane / pedestrian | 27% [23%, 32%] | 45% [39%, 51%] | 67% [61%, 72%] | 2.34 [1.94, 2.85] |
| mapanything/ego_motion / car | 14% [12%, 16%] | 31% [27%, 35%] | 52% [47%, 57%] | 2.69 [2.47, 2.94] |
| mapanything/ego_motion / pedestrian | 21% [18%, 25%] | 38% [32%, 44%] | 56% [48%, 63%] | 2.39 [1.95, 2.90] |
| mapanything/ego_or_ground / car | 16% [15%, 18%] | 37% [34%, 40%] | 63% [60%, 66%] | 2.76 [2.51, 3.00] |
| mapanything/ego_or_ground / pedestrian | 26% [22%, 32%] | 45% [39%, 51%] | 66% [60%, 72%] | 2.40 [1.91, 2.93] |
| mapanything/mono_depth.unidepth_v2 / car | 20% [18%, 22%] | 46% [43%, 48%] | 70% [67%, 72%] | 2.24 [2.08, 2.39] |
| mapanything/mono_depth.unidepth_v2 / pedestrian | 29% [24%, 34%] | 49% [43%, 55%] | 71% [66%, 75%] | 2.05 [1.70, 2.46] |
| mapanything/native / car | 5% [4%, 7%] | 12% [8%, 16%] | 27% [21%, 32%] | 7.33 [6.33, 8.28] |
| mapanything/native / pedestrian | 9% [7%, 12%] | 21% [16%, 26%] | 44% [37%, 52%] | 4.63 [3.81, 5.62] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| mapanything/lidar − mapanything/ground_plane / car | +14 [+12, +17] | -1.05 [-1.20, -0.88] |
| mapanything/lidar − mapanything/ground_plane / pedestrian | +5 [+2, +8] | -0.34 [-0.63, -0.12] |
| mapanything/lidar − mapanything/ego_motion / car | +14 [+10, +17] | -0.41 [-0.60, -0.24] |
| mapanything/lidar − mapanything/ego_motion / pedestrian | +12 [+7, +19] | -0.39 [-0.75, -0.09] |
| mapanything/lidar − mapanything/ego_or_ground / car | +7 [+6, +9] | -0.48 [-0.62, -0.35] |
| mapanything/lidar − mapanything/ego_or_ground / pedestrian | +5 [+2, +7] | -0.40 [-0.64, -0.17] |
| mapanything/lidar − mapanything/mono_depth.unidepth_v2 / car | -1 [-2, +1] | +0.05 [-0.05, +0.15] |
| mapanything/lidar − mapanything/mono_depth.unidepth_v2 / pedestrian | +1 [-1, +3] | -0.05 [-0.16, +0.05] |
| mapanything/lidar − mapanything/native / car | +33 [+28, +37] | -5.05 [-5.93, -4.04] |
| mapanything/lidar − mapanything/native / pedestrian | +29 [+24, +34] | -2.63 [-3.46, -1.95] |
| mapanything/ground_plane − mapanything/ego_motion / car | -1 [-6, +5] | +0.64 [+0.37, +0.87] |
| mapanything/ground_plane − mapanything/ego_motion / pedestrian | +7 [+1, +14] | -0.05 [-0.47, +0.43] |
| mapanything/ground_plane − mapanything/ego_or_ground / car | -7 [-10, -4] | +0.57 [+0.37, +0.74] |
| mapanything/ground_plane − mapanything/ego_or_ground / pedestrian | -0 [-4, +3] | -0.06 [-0.31, +0.30] |
| mapanything/ground_plane − mapanything/mono_depth.unidepth_v2 / car | -15 [-18, -13] | +1.10 [+0.90, +1.27] |
| mapanything/ground_plane − mapanything/mono_depth.unidepth_v2 / pedestrian | -4 [-7, -1] | +0.29 [+0.07, +0.56] |
| mapanything/ground_plane − mapanything/native / car | +19 [+14, +23] | -3.99 [-4.89, -3.03] |
| mapanything/ground_plane − mapanything/native / pedestrian | +24 [+18, +30] | -2.29 [-3.16, -1.55] |
| mapanything/ego_motion − mapanything/ego_or_ground / car | -6 [-10, -3] | -0.07 [-0.21, +0.11] |
| mapanything/ego_motion − mapanything/ego_or_ground / pedestrian | -7 [-14, -3] | -0.00 [-0.29, +0.33] |
| mapanything/ego_motion − mapanything/mono_depth.unidepth_v2 / car | -14 [-19, -10] | +0.46 [+0.27, +0.68] |
| mapanything/ego_motion − mapanything/mono_depth.unidepth_v2 / pedestrian | -11 [-18, -6] | +0.34 [+0.01, +0.70] |
| mapanything/ego_motion − mapanything/native / car | +19 [+14, +25] | -4.63 [-5.52, -3.66] |
| mapanything/ego_motion − mapanything/native / pedestrian | +17 [+10, +24] | -2.24 [-3.21, -1.40] |
| mapanything/ego_or_ground − mapanything/mono_depth.unidepth_v2 / car | -8 [-11, -6] | +0.52 [+0.36, +0.69] |
| mapanything/ego_or_ground − mapanything/mono_depth.unidepth_v2 / pedestrian | -4 [-7, -1] | +0.34 [+0.11, +0.56] |
| mapanything/ego_or_ground − mapanything/native / car | +25 [+21, +30] | -4.57 [-5.47, -3.55] |
| mapanything/ego_or_ground − mapanything/native / pedestrian | +24 [+18, +30] | -2.23 [-3.13, -1.50] |
| mapanything/mono_depth.unidepth_v2 − mapanything/native / car | +34 [+29, +38] | -5.09 [-6.01, -4.10] |
| mapanything/mono_depth.unidepth_v2 − mapanything/native / pedestrian | +28 [+23, +33] | -2.58 [-3.41, -1.88] |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything/lidar / 0–10 | 273 | 100% | 21% | 57% | 93% | 100% | 0.80 | -0.58 | 0.09 |
| mapanything/lidar / 10–20 | 1633 | 100% | 13% | 34% | 74% | 91% | 1.39 | -1.01 | 0.11 |
| mapanything/lidar / 20–30 | 2218 | 100% | 10% | 24% | 51% | 78% | 1.97 | -0.95 | 0.11 |
| mapanything/lidar / 30–50 | 3786 | 100% | 6% | 14% | 28% | 54% | 3.67 | -2.36 | 0.13 |
| mapanything/ground_plane / 0–10 | 273 | 100% | 27% | 54% | 92% | 100% | 0.89 | -0.81 | 0.08 |
| mapanything/ground_plane / 10–20 | 1633 | 100% | 11% | 24% | 58% | 89% | 1.74 | -1.49 | 0.10 |
| mapanything/ground_plane / 20–30 | 2218 | 100% | 7% | 15% | 34% | 68% | 2.80 | -2.03 | 0.11 |
| mapanything/ground_plane / 30–50 | 3786 | 100% | 4% | 10% | 20% | 39% | 5.05 | -4.15 | 0.13 |
| mapanything/ego_motion / 0–10 | 273 | 39% | 9% | 19% | 35% | 37% | 1.00 | -0.31 | 0.11 |
| mapanything/ego_motion / 10–20 | 1633 | 75% | 12% | 25% | 51% | 69% | 1.39 | -0.63 | 0.11 |
| mapanything/ego_motion / 20–30 | 2218 | 88% | 8% | 19% | 41% | 65% | 2.18 | -0.95 | 0.11 |
| mapanything/ego_motion / 30–50 | 3786 | 83% | 4% | 10% | 21% | 40% | 4.17 | -2.34 | 0.13 |
| mapanything/ego_or_ground / 0–10 | 273 | 100% | 28% | 55% | 91% | 99% | 0.87 | -0.59 | 0.08 |
| mapanything/ego_or_ground / 10–20 | 1633 | 100% | 14% | 29% | 61% | 89% | 1.57 | -1.09 | 0.11 |
| mapanything/ego_or_ground / 20–30 | 2218 | 100% | 9% | 20% | 44% | 72% | 2.29 | -1.07 | 0.11 |
| mapanything/ego_or_ground / 30–50 | 3786 | 100% | 5% | 12% | 24% | 46% | 4.36 | -2.83 | 0.13 |
| mapanything/mono_depth.unidepth_v2 / 0–10 | 273 | 100% | 21% | 60% | 95% | 100% | 0.80 | -0.49 | 0.08 |
| mapanything/mono_depth.unidepth_v2 / 10–20 | 1633 | 100% | 14% | 36% | 76% | 91% | 1.32 | -0.93 | 0.11 |
| mapanything/mono_depth.unidepth_v2 / 20–30 | 2218 | 100% | 11% | 24% | 50% | 79% | 2.01 | -0.92 | 0.12 |
| mapanything/mono_depth.unidepth_v2 / 30–50 | 3786 | 100% | 6% | 13% | 28% | 54% | 3.65 | -2.29 | 0.13 |
| mapanything/native / 0–10 | 273 | 100% | 8% | 22% | 52% | 99% | 1.96 | -1.94 | 0.07 |
| mapanything/native / 10–20 | 1633 | 100% | 4% | 11% | 24% | 54% | 3.80 | -3.66 | 0.08 |
| mapanything/native / 20–30 | 2218 | 100% | 3% | 7% | 14% | 32% | 6.05 | -5.81 | 0.09 |
| mapanything/native / 30–50 | 3786 | 100% | 1% | 3% | 8% | 17% | 10.54 | -10.41 | 0.10 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything/lidar / 0–40% | 1231 | 100% | 4% | 10% | 21% | 41% | 4.91 | -3.79 | 0.16 |
| mapanything/lidar / 40–60% | 892 | 100% | 7% | 16% | 35% | 61% | 3.07 | -1.85 | 0.21 |
| mapanything/lidar / 60–80% | 1166 | 100% | 10% | 24% | 49% | 72% | 2.09 | -1.14 | 0.17 |
| mapanything/lidar / 80–100% | 4621 | 100% | 11% | 27% | 55% | 79% | 1.84 | -1.04 | 0.10 |
| mapanything/ground_plane / 0–40% | 1231 | 100% | 3% | 7% | 17% | 32% | 6.02 | -5.12 | 0.15 |
| mapanything/ground_plane / 40–60% | 892 | 100% | 4% | 11% | 26% | 50% | 3.96 | -3.04 | 0.20 |
| mapanything/ground_plane / 60–80% | 1166 | 100% | 5% | 15% | 36% | 60% | 3.01 | -2.16 | 0.17 |
| mapanything/ground_plane / 80–100% | 4621 | 100% | 9% | 19% | 40% | 69% | 2.48 | -1.84 | 0.09 |
| mapanything/ego_motion / 0–40% | 1231 | 76% | 4% | 9% | 18% | 33% | 4.84 | -3.21 | 0.18 |
| mapanything/ego_motion / 40–60% | 892 | 88% | 4% | 11% | 28% | 51% | 3.35 | -1.68 | 0.20 |
| mapanything/ego_motion / 60–80% | 1166 | 85% | 7% | 16% | 35% | 57% | 2.55 | -1.30 | 0.17 |
| mapanything/ego_motion / 80–100% | 4621 | 80% | 9% | 19% | 38% | 58% | 2.17 | -0.93 | 0.10 |
| mapanything/ego_or_ground / 0–40% | 1231 | 100% | 5% | 10% | 20% | 38% | 5.36 | -4.19 | 0.16 |
| mapanything/ego_or_ground / 40–60% | 892 | 100% | 5% | 12% | 30% | 56% | 3.55 | -2.08 | 0.21 |
| mapanything/ego_or_ground / 60–80% | 1166 | 100% | 7% | 18% | 42% | 67% | 2.50 | -1.41 | 0.17 |
| mapanything/ego_or_ground / 80–100% | 4621 | 100% | 11% | 23% | 46% | 72% | 2.20 | -1.15 | 0.10 |
| mapanything/mono_depth.unidepth_v2 / 0–40% | 1231 | 100% | 5% | 9% | 20% | 42% | 4.83 | -3.80 | 0.16 |
| mapanything/mono_depth.unidepth_v2 / 40–60% | 892 | 100% | 6% | 16% | 36% | 61% | 2.96 | -1.74 | 0.21 |
| mapanything/mono_depth.unidepth_v2 / 60–80% | 1166 | 100% | 8% | 24% | 49% | 73% | 2.07 | -1.06 | 0.18 |
| mapanything/mono_depth.unidepth_v2 / 80–100% | 4621 | 100% | 11% | 27% | 55% | 79% | 1.78 | -0.95 | 0.10 |
| mapanything/native / 0–40% | 1231 | 100% | 1% | 3% | 7% | 18% | 9.00 | -8.72 | 0.13 |
| mapanything/native / 40–60% | 892 | 100% | 1% | 5% | 12% | 25% | 7.56 | -7.37 | 0.17 |
| mapanything/native / 60–80% | 1166 | 100% | 2% | 6% | 13% | 30% | 6.72 | -6.42 | 0.13 |
| mapanything/native / 80–100% | 4621 | 100% | 3% | 8% | 17% | 37% | 5.55 | -5.22 | 0.08 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything/lidar / car, static | 3468 | 100% | 6% | 19% | 45% | 71% | 2.26 | -1.88 | 0.24 |
| mapanything/lidar / car, moving | 2285 | 100% | 7% | 20% | 45% | 68% | 2.30 | -1.61 | 0.11 |
| mapanything/lidar / pedestrian, static | 822 | 100% | 19% | 35% | 56% | 77% | 1.65 | +0.58 | 0.06 |
| mapanything/lidar / pedestrian, moving | 1320 | 100% | 16% | 28% | 46% | 67% | 2.24 | +0.53 | 0.06 |
| mapanything/ground_plane / car, static | 3468 | 100% | 3% | 11% | 31% | 57% | 3.31 | -2.94 | 0.23 |
| mapanything/ground_plane / car, moving | 2285 | 100% | 5% | 12% | 31% | 58% | 3.35 | -2.53 | 0.11 |
| mapanything/ground_plane / pedestrian, static | 822 | 100% | 16% | 31% | 49% | 72% | 2.05 | -0.28 | 0.05 |
| mapanything/ground_plane / pedestrian, moving | 1320 | 100% | 14% | 25% | 42% | 63% | 2.63 | -0.35 | 0.06 |
| mapanything/ego_motion / car, static | 3468 | 80% | 5% | 14% | 32% | 53% | 2.62 | -1.94 | 0.25 |
| mapanything/ego_motion / car, moving | 2285 | 81% | 6% | 15% | 31% | 51% | 2.80 | -1.72 | 0.11 |
| mapanything/ego_motion / pedestrian, static | 822 | 81% | 14% | 24% | 43% | 61% | 1.81 | +1.01 | 0.06 |
| mapanything/ego_motion / pedestrian, moving | 1320 | 86% | 10% | 19% | 34% | 52% | 2.93 | +0.88 | 0.06 |
| mapanything/ego_or_ground / car, static | 3468 | 100% | 6% | 16% | 38% | 64% | 2.61 | -2.13 | 0.24 |
| mapanything/ego_or_ground / car, moving | 2285 | 100% | 7% | 17% | 36% | 62% | 2.93 | -1.98 | 0.11 |
| mapanything/ego_or_ground / pedestrian, static | 822 | 100% | 16% | 29% | 51% | 72% | 1.90 | +0.55 | 0.06 |
| mapanything/ego_or_ground / pedestrian, moving | 1320 | 100% | 14% | 25% | 42% | 62% | 2.79 | +0.54 | 0.06 |
| mapanything/mono_depth.unidepth_v2 / car, static | 3468 | 100% | 6% | 20% | 46% | 71% | 2.18 | -1.75 | 0.24 |
| mapanything/mono_depth.unidepth_v2 / car, moving | 2285 | 100% | 8% | 21% | 45% | 69% | 2.30 | -1.47 | 0.11 |
| mapanything/mono_depth.unidepth_v2 / pedestrian, static | 822 | 100% | 18% | 33% | 55% | 78% | 1.74 | +0.55 | 0.06 |
| mapanything/mono_depth.unidepth_v2 / pedestrian, moving | 1320 | 100% | 15% | 27% | 46% | 66% | 2.37 | +0.58 | 0.06 |
| mapanything/native / car, static | 3468 | 100% | 2% | 5% | 12% | 26% | 7.48 | -7.33 | 0.18 |
| mapanything/native / car, moving | 2285 | 100% | 2% | 5% | 12% | 28% | 7.08 | -6.57 | 0.09 |
| mapanything/native / pedestrian, static | 822 | 100% | 5% | 12% | 24% | 48% | 4.31 | -3.82 | 0.04 |
| mapanything/native / pedestrian, moving | 1320 | 100% | 4% | 8% | 19% | 42% | 4.87 | -4.19 | 0.05 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything/lidar / under 0.5 m/s | 1338 | 100% | 8% | 19% | 46% | 68% | 2.20 | -1.86 | 0.11 |
| mapanything/lidar / 0.5–5 m/s | 2076 | 100% | 11% | 27% | 52% | 73% | 1.91 | -0.88 | 0.11 |
| mapanything/lidar / 5 m/s and more | 4496 | 100% | 9% | 21% | 44% | 69% | 2.34 | -1.33 | 0.12 |
| mapanything/ground_plane / under 0.5 m/s | 1338 | 100% | 8% | 16% | 34% | 58% | 2.93 | -2.41 | 0.11 |
| mapanything/ground_plane / 0.5–5 m/s | 2076 | 100% | 7% | 17% | 40% | 65% | 2.62 | -1.73 | 0.11 |
| mapanything/ground_plane / 5 m/s and more | 4496 | 100% | 6% | 15% | 32% | 58% | 3.30 | -2.42 | 0.12 |
| mapanything/ego_motion / under 0.5 m/s | 1338 | 0% | 0% | 0% | 0% | 0% | – | – | – |
| mapanything/ego_motion / 0.5–5 m/s | 2076 | 93% | 9% | 20% | 41% | 62% | 2.41 | -0.47 | 0.12 |
| mapanything/ego_motion / 5 m/s and more | 4496 | 100% | 8% | 19% | 39% | 65% | 2.71 | -1.54 | 0.12 |
| mapanything/ego_or_ground / under 0.5 m/s | 1338 | 100% | 8% | 16% | 34% | 58% | 2.93 | -2.41 | 0.11 |
| mapanything/ego_or_ground / 0.5–5 m/s | 2076 | 100% | 10% | 21% | 43% | 66% | 2.46 | -0.56 | 0.12 |
| mapanything/ego_or_ground / 5 m/s and more | 4496 | 100% | 8% | 19% | 39% | 65% | 2.71 | -1.54 | 0.12 |
| mapanything/mono_depth.unidepth_v2 / under 0.5 m/s | 1338 | 100% | 7% | 18% | 47% | 69% | 2.12 | -1.65 | 0.12 |
| mapanything/mono_depth.unidepth_v2 / 0.5–5 m/s | 2076 | 100% | 11% | 28% | 51% | 73% | 1.94 | -0.79 | 0.12 |
| mapanything/mono_depth.unidepth_v2 / 5 m/s and more | 4496 | 100% | 9% | 22% | 44% | 69% | 2.32 | -1.25 | 0.12 |
| mapanything/native / under 0.5 m/s | 1338 | 100% | 2% | 6% | 16% | 37% | 5.32 | -5.22 | 0.09 |
| mapanything/native / 0.5–5 m/s | 2076 | 100% | 4% | 8% | 18% | 40% | 5.25 | -5.02 | 0.09 |
| mapanything/native / 5 m/s and more | 4496 | 100% | 2% | 6% | 12% | 26% | 7.43 | -7.04 | 0.09 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything/lidar / none | 749 | 100% | 6% | 20% | 44% | 70% | 2.46 | -1.86 | 0.28 |
| mapanything/lidar / up to 2% | 3149 | 100% | 9% | 22% | 44% | 70% | 2.30 | -1.19 | 0.11 |
| mapanything/lidar / over 2% | 4012 | 100% | 10% | 23% | 48% | 70% | 2.08 | -1.29 | 0.11 |
| mapanything/ground_plane / none | 749 | 100% | 4% | 11% | 29% | 54% | 3.62 | -3.11 | 0.28 |
| mapanything/ground_plane / up to 2% | 3149 | 100% | 6% | 14% | 32% | 59% | 3.22 | -2.28 | 0.10 |
| mapanything/ground_plane / over 2% | 4012 | 100% | 8% | 18% | 37% | 61% | 2.86 | -2.09 | 0.11 |
| mapanything/ego_motion / none | 749 | 82% | 6% | 16% | 36% | 56% | 2.41 | -1.44 | 0.33 |
| mapanything/ego_motion / up to 2% | 3149 | 87% | 7% | 17% | 33% | 56% | 2.77 | -1.15 | 0.11 |
| mapanything/ego_motion / over 2% | 4012 | 77% | 7% | 16% | 32% | 50% | 2.49 | -1.24 | 0.11 |
| mapanything/ego_or_ground / none | 749 | 100% | 7% | 17% | 40% | 64% | 2.61 | -1.96 | 0.29 |
| mapanything/ego_or_ground / up to 2% | 3149 | 100% | 8% | 18% | 37% | 64% | 2.83 | -1.37 | 0.11 |
| mapanything/ego_or_ground / over 2% | 4012 | 100% | 10% | 20% | 41% | 64% | 2.50 | -1.49 | 0.11 |
| mapanything/mono_depth.unidepth_v2 / none | 749 | 100% | 5% | 17% | 41% | 67% | 2.51 | -1.86 | 0.29 |
| mapanything/mono_depth.unidepth_v2 / up to 2% | 3149 | 100% | 9% | 23% | 45% | 71% | 2.27 | -1.10 | 0.11 |
| mapanything/mono_depth.unidepth_v2 / over 2% | 4012 | 100% | 10% | 24% | 49% | 70% | 2.07 | -1.21 | 0.11 |
| mapanything/native / none | 749 | 100% | 2% | 5% | 12% | 28% | 7.02 | -6.93 | 0.24 |
| mapanything/native / up to 2% | 3149 | 100% | 3% | 6% | 13% | 28% | 7.36 | -7.06 | 0.08 |
| mapanything/native / over 2% | 4012 | 100% | 3% | 7% | 16% | 35% | 5.77 | -5.38 | 0.09 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything/lidar / day | 7402 | 100% | 9% | 23% | 46% | 70% | 2.20 | -1.29 | 0.12 |
| mapanything/lidar / night | 508 | 100% | 6% | 17% | 45% | 66% | 2.18 | -1.40 | 0.13 |
| mapanything/ground_plane / day | 7402 | 100% | 7% | 16% | 34% | 60% | 3.10 | -2.32 | 0.11 |
| mapanything/ground_plane / night | 508 | 100% | 7% | 18% | 41% | 63% | 2.54 | -1.45 | 0.13 |
| mapanything/ego_motion / day | 7402 | 81% | 7% | 16% | 33% | 53% | 2.59 | -1.19 | 0.12 |
| mapanything/ego_motion / night | 508 | 80% | 5% | 14% | 30% | 48% | 2.92 | -1.71 | 0.14 |
| mapanything/ego_or_ground / day | 7402 | 100% | 9% | 19% | 40% | 64% | 2.63 | -1.46 | 0.12 |
| mapanything/ego_or_ground / night | 508 | 100% | 7% | 17% | 36% | 57% | 3.04 | -1.71 | 0.12 |
| mapanything/mono_depth.unidepth_v2 / day | 7402 | 100% | 9% | 23% | 47% | 71% | 2.19 | -1.25 | 0.12 |
| mapanything/mono_depth.unidepth_v2 / night | 508 | 100% | 8% | 22% | 46% | 63% | 2.17 | -0.97 | 0.14 |
| mapanything/native / day | 7402 | 100% | 3% | 7% | 15% | 32% | 6.55 | -6.24 | 0.09 |
| mapanything/native / night | 508 | 100% | 1% | 2% | 5% | 27% | 5.48 | -5.20 | 0.09 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything/lidar / day_clear | 6102 | 100% | 10% | 24% | 48% | 71% | 2.09 | -1.14 | 0.11 |
| mapanything/lidar / night | 508 | 100% | 6% | 17% | 45% | 66% | 2.18 | -1.40 | 0.13 |
| mapanything/lidar / rain | 1300 | 100% | 6% | 18% | 37% | 66% | 2.73 | -2.04 | 0.17 |
| mapanything/ground_plane / day_clear | 6102 | 100% | 8% | 16% | 36% | 61% | 2.98 | -2.16 | 0.10 |
| mapanything/ground_plane / night | 508 | 100% | 7% | 18% | 41% | 63% | 2.54 | -1.45 | 0.13 |
| mapanything/ground_plane / rain | 1300 | 100% | 4% | 11% | 27% | 55% | 3.57 | -2.98 | 0.17 |
| mapanything/ego_motion / day_clear | 6102 | 78% | 8% | 17% | 34% | 53% | 2.42 | -0.84 | 0.11 |
| mapanything/ego_motion / night | 508 | 80% | 5% | 14% | 30% | 48% | 2.92 | -1.71 | 0.14 |
| mapanything/ego_motion / rain | 1300 | 97% | 5% | 14% | 31% | 57% | 3.33 | -2.45 | 0.17 |
| mapanything/ego_or_ground / day_clear | 6102 | 100% | 9% | 20% | 41% | 66% | 2.50 | -1.26 | 0.11 |
| mapanything/ego_or_ground / night | 508 | 100% | 7% | 17% | 36% | 57% | 3.04 | -1.71 | 0.12 |
| mapanything/ego_or_ground / rain | 1300 | 100% | 5% | 14% | 32% | 59% | 3.29 | -2.42 | 0.17 |
| mapanything/mono_depth.unidepth_v2 / day_clear | 6102 | 100% | 10% | 24% | 47% | 71% | 2.14 | -1.15 | 0.11 |
| mapanything/mono_depth.unidepth_v2 / night | 508 | 100% | 8% | 22% | 46% | 63% | 2.17 | -0.97 | 0.14 |
| mapanything/mono_depth.unidepth_v2 / rain | 1300 | 100% | 7% | 19% | 43% | 68% | 2.35 | -1.68 | 0.18 |
| mapanything/native / day_clear | 6102 | 100% | 3% | 8% | 18% | 37% | 5.64 | -5.25 | 0.09 |
| mapanything/native / night | 508 | 100% | 1% | 2% | 5% | 27% | 5.48 | -5.20 | 0.09 |
| mapanything/native / rain | 1300 | 100% | 0% | 0% | 2% | 7% | 10.69 | -10.53 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything/lidar / boston-seaport | 4564 | 100% | 8% | 21% | 44% | 68% | 2.36 | -1.55 | 0.15 |
| mapanything/lidar / singapore-hollandvillage | 508 | 100% | 6% | 17% | 45% | 66% | 2.18 | -1.40 | 0.13 |
| mapanything/lidar / singapore-onenorth | 1768 | 100% | 12% | 27% | 50% | 73% | 2.04 | -0.63 | 0.08 |
| mapanything/lidar / singapore-queenstown | 1070 | 100% | 10% | 24% | 52% | 72% | 1.94 | -1.03 | 0.11 |
| mapanything/ground_plane / boston-seaport | 4564 | 100% | 6% | 13% | 30% | 57% | 3.41 | -2.65 | 0.14 |
| mapanything/ground_plane / singapore-hollandvillage | 508 | 100% | 7% | 18% | 41% | 63% | 2.54 | -1.45 | 0.13 |
| mapanything/ground_plane / singapore-onenorth | 1768 | 100% | 10% | 22% | 43% | 66% | 2.59 | -1.50 | 0.08 |
| mapanything/ground_plane / singapore-queenstown | 1070 | 100% | 6% | 16% | 38% | 62% | 2.71 | -1.95 | 0.11 |
| mapanything/ego_motion / boston-seaport | 4564 | 81% | 5% | 14% | 30% | 50% | 2.93 | -1.69 | 0.15 |
| mapanything/ego_motion / singapore-hollandvillage | 508 | 80% | 5% | 14% | 30% | 48% | 2.92 | -1.71 | 0.14 |
| mapanything/ego_motion / singapore-onenorth | 1768 | 84% | 11% | 20% | 38% | 58% | 2.29 | -0.21 | 0.09 |
| mapanything/ego_motion / singapore-queenstown | 1070 | 78% | 10% | 19% | 38% | 58% | 2.05 | -0.64 | 0.10 |
| mapanything/ego_or_ground / boston-seaport | 4564 | 100% | 7% | 17% | 37% | 62% | 2.90 | -1.87 | 0.14 |
| mapanything/ego_or_ground / singapore-hollandvillage | 508 | 100% | 7% | 17% | 36% | 57% | 3.04 | -1.71 | 0.12 |
| mapanything/ego_or_ground / singapore-onenorth | 1768 | 100% | 12% | 23% | 44% | 67% | 2.42 | -0.50 | 0.08 |
| mapanything/ego_or_ground / singapore-queenstown | 1070 | 100% | 10% | 22% | 46% | 70% | 2.18 | -1.26 | 0.11 |
| mapanything/mono_depth.unidepth_v2 / boston-seaport | 4564 | 100% | 8% | 21% | 45% | 69% | 2.27 | -1.48 | 0.15 |
| mapanything/mono_depth.unidepth_v2 / singapore-hollandvillage | 508 | 100% | 8% | 22% | 46% | 63% | 2.17 | -0.97 | 0.14 |
| mapanything/mono_depth.unidepth_v2 / singapore-onenorth | 1768 | 100% | 13% | 28% | 49% | 73% | 2.05 | -0.50 | 0.08 |
| mapanything/mono_depth.unidepth_v2 / singapore-queenstown | 1070 | 100% | 10% | 23% | 47% | 72% | 2.12 | -1.09 | 0.11 |
| mapanything/native / boston-seaport | 4564 | 100% | 1% | 3% | 8% | 20% | 8.39 | -8.21 | 0.11 |
| mapanything/native / singapore-hollandvillage | 508 | 100% | 1% | 2% | 5% | 27% | 5.48 | -5.20 | 0.09 |
| mapanything/native / singapore-onenorth | 1768 | 100% | 5% | 11% | 23% | 48% | 4.18 | -3.84 | 0.07 |
| mapanything/native / singapore-queenstown | 1070 | 100% | 6% | 15% | 31% | 55% | 3.49 | -2.68 | 0.10 |

## Surface median pushed along the ray by the class prior (`center_prior`)

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything/lidar / car | 5767 | 100% | 13% | 32% | 53% | 73% | 1.80 | -0.79 | 0.19 |
| mapanything/lidar / pedestrian | 2143 | 100% | 14% | 28% | 49% | 70% | 2.13 | +0.88 | 0.06 |
| mapanything/ground_plane / car | 5767 | 100% | 9% | 22% | 41% | 64% | 2.64 | -1.78 | 0.18 |
| mapanything/ground_plane / pedestrian | 2143 | 100% | 14% | 27% | 45% | 66% | 2.35 | +0.03 | 0.06 |
| mapanything/ego_motion / car | 5767 | 80% | 8% | 20% | 37% | 56% | 2.21 | -0.88 | 0.19 |
| mapanything/ego_motion / pedestrian | 2143 | 84% | 10% | 20% | 37% | 54% | 2.53 | +1.27 | 0.06 |
| mapanything/ego_or_ground / car | 5767 | 100% | 10% | 25% | 46% | 68% | 2.26 | -1.08 | 0.19 |
| mapanything/ego_or_ground / pedestrian | 2143 | 100% | 13% | 26% | 44% | 64% | 2.48 | +0.88 | 0.06 |
| mapanything/mono_depth.unidepth_v2 / car | 5767 | 100% | 15% | 32% | 54% | 74% | 1.77 | -0.66 | 0.19 |
| mapanything/mono_depth.unidepth_v2 / pedestrian | 2143 | 100% | 13% | 25% | 47% | 70% | 2.14 | +0.90 | 0.06 |
| mapanything/native / car | 5767 | 100% | 3% | 8% | 17% | 33% | 6.45 | -6.10 | 0.15 |
| mapanything/native / pedestrian | 2143 | 100% | 5% | 11% | 24% | 47% | 4.36 | -3.73 | 0.05 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| mapanything/lidar / car | 32% [29%, 34%] | 53% [50%, 56%] | 73% [71%, 76%] | 1.80 [1.67, 1.97] |
| mapanything/lidar / pedestrian | 28% [23%, 33%] | 49% [43%, 54%] | 70% [66%, 75%] | 2.13 [1.71, 2.52] |
| mapanything/ground_plane / car | 22% [19%, 24%] | 41% [38%, 44%] | 64% [61%, 67%] | 2.64 [2.40, 2.89] |
| mapanything/ground_plane / pedestrian | 27% [23%, 33%] | 45% [39%, 51%] | 66% [61%, 72%] | 2.35 [1.93, 2.81] |
| mapanything/ego_motion / car | 20% [18%, 23%] | 37% [33%, 41%] | 56% [50%, 61%] | 2.21 [2.06, 2.43] |
| mapanything/ego_motion / pedestrian | 20% [16%, 24%] | 37% [31%, 42%] | 54% [47%, 62%] | 2.53 [2.10, 3.06] |
| mapanything/ego_or_ground / car | 25% [23%, 27%] | 46% [43%, 49%] | 68% [65%, 71%] | 2.26 [2.09, 2.48] |
| mapanything/ego_or_ground / pedestrian | 26% [21%, 31%] | 44% [38%, 50%] | 64% [58%, 70%] | 2.48 [2.00, 3.09] |
| mapanything/mono_depth.unidepth_v2 / car | 32% [30%, 35%] | 54% [51%, 57%] | 74% [72%, 77%] | 1.77 [1.63, 1.92] |
| mapanything/mono_depth.unidepth_v2 / pedestrian | 25% [22%, 30%] | 47% [42%, 53%] | 70% [66%, 75%] | 2.14 [1.80, 2.54] |
| mapanything/native / car | 8% [5%, 11%] | 17% [13%, 21%] | 33% [28%, 39%] | 6.45 [5.47, 7.37] |
| mapanything/native / pedestrian | 11% [8%, 14%] | 24% [19%, 30%] | 47% [39%, 54%] | 4.36 [3.57, 5.39] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| mapanything/lidar − mapanything/ground_plane / car | +12 [+10, +15] | -0.84 [-1.00, -0.67] |
| mapanything/lidar − mapanything/ground_plane / pedestrian | +3 [+0, +7] | -0.22 [-0.49, +0.00] |
| mapanything/lidar − mapanything/ego_motion / car | +16 [+13, +20] | -0.41 [-0.56, -0.29] |
| mapanything/lidar − mapanything/ego_motion / pedestrian | +12 [+7, +18] | -0.40 [-0.78, -0.04] |
| mapanything/lidar − mapanything/ego_or_ground / car | +7 [+6, +9] | -0.46 [-0.59, -0.36] |
| mapanything/lidar − mapanything/ego_or_ground / pedestrian | +4 [+2, +7] | -0.35 [-0.63, -0.12] |
| mapanything/lidar − mapanything/mono_depth.unidepth_v2 / car | -1 [-2, +1] | +0.03 [-0.03, +0.11] |
| mapanything/lidar − mapanything/mono_depth.unidepth_v2 / pedestrian | +1 [-0, +2] | -0.01 [-0.15, +0.07] |
| mapanything/lidar − mapanything/native / car | +37 [+31, +41] | -4.65 [-5.52, -3.68] |
| mapanything/lidar − mapanything/native / pedestrian | +24 [+19, +29] | -2.23 [-3.10, -1.53] |
| mapanything/ground_plane − mapanything/ego_motion / car | +4 [-1, +9] | +0.43 [+0.20, +0.63] |
| mapanything/ground_plane − mapanything/ego_motion / pedestrian | +8 [+2, +15] | -0.18 [-0.61, +0.26] |
| mapanything/ground_plane − mapanything/ego_or_ground / car | -5 [-7, -2] | +0.38 [+0.20, +0.54] |
| mapanything/ground_plane − mapanything/ego_or_ground / pedestrian | +1 [-3, +4] | -0.12 [-0.43, +0.19] |
| mapanything/ground_plane − mapanything/mono_depth.unidepth_v2 / car | -13 [-15, -10] | +0.87 [+0.70, +1.06] |
| mapanything/ground_plane − mapanything/mono_depth.unidepth_v2 / pedestrian | -2 [-6, +1] | +0.21 [-0.03, +0.42] |
| mapanything/ground_plane − mapanything/native / car | +24 [+20, +29] | -3.81 [-4.69, -2.88] |
| mapanything/ground_plane − mapanything/native / pedestrian | +21 [+15, +26] | -2.01 [-2.90, -1.28] |
| mapanything/ego_motion − mapanything/ego_or_ground / car | -9 [-13, -5] | -0.05 [-0.16, +0.07] |
| mapanything/ego_motion − mapanything/ego_or_ground / pedestrian | -8 [-14, -3] | +0.06 [-0.28, +0.38] |
| mapanything/ego_motion − mapanything/mono_depth.unidepth_v2 / car | -17 [-21, -13] | +0.44 [+0.32, +0.62] |
| mapanything/ego_motion − mapanything/mono_depth.unidepth_v2 / pedestrian | -11 [-17, -5] | +0.39 [+0.02, +0.74] |
| mapanything/ego_motion − mapanything/native / car | +20 [+14, +27] | -4.25 [-5.09, -3.28] |
| mapanything/ego_motion − mapanything/native / pedestrian | +12 [+5, +20] | -1.83 [-2.88, -0.97] |
| mapanything/ego_or_ground − mapanything/mono_depth.unidepth_v2 / car | -8 [-10, -6] | +0.49 [+0.38, +0.65] |
| mapanything/ego_or_ground − mapanything/mono_depth.unidepth_v2 / pedestrian | -3 [-5, -1] | +0.33 [+0.08, +0.60] |
| mapanything/ego_or_ground − mapanything/native / car | +29 [+24, +34] | -4.19 [-5.04, -3.20] |
| mapanything/ego_or_ground − mapanything/native / pedestrian | +20 [+14, +26] | -1.89 [-2.78, -1.11] |
| mapanything/mono_depth.unidepth_v2 − mapanything/native / car | +37 [+32, +42] | -4.69 [-5.63, -3.69] |
| mapanything/mono_depth.unidepth_v2 − mapanything/native / pedestrian | +23 [+17, +28] | -2.22 [-3.08, -1.50] |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything/lidar / 0–10 | 273 | 100% | 25% | 77% | 99% | 100% | 0.63 | +0.34 | 0.09 |
| mapanything/lidar / 10–20 | 1633 | 100% | 25% | 57% | 81% | 93% | 0.90 | -0.14 | 0.11 |
| mapanything/lidar / 20–30 | 2218 | 100% | 15% | 33% | 58% | 80% | 1.67 | -0.09 | 0.12 |
| mapanything/lidar / 30–50 | 3786 | 100% | 6% | 15% | 32% | 58% | 3.24 | -1.45 | 0.14 |
| mapanything/ground_plane / 0–10 | 273 | 100% | 40% | 84% | 99% | 100% | 0.60 | -0.03 | 0.09 |
| mapanything/ground_plane / 10–20 | 1633 | 100% | 18% | 43% | 75% | 91% | 1.17 | -0.64 | 0.11 |
| mapanything/ground_plane / 20–30 | 2218 | 100% | 9% | 21% | 44% | 73% | 2.28 | -1.20 | 0.11 |
| mapanything/ground_plane / 30–50 | 3786 | 100% | 5% | 12% | 23% | 45% | 4.43 | -3.26 | 0.13 |
| mapanything/ego_motion / 0–10 | 273 | 39% | 10% | 26% | 36% | 37% | 0.72 | +0.40 | 0.13 |
| mapanything/ego_motion / 10–20 | 1633 | 75% | 15% | 35% | 56% | 70% | 1.09 | +0.13 | 0.12 |
| mapanything/ego_motion / 20–30 | 2218 | 88% | 11% | 25% | 46% | 67% | 1.89 | -0.13 | 0.12 |
| mapanything/ego_motion / 30–50 | 3786 | 83% | 5% | 11% | 24% | 44% | 3.76 | -1.47 | 0.13 |
| mapanything/ego_or_ground / 0–10 | 273 | 100% | 37% | 79% | 97% | 99% | 0.62 | +0.14 | 0.09 |
| mapanything/ego_or_ground / 10–20 | 1633 | 100% | 19% | 42% | 73% | 90% | 1.21 | -0.23 | 0.11 |
| mapanything/ego_or_ground / 20–30 | 2218 | 100% | 12% | 27% | 50% | 74% | 2.01 | -0.23 | 0.12 |
| mapanything/ego_or_ground / 30–50 | 3786 | 100% | 5% | 13% | 27% | 51% | 3.94 | -1.91 | 0.13 |
| mapanything/mono_depth.unidepth_v2 / 0–10 | 273 | 100% | 30% | 74% | 100% | 100% | 0.66 | +0.39 | 0.09 |
| mapanything/mono_depth.unidepth_v2 / 10–20 | 1633 | 100% | 29% | 58% | 81% | 92% | 0.82 | -0.06 | 0.11 |
| mapanything/mono_depth.unidepth_v2 / 20–30 | 2218 | 100% | 14% | 32% | 58% | 80% | 1.64 | -0.07 | 0.12 |
| mapanything/mono_depth.unidepth_v2 / 30–50 | 3786 | 100% | 6% | 15% | 33% | 59% | 3.24 | -1.38 | 0.14 |
| mapanything/native / 0–10 | 273 | 100% | 17% | 37% | 81% | 100% | 1.34 | -1.32 | 0.08 |
| mapanything/native / 10–20 | 1633 | 100% | 6% | 15% | 31% | 69% | 3.02 | -2.85 | 0.09 |
| mapanything/native / 20–30 | 2218 | 100% | 4% | 8% | 19% | 37% | 5.37 | -5.05 | 0.09 |
| mapanything/native / 30–50 | 3786 | 100% | 2% | 4% | 9% | 19% | 9.79 | -9.55 | 0.11 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything/lidar / 0–40% | 1231 | 100% | 5% | 12% | 23% | 46% | 4.36 | -2.96 | 0.17 |
| mapanything/lidar / 40–60% | 892 | 100% | 9% | 20% | 42% | 65% | 2.56 | -1.01 | 0.22 |
| mapanything/lidar / 60–80% | 1166 | 100% | 14% | 31% | 53% | 75% | 1.79 | -0.29 | 0.18 |
| mapanything/lidar / 80–100% | 4621 | 100% | 16% | 38% | 61% | 80% | 1.44 | -0.14 | 0.10 |
| mapanything/ground_plane / 0–40% | 1231 | 100% | 4% | 10% | 19% | 37% | 5.30 | -4.37 | 0.16 |
| mapanything/ground_plane / 40–60% | 892 | 100% | 5% | 14% | 32% | 55% | 3.44 | -2.14 | 0.21 |
| mapanything/ground_plane / 60–80% | 1166 | 100% | 10% | 25% | 42% | 66% | 2.51 | -1.27 | 0.17 |
| mapanything/ground_plane / 80–100% | 4621 | 100% | 13% | 28% | 50% | 73% | 1.96 | -0.97 | 0.10 |
| mapanything/ego_motion / 0–40% | 1231 | 76% | 4% | 10% | 19% | 35% | 4.48 | -2.30 | 0.18 |
| mapanything/ego_motion / 40–60% | 892 | 88% | 5% | 14% | 32% | 56% | 2.98 | -0.90 | 0.20 |
| mapanything/ego_motion / 60–80% | 1166 | 85% | 7% | 21% | 40% | 60% | 2.17 | -0.40 | 0.17 |
| mapanything/ego_motion / 80–100% | 4621 | 80% | 11% | 24% | 42% | 60% | 1.88 | -0.08 | 0.10 |
| mapanything/ego_or_ground / 0–40% | 1231 | 100% | 5% | 11% | 22% | 42% | 4.79 | -3.39 | 0.17 |
| mapanything/ego_or_ground / 40–60% | 892 | 100% | 5% | 15% | 35% | 61% | 3.08 | -1.18 | 0.21 |
| mapanything/ego_or_ground / 60–80% | 1166 | 100% | 10% | 26% | 48% | 70% | 2.12 | -0.58 | 0.18 |
| mapanything/ego_or_ground / 80–100% | 4621 | 100% | 14% | 30% | 53% | 74% | 1.80 | -0.26 | 0.10 |
| mapanything/mono_depth.unidepth_v2 / 0–40% | 1231 | 100% | 6% | 11% | 23% | 47% | 4.26 | -2.98 | 0.17 |
| mapanything/mono_depth.unidepth_v2 / 40–60% | 892 | 100% | 7% | 20% | 42% | 66% | 2.48 | -0.90 | 0.22 |
| mapanything/mono_depth.unidepth_v2 / 60–80% | 1166 | 100% | 15% | 31% | 54% | 76% | 1.75 | -0.20 | 0.18 |
| mapanything/mono_depth.unidepth_v2 / 80–100% | 4621 | 100% | 18% | 38% | 62% | 81% | 1.43 | -0.07 | 0.10 |
| mapanything/native / 0–40% | 1231 | 100% | 1% | 3% | 9% | 21% | 8.26 | -7.90 | 0.14 |
| mapanything/native / 40–60% | 892 | 100% | 2% | 6% | 15% | 30% | 7.02 | -6.73 | 0.17 |
| mapanything/native / 60–80% | 1166 | 100% | 2% | 7% | 16% | 34% | 6.05 | -5.63 | 0.14 |
| mapanything/native / 80–100% | 4621 | 100% | 5% | 11% | 23% | 44% | 4.86 | -4.39 | 0.08 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything/lidar / car, static | 3468 | 100% | 12% | 32% | 54% | 76% | 1.78 | -0.90 | 0.25 |
| mapanything/lidar / car, moving | 2285 | 100% | 15% | 32% | 52% | 71% | 1.84 | -0.63 | 0.12 |
| mapanything/lidar / pedestrian, static | 822 | 100% | 16% | 30% | 54% | 77% | 1.70 | +0.92 | 0.06 |
| mapanything/lidar / pedestrian, moving | 1320 | 100% | 13% | 26% | 45% | 66% | 2.38 | +0.87 | 0.06 |
| mapanything/ground_plane / car, static | 3468 | 100% | 8% | 22% | 42% | 65% | 2.62 | -1.96 | 0.24 |
| mapanything/ground_plane / car, moving | 2285 | 100% | 9% | 21% | 41% | 63% | 2.65 | -1.55 | 0.11 |
| mapanything/ground_plane / pedestrian, static | 822 | 100% | 16% | 30% | 49% | 73% | 2.07 | +0.06 | 0.06 |
| mapanything/ground_plane / pedestrian, moving | 1320 | 100% | 12% | 26% | 42% | 63% | 2.56 | -0.02 | 0.06 |
| mapanything/ego_motion / car, static | 3468 | 80% | 8% | 20% | 38% | 57% | 2.16 | -0.96 | 0.26 |
| mapanything/ego_motion / car, moving | 2285 | 81% | 10% | 20% | 37% | 54% | 2.33 | -0.74 | 0.11 |
| mapanything/ego_motion / pedestrian, static | 822 | 81% | 11% | 23% | 42% | 60% | 1.93 | +1.35 | 0.06 |
| mapanything/ego_motion / pedestrian, moving | 1320 | 86% | 9% | 18% | 33% | 51% | 3.06 | +1.22 | 0.06 |
| mapanything/ego_or_ground / car, static | 3468 | 100% | 10% | 26% | 47% | 70% | 2.17 | -1.15 | 0.25 |
| mapanything/ego_or_ground / car, moving | 2285 | 100% | 11% | 24% | 44% | 66% | 2.41 | -1.00 | 0.12 |
| mapanything/ego_or_ground / pedestrian, static | 822 | 100% | 14% | 29% | 50% | 71% | 2.00 | +0.89 | 0.06 |
| mapanything/ego_or_ground / pedestrian, moving | 1320 | 100% | 12% | 24% | 41% | 61% | 2.86 | +0.88 | 0.06 |
| mapanything/mono_depth.unidepth_v2 / car, static | 3468 | 100% | 14% | 32% | 55% | 76% | 1.74 | -0.77 | 0.25 |
| mapanything/mono_depth.unidepth_v2 / car, moving | 2285 | 100% | 16% | 32% | 53% | 71% | 1.82 | -0.49 | 0.12 |
| mapanything/mono_depth.unidepth_v2 / pedestrian, static | 822 | 100% | 16% | 28% | 53% | 78% | 1.81 | +0.89 | 0.06 |
| mapanything/mono_depth.unidepth_v2 / pedestrian, moving | 1320 | 100% | 11% | 24% | 44% | 66% | 2.42 | +0.92 | 0.06 |
| mapanything/native / car, static | 3468 | 100% | 3% | 8% | 17% | 33% | 6.57 | -6.35 | 0.19 |
| mapanything/native / car, moving | 2285 | 100% | 3% | 8% | 17% | 34% | 6.27 | -5.59 | 0.09 |
| mapanything/native / pedestrian, static | 822 | 100% | 6% | 14% | 27% | 49% | 4.07 | -3.48 | 0.05 |
| mapanything/native / pedestrian, moving | 1320 | 100% | 5% | 9% | 22% | 45% | 4.66 | -3.85 | 0.05 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything/lidar / under 0.5 m/s | 1338 | 100% | 11% | 32% | 52% | 72% | 1.84 | -0.91 | 0.12 |
| mapanything/lidar / 0.5–5 m/s | 2076 | 100% | 15% | 33% | 54% | 75% | 1.72 | -0.03 | 0.12 |
| mapanything/lidar / 5 m/s and more | 4496 | 100% | 13% | 29% | 51% | 72% | 1.95 | -0.42 | 0.13 |
| mapanything/ground_plane / under 0.5 m/s | 1338 | 100% | 12% | 26% | 45% | 63% | 2.42 | -1.45 | 0.11 |
| mapanything/ground_plane / 0.5–5 m/s | 2076 | 100% | 11% | 26% | 46% | 68% | 2.31 | -0.89 | 0.11 |
| mapanything/ground_plane / 5 m/s and more | 4496 | 100% | 9% | 21% | 39% | 63% | 2.70 | -1.54 | 0.12 |
| mapanything/ego_motion / under 0.5 m/s | 1338 | 0% | 0% | 0% | 0% | 0% | – | – | – |
| mapanything/ego_motion / 0.5–5 m/s | 2076 | 93% | 11% | 25% | 42% | 62% | 2.40 | +0.33 | 0.12 |
| mapanything/ego_motion / 5 m/s and more | 4496 | 100% | 10% | 24% | 46% | 69% | 2.24 | -0.65 | 0.13 |
| mapanything/ego_or_ground / under 0.5 m/s | 1338 | 100% | 12% | 26% | 45% | 63% | 2.42 | -1.45 | 0.11 |
| mapanything/ego_or_ground / 0.5–5 m/s | 2076 | 100% | 12% | 26% | 45% | 66% | 2.43 | +0.20 | 0.12 |
| mapanything/ego_or_ground / 5 m/s and more | 4496 | 100% | 10% | 24% | 46% | 69% | 2.24 | -0.65 | 0.13 |
| mapanything/mono_depth.unidepth_v2 / under 0.5 m/s | 1338 | 100% | 15% | 33% | 53% | 73% | 1.77 | -0.74 | 0.12 |
| mapanything/mono_depth.unidepth_v2 / 0.5–5 m/s | 2076 | 100% | 15% | 32% | 54% | 75% | 1.77 | +0.03 | 0.12 |
| mapanything/mono_depth.unidepth_v2 / 5 m/s and more | 4496 | 100% | 13% | 29% | 51% | 72% | 1.93 | -0.35 | 0.13 |
| mapanything/native / under 0.5 m/s | 1338 | 100% | 3% | 11% | 24% | 46% | 4.57 | -4.30 | 0.09 |
| mapanything/native / 0.5–5 m/s | 2076 | 100% | 5% | 11% | 24% | 45% | 4.56 | -4.22 | 0.09 |
| mapanything/native / 5 m/s and more | 4496 | 100% | 3% | 7% | 15% | 31% | 6.72 | -6.25 | 0.10 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything/lidar / none | 749 | 100% | 10% | 26% | 48% | 75% | 2.08 | -0.89 | 0.30 |
| mapanything/lidar / up to 2% | 3149 | 100% | 14% | 29% | 50% | 73% | 1.97 | -0.35 | 0.11 |
| mapanything/lidar / over 2% | 4012 | 100% | 14% | 33% | 54% | 72% | 1.76 | -0.40 | 0.12 |
| mapanything/ground_plane / none | 749 | 100% | 5% | 17% | 37% | 61% | 3.00 | -2.16 | 0.29 |
| mapanything/ground_plane / up to 2% | 3149 | 100% | 9% | 21% | 40% | 65% | 2.71 | -1.43 | 0.11 |
| mapanything/ground_plane / over 2% | 4012 | 100% | 11% | 25% | 45% | 65% | 2.35 | -1.21 | 0.11 |
| mapanything/ego_motion / none | 749 | 82% | 7% | 19% | 37% | 59% | 2.19 | -0.48 | 0.35 |
| mapanything/ego_motion / up to 2% | 3149 | 87% | 9% | 20% | 37% | 58% | 2.48 | -0.30 | 0.12 |
| mapanything/ego_motion / over 2% | 4012 | 77% | 9% | 21% | 37% | 52% | 2.15 | -0.39 | 0.11 |
| mapanything/ego_or_ground / none | 749 | 100% | 7% | 22% | 44% | 68% | 2.43 | -1.01 | 0.30 |
| mapanything/ego_or_ground / up to 2% | 3149 | 100% | 11% | 24% | 43% | 67% | 2.51 | -0.52 | 0.11 |
| mapanything/ego_or_ground / over 2% | 4012 | 100% | 12% | 27% | 48% | 67% | 2.15 | -0.61 | 0.12 |
| mapanything/mono_depth.unidepth_v2 / none | 749 | 100% | 11% | 25% | 46% | 74% | 2.16 | -0.91 | 0.31 |
| mapanything/mono_depth.unidepth_v2 / up to 2% | 3149 | 100% | 14% | 29% | 52% | 73% | 1.90 | -0.21 | 0.11 |
| mapanything/mono_depth.unidepth_v2 / over 2% | 4012 | 100% | 15% | 32% | 54% | 73% | 1.77 | -0.32 | 0.12 |
| mapanything/native / none | 749 | 100% | 2% | 8% | 18% | 34% | 6.14 | -6.00 | 0.25 |
| mapanything/native / up to 2% | 3149 | 100% | 3% | 8% | 16% | 32% | 6.70 | -6.31 | 0.09 |
| mapanything/native / over 2% | 4012 | 100% | 4% | 10% | 21% | 41% | 5.05 | -4.58 | 0.09 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything/lidar / day | 7402 | 100% | 13% | 31% | 52% | 73% | 1.88 | -0.41 | 0.12 |
| mapanything/lidar / night | 508 | 100% | 17% | 33% | 54% | 65% | 1.69 | -0.43 | 0.14 |
| mapanything/ground_plane / day | 7402 | 100% | 10% | 23% | 42% | 65% | 2.57 | -1.42 | 0.12 |
| mapanything/ground_plane / night | 508 | 100% | 13% | 29% | 48% | 62% | 2.23 | -0.48 | 0.14 |
| mapanything/ego_motion / day | 7402 | 81% | 9% | 20% | 37% | 56% | 2.27 | -0.33 | 0.12 |
| mapanything/ego_motion / night | 508 | 80% | 9% | 19% | 37% | 52% | 2.31 | -0.76 | 0.14 |
| mapanything/ego_or_ground / day | 7402 | 100% | 11% | 25% | 46% | 68% | 2.29 | -0.59 | 0.12 |
| mapanything/ego_or_ground / night | 508 | 100% | 11% | 23% | 45% | 60% | 2.57 | -0.76 | 0.13 |
| mapanything/mono_depth.unidepth_v2 / day | 7402 | 100% | 14% | 30% | 52% | 74% | 1.86 | -0.36 | 0.12 |
| mapanything/mono_depth.unidepth_v2 / night | 508 | 100% | 18% | 34% | 51% | 62% | 1.89 | -0.01 | 0.14 |
| mapanything/native / day | 7402 | 100% | 4% | 9% | 19% | 37% | 5.85 | -5.43 | 0.10 |
| mapanything/native / night | 508 | 100% | 1% | 3% | 11% | 40% | 4.59 | -4.22 | 0.10 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything/lidar / day_clear | 6102 | 100% | 13% | 32% | 53% | 74% | 1.84 | -0.28 | 0.11 |
| mapanything/lidar / night | 508 | 100% | 17% | 33% | 54% | 65% | 1.69 | -0.43 | 0.14 |
| mapanything/lidar / rain | 1300 | 100% | 11% | 26% | 48% | 70% | 2.13 | -1.08 | 0.18 |
| mapanything/ground_plane / day_clear | 6102 | 100% | 11% | 24% | 43% | 65% | 2.48 | -1.32 | 0.11 |
| mapanything/ground_plane / night | 508 | 100% | 13% | 29% | 48% | 62% | 2.23 | -0.48 | 0.14 |
| mapanything/ground_plane / rain | 1300 | 100% | 6% | 18% | 37% | 61% | 2.95 | -2.02 | 0.17 |
| mapanything/ego_motion / day_clear | 6102 | 78% | 9% | 21% | 37% | 54% | 2.17 | -0.07 | 0.11 |
| mapanything/ego_motion / night | 508 | 80% | 9% | 19% | 37% | 52% | 2.31 | -0.76 | 0.14 |
| mapanything/ego_motion / rain | 1300 | 97% | 8% | 19% | 39% | 62% | 2.72 | -1.49 | 0.18 |
| mapanything/ego_or_ground / day_clear | 6102 | 100% | 12% | 26% | 47% | 68% | 2.21 | -0.42 | 0.11 |
| mapanything/ego_or_ground / night | 508 | 100% | 11% | 23% | 45% | 60% | 2.57 | -0.76 | 0.13 |
| mapanything/ego_or_ground / rain | 1300 | 100% | 8% | 20% | 40% | 64% | 2.69 | -1.45 | 0.18 |
| mapanything/mono_depth.unidepth_v2 / day_clear | 6102 | 100% | 15% | 31% | 53% | 74% | 1.83 | -0.30 | 0.11 |
| mapanything/mono_depth.unidepth_v2 / night | 508 | 100% | 18% | 34% | 51% | 62% | 1.89 | -0.01 | 0.14 |
| mapanything/mono_depth.unidepth_v2 / rain | 1300 | 100% | 11% | 28% | 51% | 72% | 1.97 | -0.71 | 0.18 |
| mapanything/native / day_clear | 6102 | 100% | 5% | 11% | 23% | 42% | 5.04 | -4.48 | 0.09 |
| mapanything/native / night | 508 | 100% | 1% | 3% | 11% | 40% | 4.59 | -4.22 | 0.10 |
| mapanything/native / rain | 1300 | 100% | 0% | 1% | 4% | 11% | 9.79 | -9.62 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `mapanything/ego_motion`, `mapanything/ego_or_ground`; LiDAR-free: `mapanything/ground_plane`, `mapanything/mono_depth.unidepth_v2`, `mapanything/native`; LiDAR: `mapanything/lidar`.

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| mapanything/lidar / boston-seaport | 4564 | 100% | 12% | 30% | 52% | 72% | 1.88 | -0.62 | 0.15 |
| mapanything/lidar / singapore-hollandvillage | 508 | 100% | 17% | 33% | 54% | 65% | 1.69 | -0.43 | 0.14 |
| mapanything/lidar / singapore-onenorth | 1768 | 100% | 14% | 30% | 51% | 76% | 1.95 | -0.03 | 0.09 |
| mapanything/lidar / singapore-queenstown | 1070 | 100% | 15% | 34% | 54% | 73% | 1.76 | -0.16 | 0.11 |
| mapanything/ground_plane / boston-seaport | 4564 | 100% | 9% | 21% | 39% | 63% | 2.76 | -1.74 | 0.14 |
| mapanything/ground_plane / singapore-hollandvillage | 508 | 100% | 13% | 29% | 48% | 62% | 2.23 | -0.48 | 0.14 |
| mapanything/ground_plane / singapore-onenorth | 1768 | 100% | 12% | 26% | 46% | 69% | 2.31 | -0.79 | 0.08 |
| mapanything/ground_plane / singapore-queenstown | 1070 | 100% | 9% | 24% | 45% | 66% | 2.30 | -1.10 | 0.11 |
| mapanything/ego_motion / boston-seaport | 4564 | 81% | 8% | 19% | 35% | 54% | 2.46 | -0.73 | 0.15 |
| mapanything/ego_motion / singapore-hollandvillage | 508 | 80% | 9% | 19% | 37% | 52% | 2.31 | -0.76 | 0.14 |
| mapanything/ego_motion / singapore-onenorth | 1768 | 84% | 10% | 22% | 39% | 59% | 2.17 | +0.44 | 0.09 |
| mapanything/ego_motion / singapore-queenstown | 1070 | 78% | 10% | 22% | 41% | 58% | 1.90 | +0.14 | 0.10 |
| mapanything/ego_or_ground / boston-seaport | 4564 | 100% | 11% | 24% | 44% | 66% | 2.43 | -0.91 | 0.15 |
| mapanything/ego_or_ground / singapore-hollandvillage | 508 | 100% | 11% | 23% | 45% | 60% | 2.57 | -0.76 | 0.13 |
| mapanything/ego_or_ground / singapore-onenorth | 1768 | 100% | 12% | 26% | 46% | 69% | 2.25 | +0.06 | 0.09 |
| mapanything/ego_or_ground / singapore-queenstown | 1070 | 100% | 12% | 29% | 51% | 71% | 1.93 | -0.39 | 0.11 |
| mapanything/mono_depth.unidepth_v2 / boston-seaport | 4564 | 100% | 13% | 31% | 53% | 73% | 1.84 | -0.55 | 0.15 |
| mapanything/mono_depth.unidepth_v2 / singapore-hollandvillage | 508 | 100% | 18% | 34% | 51% | 62% | 1.89 | -0.01 | 0.14 |
| mapanything/mono_depth.unidepth_v2 / singapore-onenorth | 1768 | 100% | 14% | 28% | 51% | 76% | 1.93 | +0.16 | 0.09 |
| mapanything/mono_depth.unidepth_v2 / singapore-queenstown | 1070 | 100% | 16% | 32% | 53% | 74% | 1.85 | -0.25 | 0.11 |
| mapanything/native / boston-seaport | 4564 | 100% | 2% | 5% | 11% | 26% | 7.60 | -7.34 | 0.11 |
| mapanything/native / singapore-hollandvillage | 508 | 100% | 1% | 3% | 11% | 40% | 4.59 | -4.22 | 0.10 |
| mapanything/native / singapore-onenorth | 1768 | 100% | 6% | 14% | 30% | 52% | 3.66 | -3.20 | 0.07 |
| mapanything/native / singapore-queenstown | 1070 | 100% | 10% | 21% | 37% | 58% | 3.18 | -2.02 | 0.11 |
