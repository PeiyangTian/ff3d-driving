<!-- s5-reporting-set -->
**Set:** val; FULL: 2887 / 2887 clips, 150 / 150 scenes.

S5 official val reporting, FULL cohort: 2887/2887 clips, 150/150 scenes. Code `3bcc7caa8c17454dbb6f008763ee72ffe094022e`; seed 0. Clip SHA256 `c1afa19643e55501f763bf055d861a07e4b599a8735f27f12e9b89618ddcbeed`. Weights `$ROOT/cs543/root/weights/s5_omega_reproduce/vggt_omega_1b_416_reproduce.pt`, SHA256 `e900833330eb0e570e10543e6108d0dd704fa7c8dbc32738a645987875298896`. Auditable command/dependency record: `$ROOT/cs543/runs/s5/progressive_batches/val_vggt_omega_2887_20261211T214507_cpu/evaluation/run.json`.

# Localization, masks = oracle_gt, 2887 clips from 150 scenes

`lifted`: share of scored ground-truth objects with a matched 3D centre (within 4 m when masks come from the detector). R@t: share within t metres in the ground plane. Error statistics are over those objects only. Radial < 0 means nearer to the camera than the box centre.

## Surface median (`center`)

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_omega/lidar / car | 5767 | 100% | 4% | 14% | 44% | 70% | 2.27 | -2.14 | 0.17 |
| vggt_omega/lidar / pedestrian | 2143 | 100% | 20% | 38% | 58% | 79% | 1.50 | -0.07 | 0.05 |
| vggt_omega/ground_plane / car | 5767 | 100% | 1% | 4% | 16% | 49% | 4.09 | -4.01 | 0.16 |
| vggt_omega/ground_plane / pedestrian | 2143 | 100% | 16% | 29% | 46% | 69% | 2.25 | -1.66 | 0.05 |
| vggt_omega/ego_motion / car | 5767 | 80% | 5% | 15% | 39% | 60% | 2.07 | -1.91 | 0.18 |
| vggt_omega/ego_motion / pedestrian | 2143 | 84% | 15% | 28% | 46% | 65% | 1.74 | -0.16 | 0.05 |
| vggt_omega/ego_or_ground / car | 5767 | 100% | 5% | 16% | 42% | 69% | 2.35 | -2.20 | 0.17 |
| vggt_omega/ego_or_ground / pedestrian | 2143 | 100% | 19% | 34% | 54% | 76% | 1.75 | -0.35 | 0.05 |
| vggt_omega/mono_depth.unidepth_v2 / car | 5767 | 100% | 6% | 18% | 47% | 71% | 2.14 | -1.99 | 0.18 |
| vggt_omega/mono_depth.unidepth_v2 / pedestrian | 2143 | 100% | 19% | 36% | 57% | 78% | 1.57 | -0.06 | 0.05 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| vggt_omega/lidar / car | 14% [12%, 16%] | 44% [40%, 47%] | 70% [66%, 73%] | 2.27 [2.11, 2.46] |
| vggt_omega/lidar / pedestrian | 38% [33%, 43%] | 58% [54%, 63%] | 79% [76%, 82%] | 1.50 [1.28, 1.78] |
| vggt_omega/ground_plane / car | 4% [3%, 5%] | 16% [14%, 19%] | 49% [45%, 53%] | 4.09 [3.75, 4.45] |
| vggt_omega/ground_plane / pedestrian | 29% [24%, 34%] | 46% [41%, 51%] | 69% [64%, 74%] | 2.25 [1.92, 2.64] |
| vggt_omega/ego_motion / car | 15% [13%, 17%] | 39% [34%, 43%] | 60% [53%, 66%] | 2.07 [1.96, 2.19] |
| vggt_omega/ego_motion / pedestrian | 28% [23%, 32%] | 46% [40%, 52%] | 65% [57%, 72%] | 1.74 [1.54, 1.99] |
| vggt_omega/ego_or_ground / car | 16% [13%, 18%] | 42% [39%, 46%] | 69% [64%, 73%] | 2.35 [2.17, 2.59] |
| vggt_omega/ego_or_ground / pedestrian | 34% [29%, 38%] | 54% [50%, 59%] | 76% [73%, 80%] | 1.75 [1.51, 2.01] |
| vggt_omega/mono_depth.unidepth_v2 / car | 18% [16%, 20%] | 47% [43%, 50%] | 71% [68%, 75%] | 2.14 [2.00, 2.33] |
| vggt_omega/mono_depth.unidepth_v2 / pedestrian | 36% [32%, 41%] | 57% [53%, 62%] | 78% [75%, 81%] | 1.57 [1.35, 1.81] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| vggt_omega/lidar − vggt_omega/ground_plane / car | +27 [+24, +30] | -1.82 [-2.05, -1.60] |
| vggt_omega/lidar − vggt_omega/ground_plane / pedestrian | +12 [+8, +16] | -0.75 [-1.00, -0.50] |
| vggt_omega/lidar − vggt_omega/ego_motion / car | +5 [+0, +9] | +0.20 [+0.05, +0.37] |
| vggt_omega/lidar − vggt_omega/ego_motion / pedestrian | +12 [+7, +19] | -0.24 [-0.43, -0.06] |
| vggt_omega/lidar − vggt_omega/ego_or_ground / car | +1 [-3, +5] | -0.08 [-0.23, +0.09] |
| vggt_omega/lidar − vggt_omega/ego_or_ground / pedestrian | +4 [+2, +6] | -0.25 [-0.36, -0.12] |
| vggt_omega/lidar − vggt_omega/mono_depth.unidepth_v2 / car | -3 [-5, -1] | +0.13 [+0.03, +0.23] |
| vggt_omega/lidar − vggt_omega/mono_depth.unidepth_v2 / pedestrian | +1 [-1, +3] | -0.07 [-0.18, +0.08] |
| vggt_omega/ground_plane − vggt_omega/ego_motion / car | -23 [-28, -17] | +2.03 [+1.71, +2.37] |
| vggt_omega/ground_plane − vggt_omega/ego_motion / pedestrian | -0 [-7, +8] | +0.52 [+0.18, +0.84] |
| vggt_omega/ground_plane − vggt_omega/ego_or_ground / car | -26 [-30, -22] | +1.74 [+1.44, +2.08] |
| vggt_omega/ground_plane − vggt_omega/ego_or_ground / pedestrian | -8 [-12, -5] | +0.50 [+0.27, +0.76] |
| vggt_omega/ground_plane − vggt_omega/mono_depth.unidepth_v2 / car | -30 [-33, -27] | +1.95 [+1.73, +2.18] |
| vggt_omega/ground_plane − vggt_omega/mono_depth.unidepth_v2 / pedestrian | -11 [-15, -7] | +0.68 [+0.40, +0.99] |
| vggt_omega/ego_motion − vggt_omega/ego_or_ground / car | -4 [-6, -2] | -0.29 [-0.46, -0.14] |
| vggt_omega/ego_motion − vggt_omega/ego_or_ground / pedestrian | -8 [-14, -3] | -0.01 [-0.17, +0.17] |
| vggt_omega/ego_motion − vggt_omega/mono_depth.unidepth_v2 / car | -8 [-12, -3] | -0.08 [-0.25, +0.07] |
| vggt_omega/ego_motion − vggt_omega/mono_depth.unidepth_v2 / pedestrian | -11 [-18, -5] | +0.16 [-0.00, +0.36] |
| vggt_omega/ego_or_ground − vggt_omega/mono_depth.unidepth_v2 / car | -4 [-7, -0] | +0.21 [+0.03, +0.36] |
| vggt_omega/ego_or_ground − vggt_omega/mono_depth.unidepth_v2 / pedestrian | -3 [-6, -0] | +0.18 [+0.03, +0.34] |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_omega/lidar / 0–10 | 273 | 100% | 19% | 57% | 97% | 100% | 0.92 | -0.56 | 0.08 |
| vggt_omega/lidar / 10–20 | 1633 | 100% | 12% | 29% | 77% | 95% | 1.49 | -1.32 | 0.11 |
| vggt_omega/lidar / 20–30 | 2218 | 100% | 9% | 23% | 55% | 86% | 1.86 | -1.53 | 0.11 |
| vggt_omega/lidar / 30–50 | 3786 | 100% | 6% | 12% | 27% | 52% | 3.76 | -3.39 | 0.12 |
| vggt_omega/ground_plane / 0–10 | 273 | 100% | 25% | 39% | 88% | 100% | 1.24 | -1.14 | 0.07 |
| vggt_omega/ground_plane / 10–20 | 1633 | 100% | 9% | 19% | 43% | 93% | 2.19 | -2.13 | 0.10 |
| vggt_omega/ground_plane / 20–30 | 2218 | 100% | 5% | 11% | 25% | 66% | 3.21 | -3.09 | 0.10 |
| vggt_omega/ground_plane / 30–50 | 3786 | 100% | 2% | 5% | 11% | 28% | 6.13 | -6.02 | 0.11 |
| vggt_omega/ego_motion / 0–10 | 273 | 39% | 8% | 22% | 37% | 39% | 0.86 | -0.47 | 0.14 |
| vggt_omega/ego_motion / 10–20 | 1633 | 75% | 11% | 26% | 59% | 73% | 1.33 | -1.10 | 0.11 |
| vggt_omega/ego_motion / 20–30 | 2218 | 88% | 9% | 23% | 52% | 77% | 1.71 | -1.32 | 0.10 |
| vggt_omega/ego_motion / 30–50 | 3786 | 83% | 5% | 12% | 27% | 49% | 3.23 | -2.83 | 0.12 |
| vggt_omega/ego_or_ground / 0–10 | 273 | 100% | 21% | 44% | 91% | 100% | 1.12 | -0.94 | 0.07 |
| vggt_omega/ego_or_ground / 10–20 | 1633 | 100% | 13% | 29% | 67% | 95% | 1.53 | -1.34 | 0.10 |
| vggt_omega/ego_or_ground / 20–30 | 2218 | 100% | 9% | 24% | 54% | 82% | 1.84 | -1.46 | 0.10 |
| vggt_omega/ego_or_ground / 30–50 | 3786 | 100% | 6% | 13% | 28% | 52% | 3.80 | -3.33 | 0.12 |
| vggt_omega/mono_depth.unidepth_v2 / 0–10 | 273 | 100% | 23% | 60% | 98% | 100% | 0.92 | -0.45 | 0.08 |
| vggt_omega/mono_depth.unidepth_v2 / 10–20 | 1633 | 100% | 14% | 33% | 80% | 95% | 1.33 | -1.11 | 0.11 |
| vggt_omega/mono_depth.unidepth_v2 / 20–30 | 2218 | 100% | 11% | 27% | 56% | 85% | 1.78 | -1.37 | 0.11 |
| vggt_omega/mono_depth.unidepth_v2 / 30–50 | 3786 | 100% | 6% | 13% | 29% | 55% | 3.55 | -3.12 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_omega/lidar / 0–40% | 1231 | 100% | 5% | 10% | 23% | 42% | 4.80 | -4.56 | 0.15 |
| vggt_omega/lidar / 40–60% | 892 | 100% | 6% | 15% | 33% | 60% | 3.10 | -2.82 | 0.19 |
| vggt_omega/lidar / 60–80% | 1166 | 100% | 8% | 21% | 46% | 70% | 2.17 | -1.96 | 0.17 |
| vggt_omega/lidar / 80–100% | 4621 | 100% | 10% | 24% | 57% | 83% | 1.78 | -1.54 | 0.09 |
| vggt_omega/ground_plane / 0–40% | 1231 | 100% | 3% | 7% | 14% | 29% | 6.81 | -6.64 | 0.14 |
| vggt_omega/ground_plane / 40–60% | 892 | 100% | 2% | 6% | 16% | 39% | 4.90 | -4.77 | 0.18 |
| vggt_omega/ground_plane / 60–80% | 1166 | 100% | 4% | 8% | 21% | 50% | 3.96 | -3.81 | 0.16 |
| vggt_omega/ground_plane / 80–100% | 4621 | 100% | 7% | 13% | 29% | 65% | 2.93 | -2.79 | 0.08 |
| vggt_omega/ego_motion / 0–40% | 1231 | 76% | 3% | 8% | 19% | 36% | 4.44 | -3.98 | 0.16 |
| vggt_omega/ego_motion / 40–60% | 892 | 88% | 5% | 14% | 33% | 55% | 2.81 | -2.39 | 0.18 |
| vggt_omega/ego_motion / 60–80% | 1166 | 85% | 7% | 19% | 42% | 65% | 2.01 | -1.72 | 0.16 |
| vggt_omega/ego_motion / 80–100% | 4621 | 80% | 9% | 22% | 47% | 68% | 1.68 | -1.27 | 0.09 |
| vggt_omega/ego_or_ground / 0–40% | 1231 | 100% | 5% | 11% | 24% | 43% | 5.02 | -4.70 | 0.15 |
| vggt_omega/ego_or_ground / 40–60% | 892 | 100% | 5% | 15% | 34% | 58% | 3.18 | -2.77 | 0.19 |
| vggt_omega/ego_or_ground / 60–80% | 1166 | 100% | 7% | 21% | 46% | 71% | 2.15 | -1.93 | 0.17 |
| vggt_omega/ego_or_ground / 80–100% | 4621 | 100% | 11% | 24% | 54% | 81% | 1.87 | -1.51 | 0.09 |
| vggt_omega/mono_depth.unidepth_v2 / 0–40% | 1231 | 100% | 5% | 11% | 23% | 43% | 4.76 | -4.43 | 0.15 |
| vggt_omega/mono_depth.unidepth_v2 / 40–60% | 892 | 100% | 7% | 16% | 35% | 62% | 2.87 | -2.64 | 0.19 |
| vggt_omega/mono_depth.unidepth_v2 / 60–80% | 1166 | 100% | 10% | 23% | 49% | 73% | 2.03 | -1.80 | 0.17 |
| vggt_omega/mono_depth.unidepth_v2 / 80–100% | 4621 | 100% | 12% | 27% | 60% | 84% | 1.66 | -1.36 | 0.09 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_omega/lidar / car, static | 3468 | 100% | 4% | 13% | 43% | 68% | 2.33 | -2.18 | 0.23 |
| vggt_omega/lidar / car, moving | 2285 | 100% | 5% | 15% | 45% | 72% | 2.18 | -2.07 | 0.11 |
| vggt_omega/lidar / pedestrian, static | 822 | 100% | 27% | 48% | 68% | 84% | 1.08 | -0.14 | 0.05 |
| vggt_omega/lidar / pedestrian, moving | 1320 | 100% | 15% | 32% | 53% | 76% | 1.85 | +0.04 | 0.05 |
| vggt_omega/ground_plane / car, static | 3468 | 100% | 1% | 4% | 15% | 48% | 4.17 | -4.11 | 0.22 |
| vggt_omega/ground_plane / car, moving | 2285 | 100% | 2% | 5% | 18% | 51% | 3.92 | -3.84 | 0.10 |
| vggt_omega/ground_plane / pedestrian, static | 822 | 100% | 18% | 33% | 53% | 75% | 1.84 | -1.50 | 0.05 |
| vggt_omega/ground_plane / pedestrian, moving | 1320 | 100% | 14% | 26% | 42% | 66% | 2.57 | -1.81 | 0.05 |
| vggt_omega/ego_motion / car, static | 3468 | 80% | 4% | 15% | 39% | 58% | 2.06 | -1.91 | 0.25 |
| vggt_omega/ego_motion / car, moving | 2285 | 81% | 6% | 15% | 39% | 62% | 2.07 | -1.90 | 0.10 |
| vggt_omega/ego_motion / pedestrian, static | 822 | 81% | 19% | 34% | 53% | 70% | 1.22 | -0.25 | 0.05 |
| vggt_omega/ego_motion / pedestrian, moving | 1320 | 86% | 13% | 24% | 42% | 62% | 2.10 | -0.07 | 0.05 |
| vggt_omega/ego_or_ground / car, static | 3468 | 100% | 4% | 16% | 43% | 69% | 2.33 | -2.20 | 0.23 |
| vggt_omega/ego_or_ground / car, moving | 2285 | 100% | 6% | 16% | 41% | 69% | 2.39 | -2.19 | 0.11 |
| vggt_omega/ego_or_ground / pedestrian, static | 822 | 100% | 22% | 40% | 63% | 82% | 1.31 | -0.55 | 0.05 |
| vggt_omega/ego_or_ground / pedestrian, moving | 1320 | 100% | 17% | 29% | 49% | 73% | 2.07 | -0.20 | 0.05 |
| vggt_omega/mono_depth.unidepth_v2 / car, static | 3468 | 100% | 6% | 18% | 46% | 70% | 2.17 | -2.00 | 0.24 |
| vggt_omega/mono_depth.unidepth_v2 / car, moving | 2285 | 100% | 7% | 18% | 48% | 73% | 2.10 | -1.94 | 0.11 |
| vggt_omega/mono_depth.unidepth_v2 / pedestrian, static | 822 | 100% | 26% | 47% | 68% | 83% | 1.09 | -0.11 | 0.05 |
| vggt_omega/mono_depth.unidepth_v2 / pedestrian, moving | 1320 | 100% | 14% | 29% | 51% | 75% | 1.93 | +0.02 | 0.05 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_omega/lidar / under 0.5 m/s | 1338 | 100% | 7% | 19% | 44% | 63% | 2.30 | -1.98 | 0.11 |
| vggt_omega/lidar / 0.5–5 m/s | 2076 | 100% | 11% | 25% | 53% | 74% | 1.88 | -1.58 | 0.11 |
| vggt_omega/lidar / 5 m/s and more | 4496 | 100% | 8% | 18% | 46% | 74% | 2.16 | -1.88 | 0.12 |
| vggt_omega/ground_plane / under 0.5 m/s | 1338 | 100% | 6% | 12% | 27% | 51% | 3.88 | -3.51 | 0.10 |
| vggt_omega/ground_plane / 0.5–5 m/s | 2076 | 100% | 7% | 13% | 28% | 58% | 3.27 | -3.07 | 0.10 |
| vggt_omega/ground_plane / 5 m/s and more | 4496 | 100% | 4% | 9% | 22% | 54% | 3.70 | -3.58 | 0.11 |
| vggt_omega/ego_motion / under 0.5 m/s | 1338 | 0% | 0% | 0% | 0% | 0% | – | – | – |
| vggt_omega/ego_motion / 0.5–5 m/s | 2076 | 93% | 10% | 23% | 48% | 69% | 1.91 | -1.47 | 0.11 |
| vggt_omega/ego_motion / 5 m/s and more | 4496 | 100% | 9% | 21% | 49% | 76% | 2.03 | -1.68 | 0.12 |
| vggt_omega/ego_or_ground / under 0.5 m/s | 1338 | 100% | 6% | 12% | 27% | 51% | 3.88 | -3.51 | 0.10 |
| vggt_omega/ego_or_ground / 0.5–5 m/s | 2076 | 100% | 10% | 24% | 50% | 73% | 2.01 | -1.55 | 0.11 |
| vggt_omega/ego_or_ground / 5 m/s and more | 4496 | 100% | 9% | 21% | 49% | 76% | 2.03 | -1.68 | 0.12 |
| vggt_omega/mono_depth.unidepth_v2 / under 0.5 m/s | 1338 | 100% | 8% | 20% | 46% | 63% | 2.17 | -1.89 | 0.11 |
| vggt_omega/mono_depth.unidepth_v2 / 0.5–5 m/s | 2076 | 100% | 13% | 27% | 53% | 74% | 1.82 | -1.42 | 0.11 |
| vggt_omega/mono_depth.unidepth_v2 / 5 m/s and more | 4496 | 100% | 9% | 21% | 49% | 76% | 2.04 | -1.71 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_omega/lidar / none | 749 | 100% | 7% | 16% | 43% | 67% | 2.34 | -2.08 | 0.29 |
| vggt_omega/lidar / up to 2% | 3149 | 100% | 9% | 20% | 47% | 73% | 2.14 | -1.81 | 0.10 |
| vggt_omega/lidar / over 2% | 4012 | 100% | 9% | 21% | 49% | 72% | 2.04 | -1.78 | 0.11 |
| vggt_omega/ground_plane / none | 749 | 100% | 3% | 7% | 20% | 48% | 4.16 | -3.97 | 0.27 |
| vggt_omega/ground_plane / up to 2% | 3149 | 100% | 4% | 9% | 21% | 54% | 3.70 | -3.58 | 0.09 |
| vggt_omega/ground_plane / over 2% | 4012 | 100% | 6% | 13% | 27% | 56% | 3.40 | -3.24 | 0.10 |
| vggt_omega/ego_motion / none | 749 | 82% | 4% | 14% | 36% | 55% | 2.33 | -2.05 | 0.33 |
| vggt_omega/ego_motion / up to 2% | 3149 | 87% | 8% | 20% | 44% | 67% | 1.98 | -1.61 | 0.11 |
| vggt_omega/ego_motion / over 2% | 4012 | 77% | 8% | 18% | 39% | 58% | 1.95 | -1.57 | 0.10 |
| vggt_omega/ego_or_ground / none | 749 | 100% | 5% | 16% | 42% | 66% | 2.42 | -2.10 | 0.29 |
| vggt_omega/ego_or_ground / up to 2% | 3149 | 100% | 9% | 21% | 47% | 73% | 2.17 | -1.79 | 0.10 |
| vggt_omega/ego_or_ground / over 2% | 4012 | 100% | 9% | 21% | 46% | 70% | 2.21 | -1.89 | 0.10 |
| vggt_omega/mono_depth.unidepth_v2 / none | 749 | 100% | 8% | 20% | 44% | 69% | 2.28 | -1.98 | 0.29 |
| vggt_omega/mono_depth.unidepth_v2 / up to 2% | 3149 | 100% | 10% | 24% | 50% | 74% | 2.00 | -1.61 | 0.10 |
| vggt_omega/mono_depth.unidepth_v2 / over 2% | 4012 | 100% | 10% | 22% | 50% | 73% | 2.00 | -1.68 | 0.11 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_omega/lidar / day | 7402 | 100% | 9% | 21% | 47% | 73% | 2.11 | -1.80 | 0.11 |
| vggt_omega/lidar / night | 508 | 100% | 4% | 10% | 48% | 67% | 2.04 | -1.93 | 0.11 |
| vggt_omega/ground_plane / day | 7402 | 100% | 5% | 11% | 24% | 54% | 3.66 | -3.52 | 0.10 |
| vggt_omega/ground_plane / night | 508 | 100% | 2% | 5% | 29% | 62% | 2.78 | -2.59 | 0.10 |
| vggt_omega/ego_motion / day | 7402 | 81% | 8% | 19% | 41% | 62% | 1.96 | -1.56 | 0.11 |
| vggt_omega/ego_motion / night | 508 | 80% | 3% | 8% | 32% | 54% | 2.25 | -2.13 | 0.13 |
| vggt_omega/ego_or_ground / day | 7402 | 100% | 9% | 21% | 46% | 71% | 2.20 | -1.82 | 0.11 |
| vggt_omega/ego_or_ground / night | 508 | 100% | 3% | 8% | 40% | 64% | 2.31 | -2.18 | 0.11 |
| vggt_omega/mono_depth.unidepth_v2 / day | 7402 | 100% | 10% | 23% | 49% | 73% | 2.05 | -1.69 | 0.11 |
| vggt_omega/mono_depth.unidepth_v2 / night | 508 | 100% | 7% | 21% | 58% | 70% | 1.68 | -1.55 | 0.11 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_omega/lidar / day_clear | 6102 | 100% | 10% | 23% | 49% | 73% | 2.03 | -1.70 | 0.10 |
| vggt_omega/lidar / night | 508 | 100% | 4% | 10% | 48% | 67% | 2.04 | -1.93 | 0.11 |
| vggt_omega/lidar / rain | 1300 | 100% | 5% | 14% | 40% | 70% | 2.42 | -2.31 | 0.17 |
| vggt_omega/ground_plane / day_clear | 6102 | 100% | 6% | 13% | 26% | 55% | 3.58 | -3.43 | 0.10 |
| vggt_omega/ground_plane / night | 508 | 100% | 2% | 5% | 29% | 62% | 2.78 | -2.59 | 0.10 |
| vggt_omega/ground_plane / rain | 1300 | 100% | 2% | 4% | 15% | 50% | 3.98 | -3.93 | 0.16 |
| vggt_omega/ego_motion / day_clear | 6102 | 78% | 8% | 19% | 40% | 59% | 1.94 | -1.49 | 0.10 |
| vggt_omega/ego_motion / night | 508 | 80% | 3% | 8% | 32% | 54% | 2.25 | -2.13 | 0.13 |
| vggt_omega/ego_motion / rain | 1300 | 97% | 7% | 20% | 47% | 73% | 2.09 | -1.79 | 0.18 |
| vggt_omega/ego_or_ground / day_clear | 6102 | 100% | 10% | 22% | 46% | 71% | 2.22 | -1.82 | 0.10 |
| vggt_omega/ego_or_ground / night | 508 | 100% | 3% | 8% | 40% | 64% | 2.31 | -2.18 | 0.11 |
| vggt_omega/ego_or_ground / rain | 1300 | 100% | 7% | 20% | 48% | 74% | 2.10 | -1.83 | 0.17 |
| vggt_omega/mono_depth.unidepth_v2 / day_clear | 6102 | 100% | 10% | 23% | 49% | 73% | 2.05 | -1.67 | 0.10 |
| vggt_omega/mono_depth.unidepth_v2 / night | 508 | 100% | 7% | 21% | 58% | 70% | 1.68 | -1.55 | 0.11 |
| vggt_omega/mono_depth.unidepth_v2 / rain | 1300 | 100% | 8% | 21% | 49% | 75% | 2.04 | -1.80 | 0.17 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_omega/lidar / boston-seaport | 4564 | 100% | 6% | 17% | 45% | 72% | 2.21 | -1.96 | 0.14 |
| vggt_omega/lidar / singapore-hollandvillage | 508 | 100% | 4% | 10% | 48% | 67% | 2.04 | -1.93 | 0.11 |
| vggt_omega/lidar / singapore-onenorth | 1768 | 100% | 15% | 30% | 54% | 76% | 1.79 | -1.29 | 0.08 |
| vggt_omega/lidar / singapore-queenstown | 1070 | 100% | 9% | 21% | 49% | 68% | 2.08 | -1.79 | 0.11 |
| vggt_omega/ground_plane / boston-seaport | 4564 | 100% | 3% | 7% | 17% | 49% | 4.08 | -3.99 | 0.13 |
| vggt_omega/ground_plane / singapore-hollandvillage | 508 | 100% | 2% | 5% | 29% | 62% | 2.78 | -2.59 | 0.10 |
| vggt_omega/ground_plane / singapore-onenorth | 1768 | 100% | 11% | 21% | 38% | 63% | 2.75 | -2.38 | 0.07 |
| vggt_omega/ground_plane / singapore-queenstown | 1070 | 100% | 6% | 13% | 30% | 60% | 3.27 | -3.05 | 0.10 |
| vggt_omega/ego_motion / boston-seaport | 4564 | 81% | 7% | 17% | 41% | 61% | 1.99 | -1.63 | 0.15 |
| vggt_omega/ego_motion / singapore-hollandvillage | 508 | 80% | 3% | 8% | 32% | 54% | 2.25 | -2.13 | 0.13 |
| vggt_omega/ego_motion / singapore-onenorth | 1768 | 84% | 11% | 25% | 45% | 65% | 1.82 | -1.18 | 0.08 |
| vggt_omega/ego_motion / singapore-queenstown | 1070 | 78% | 8% | 17% | 38% | 58% | 2.03 | -1.77 | 0.09 |
| vggt_omega/ego_or_ground / boston-seaport | 4564 | 100% | 8% | 20% | 45% | 72% | 2.24 | -1.91 | 0.14 |
| vggt_omega/ego_or_ground / singapore-hollandvillage | 508 | 100% | 3% | 8% | 40% | 64% | 2.31 | -2.18 | 0.11 |
| vggt_omega/ego_or_ground / singapore-onenorth | 1768 | 100% | 13% | 28% | 50% | 73% | 1.97 | -1.33 | 0.08 |
| vggt_omega/ego_or_ground / singapore-queenstown | 1070 | 100% | 9% | 17% | 43% | 66% | 2.39 | -2.00 | 0.11 |
| vggt_omega/mono_depth.unidepth_v2 / boston-seaport | 4564 | 100% | 7% | 19% | 46% | 73% | 2.14 | -1.88 | 0.14 |
| vggt_omega/mono_depth.unidepth_v2 / singapore-hollandvillage | 508 | 100% | 7% | 21% | 58% | 70% | 1.68 | -1.55 | 0.11 |
| vggt_omega/mono_depth.unidepth_v2 / singapore-onenorth | 1768 | 100% | 16% | 33% | 56% | 77% | 1.67 | -0.92 | 0.08 |
| vggt_omega/mono_depth.unidepth_v2 / singapore-queenstown | 1070 | 100% | 12% | 25% | 48% | 69% | 2.11 | -1.65 | 0.11 |

## Surface median pushed along the ray by the class prior (`center_prior`)

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_omega/lidar / car | 5767 | 100% | 14% | 36% | 57% | 75% | 1.51 | -1.17 | 0.18 |
| vggt_omega/lidar / pedestrian | 2143 | 100% | 16% | 36% | 58% | 80% | 1.56 | +0.27 | 0.06 |
| vggt_omega/ground_plane / car | 5767 | 100% | 4% | 13% | 33% | 59% | 3.16 | -3.03 | 0.17 |
| vggt_omega/ground_plane / pedestrian | 2143 | 100% | 16% | 30% | 49% | 71% | 2.07 | -1.32 | 0.05 |
| vggt_omega/ego_motion / car | 5767 | 80% | 13% | 30% | 49% | 63% | 1.41 | -0.93 | 0.18 |
| vggt_omega/ego_motion / pedestrian | 2143 | 84% | 13% | 27% | 46% | 65% | 1.74 | +0.18 | 0.05 |
| vggt_omega/ego_or_ground / car | 5767 | 100% | 14% | 33% | 56% | 74% | 1.65 | -1.23 | 0.18 |
| vggt_omega/ego_or_ground / pedestrian | 2143 | 100% | 16% | 33% | 54% | 76% | 1.73 | -0.01 | 0.05 |
| vggt_omega/mono_depth.unidepth_v2 / car | 5767 | 100% | 16% | 37% | 59% | 77% | 1.45 | -1.01 | 0.18 |
| vggt_omega/mono_depth.unidepth_v2 / pedestrian | 2143 | 100% | 15% | 33% | 58% | 78% | 1.60 | +0.28 | 0.05 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| vggt_omega/lidar / car | 36% [32%, 39%] | 57% [54%, 61%] | 75% [71%, 79%] | 1.51 [1.37, 1.71] |
| vggt_omega/lidar / pedestrian | 36% [31%, 40%] | 58% [53%, 63%] | 80% [76%, 83%] | 1.56 [1.34, 1.81] |
| vggt_omega/ground_plane / car | 13% [11%, 15%] | 33% [29%, 37%] | 59% [55%, 62%] | 3.16 [2.84, 3.53] |
| vggt_omega/ground_plane / pedestrian | 30% [26%, 35%] | 49% [43%, 54%] | 71% [67%, 76%] | 2.07 [1.72, 2.48] |
| vggt_omega/ego_motion / car | 30% [26%, 34%] | 49% [43%, 54%] | 63% [56%, 70%] | 1.41 [1.30, 1.53] |
| vggt_omega/ego_motion / pedestrian | 27% [22%, 32%] | 46% [39%, 52%] | 65% [58%, 72%] | 1.74 [1.51, 2.02] |
| vggt_omega/ego_or_ground / car | 33% [30%, 36%] | 56% [52%, 60%] | 74% [69%, 77%] | 1.65 [1.48, 1.88] |
| vggt_omega/ego_or_ground / pedestrian | 33% [27%, 38%] | 54% [49%, 59%] | 76% [73%, 80%] | 1.73 [1.46, 2.03] |
| vggt_omega/mono_depth.unidepth_v2 / car | 37% [34%, 40%] | 59% [56%, 63%] | 77% [73%, 80%] | 1.45 [1.31, 1.64] |
| vggt_omega/mono_depth.unidepth_v2 / pedestrian | 33% [29%, 37%] | 58% [53%, 63%] | 78% [75%, 82%] | 1.60 [1.42, 1.82] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| vggt_omega/lidar − vggt_omega/ground_plane / car | +24 [+21, +27] | -1.66 [-1.89, -1.42] |
| vggt_omega/lidar − vggt_omega/ground_plane / pedestrian | +9 [+5, +13] | -0.51 [-0.80, -0.27] |
| vggt_omega/lidar − vggt_omega/ego_motion / car | +8 [+4, +13] | +0.09 [-0.02, +0.25] |
| vggt_omega/lidar − vggt_omega/ego_motion / pedestrian | +12 [+7, +19] | -0.18 [-0.40, -0.03] |
| vggt_omega/lidar − vggt_omega/ego_or_ground / car | +1 [-1, +4] | -0.14 [-0.27, -0.00] |
| vggt_omega/lidar − vggt_omega/ego_or_ground / pedestrian | +4 [+2, +6] | -0.17 [-0.31, -0.08] |
| vggt_omega/lidar − vggt_omega/mono_depth.unidepth_v2 / car | -2 [-3, -1] | +0.05 [-0.01, +0.13] |
| vggt_omega/lidar − vggt_omega/mono_depth.unidepth_v2 / pedestrian | -0 [-3, +2] | -0.04 [-0.16, +0.09] |
| vggt_omega/ground_plane − vggt_omega/ego_motion / car | -16 [-22, -8] | +1.75 [+1.45, +2.08] |
| vggt_omega/ground_plane − vggt_omega/ego_motion / pedestrian | +3 [-3, +11] | +0.33 [-0.01, +0.66] |
| vggt_omega/ground_plane − vggt_omega/ego_or_ground / car | -23 [-27, -18] | +1.51 [+1.23, +1.82] |
| vggt_omega/ground_plane − vggt_omega/ego_or_ground / pedestrian | -6 [-9, -2] | +0.34 [+0.10, +0.62] |
| vggt_omega/ground_plane − vggt_omega/mono_depth.unidepth_v2 / car | -26 [-29, -23] | +1.71 [+1.49, +1.95] |
| vggt_omega/ground_plane − vggt_omega/mono_depth.unidepth_v2 / pedestrian | -9 [-13, -4] | +0.47 [+0.17, +0.78] |
| vggt_omega/ego_motion − vggt_omega/ego_or_ground / car | -7 [-11, -4] | -0.24 [-0.41, -0.10] |
| vggt_omega/ego_motion − vggt_omega/ego_or_ground / pedestrian | -9 [-15, -3] | +0.01 [-0.14, +0.20] |
| vggt_omega/ego_motion − vggt_omega/mono_depth.unidepth_v2 / car | -10 [-15, -6] | -0.04 [-0.18, +0.09] |
| vggt_omega/ego_motion − vggt_omega/mono_depth.unidepth_v2 / pedestrian | -12 [-19, -6] | +0.14 [-0.01, +0.34] |
| vggt_omega/ego_or_ground − vggt_omega/mono_depth.unidepth_v2 / car | -3 [-5, -1] | +0.20 [+0.06, +0.33] |
| vggt_omega/ego_or_ground − vggt_omega/mono_depth.unidepth_v2 / pedestrian | -4 [-7, -1] | +0.13 [-0.02, +0.32] |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_omega/lidar / 0–10 | 273 | 100% | 23% | 78% | 99% | 100% | 0.67 | +0.23 | 0.09 |
| vggt_omega/lidar / 10–20 | 1633 | 100% | 24% | 64% | 88% | 95% | 0.81 | -0.40 | 0.11 |
| vggt_omega/lidar / 20–30 | 2218 | 100% | 17% | 41% | 68% | 88% | 1.27 | -0.64 | 0.11 |
| vggt_omega/lidar / 30–50 | 3786 | 100% | 7% | 17% | 35% | 60% | 3.08 | -2.53 | 0.12 |
| vggt_omega/ground_plane / 0–10 | 273 | 100% | 25% | 79% | 98% | 100% | 0.73 | -0.29 | 0.09 |
| vggt_omega/ground_plane / 10–20 | 1633 | 100% | 14% | 33% | 77% | 95% | 1.38 | -1.23 | 0.11 |
| vggt_omega/ground_plane / 20–30 | 2218 | 100% | 8% | 17% | 39% | 77% | 2.47 | -2.23 | 0.10 |
| vggt_omega/ground_plane / 30–50 | 3786 | 100% | 3% | 7% | 15% | 36% | 5.32 | -5.16 | 0.12 |
| vggt_omega/ego_motion / 0–10 | 273 | 39% | 13% | 30% | 38% | 39% | 0.66 | +0.35 | 0.16 |
| vggt_omega/ego_motion / 10–20 | 1633 | 75% | 23% | 48% | 67% | 73% | 0.77 | -0.19 | 0.12 |
| vggt_omega/ego_motion / 20–30 | 2218 | 88% | 17% | 37% | 61% | 78% | 1.24 | -0.45 | 0.11 |
| vggt_omega/ego_motion / 30–50 | 3786 | 83% | 7% | 17% | 33% | 53% | 2.66 | -1.93 | 0.12 |
| vggt_omega/ego_or_ground / 0–10 | 273 | 100% | 23% | 79% | 98% | 100% | 0.74 | -0.08 | 0.09 |
| vggt_omega/ego_or_ground / 10–20 | 1633 | 100% | 25% | 53% | 85% | 96% | 0.94 | -0.43 | 0.11 |
| vggt_omega/ego_or_ground / 20–30 | 2218 | 100% | 18% | 39% | 64% | 85% | 1.35 | -0.57 | 0.11 |
| vggt_omega/ego_or_ground / 30–50 | 3786 | 100% | 8% | 18% | 35% | 57% | 3.20 | -2.45 | 0.12 |
| vggt_omega/mono_depth.unidepth_v2 / 0–10 | 273 | 100% | 34% | 74% | 99% | 100% | 0.64 | +0.31 | 0.09 |
| vggt_omega/mono_depth.unidepth_v2 / 10–20 | 1633 | 100% | 28% | 66% | 88% | 95% | 0.77 | -0.20 | 0.11 |
| vggt_omega/mono_depth.unidepth_v2 / 20–30 | 2218 | 100% | 18% | 39% | 69% | 88% | 1.26 | -0.51 | 0.11 |
| vggt_omega/mono_depth.unidepth_v2 / 30–50 | 3786 | 100% | 8% | 18% | 38% | 62% | 2.87 | -2.23 | 0.13 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_omega/lidar / 0–40% | 1231 | 100% | 5% | 13% | 26% | 48% | 4.36 | -3.76 | 0.16 |
| vggt_omega/lidar / 40–60% | 892 | 100% | 8% | 22% | 42% | 66% | 2.45 | -2.03 | 0.20 |
| vggt_omega/lidar / 60–80% | 1166 | 100% | 16% | 36% | 57% | 75% | 1.52 | -1.07 | 0.18 |
| vggt_omega/lidar / 80–100% | 4621 | 100% | 17% | 44% | 69% | 86% | 1.15 | -0.60 | 0.09 |
| vggt_omega/ground_plane / 0–40% | 1231 | 100% | 3% | 7% | 17% | 34% | 6.05 | -5.89 | 0.14 |
| vggt_omega/ground_plane / 40–60% | 892 | 100% | 4% | 10% | 22% | 48% | 4.21 | -4.06 | 0.18 |
| vggt_omega/ground_plane / 60–80% | 1166 | 100% | 7% | 16% | 34% | 58% | 3.15 | -2.95 | 0.16 |
| vggt_omega/ground_plane / 80–100% | 4621 | 100% | 9% | 22% | 47% | 73% | 2.17 | -1.87 | 0.09 |
| vggt_omega/ego_motion / 0–40% | 1231 | 76% | 5% | 12% | 22% | 39% | 3.90 | -3.38 | 0.17 |
| vggt_omega/ego_motion / 40–60% | 892 | 88% | 9% | 21% | 40% | 60% | 2.28 | -1.64 | 0.19 |
| vggt_omega/ego_motion / 60–80% | 1166 | 85% | 14% | 33% | 51% | 69% | 1.38 | -0.85 | 0.17 |
| vggt_omega/ego_motion / 80–100% | 4621 | 80% | 16% | 35% | 55% | 70% | 1.19 | -0.37 | 0.10 |
| vggt_omega/ego_or_ground / 0–40% | 1231 | 100% | 6% | 14% | 27% | 47% | 4.36 | -3.95 | 0.15 |
| vggt_omega/ego_or_ground / 40–60% | 892 | 100% | 9% | 22% | 42% | 63% | 2.54 | -2.02 | 0.20 |
| vggt_omega/ego_or_ground / 60–80% | 1166 | 100% | 15% | 35% | 56% | 75% | 1.63 | -1.06 | 0.18 |
| vggt_omega/ego_or_ground / 80–100% | 4621 | 100% | 18% | 40% | 66% | 84% | 1.31 | -0.62 | 0.09 |
| vggt_omega/mono_depth.unidepth_v2 / 0–40% | 1231 | 100% | 6% | 13% | 27% | 48% | 4.20 | -3.65 | 0.16 |
| vggt_omega/mono_depth.unidepth_v2 / 40–60% | 892 | 100% | 9% | 21% | 44% | 68% | 2.27 | -1.80 | 0.20 |
| vggt_omega/mono_depth.unidepth_v2 / 60–80% | 1166 | 100% | 15% | 36% | 59% | 78% | 1.45 | -0.90 | 0.18 |
| vggt_omega/mono_depth.unidepth_v2 / 80–100% | 4621 | 100% | 20% | 45% | 70% | 87% | 1.14 | -0.43 | 0.09 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_omega/lidar / car, static | 3468 | 100% | 12% | 35% | 56% | 74% | 1.56 | -1.20 | 0.25 |
| vggt_omega/lidar / car, moving | 2285 | 100% | 15% | 36% | 59% | 77% | 1.44 | -1.09 | 0.11 |
| vggt_omega/lidar / pedestrian, static | 822 | 100% | 22% | 46% | 68% | 85% | 1.17 | +0.20 | 0.05 |
| vggt_omega/lidar / pedestrian, moving | 1320 | 100% | 13% | 29% | 52% | 77% | 1.89 | +0.38 | 0.06 |
| vggt_omega/ground_plane / car, static | 3468 | 100% | 4% | 12% | 32% | 57% | 3.25 | -3.13 | 0.23 |
| vggt_omega/ground_plane / car, moving | 2285 | 100% | 5% | 14% | 35% | 61% | 2.99 | -2.86 | 0.11 |
| vggt_omega/ground_plane / pedestrian, static | 822 | 100% | 21% | 37% | 57% | 77% | 1.59 | -1.16 | 0.05 |
| vggt_omega/ground_plane / pedestrian, moving | 1320 | 100% | 13% | 26% | 44% | 68% | 2.43 | -1.47 | 0.05 |
| vggt_omega/ego_motion / car, static | 3468 | 80% | 13% | 31% | 47% | 62% | 1.41 | -0.94 | 0.26 |
| vggt_omega/ego_motion / car, moving | 2285 | 81% | 13% | 30% | 51% | 65% | 1.41 | -0.92 | 0.10 |
| vggt_omega/ego_motion / pedestrian, static | 822 | 81% | 17% | 34% | 53% | 70% | 1.28 | +0.09 | 0.05 |
| vggt_omega/ego_motion / pedestrian, moving | 1320 | 86% | 11% | 22% | 41% | 62% | 2.12 | +0.26 | 0.05 |
| vggt_omega/ego_or_ground / car, static | 3468 | 100% | 14% | 34% | 56% | 74% | 1.59 | -1.23 | 0.24 |
| vggt_omega/ego_or_ground / car, moving | 2285 | 100% | 14% | 32% | 56% | 74% | 1.72 | -1.21 | 0.11 |
| vggt_omega/ego_or_ground / pedestrian, static | 822 | 100% | 21% | 41% | 64% | 82% | 1.29 | -0.21 | 0.05 |
| vggt_omega/ego_or_ground / pedestrian, moving | 1320 | 100% | 13% | 27% | 49% | 73% | 2.10 | +0.14 | 0.05 |
| vggt_omega/mono_depth.unidepth_v2 / car, static | 3468 | 100% | 15% | 36% | 58% | 76% | 1.49 | -1.02 | 0.25 |
| vggt_omega/mono_depth.unidepth_v2 / car, moving | 2285 | 100% | 18% | 38% | 61% | 78% | 1.39 | -0.97 | 0.11 |
| vggt_omega/mono_depth.unidepth_v2 / pedestrian, static | 822 | 100% | 21% | 43% | 68% | 84% | 1.22 | +0.22 | 0.05 |
| vggt_omega/mono_depth.unidepth_v2 / pedestrian, moving | 1320 | 100% | 12% | 26% | 52% | 75% | 1.90 | +0.36 | 0.06 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_omega/lidar / under 0.5 m/s | 1338 | 100% | 11% | 34% | 52% | 66% | 1.72 | -1.04 | 0.11 |
| vggt_omega/lidar / 0.5–5 m/s | 2076 | 100% | 16% | 38% | 59% | 78% | 1.42 | -0.68 | 0.11 |
| vggt_omega/lidar / 5 m/s and more | 4496 | 100% | 14% | 35% | 58% | 79% | 1.53 | -0.97 | 0.12 |
| vggt_omega/ground_plane / under 0.5 m/s | 1338 | 100% | 7% | 20% | 41% | 56% | 3.06 | -2.80 | 0.10 |
| vggt_omega/ground_plane / 0.5–5 m/s | 2076 | 100% | 9% | 20% | 41% | 64% | 2.62 | -2.26 | 0.10 |
| vggt_omega/ground_plane / 5 m/s and more | 4496 | 100% | 7% | 16% | 35% | 63% | 2.90 | -2.72 | 0.11 |
| vggt_omega/ego_motion / under 0.5 m/s | 1338 | 0% | 0% | 0% | 0% | 0% | – | – | – |
| vggt_omega/ego_motion / 0.5–5 m/s | 2076 | 93% | 16% | 33% | 53% | 72% | 1.59 | -0.63 | 0.11 |
| vggt_omega/ego_motion / 5 m/s and more | 4496 | 100% | 16% | 37% | 60% | 79% | 1.47 | -0.79 | 0.12 |
| vggt_omega/ego_or_ground / under 0.5 m/s | 1338 | 100% | 7% | 20% | 41% | 56% | 3.06 | -2.80 | 0.10 |
| vggt_omega/ego_or_ground / 0.5–5 m/s | 2076 | 100% | 16% | 34% | 56% | 76% | 1.68 | -0.71 | 0.11 |
| vggt_omega/ego_or_ground / 5 m/s and more | 4496 | 100% | 16% | 37% | 60% | 79% | 1.47 | -0.79 | 0.12 |
| vggt_omega/mono_depth.unidepth_v2 / under 0.5 m/s | 1338 | 100% | 14% | 33% | 53% | 67% | 1.71 | -1.01 | 0.11 |
| vggt_omega/mono_depth.unidepth_v2 / 0.5–5 m/s | 2076 | 100% | 16% | 37% | 60% | 78% | 1.48 | -0.55 | 0.11 |
| vggt_omega/mono_depth.unidepth_v2 / 5 m/s and more | 4496 | 100% | 16% | 36% | 60% | 80% | 1.47 | -0.81 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_omega/lidar / none | 749 | 100% | 10% | 32% | 53% | 74% | 1.78 | -1.11 | 0.31 |
| vggt_omega/lidar / up to 2% | 3149 | 100% | 15% | 35% | 57% | 78% | 1.53 | -0.92 | 0.10 |
| vggt_omega/lidar / over 2% | 4012 | 100% | 14% | 37% | 58% | 76% | 1.47 | -0.89 | 0.11 |
| vggt_omega/ground_plane / none | 749 | 100% | 5% | 15% | 32% | 57% | 3.28 | -3.03 | 0.29 |
| vggt_omega/ground_plane / up to 2% | 3149 | 100% | 7% | 15% | 34% | 62% | 3.00 | -2.77 | 0.10 |
| vggt_omega/ground_plane / over 2% | 4012 | 100% | 9% | 20% | 41% | 63% | 2.68 | -2.43 | 0.10 |
| vggt_omega/ego_motion / none | 749 | 82% | 10% | 25% | 42% | 60% | 1.91 | -1.07 | 0.34 |
| vggt_omega/ego_motion / up to 2% | 3149 | 87% | 14% | 32% | 51% | 69% | 1.51 | -0.72 | 0.11 |
| vggt_omega/ego_motion / over 2% | 4012 | 77% | 13% | 29% | 47% | 60% | 1.44 | -0.66 | 0.10 |
| vggt_omega/ego_or_ground / none | 749 | 100% | 11% | 30% | 51% | 71% | 1.93 | -1.15 | 0.30 |
| vggt_omega/ego_or_ground / up to 2% | 3149 | 100% | 15% | 33% | 56% | 76% | 1.64 | -0.92 | 0.10 |
| vggt_omega/ego_or_ground / over 2% | 4012 | 100% | 15% | 33% | 56% | 74% | 1.66 | -1.01 | 0.11 |
| vggt_omega/mono_depth.unidepth_v2 / none | 749 | 100% | 11% | 32% | 55% | 76% | 1.69 | -1.02 | 0.31 |
| vggt_omega/mono_depth.unidepth_v2 / up to 2% | 3149 | 100% | 17% | 36% | 59% | 79% | 1.50 | -0.72 | 0.10 |
| vggt_omega/mono_depth.unidepth_v2 / over 2% | 4012 | 100% | 16% | 36% | 59% | 76% | 1.46 | -0.79 | 0.11 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_omega/lidar / day | 7402 | 100% | 14% | 35% | 57% | 77% | 1.54 | -0.91 | 0.12 |
| vggt_omega/lidar / night | 508 | 100% | 16% | 43% | 61% | 69% | 1.21 | -0.95 | 0.11 |
| vggt_omega/ground_plane / day | 7402 | 100% | 7% | 17% | 37% | 62% | 2.92 | -2.71 | 0.11 |
| vggt_omega/ground_plane / night | 508 | 100% | 7% | 24% | 51% | 66% | 1.93 | -1.62 | 0.11 |
| vggt_omega/ego_motion / day | 7402 | 81% | 14% | 30% | 48% | 64% | 1.51 | -0.67 | 0.12 |
| vggt_omega/ego_motion / night | 508 | 80% | 10% | 28% | 48% | 57% | 1.40 | -1.16 | 0.13 |
| vggt_omega/ego_or_ground / day | 7402 | 100% | 15% | 33% | 56% | 75% | 1.69 | -0.95 | 0.12 |
| vggt_omega/ego_or_ground / night | 508 | 100% | 12% | 35% | 57% | 67% | 1.49 | -1.20 | 0.11 |
| vggt_omega/mono_depth.unidepth_v2 / day | 7402 | 100% | 15% | 35% | 59% | 78% | 1.52 | -0.81 | 0.12 |
| vggt_omega/mono_depth.unidepth_v2 / night | 508 | 100% | 26% | 49% | 62% | 72% | 1.02 | -0.57 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_omega/lidar / day_clear | 6102 | 100% | 15% | 36% | 58% | 77% | 1.50 | -0.82 | 0.11 |
| vggt_omega/lidar / night | 508 | 100% | 16% | 43% | 61% | 69% | 1.21 | -0.95 | 0.11 |
| vggt_omega/lidar / rain | 1300 | 100% | 12% | 31% | 55% | 76% | 1.69 | -1.33 | 0.18 |
| vggt_omega/ground_plane / day_clear | 6102 | 100% | 8% | 18% | 38% | 62% | 2.88 | -2.64 | 0.10 |
| vggt_omega/ground_plane / night | 508 | 100% | 7% | 24% | 51% | 66% | 1.93 | -1.62 | 0.11 |
| vggt_omega/ground_plane / rain | 1300 | 100% | 3% | 11% | 31% | 61% | 3.08 | -2.97 | 0.16 |
| vggt_omega/ego_motion / day_clear | 6102 | 78% | 13% | 28% | 46% | 62% | 1.51 | -0.64 | 0.10 |
| vggt_omega/ego_motion / night | 508 | 80% | 10% | 28% | 48% | 57% | 1.40 | -1.16 | 0.13 |
| vggt_omega/ego_motion / rain | 1300 | 97% | 15% | 35% | 58% | 77% | 1.52 | -0.82 | 0.18 |
| vggt_omega/ego_or_ground / day_clear | 6102 | 100% | 15% | 32% | 55% | 74% | 1.73 | -0.96 | 0.11 |
| vggt_omega/ego_or_ground / night | 508 | 100% | 12% | 35% | 57% | 67% | 1.49 | -1.20 | 0.11 |
| vggt_omega/ego_or_ground / rain | 1300 | 100% | 15% | 36% | 59% | 78% | 1.53 | -0.87 | 0.18 |
| vggt_omega/mono_depth.unidepth_v2 / day_clear | 6102 | 100% | 15% | 35% | 58% | 77% | 1.54 | -0.80 | 0.11 |
| vggt_omega/mono_depth.unidepth_v2 / night | 508 | 100% | 26% | 49% | 62% | 72% | 1.02 | -0.57 | 0.12 |
| vggt_omega/mono_depth.unidepth_v2 / rain | 1300 | 100% | 16% | 36% | 60% | 80% | 1.45 | -0.84 | 0.18 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `vggt_omega/ego_motion`, `vggt_omega/ego_or_ground`; LiDAR-free: `vggt_omega/ground_plane`, `vggt_omega/mono_depth.unidepth_v2`; LiDAR: `vggt_omega/lidar`.

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_omega/lidar / boston-seaport | 4564 | 100% | 13% | 34% | 57% | 77% | 1.57 | -1.02 | 0.15 |
| vggt_omega/lidar / singapore-hollandvillage | 508 | 100% | 16% | 43% | 61% | 69% | 1.21 | -0.95 | 0.11 |
| vggt_omega/lidar / singapore-onenorth | 1768 | 100% | 17% | 36% | 59% | 80% | 1.50 | -0.52 | 0.08 |
| vggt_omega/lidar / singapore-queenstown | 1070 | 100% | 15% | 38% | 57% | 71% | 1.44 | -0.86 | 0.11 |
| vggt_omega/ground_plane / boston-seaport | 4564 | 100% | 5% | 12% | 32% | 59% | 3.21 | -3.11 | 0.13 |
| vggt_omega/ground_plane / singapore-hollandvillage | 508 | 100% | 7% | 24% | 51% | 66% | 1.93 | -1.62 | 0.11 |
| vggt_omega/ground_plane / singapore-onenorth | 1768 | 100% | 14% | 27% | 46% | 68% | 2.30 | -1.74 | 0.08 |
| vggt_omega/ground_plane / singapore-queenstown | 1070 | 100% | 9% | 23% | 42% | 64% | 2.60 | -2.18 | 0.11 |
| vggt_omega/ego_motion / boston-seaport | 4564 | 81% | 13% | 30% | 48% | 64% | 1.50 | -0.68 | 0.15 |
| vggt_omega/ego_motion / singapore-hollandvillage | 508 | 80% | 10% | 28% | 48% | 57% | 1.40 | -1.16 | 0.13 |
| vggt_omega/ego_motion / singapore-onenorth | 1768 | 84% | 15% | 28% | 49% | 67% | 1.59 | -0.46 | 0.08 |
| vggt_omega/ego_motion / singapore-queenstown | 1070 | 78% | 12% | 28% | 47% | 60% | 1.44 | -0.89 | 0.10 |
| vggt_omega/ego_or_ground / boston-seaport | 4564 | 100% | 14% | 33% | 56% | 76% | 1.66 | -1.00 | 0.15 |
| vggt_omega/ego_or_ground / singapore-hollandvillage | 508 | 100% | 12% | 35% | 57% | 67% | 1.49 | -1.20 | 0.11 |
| vggt_omega/ego_or_ground / singapore-onenorth | 1768 | 100% | 17% | 32% | 56% | 76% | 1.72 | -0.66 | 0.08 |
| vggt_omega/ego_or_ground / singapore-queenstown | 1070 | 100% | 13% | 32% | 54% | 68% | 1.76 | -1.07 | 0.11 |
| vggt_omega/mono_depth.unidepth_v2 / boston-seaport | 4564 | 100% | 14% | 34% | 59% | 78% | 1.52 | -0.96 | 0.15 |
| vggt_omega/mono_depth.unidepth_v2 / singapore-hollandvillage | 508 | 100% | 26% | 49% | 62% | 72% | 1.02 | -0.57 | 0.12 |
| vggt_omega/mono_depth.unidepth_v2 / singapore-onenorth | 1768 | 100% | 17% | 37% | 60% | 80% | 1.48 | -0.22 | 0.08 |
| vggt_omega/mono_depth.unidepth_v2 / singapore-queenstown | 1070 | 100% | 16% | 36% | 55% | 71% | 1.62 | -0.77 | 0.11 |
