<!-- s5-reporting-set -->
**Set:** val; FULL: 2887 / 2887 clips, 150 / 150 scenes.

S5 official val reporting, FULL cohort: 2887/2887 clips, 150/150 scenes. Code `3bcc7caa8c17454dbb6f008763ee72ffe094022e`; seed 0. Clip SHA256 `c1afa19643e55501f763bf055d861a07e4b599a8735f27f12e9b89618ddcbeed`. Weights `/mnt/workspace/shared/pretrained_models/Pi3/model.safetensors`, SHA256 `33580e4702ac671558aedeab1148fd08118f7ce45bdbeb99f3e3cf340062875d`. Auditable command/dependency record: `$ROOT/cs543/runs/s5/progressive_batches/val_pi3_2887_20261211T211802_cpu/evaluation/run.json`.

# Localization, masks = oracle_gt, 2887 clips from 150 scenes

`lifted`: share of scored ground-truth objects with a matched 3D centre (within 4 m when masks come from the detector). R@t: share within t metres in the ground plane. Error statistics are over those objects only. Radial < 0 means nearer to the camera than the box centre.

## Surface median (`center`)

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3/lidar / car | 5767 | 100% | 9% | 26% | 59% | 83% | 1.72 | -1.23 | 0.19 |
| pi3/lidar / pedestrian | 2143 | 100% | 26% | 44% | 64% | 82% | 1.23 | +0.02 | 0.06 |
| pi3/ground_plane / car | 5767 | 100% | 7% | 20% | 49% | 78% | 2.03 | -1.57 | 0.18 |
| pi3/ground_plane / pedestrian | 2143 | 100% | 22% | 38% | 60% | 79% | 1.44 | -0.13 | 0.06 |
| pi3/ego_motion / car | 5767 | 80% | 6% | 16% | 40% | 64% | 1.98 | -1.63 | 0.18 |
| pi3/ego_motion / pedestrian | 2143 | 84% | 19% | 34% | 52% | 67% | 1.41 | -0.41 | 0.05 |
| pi3/ego_or_ground / car | 5767 | 100% | 6% | 18% | 47% | 77% | 2.10 | -1.79 | 0.18 |
| pi3/ego_or_ground / pedestrian | 2143 | 100% | 24% | 42% | 63% | 80% | 1.36 | -0.42 | 0.05 |
| pi3/mono_depth.unidepth_v2 / car | 5767 | 100% | 10% | 27% | 60% | 83% | 1.66 | -1.12 | 0.19 |
| pi3/mono_depth.unidepth_v2 / pedestrian | 2143 | 100% | 25% | 42% | 64% | 81% | 1.27 | -0.01 | 0.06 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| pi3/lidar / car | 26% [23%, 29%] | 59% [55%, 63%] | 83% [80%, 85%] | 1.72 [1.59, 1.83] |
| pi3/lidar / pedestrian | 44% [39%, 48%] | 64% [60%, 68%] | 82% [79%, 85%] | 1.23 [1.06, 1.43] |
| pi3/ground_plane / car | 20% [18%, 23%] | 49% [45%, 53%] | 78% [75%, 81%] | 2.03 [1.88, 2.17] |
| pi3/ground_plane / pedestrian | 38% [34%, 43%] | 60% [55%, 64%] | 79% [76%, 82%] | 1.44 [1.27, 1.73] |
| pi3/ego_motion / car | 16% [13%, 18%] | 40% [36%, 45%] | 64% [57%, 70%] | 1.98 [1.90, 2.08] |
| pi3/ego_motion / pedestrian | 34% [30%, 39%] | 52% [46%, 58%] | 67% [59%, 74%] | 1.41 [1.23, 1.60] |
| pi3/ego_or_ground / car | 18% [16%, 20%] | 47% [43%, 50%] | 77% [74%, 80%] | 2.10 [1.98, 2.25] |
| pi3/ego_or_ground / pedestrian | 42% [37%, 46%] | 63% [58%, 67%] | 80% [76%, 83%] | 1.36 [1.16, 1.57] |
| pi3/mono_depth.unidepth_v2 / car | 27% [24%, 30%] | 60% [56%, 63%] | 83% [80%, 85%] | 1.66 [1.55, 1.78] |
| pi3/mono_depth.unidepth_v2 / pedestrian | 42% [37%, 48%] | 64% [59%, 68%] | 81% [78%, 84%] | 1.27 [1.08, 1.52] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| pi3/lidar − pi3/ground_plane / car | +10 [+7, +12] | -0.31 [-0.40, -0.23] |
| pi3/lidar − pi3/ground_plane / pedestrian | +5 [+2, +7] | -0.22 [-0.36, -0.13] |
| pi3/lidar − pi3/ego_motion / car | +18 [+16, +21] | -0.27 [-0.40, -0.15] |
| pi3/lidar − pi3/ego_motion / pedestrian | +12 [+6, +19] | -0.18 [-0.33, -0.02] |
| pi3/lidar − pi3/ego_or_ground / car | +12 [+9, +14] | -0.38 [-0.48, -0.30] |
| pi3/lidar − pi3/ego_or_ground / pedestrian | +2 [-1, +4] | -0.13 [-0.21, -0.02] |
| pi3/lidar − pi3/mono_depth.unidepth_v2 / car | -1 [-3, +1] | +0.05 [-0.01, +0.12] |
| pi3/lidar − pi3/mono_depth.unidepth_v2 / pedestrian | +0 [-1, +2] | -0.04 [-0.14, +0.04] |
| pi3/ground_plane − pi3/ego_motion / car | +9 [+6, +12] | +0.04 [-0.08, +0.17] |
| pi3/ground_plane − pi3/ego_motion / pedestrian | +7 [+1, +15] | +0.04 [-0.14, +0.25] |
| pi3/ground_plane − pi3/ego_or_ground / car | +2 [+0, +4] | -0.07 [-0.14, -0.01] |
| pi3/ground_plane − pi3/ego_or_ground / pedestrian | -3 [-6, -0] | +0.09 [-0.00, +0.23] |
| pi3/ground_plane − pi3/mono_depth.unidepth_v2 / car | -11 [-13, -8] | +0.37 [+0.26, +0.46] |
| pi3/ground_plane − pi3/mono_depth.unidepth_v2 / pedestrian | -4 [-7, -2] | +0.17 [+0.05, +0.32] |
| pi3/ego_motion − pi3/ego_or_ground / car | -6 [-9, -4] | -0.11 [-0.22, -0.04] |
| pi3/ego_motion − pi3/ego_or_ground / pedestrian | -10 [-18, -5] | +0.05 [-0.07, +0.21] |
| pi3/ego_motion − pi3/mono_depth.unidepth_v2 / car | -19 [-22, -16] | +0.32 [+0.20, +0.44] |
| pi3/ego_motion − pi3/mono_depth.unidepth_v2 / pedestrian | -12 [-18, -5] | +0.13 [-0.04, +0.29] |
| pi3/ego_or_ground − pi3/mono_depth.unidepth_v2 / car | -13 [-15, -10] | +0.44 [+0.35, +0.53] |
| pi3/ego_or_ground − pi3/mono_depth.unidepth_v2 / pedestrian | -1 [-4, +1] | +0.08 [-0.04, +0.18] |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3/lidar / 0–10 | 273 | 100% | 33% | 48% | 91% | 100% | 1.08 | -0.99 | 0.07 |
| pi3/lidar / 10–20 | 1633 | 100% | 17% | 36% | 75% | 94% | 1.38 | -1.24 | 0.11 |
| pi3/lidar / 20–30 | 2218 | 100% | 16% | 37% | 70% | 89% | 1.32 | -0.75 | 0.12 |
| pi3/lidar / 30–50 | 3786 | 100% | 10% | 23% | 46% | 72% | 2.24 | -0.86 | 0.14 |
| pi3/ground_plane / 0–10 | 273 | 100% | 31% | 47% | 91% | 100% | 1.09 | -1.04 | 0.08 |
| pi3/ground_plane / 10–20 | 1633 | 100% | 14% | 32% | 68% | 94% | 1.50 | -1.36 | 0.11 |
| pi3/ground_plane / 20–30 | 2218 | 100% | 13% | 30% | 60% | 86% | 1.61 | -1.00 | 0.12 |
| pi3/ground_plane / 30–50 | 3786 | 100% | 8% | 18% | 38% | 66% | 2.71 | -1.42 | 0.13 |
| pi3/ego_motion / 0–10 | 273 | 39% | 10% | 21% | 36% | 39% | 0.94 | -0.87 | 0.12 |
| pi3/ego_motion / 10–20 | 1633 | 75% | 12% | 26% | 56% | 73% | 1.42 | -1.30 | 0.11 |
| pi3/ego_motion / 20–30 | 2218 | 88% | 12% | 27% | 56% | 78% | 1.59 | -1.16 | 0.11 |
| pi3/ego_motion / 30–50 | 3786 | 83% | 6% | 15% | 32% | 55% | 2.67 | -1.68 | 0.13 |
| pi3/ego_or_ground / 0–10 | 273 | 100% | 29% | 48% | 90% | 100% | 1.07 | -1.03 | 0.08 |
| pi3/ego_or_ground / 10–20 | 1633 | 100% | 14% | 29% | 65% | 94% | 1.62 | -1.49 | 0.10 |
| pi3/ego_or_ground / 20–30 | 2218 | 100% | 13% | 29% | 60% | 85% | 1.69 | -1.24 | 0.11 |
| pi3/ego_or_ground / 30–50 | 3786 | 100% | 7% | 18% | 37% | 65% | 2.76 | -1.82 | 0.13 |
| pi3/mono_depth.unidepth_v2 / 0–10 | 273 | 100% | 31% | 48% | 93% | 100% | 1.04 | -0.99 | 0.07 |
| pi3/mono_depth.unidepth_v2 / 10–20 | 1633 | 100% | 18% | 37% | 77% | 94% | 1.34 | -1.19 | 0.11 |
| pi3/mono_depth.unidepth_v2 / 20–30 | 2218 | 100% | 16% | 38% | 69% | 89% | 1.31 | -0.68 | 0.12 |
| pi3/mono_depth.unidepth_v2 / 30–50 | 3786 | 100% | 11% | 24% | 47% | 72% | 2.21 | -0.70 | 0.14 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3/lidar / 0–40% | 1231 | 100% | 6% | 13% | 29% | 51% | 3.87 | -2.91 | 0.15 |
| pi3/lidar / 40–60% | 892 | 100% | 8% | 23% | 52% | 77% | 1.90 | -1.10 | 0.21 |
| pi3/lidar / 60–80% | 1166 | 100% | 10% | 31% | 62% | 84% | 1.55 | -0.76 | 0.18 |
| pi3/lidar / 80–100% | 4621 | 100% | 17% | 36% | 70% | 91% | 1.41 | -0.77 | 0.10 |
| pi3/ground_plane / 0–40% | 1231 | 100% | 5% | 12% | 27% | 48% | 4.28 | -3.17 | 0.15 |
| pi3/ground_plane / 40–60% | 892 | 100% | 9% | 20% | 43% | 71% | 2.31 | -1.39 | 0.20 |
| pi3/ground_plane / 60–80% | 1166 | 100% | 8% | 25% | 56% | 81% | 1.75 | -1.06 | 0.18 |
| pi3/ground_plane / 80–100% | 4621 | 100% | 14% | 30% | 59% | 87% | 1.68 | -1.03 | 0.09 |
| pi3/ego_motion / 0–40% | 1231 | 76% | 3% | 8% | 21% | 37% | 4.11 | -3.26 | 0.16 |
| pi3/ego_motion / 40–60% | 892 | 88% | 5% | 17% | 40% | 64% | 2.25 | -1.66 | 0.20 |
| pi3/ego_motion / 60–80% | 1166 | 85% | 9% | 23% | 49% | 69% | 1.70 | -1.12 | 0.17 |
| pi3/ego_motion / 80–100% | 4621 | 80% | 12% | 25% | 49% | 71% | 1.64 | -1.16 | 0.10 |
| pi3/ego_or_ground / 0–40% | 1231 | 100% | 4% | 11% | 27% | 46% | 4.57 | -3.62 | 0.15 |
| pi3/ego_or_ground / 40–60% | 892 | 100% | 6% | 18% | 44% | 71% | 2.32 | -1.74 | 0.21 |
| pi3/ego_or_ground / 60–80% | 1166 | 100% | 10% | 26% | 56% | 80% | 1.76 | -1.21 | 0.18 |
| pi3/ego_or_ground / 80–100% | 4621 | 100% | 14% | 29% | 58% | 87% | 1.75 | -1.30 | 0.09 |
| pi3/mono_depth.unidepth_v2 / 0–40% | 1231 | 100% | 5% | 13% | 28% | 53% | 3.65 | -2.67 | 0.15 |
| pi3/mono_depth.unidepth_v2 / 40–60% | 892 | 100% | 10% | 26% | 53% | 76% | 1.87 | -0.96 | 0.21 |
| pi3/mono_depth.unidepth_v2 / 60–80% | 1166 | 100% | 14% | 34% | 64% | 84% | 1.43 | -0.59 | 0.18 |
| pi3/mono_depth.unidepth_v2 / 80–100% | 4621 | 100% | 18% | 37% | 70% | 91% | 1.38 | -0.66 | 0.10 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3/lidar / car, static | 3468 | 100% | 8% | 26% | 57% | 82% | 1.74 | -1.26 | 0.25 |
| pi3/lidar / car, moving | 2285 | 100% | 10% | 25% | 61% | 84% | 1.69 | -1.18 | 0.12 |
| pi3/lidar / pedestrian, static | 822 | 100% | 27% | 48% | 70% | 87% | 1.07 | +0.18 | 0.05 |
| pi3/lidar / pedestrian, moving | 1320 | 100% | 25% | 41% | 61% | 79% | 1.37 | -0.10 | 0.06 |
| pi3/ground_plane / car, static | 3468 | 100% | 7% | 20% | 48% | 76% | 2.09 | -1.65 | 0.24 |
| pi3/ground_plane / car, moving | 2285 | 100% | 8% | 22% | 51% | 81% | 1.96 | -1.44 | 0.12 |
| pi3/ground_plane / pedestrian, static | 822 | 100% | 22% | 42% | 65% | 84% | 1.25 | +0.11 | 0.05 |
| pi3/ground_plane / pedestrian, moving | 1320 | 100% | 22% | 36% | 56% | 76% | 1.65 | -0.27 | 0.06 |
| pi3/ego_motion / car, static | 3468 | 80% | 5% | 16% | 40% | 62% | 2.00 | -1.69 | 0.25 |
| pi3/ego_motion / car, moving | 2285 | 81% | 7% | 15% | 41% | 67% | 1.97 | -1.58 | 0.11 |
| pi3/ego_motion / pedestrian, static | 822 | 81% | 22% | 39% | 58% | 71% | 1.09 | -0.09 | 0.05 |
| pi3/ego_motion / pedestrian, moving | 1320 | 86% | 18% | 31% | 49% | 65% | 1.66 | -0.57 | 0.05 |
| pi3/ego_or_ground / car, static | 3468 | 100% | 6% | 18% | 46% | 75% | 2.12 | -1.85 | 0.24 |
| pi3/ego_or_ground / car, moving | 2285 | 100% | 8% | 18% | 48% | 80% | 2.06 | -1.69 | 0.11 |
| pi3/ego_or_ground / pedestrian, static | 822 | 100% | 25% | 47% | 70% | 86% | 1.12 | -0.21 | 0.05 |
| pi3/ego_or_ground / pedestrian, moving | 1320 | 100% | 23% | 39% | 58% | 76% | 1.58 | -0.53 | 0.06 |
| pi3/mono_depth.unidepth_v2 / car, static | 3468 | 100% | 10% | 28% | 59% | 82% | 1.65 | -1.17 | 0.25 |
| pi3/mono_depth.unidepth_v2 / car, moving | 2285 | 100% | 11% | 27% | 61% | 84% | 1.67 | -1.03 | 0.12 |
| pi3/mono_depth.unidepth_v2 / pedestrian, static | 822 | 100% | 31% | 49% | 70% | 86% | 1.01 | +0.13 | 0.05 |
| pi3/mono_depth.unidepth_v2 / pedestrian, moving | 1320 | 100% | 21% | 38% | 60% | 78% | 1.48 | -0.12 | 0.06 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3/lidar / under 0.5 m/s | 1338 | 100% | 11% | 21% | 48% | 76% | 2.07 | -1.73 | 0.11 |
| pi3/lidar / 0.5–5 m/s | 2076 | 100% | 16% | 33% | 62% | 83% | 1.57 | -0.95 | 0.12 |
| pi3/lidar / 5 m/s and more | 4496 | 100% | 13% | 32% | 63% | 84% | 1.52 | -0.77 | 0.13 |
| pi3/ground_plane / under 0.5 m/s | 1338 | 100% | 8% | 18% | 39% | 69% | 2.54 | -2.15 | 0.11 |
| pi3/ground_plane / 0.5–5 m/s | 2076 | 100% | 12% | 26% | 51% | 78% | 1.97 | -1.25 | 0.12 |
| pi3/ground_plane / 5 m/s and more | 4496 | 100% | 12% | 27% | 56% | 81% | 1.75 | -1.01 | 0.12 |
| pi3/ego_motion / under 0.5 m/s | 1338 | 0% | 0% | 0% | 0% | 0% | – | – | – |
| pi3/ego_motion / 0.5–5 m/s | 2076 | 93% | 12% | 24% | 49% | 71% | 1.88 | -1.45 | 0.11 |
| pi3/ego_motion / 5 m/s and more | 4496 | 100% | 11% | 25% | 54% | 81% | 1.86 | -1.29 | 0.12 |
| pi3/ego_or_ground / under 0.5 m/s | 1338 | 100% | 8% | 18% | 39% | 69% | 2.54 | -2.15 | 0.11 |
| pi3/ego_or_ground / 0.5–5 m/s | 2076 | 100% | 13% | 26% | 52% | 76% | 1.89 | -1.46 | 0.11 |
| pi3/ego_or_ground / 5 m/s and more | 4496 | 100% | 11% | 25% | 54% | 81% | 1.86 | -1.29 | 0.12 |
| pi3/mono_depth.unidepth_v2 / under 0.5 m/s | 1338 | 100% | 12% | 22% | 49% | 77% | 2.09 | -1.67 | 0.11 |
| pi3/mono_depth.unidepth_v2 / 0.5–5 m/s | 2076 | 100% | 16% | 33% | 64% | 83% | 1.51 | -0.86 | 0.12 |
| pi3/mono_depth.unidepth_v2 / 5 m/s and more | 4496 | 100% | 14% | 33% | 63% | 83% | 1.51 | -0.61 | 0.13 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3/lidar / none | 749 | 100% | 9% | 26% | 55% | 80% | 1.77 | -1.18 | 0.29 |
| pi3/lidar / up to 2% | 3149 | 100% | 14% | 32% | 61% | 83% | 1.56 | -0.73 | 0.11 |
| pi3/lidar / over 2% | 4012 | 100% | 14% | 30% | 61% | 82% | 1.66 | -1.07 | 0.11 |
| pi3/ground_plane / none | 749 | 100% | 6% | 18% | 44% | 73% | 2.34 | -1.64 | 0.28 |
| pi3/ground_plane / up to 2% | 3149 | 100% | 12% | 27% | 54% | 79% | 1.84 | -0.98 | 0.11 |
| pi3/ground_plane / over 2% | 4012 | 100% | 12% | 26% | 52% | 79% | 1.90 | -1.37 | 0.11 |
| pi3/ego_motion / none | 749 | 82% | 6% | 17% | 36% | 59% | 2.25 | -1.68 | 0.32 |
| pi3/ego_motion / up to 2% | 3149 | 87% | 11% | 23% | 47% | 69% | 1.82 | -1.17 | 0.11 |
| pi3/ego_motion / over 2% | 4012 | 77% | 9% | 20% | 42% | 62% | 1.84 | -1.43 | 0.11 |
| pi3/ego_or_ground / none | 749 | 100% | 7% | 19% | 44% | 72% | 2.22 | -1.74 | 0.28 |
| pi3/ego_or_ground / up to 2% | 3149 | 100% | 12% | 26% | 53% | 78% | 1.87 | -1.24 | 0.11 |
| pi3/ego_or_ground / over 2% | 4012 | 100% | 12% | 24% | 51% | 78% | 1.97 | -1.60 | 0.11 |
| pi3/mono_depth.unidepth_v2 / none | 749 | 100% | 10% | 26% | 54% | 81% | 1.84 | -1.25 | 0.29 |
| pi3/mono_depth.unidepth_v2 / up to 2% | 3149 | 100% | 15% | 34% | 62% | 83% | 1.50 | -0.56 | 0.11 |
| pi3/mono_depth.unidepth_v2 / over 2% | 4012 | 100% | 14% | 30% | 61% | 82% | 1.62 | -0.97 | 0.11 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3/lidar / day | 7402 | 100% | 14% | 31% | 61% | 83% | 1.60 | -0.89 | 0.12 |
| pi3/lidar / night | 508 | 100% | 7% | 18% | 53% | 72% | 1.94 | -1.55 | 0.13 |
| pi3/ground_plane / day | 7402 | 100% | 11% | 26% | 52% | 79% | 1.92 | -1.23 | 0.12 |
| pi3/ground_plane / night | 508 | 100% | 10% | 20% | 54% | 70% | 1.88 | -1.27 | 0.13 |
| pi3/ego_motion / day | 7402 | 81% | 10% | 21% | 44% | 65% | 1.86 | -1.35 | 0.12 |
| pi3/ego_motion / night | 508 | 80% | 6% | 15% | 44% | 59% | 1.87 | -1.27 | 0.14 |
| pi3/ego_or_ground / day | 7402 | 100% | 11% | 25% | 51% | 78% | 1.96 | -1.47 | 0.12 |
| pi3/ego_or_ground / night | 508 | 100% | 7% | 16% | 52% | 70% | 1.94 | -1.42 | 0.12 |
| pi3/mono_depth.unidepth_v2 / day | 7402 | 100% | 15% | 32% | 61% | 83% | 1.56 | -0.81 | 0.12 |
| pi3/mono_depth.unidepth_v2 / night | 508 | 100% | 6% | 17% | 53% | 69% | 1.91 | -1.44 | 0.13 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3/lidar / day_clear | 6102 | 100% | 15% | 32% | 61% | 83% | 1.57 | -0.77 | 0.11 |
| pi3/lidar / night | 508 | 100% | 7% | 18% | 53% | 72% | 1.94 | -1.55 | 0.13 |
| pi3/lidar / rain | 1300 | 100% | 10% | 28% | 57% | 82% | 1.72 | -1.31 | 0.18 |
| pi3/ground_plane / day_clear | 6102 | 100% | 13% | 27% | 53% | 79% | 1.85 | -1.07 | 0.11 |
| pi3/ground_plane / night | 508 | 100% | 10% | 20% | 54% | 70% | 1.88 | -1.27 | 0.13 |
| pi3/ground_plane / rain | 1300 | 100% | 6% | 19% | 45% | 77% | 2.19 | -1.82 | 0.18 |
| pi3/ego_motion / day_clear | 6102 | 78% | 10% | 22% | 43% | 63% | 1.79 | -1.21 | 0.11 |
| pi3/ego_motion / night | 508 | 80% | 6% | 15% | 44% | 59% | 1.87 | -1.27 | 0.14 |
| pi3/ego_motion / rain | 1300 | 97% | 7% | 19% | 46% | 75% | 2.11 | -1.85 | 0.18 |
| pi3/ego_or_ground / day_clear | 6102 | 100% | 12% | 26% | 52% | 78% | 1.91 | -1.37 | 0.11 |
| pi3/ego_or_ground / night | 508 | 100% | 7% | 16% | 52% | 70% | 1.94 | -1.42 | 0.12 |
| pi3/ego_or_ground / rain | 1300 | 100% | 7% | 19% | 46% | 77% | 2.13 | -1.88 | 0.18 |
| pi3/mono_depth.unidepth_v2 / day_clear | 6102 | 100% | 15% | 32% | 61% | 83% | 1.57 | -0.78 | 0.11 |
| pi3/mono_depth.unidepth_v2 / night | 508 | 100% | 6% | 17% | 53% | 69% | 1.91 | -1.44 | 0.13 |
| pi3/mono_depth.unidepth_v2 / rain | 1300 | 100% | 14% | 34% | 62% | 84% | 1.52 | -0.89 | 0.18 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3/lidar / boston-seaport | 4564 | 100% | 12% | 29% | 60% | 83% | 1.62 | -1.00 | 0.15 |
| pi3/lidar / singapore-hollandvillage | 508 | 100% | 7% | 18% | 53% | 72% | 1.94 | -1.55 | 0.13 |
| pi3/lidar / singapore-onenorth | 1768 | 100% | 19% | 39% | 63% | 84% | 1.39 | -0.48 | 0.08 |
| pi3/lidar / singapore-queenstown | 1070 | 100% | 14% | 28% | 59% | 80% | 1.74 | -1.11 | 0.12 |
| pi3/ground_plane / boston-seaport | 4564 | 100% | 9% | 23% | 49% | 79% | 2.02 | -1.51 | 0.15 |
| pi3/ground_plane / singapore-hollandvillage | 508 | 100% | 10% | 20% | 54% | 70% | 1.88 | -1.27 | 0.13 |
| pi3/ground_plane / singapore-onenorth | 1768 | 100% | 17% | 34% | 59% | 81% | 1.59 | -0.46 | 0.08 |
| pi3/ground_plane / singapore-queenstown | 1070 | 100% | 11% | 25% | 51% | 76% | 1.97 | -1.13 | 0.12 |
| pi3/ego_motion / boston-seaport | 4564 | 81% | 7% | 18% | 41% | 64% | 1.99 | -1.62 | 0.15 |
| pi3/ego_motion / singapore-hollandvillage | 508 | 80% | 6% | 15% | 44% | 59% | 1.87 | -1.27 | 0.14 |
| pi3/ego_motion / singapore-onenorth | 1768 | 84% | 15% | 30% | 51% | 68% | 1.53 | -0.80 | 0.08 |
| pi3/ego_motion / singapore-queenstown | 1070 | 78% | 12% | 22% | 44% | 62% | 1.76 | -0.99 | 0.10 |
| pi3/ego_or_ground / boston-seaport | 4564 | 100% | 9% | 21% | 48% | 78% | 2.08 | -1.72 | 0.14 |
| pi3/ego_or_ground / singapore-hollandvillage | 508 | 100% | 7% | 16% | 52% | 70% | 1.94 | -1.42 | 0.12 |
| pi3/ego_or_ground / singapore-onenorth | 1768 | 100% | 16% | 34% | 59% | 80% | 1.57 | -0.83 | 0.08 |
| pi3/ego_or_ground / singapore-queenstown | 1070 | 100% | 13% | 24% | 51% | 76% | 1.96 | -1.39 | 0.12 |
| pi3/mono_depth.unidepth_v2 / boston-seaport | 4564 | 100% | 13% | 30% | 61% | 84% | 1.60 | -0.92 | 0.15 |
| pi3/mono_depth.unidepth_v2 / singapore-hollandvillage | 508 | 100% | 6% | 17% | 53% | 69% | 1.91 | -1.44 | 0.13 |
| pi3/mono_depth.unidepth_v2 / singapore-onenorth | 1768 | 100% | 22% | 40% | 65% | 83% | 1.33 | -0.29 | 0.08 |
| pi3/mono_depth.unidepth_v2 / singapore-queenstown | 1070 | 100% | 12% | 28% | 57% | 81% | 1.74 | -1.12 | 0.12 |

## Surface median pushed along the ray by the class prior (`center_prior`)

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3/lidar / car | 5767 | 100% | 18% | 41% | 65% | 84% | 1.27 | -0.25 | 0.19 |
| pi3/lidar / pedestrian | 2143 | 100% | 23% | 43% | 64% | 82% | 1.28 | +0.36 | 0.06 |
| pi3/ground_plane / car | 5767 | 100% | 14% | 34% | 60% | 81% | 1.53 | -0.59 | 0.19 |
| pi3/ground_plane / pedestrian | 2143 | 100% | 21% | 38% | 59% | 79% | 1.48 | +0.21 | 0.06 |
| pi3/ego_motion / car | 5767 | 80% | 12% | 29% | 51% | 66% | 1.41 | -0.66 | 0.19 |
| pi3/ego_motion / pedestrian | 2143 | 84% | 19% | 35% | 52% | 67% | 1.33 | -0.07 | 0.06 |
| pi3/ego_or_ground / car | 5767 | 100% | 13% | 33% | 60% | 80% | 1.55 | -0.81 | 0.19 |
| pi3/ego_or_ground / pedestrian | 2143 | 100% | 25% | 43% | 63% | 80% | 1.28 | -0.08 | 0.06 |
| pi3/mono_depth.unidepth_v2 / car | 5767 | 100% | 17% | 40% | 65% | 83% | 1.31 | -0.14 | 0.19 |
| pi3/mono_depth.unidepth_v2 / pedestrian | 2143 | 100% | 22% | 41% | 64% | 81% | 1.34 | +0.33 | 0.06 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| pi3/lidar / car | 41% [38%, 44%] | 65% [62%, 68%] | 84% [81%, 86%] | 1.27 [1.16, 1.39] |
| pi3/lidar / pedestrian | 43% [38%, 48%] | 64% [60%, 69%] | 82% [78%, 85%] | 1.28 [1.09, 1.52] |
| pi3/ground_plane / car | 34% [31%, 37%] | 60% [57%, 63%] | 81% [78%, 83%] | 1.53 [1.41, 1.68] |
| pi3/ground_plane / pedestrian | 38% [33%, 43%] | 59% [55%, 64%] | 79% [76%, 83%] | 1.48 [1.23, 1.75] |
| pi3/ego_motion / car | 29% [25%, 33%] | 51% [44%, 56%] | 66% [59%, 73%] | 1.41 [1.34, 1.51] |
| pi3/ego_motion / pedestrian | 35% [30%, 40%] | 52% [45%, 59%] | 67% [59%, 74%] | 1.33 [1.15, 1.54] |
| pi3/ego_or_ground / car | 33% [30%, 36%] | 60% [57%, 63%] | 80% [78%, 83%] | 1.55 [1.42, 1.71] |
| pi3/ego_or_ground / pedestrian | 43% [38%, 48%] | 63% [58%, 67%] | 80% [76%, 83%] | 1.28 [1.08, 1.53] |
| pi3/mono_depth.unidepth_v2 / car | 40% [37%, 43%] | 65% [62%, 68%] | 83% [81%, 85%] | 1.31 [1.21, 1.41] |
| pi3/mono_depth.unidepth_v2 / pedestrian | 41% [36%, 47%] | 64% [59%, 68%] | 81% [78%, 84%] | 1.34 [1.11, 1.56] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| pi3/lidar − pi3/ground_plane / car | +5 [+3, +7] | -0.26 [-0.34, -0.20] |
| pi3/lidar − pi3/ground_plane / pedestrian | +5 [+3, +8] | -0.20 [-0.34, -0.09] |
| pi3/lidar − pi3/ego_motion / car | +15 [+10, +19] | -0.14 [-0.23, -0.03] |
| pi3/lidar − pi3/ego_motion / pedestrian | +12 [+6, +20] | -0.05 [-0.23, +0.10] |
| pi3/lidar − pi3/ego_or_ground / car | +5 [+3, +7] | -0.28 [-0.37, -0.20] |
| pi3/lidar − pi3/ego_or_ground / pedestrian | +2 [-1, +5] | +0.00 [-0.12, +0.09] |
| pi3/lidar − pi3/mono_depth.unidepth_v2 / car | +0 [-1, +1] | -0.04 [-0.09, +0.01] |
| pi3/lidar − pi3/mono_depth.unidepth_v2 / pedestrian | +1 [-1, +3] | -0.06 [-0.14, +0.03] |
| pi3/ground_plane − pi3/ego_motion / car | +10 [+6, +13] | +0.12 [+0.01, +0.25] |
| pi3/ground_plane − pi3/ego_motion / pedestrian | +7 [+0, +15] | +0.16 [-0.07, +0.36] |
| pi3/ground_plane − pi3/ego_or_ground / car | -0 [-1, +1] | -0.02 [-0.07, +0.05] |
| pi3/ground_plane − pi3/ego_or_ground / pedestrian | -3 [-6, -1] | +0.21 [+0.07, +0.33] |
| pi3/ground_plane − pi3/mono_depth.unidepth_v2 / car | -5 [-7, -3] | +0.22 [+0.15, +0.32] |
| pi3/ground_plane − pi3/mono_depth.unidepth_v2 / pedestrian | -4 [-8, -2] | +0.14 [+0.02, +0.31] |
| pi3/ego_motion − pi3/ego_or_ground / car | -10 [-13, -6] | -0.14 [-0.26, -0.04] |
| pi3/ego_motion − pi3/ego_or_ground / pedestrian | -10 [-17, -5] | +0.05 [-0.10, +0.22] |
| pi3/ego_motion − pi3/mono_depth.unidepth_v2 / car | -14 [-20, -10] | +0.10 [+0.00, +0.21] |
| pi3/ego_motion − pi3/mono_depth.unidepth_v2 / pedestrian | -11 [-18, -5] | -0.01 [-0.15, +0.17] |
| pi3/ego_or_ground − pi3/mono_depth.unidepth_v2 / car | -5 [-8, -2] | +0.24 [+0.15, +0.35] |
| pi3/ego_or_ground − pi3/mono_depth.unidepth_v2 / pedestrian | -1 [-4, +2] | -0.06 [-0.15, +0.10] |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3/lidar / 0–10 | 273 | 100% | 49% | 89% | 100% | 100% | 0.51 | -0.14 | 0.08 |
| pi3/lidar / 10–20 | 1633 | 100% | 28% | 65% | 90% | 95% | 0.79 | -0.35 | 0.11 |
| pi3/lidar / 20–30 | 2218 | 100% | 23% | 46% | 74% | 90% | 1.11 | +0.08 | 0.12 |
| pi3/lidar / 30–50 | 3786 | 100% | 11% | 25% | 47% | 73% | 2.19 | -0.00 | 0.14 |
| pi3/ground_plane / 0–10 | 273 | 100% | 43% | 87% | 100% | 100% | 0.58 | -0.21 | 0.09 |
| pi3/ground_plane / 10–20 | 1633 | 100% | 25% | 55% | 85% | 94% | 0.90 | -0.49 | 0.11 |
| pi3/ground_plane / 20–30 | 2218 | 100% | 18% | 39% | 67% | 87% | 1.30 | -0.16 | 0.12 |
| pi3/ground_plane / 30–50 | 3786 | 100% | 9% | 20% | 42% | 69% | 2.51 | -0.55 | 0.14 |
| pi3/ego_motion / 0–10 | 273 | 39% | 15% | 33% | 39% | 39% | 0.58 | -0.13 | 0.13 |
| pi3/ego_motion / 10–20 | 1633 | 75% | 21% | 48% | 68% | 73% | 0.78 | -0.46 | 0.12 |
| pi3/ego_motion / 20–30 | 2218 | 88% | 17% | 39% | 64% | 79% | 1.14 | -0.33 | 0.11 |
| pi3/ego_motion / 30–50 | 3786 | 83% | 8% | 18% | 37% | 58% | 2.32 | -0.84 | 0.13 |
| pi3/ego_or_ground / 0–10 | 273 | 100% | 43% | 85% | 100% | 100% | 0.58 | -0.28 | 0.08 |
| pi3/ego_or_ground / 10–20 | 1633 | 100% | 24% | 55% | 86% | 95% | 0.89 | -0.65 | 0.11 |
| pi3/ego_or_ground / 20–30 | 2218 | 100% | 18% | 41% | 69% | 88% | 1.23 | -0.42 | 0.12 |
| pi3/ego_or_ground / 30–50 | 3786 | 100% | 10% | 21% | 42% | 68% | 2.42 | -0.96 | 0.14 |
| pi3/mono_depth.unidepth_v2 / 0–10 | 273 | 100% | 45% | 92% | 100% | 100% | 0.56 | -0.13 | 0.08 |
| pi3/mono_depth.unidepth_v2 / 10–20 | 1633 | 100% | 30% | 65% | 90% | 95% | 0.75 | -0.32 | 0.11 |
| pi3/mono_depth.unidepth_v2 / 20–30 | 2218 | 100% | 20% | 44% | 73% | 89% | 1.14 | +0.16 | 0.12 |
| pi3/mono_depth.unidepth_v2 / 30–50 | 3786 | 100% | 11% | 24% | 46% | 72% | 2.20 | +0.16 | 0.14 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3/lidar / 0–40% | 1231 | 100% | 6% | 17% | 32% | 56% | 3.40 | -2.15 | 0.16 |
| pi3/lidar / 40–60% | 892 | 100% | 11% | 32% | 55% | 77% | 1.72 | -0.26 | 0.21 |
| pi3/lidar / 60–80% | 1166 | 100% | 19% | 41% | 64% | 85% | 1.27 | +0.12 | 0.19 |
| pi3/lidar / 80–100% | 4621 | 100% | 24% | 50% | 76% | 91% | 0.99 | +0.05 | 0.10 |
| pi3/ground_plane / 0–40% | 1231 | 100% | 7% | 15% | 30% | 52% | 3.76 | -2.42 | 0.16 |
| pi3/ground_plane / 40–60% | 892 | 100% | 9% | 25% | 49% | 76% | 2.07 | -0.63 | 0.21 |
| pi3/ground_plane / 60–80% | 1166 | 100% | 14% | 37% | 62% | 83% | 1.43 | -0.22 | 0.19 |
| pi3/ground_plane / 80–100% | 4621 | 100% | 20% | 42% | 69% | 88% | 1.21 | -0.19 | 0.10 |
| pi3/ego_motion / 0–40% | 1231 | 76% | 4% | 11% | 25% | 41% | 3.65 | -2.58 | 0.17 |
| pi3/ego_motion / 40–60% | 892 | 88% | 8% | 23% | 46% | 66% | 1.90 | -0.87 | 0.20 |
| pi3/ego_motion / 60–80% | 1166 | 85% | 13% | 32% | 54% | 70% | 1.36 | -0.23 | 0.17 |
| pi3/ego_motion / 80–100% | 4621 | 80% | 17% | 37% | 58% | 72% | 1.10 | -0.31 | 0.10 |
| pi3/ego_or_ground / 0–40% | 1231 | 100% | 5% | 14% | 31% | 50% | 3.94 | -2.84 | 0.15 |
| pi3/ego_or_ground / 40–60% | 892 | 100% | 9% | 24% | 51% | 74% | 1.96 | -0.93 | 0.21 |
| pi3/ego_or_ground / 60–80% | 1166 | 100% | 15% | 36% | 63% | 82% | 1.42 | -0.35 | 0.18 |
| pi3/ego_or_ground / 80–100% | 4621 | 100% | 21% | 44% | 70% | 89% | 1.16 | -0.44 | 0.10 |
| pi3/mono_depth.unidepth_v2 / 0–40% | 1231 | 100% | 7% | 15% | 33% | 57% | 3.29 | -1.94 | 0.16 |
| pi3/mono_depth.unidepth_v2 / 40–60% | 892 | 100% | 11% | 28% | 56% | 79% | 1.72 | -0.19 | 0.22 |
| pi3/mono_depth.unidepth_v2 / 60–80% | 1166 | 100% | 18% | 42% | 65% | 84% | 1.28 | +0.20 | 0.19 |
| pi3/mono_depth.unidepth_v2 / 80–100% | 4621 | 100% | 23% | 49% | 75% | 90% | 1.04 | +0.14 | 0.10 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3/lidar / car, static | 3468 | 100% | 16% | 39% | 64% | 84% | 1.35 | -0.28 | 0.26 |
| pi3/lidar / car, moving | 2285 | 100% | 20% | 44% | 67% | 84% | 1.17 | -0.20 | 0.12 |
| pi3/lidar / pedestrian, static | 822 | 100% | 23% | 46% | 69% | 86% | 1.17 | +0.52 | 0.06 |
| pi3/lidar / pedestrian, moving | 1320 | 100% | 23% | 41% | 62% | 79% | 1.38 | +0.24 | 0.06 |
| pi3/ground_plane / car, static | 3468 | 100% | 13% | 33% | 58% | 80% | 1.62 | -0.67 | 0.25 |
| pi3/ground_plane / car, moving | 2285 | 100% | 16% | 36% | 63% | 82% | 1.43 | -0.46 | 0.12 |
| pi3/ground_plane / pedestrian, static | 822 | 100% | 22% | 42% | 63% | 84% | 1.31 | +0.45 | 0.06 |
| pi3/ground_plane / pedestrian, moving | 1320 | 100% | 21% | 36% | 57% | 77% | 1.60 | +0.07 | 0.06 |
| pi3/ego_motion / car, static | 3468 | 80% | 11% | 28% | 49% | 65% | 1.47 | -0.71 | 0.26 |
| pi3/ego_motion / car, moving | 2285 | 81% | 13% | 31% | 53% | 68% | 1.34 | -0.60 | 0.11 |
| pi3/ego_motion / pedestrian, static | 822 | 81% | 21% | 39% | 56% | 70% | 1.09 | +0.25 | 0.05 |
| pi3/ego_motion / pedestrian, moving | 1320 | 86% | 18% | 33% | 50% | 65% | 1.55 | -0.23 | 0.06 |
| pi3/ego_or_ground / car, static | 3468 | 100% | 13% | 32% | 58% | 79% | 1.63 | -0.88 | 0.25 |
| pi3/ego_or_ground / car, moving | 2285 | 100% | 14% | 34% | 63% | 82% | 1.44 | -0.71 | 0.12 |
| pi3/ego_or_ground / pedestrian, static | 822 | 100% | 25% | 47% | 68% | 85% | 1.09 | +0.13 | 0.06 |
| pi3/ego_or_ground / pedestrian, moving | 1320 | 100% | 24% | 40% | 59% | 76% | 1.49 | -0.19 | 0.06 |
| pi3/mono_depth.unidepth_v2 / car, static | 3468 | 100% | 16% | 38% | 65% | 84% | 1.35 | -0.19 | 0.26 |
| pi3/mono_depth.unidepth_v2 / car, moving | 2285 | 100% | 19% | 43% | 65% | 83% | 1.23 | -0.05 | 0.12 |
| pi3/mono_depth.unidepth_v2 / pedestrian, static | 822 | 100% | 24% | 47% | 69% | 86% | 1.11 | +0.46 | 0.06 |
| pi3/mono_depth.unidepth_v2 / pedestrian, moving | 1320 | 100% | 21% | 38% | 60% | 78% | 1.49 | +0.21 | 0.06 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3/lidar / under 0.5 m/s | 1338 | 100% | 14% | 35% | 60% | 80% | 1.48 | -0.83 | 0.12 |
| pi3/lidar / 0.5–5 m/s | 2076 | 100% | 22% | 44% | 67% | 84% | 1.18 | -0.16 | 0.12 |
| pi3/lidar / 5 m/s and more | 4496 | 100% | 19% | 42% | 65% | 84% | 1.23 | +0.12 | 0.13 |
| pi3/ground_plane / under 0.5 m/s | 1338 | 100% | 13% | 26% | 51% | 74% | 1.98 | -1.19 | 0.11 |
| pi3/ground_plane / 0.5–5 m/s | 2076 | 100% | 16% | 35% | 59% | 80% | 1.55 | -0.46 | 0.12 |
| pi3/ground_plane / 5 m/s and more | 4496 | 100% | 17% | 38% | 63% | 83% | 1.39 | -0.13 | 0.13 |
| pi3/ego_motion / under 0.5 m/s | 1338 | 0% | 0% | 0% | 0% | 0% | – | – | – |
| pi3/ego_motion / 0.5–5 m/s | 2076 | 93% | 16% | 35% | 57% | 73% | 1.43 | -0.66 | 0.12 |
| pi3/ego_motion / 5 m/s and more | 4496 | 100% | 17% | 38% | 64% | 83% | 1.37 | -0.43 | 0.13 |
| pi3/ego_or_ground / under 0.5 m/s | 1338 | 100% | 13% | 26% | 51% | 74% | 1.98 | -1.19 | 0.11 |
| pi3/ego_or_ground / 0.5–5 m/s | 2076 | 100% | 18% | 37% | 61% | 79% | 1.43 | -0.68 | 0.12 |
| pi3/ego_or_ground / 5 m/s and more | 4496 | 100% | 17% | 38% | 64% | 83% | 1.37 | -0.43 | 0.13 |
| pi3/mono_depth.unidepth_v2 / under 0.5 m/s | 1338 | 100% | 14% | 35% | 60% | 79% | 1.45 | -0.76 | 0.12 |
| pi3/mono_depth.unidepth_v2 / 0.5–5 m/s | 2076 | 100% | 21% | 44% | 69% | 84% | 1.19 | -0.13 | 0.12 |
| pi3/mono_depth.unidepth_v2 / 5 m/s and more | 4496 | 100% | 18% | 40% | 64% | 83% | 1.31 | +0.26 | 0.13 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3/lidar / none | 749 | 100% | 11% | 32% | 61% | 82% | 1.50 | -0.22 | 0.30 |
| pi3/lidar / up to 2% | 3149 | 100% | 19% | 40% | 63% | 84% | 1.32 | +0.11 | 0.11 |
| pi3/lidar / over 2% | 4012 | 100% | 21% | 44% | 67% | 83% | 1.18 | -0.21 | 0.12 |
| pi3/ground_plane / none | 749 | 100% | 11% | 27% | 52% | 77% | 1.89 | -0.67 | 0.29 |
| pi3/ground_plane / up to 2% | 3149 | 100% | 15% | 34% | 59% | 81% | 1.58 | -0.14 | 0.11 |
| pi3/ground_plane / over 2% | 4012 | 100% | 18% | 37% | 62% | 81% | 1.43 | -0.52 | 0.12 |
| pi3/ego_motion / none | 749 | 82% | 9% | 22% | 45% | 63% | 1.79 | -0.70 | 0.33 |
| pi3/ego_motion / up to 2% | 3149 | 87% | 15% | 32% | 53% | 70% | 1.49 | -0.30 | 0.12 |
| pi3/ego_motion / over 2% | 4012 | 77% | 14% | 31% | 50% | 64% | 1.28 | -0.60 | 0.11 |
| pi3/ego_or_ground / none | 749 | 100% | 10% | 27% | 55% | 76% | 1.80 | -0.76 | 0.30 |
| pi3/ego_or_ground / up to 2% | 3149 | 100% | 17% | 36% | 60% | 80% | 1.55 | -0.40 | 0.11 |
| pi3/ego_or_ground / over 2% | 4012 | 100% | 17% | 38% | 62% | 81% | 1.39 | -0.74 | 0.11 |
| pi3/mono_depth.unidepth_v2 / none | 749 | 100% | 11% | 31% | 62% | 83% | 1.53 | -0.32 | 0.30 |
| pi3/mono_depth.unidepth_v2 / up to 2% | 3149 | 100% | 18% | 39% | 63% | 83% | 1.37 | +0.25 | 0.11 |
| pi3/mono_depth.unidepth_v2 / over 2% | 4012 | 100% | 20% | 43% | 66% | 82% | 1.22 | -0.15 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3/lidar / day | 7402 | 100% | 19% | 42% | 65% | 84% | 1.28 | -0.06 | 0.12 |
| pi3/lidar / night | 508 | 100% | 18% | 42% | 60% | 72% | 1.18 | -0.57 | 0.13 |
| pi3/ground_plane / day | 7402 | 100% | 16% | 35% | 60% | 81% | 1.53 | -0.40 | 0.12 |
| pi3/ground_plane / night | 508 | 100% | 18% | 42% | 59% | 68% | 1.24 | -0.31 | 0.14 |
| pi3/ego_motion / day | 7402 | 81% | 14% | 31% | 51% | 67% | 1.40 | -0.51 | 0.12 |
| pi3/ego_motion / night | 508 | 80% | 14% | 32% | 48% | 58% | 1.25 | -0.30 | 0.15 |
| pi3/ego_or_ground / day | 7402 | 100% | 16% | 36% | 61% | 81% | 1.50 | -0.63 | 0.12 |
| pi3/ego_or_ground / night | 508 | 100% | 18% | 40% | 57% | 68% | 1.30 | -0.45 | 0.14 |
| pi3/mono_depth.unidepth_v2 / day | 7402 | 100% | 19% | 40% | 65% | 84% | 1.32 | +0.02 | 0.12 |
| pi3/mono_depth.unidepth_v2 / night | 508 | 100% | 16% | 42% | 58% | 69% | 1.30 | -0.47 | 0.14 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3/lidar / day_clear | 6102 | 100% | 19% | 41% | 65% | 84% | 1.29 | +0.01 | 0.12 |
| pi3/lidar / night | 508 | 100% | 18% | 42% | 60% | 72% | 1.18 | -0.57 | 0.13 |
| pi3/lidar / rain | 1300 | 100% | 18% | 43% | 67% | 83% | 1.21 | -0.35 | 0.19 |
| pi3/ground_plane / day_clear | 6102 | 100% | 16% | 35% | 60% | 81% | 1.53 | -0.28 | 0.11 |
| pi3/ground_plane / night | 508 | 100% | 18% | 42% | 59% | 68% | 1.24 | -0.31 | 0.14 |
| pi3/ground_plane / rain | 1300 | 100% | 14% | 33% | 59% | 82% | 1.55 | -0.84 | 0.18 |
| pi3/ego_motion / day_clear | 6102 | 78% | 14% | 30% | 49% | 64% | 1.38 | -0.40 | 0.11 |
| pi3/ego_motion / night | 508 | 80% | 14% | 32% | 48% | 58% | 1.25 | -0.30 | 0.15 |
| pi3/ego_motion / rain | 1300 | 97% | 14% | 34% | 61% | 79% | 1.46 | -0.89 | 0.18 |
| pi3/ego_or_ground / day_clear | 6102 | 100% | 17% | 36% | 61% | 81% | 1.50 | -0.56 | 0.11 |
| pi3/ego_or_ground / night | 508 | 100% | 18% | 40% | 57% | 68% | 1.30 | -0.45 | 0.14 |
| pi3/ego_or_ground / rain | 1300 | 100% | 14% | 35% | 62% | 81% | 1.47 | -0.91 | 0.18 |
| pi3/mono_depth.unidepth_v2 / day_clear | 6102 | 100% | 19% | 40% | 65% | 83% | 1.33 | +0.00 | 0.12 |
| pi3/mono_depth.unidepth_v2 / night | 508 | 100% | 16% | 42% | 58% | 69% | 1.30 | -0.47 | 0.14 |
| pi3/mono_depth.unidepth_v2 / rain | 1300 | 100% | 17% | 41% | 66% | 85% | 1.25 | +0.08 | 0.19 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** odometry upper bound: `pi3/ego_motion`, `pi3/ego_or_ground`; LiDAR-free: `pi3/ground_plane`, `pi3/mono_depth.unidepth_v2`; LiDAR: `pi3/lidar`.

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3/lidar / boston-seaport | 4564 | 100% | 19% | 41% | 66% | 84% | 1.28 | -0.09 | 0.15 |
| pi3/lidar / singapore-hollandvillage | 508 | 100% | 18% | 42% | 60% | 72% | 1.18 | -0.57 | 0.13 |
| pi3/lidar / singapore-onenorth | 1768 | 100% | 21% | 43% | 65% | 85% | 1.24 | +0.15 | 0.08 |
| pi3/lidar / singapore-queenstown | 1070 | 100% | 18% | 42% | 64% | 80% | 1.30 | -0.27 | 0.12 |
| pi3/ground_plane / boston-seaport | 4564 | 100% | 16% | 34% | 60% | 82% | 1.53 | -0.59 | 0.15 |
| pi3/ground_plane / singapore-hollandvillage | 508 | 100% | 18% | 42% | 59% | 68% | 1.24 | -0.31 | 0.14 |
| pi3/ground_plane / singapore-onenorth | 1768 | 100% | 17% | 37% | 61% | 82% | 1.46 | +0.15 | 0.08 |
| pi3/ground_plane / singapore-queenstown | 1070 | 100% | 16% | 34% | 58% | 77% | 1.63 | -0.27 | 0.12 |
| pi3/ego_motion / boston-seaport | 4564 | 81% | 12% | 29% | 51% | 67% | 1.44 | -0.70 | 0.15 |
| pi3/ego_motion / singapore-hollandvillage | 508 | 80% | 14% | 32% | 48% | 58% | 1.25 | -0.30 | 0.15 |
| pi3/ego_motion / singapore-onenorth | 1768 | 84% | 18% | 35% | 54% | 69% | 1.28 | -0.20 | 0.08 |
| pi3/ego_motion / singapore-queenstown | 1070 | 78% | 13% | 30% | 49% | 62% | 1.42 | -0.23 | 0.10 |
| pi3/ego_or_ground / boston-seaport | 4564 | 100% | 15% | 34% | 61% | 82% | 1.53 | -0.80 | 0.15 |
| pi3/ego_or_ground / singapore-hollandvillage | 508 | 100% | 18% | 40% | 57% | 68% | 1.30 | -0.45 | 0.14 |
| pi3/ego_or_ground / singapore-onenorth | 1768 | 100% | 21% | 40% | 63% | 82% | 1.35 | -0.23 | 0.08 |
| pi3/ego_or_ground / singapore-queenstown | 1070 | 100% | 14% | 36% | 60% | 77% | 1.55 | -0.57 | 0.12 |
| pi3/mono_depth.unidepth_v2 / boston-seaport | 4564 | 100% | 17% | 39% | 65% | 84% | 1.32 | -0.00 | 0.15 |
| pi3/mono_depth.unidepth_v2 / singapore-hollandvillage | 508 | 100% | 16% | 42% | 58% | 69% | 1.30 | -0.47 | 0.14 |
| pi3/mono_depth.unidepth_v2 / singapore-onenorth | 1768 | 100% | 22% | 43% | 65% | 83% | 1.26 | +0.31 | 0.08 |
| pi3/mono_depth.unidepth_v2 / singapore-queenstown | 1070 | 100% | 19% | 39% | 66% | 82% | 1.33 | -0.38 | 0.12 |
