<!-- s5-reporting-set -->
**Set:** val; FULL: 2887 / 2887 clips, 150 / 150 scenes.

S5 official val reporting, FULL cohort: 2887/2887 clips, 150/150 scenes. Code `3bcc7caa8c17454dbb6f008763ee72ffe094022e`; seed 0. Clip SHA256 `c1afa19643e55501f763bf055d861a07e4b599a8735f27f12e9b89618ddcbeed`. Weights `$ROOT/cs543/root/weights/s5_unidepth_v2`, SHA256 `ba73d3de735302ccc64a50f1e557122050c4b1893e6060b28dba05d6af3e67c6`. Auditable command/dependency record: `$ROOT/cs543/runs/s5/progressive_batches/val_unidepth_v2_2887_20261211T204909_cpu/evaluation/run.json`.

# Localization, masks = oracle_gt, 2887 clips from 150 scenes

`lifted`: share of scored ground-truth objects with a matched 3D centre (within 4 m when masks come from the detector). R@t: share within t metres in the ground plane. Error statistics are over those objects only. Radial < 0 means nearer to the camera than the box centre.

## Surface median (`center`)

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / car | 5767 | 100% | 9% | 23% | 60% | 85% | 1.74 | -1.53 | 0.18 |
| unidepth_v2/lidar / pedestrian | 2143 | 100% | 30% | 47% | 66% | 81% | 1.12 | +0.16 | 0.06 |
| unidepth_v2/ground_plane / car | 5767 | 100% | 9% | 22% | 55% | 83% | 1.85 | -1.58 | 0.18 |
| unidepth_v2/ground_plane / pedestrian | 2143 | 100% | 25% | 42% | 62% | 80% | 1.31 | +0.12 | 0.06 |
| unidepth_v2/native / car | 5767 | 100% | 11% | 27% | 63% | 85% | 1.60 | -1.30 | 0.19 |
| unidepth_v2/native / pedestrian | 2143 | 100% | 27% | 45% | 65% | 81% | 1.19 | +0.33 | 0.06 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| unidepth_v2/lidar / car | 23% [20%, 26%] | 60% [57%, 63%] | 85% [83%, 87%] | 1.74 [1.66, 1.82] |
| unidepth_v2/lidar / pedestrian | 47% [42%, 52%] | 66% [60%, 70%] | 81% [77%, 84%] | 1.12 [0.93, 1.38] |
| unidepth_v2/ground_plane / car | 22% [19%, 25%] | 55% [52%, 58%] | 83% [81%, 86%] | 1.85 [1.76, 1.95] |
| unidepth_v2/ground_plane / pedestrian | 42% [37%, 46%] | 62% [57%, 66%] | 80% [76%, 83%] | 1.31 [1.14, 1.56] |
| unidepth_v2/native / car | 27% [24%, 30%] | 63% [60%, 67%] | 85% [83%, 87%] | 1.60 [1.52, 1.70] |
| unidepth_v2/native / pedestrian | 45% [40%, 50%] | 65% [60%, 69%] | 81% [77%, 84%] | 1.19 [0.99, 1.39] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| unidepth_v2/lidar − unidepth_v2/ground_plane / car | +5 [+3, +6] | -0.11 [-0.16, -0.06] |
| unidepth_v2/lidar − unidepth_v2/ground_plane / pedestrian | +4 [+2, +5] | -0.19 [-0.30, -0.09] |
| unidepth_v2/lidar − unidepth_v2/native / car | -4 [-6, -2] | +0.14 [+0.09, +0.19] |
| unidepth_v2/lidar − unidepth_v2/native / pedestrian | +1 [-1, +2] | -0.07 [-0.16, +0.03] |
| unidepth_v2/ground_plane − unidepth_v2/native / car | -9 [-11, -6] | +0.26 [+0.18, +0.32] |
| unidepth_v2/ground_plane − unidepth_v2/native / pedestrian | -3 [-5, -1] | +0.12 [+0.01, +0.25] |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / 0–10 | 273 | 100% | 36% | 47% | 97% | 100% | 1.08 | -1.03 | 0.07 |
| unidepth_v2/lidar / 10–20 | 1633 | 100% | 18% | 31% | 75% | 96% | 1.53 | -1.45 | 0.11 |
| unidepth_v2/lidar / 20–30 | 2218 | 100% | 14% | 32% | 65% | 88% | 1.57 | -1.09 | 0.12 |
| unidepth_v2/lidar / 30–50 | 3786 | 100% | 11% | 26% | 51% | 75% | 1.96 | -0.97 | 0.14 |
| unidepth_v2/ground_plane / 0–10 | 273 | 100% | 33% | 48% | 95% | 100% | 1.06 | -1.00 | 0.07 |
| unidepth_v2/ground_plane / 10–20 | 1633 | 100% | 15% | 30% | 69% | 96% | 1.59 | -1.51 | 0.10 |
| unidepth_v2/ground_plane / 20–30 | 2218 | 100% | 13% | 29% | 60% | 87% | 1.65 | -1.17 | 0.12 |
| unidepth_v2/ground_plane / 30–50 | 3786 | 100% | 11% | 24% | 47% | 73% | 2.19 | -1.03 | 0.14 |
| unidepth_v2/native / 0–10 | 273 | 100% | 34% | 49% | 97% | 100% | 1.02 | -0.96 | 0.07 |
| unidepth_v2/native / 10–20 | 1633 | 100% | 18% | 35% | 80% | 96% | 1.39 | -1.26 | 0.11 |
| unidepth_v2/native / 20–30 | 2218 | 100% | 15% | 35% | 68% | 88% | 1.43 | -0.86 | 0.12 |
| unidepth_v2/native / 30–50 | 3786 | 100% | 13% | 28% | 52% | 76% | 1.86 | -0.62 | 0.14 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / 0–40% | 1231 | 100% | 5% | 13% | 28% | 50% | 3.98 | -2.29 | 0.17 |
| unidepth_v2/lidar / 40–60% | 892 | 100% | 7% | 22% | 50% | 78% | 2.00 | -1.14 | 0.23 |
| unidepth_v2/lidar / 60–80% | 1166 | 100% | 12% | 32% | 67% | 85% | 1.46 | -0.96 | 0.18 |
| unidepth_v2/lidar / 80–100% | 4621 | 100% | 19% | 35% | 71% | 94% | 1.47 | -1.06 | 0.09 |
| unidepth_v2/ground_plane / 0–40% | 1231 | 100% | 6% | 12% | 27% | 49% | 4.07 | -2.47 | 0.17 |
| unidepth_v2/ground_plane / 40–60% | 892 | 100% | 8% | 22% | 48% | 74% | 2.06 | -1.15 | 0.23 |
| unidepth_v2/ground_plane / 60–80% | 1166 | 100% | 13% | 28% | 60% | 84% | 1.64 | -1.11 | 0.18 |
| unidepth_v2/ground_plane / 80–100% | 4621 | 100% | 16% | 32% | 66% | 93% | 1.55 | -1.14 | 0.09 |
| unidepth_v2/native / 0–40% | 1231 | 100% | 5% | 13% | 28% | 51% | 3.90 | -2.11 | 0.17 |
| unidepth_v2/native / 40–60% | 892 | 100% | 9% | 25% | 53% | 78% | 1.83 | -0.87 | 0.23 |
| unidepth_v2/native / 60–80% | 1166 | 100% | 14% | 35% | 68% | 85% | 1.37 | -0.76 | 0.18 |
| unidepth_v2/native / 80–100% | 4621 | 100% | 19% | 38% | 74% | 94% | 1.33 | -0.82 | 0.09 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / car, static | 3468 | 100% | 7% | 22% | 56% | 82% | 1.81 | -1.58 | 0.24 |
| unidepth_v2/lidar / car, moving | 2285 | 100% | 11% | 25% | 65% | 90% | 1.67 | -1.45 | 0.12 |
| unidepth_v2/lidar / pedestrian, static | 822 | 100% | 28% | 46% | 66% | 80% | 1.14 | +0.20 | 0.05 |
| unidepth_v2/lidar / pedestrian, moving | 1320 | 100% | 30% | 47% | 66% | 82% | 1.11 | +0.15 | 0.06 |
| unidepth_v2/ground_plane / car, static | 3468 | 100% | 7% | 20% | 52% | 80% | 1.92 | -1.65 | 0.24 |
| unidepth_v2/ground_plane / car, moving | 2285 | 100% | 11% | 25% | 59% | 88% | 1.75 | -1.50 | 0.12 |
| unidepth_v2/ground_plane / pedestrian, static | 822 | 100% | 27% | 43% | 63% | 80% | 1.23 | +0.20 | 0.05 |
| unidepth_v2/ground_plane / pedestrian, moving | 1320 | 100% | 24% | 41% | 61% | 80% | 1.37 | +0.07 | 0.06 |
| unidepth_v2/native / car, static | 3468 | 100% | 10% | 26% | 60% | 83% | 1.69 | -1.37 | 0.24 |
| unidepth_v2/native / car, moving | 2285 | 100% | 12% | 30% | 69% | 90% | 1.50 | -1.19 | 0.12 |
| unidepth_v2/native / pedestrian, static | 822 | 100% | 28% | 45% | 63% | 80% | 1.24 | +0.30 | 0.05 |
| unidepth_v2/native / pedestrian, moving | 1320 | 100% | 26% | 45% | 66% | 81% | 1.17 | +0.35 | 0.06 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / under 0.5 m/s | 1338 | 100% | 14% | 27% | 59% | 81% | 1.77 | -1.41 | 0.12 |
| unidepth_v2/lidar / 0.5–5 m/s | 2076 | 100% | 17% | 33% | 65% | 85% | 1.58 | -0.92 | 0.12 |
| unidepth_v2/lidar / 5 m/s and more | 4496 | 100% | 13% | 29% | 61% | 84% | 1.66 | -1.14 | 0.13 |
| unidepth_v2/ground_plane / under 0.5 m/s | 1338 | 100% | 14% | 26% | 55% | 80% | 1.83 | -1.48 | 0.12 |
| unidepth_v2/ground_plane / 0.5–5 m/s | 2076 | 100% | 14% | 28% | 57% | 84% | 1.74 | -1.12 | 0.12 |
| unidepth_v2/ground_plane / 5 m/s and more | 4496 | 100% | 12% | 27% | 57% | 83% | 1.75 | -1.19 | 0.12 |
| unidepth_v2/native / under 0.5 m/s | 1338 | 100% | 14% | 28% | 60% | 81% | 1.66 | -1.34 | 0.12 |
| unidepth_v2/native / 0.5–5 m/s | 2076 | 100% | 18% | 35% | 67% | 86% | 1.48 | -0.71 | 0.12 |
| unidepth_v2/native / 5 m/s and more | 4496 | 100% | 14% | 32% | 64% | 84% | 1.52 | -0.87 | 0.13 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / none | 749 | 100% | 8% | 22% | 51% | 77% | 1.97 | -1.42 | 0.30 |
| unidepth_v2/lidar / up to 2% | 3149 | 100% | 14% | 32% | 62% | 86% | 1.57 | -0.98 | 0.11 |
| unidepth_v2/lidar / over 2% | 4012 | 100% | 16% | 29% | 62% | 84% | 1.66 | -1.21 | 0.11 |
| unidepth_v2/ground_plane / none | 749 | 100% | 7% | 19% | 47% | 76% | 2.12 | -1.56 | 0.30 |
| unidepth_v2/ground_plane / up to 2% | 3149 | 100% | 14% | 30% | 59% | 84% | 1.67 | -1.01 | 0.11 |
| unidepth_v2/ground_plane / over 2% | 4012 | 100% | 13% | 27% | 57% | 83% | 1.77 | -1.31 | 0.11 |
| unidepth_v2/native / none | 749 | 100% | 9% | 24% | 53% | 78% | 1.90 | -1.28 | 0.30 |
| unidepth_v2/native / up to 2% | 3149 | 100% | 16% | 35% | 65% | 86% | 1.49 | -0.69 | 0.11 |
| unidepth_v2/native / over 2% | 4012 | 100% | 16% | 32% | 65% | 84% | 1.53 | -0.99 | 0.11 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / day | 7402 | 100% | 15% | 30% | 61% | 85% | 1.65 | -1.09 | 0.12 |
| unidepth_v2/lidar / night | 508 | 100% | 8% | 19% | 64% | 76% | 1.70 | -1.51 | 0.12 |
| unidepth_v2/ground_plane / day | 7402 | 100% | 13% | 28% | 57% | 83% | 1.75 | -1.17 | 0.12 |
| unidepth_v2/ground_plane / night | 508 | 100% | 7% | 17% | 55% | 74% | 1.89 | -1.60 | 0.12 |
| unidepth_v2/native / day | 7402 | 100% | 16% | 33% | 64% | 85% | 1.53 | -0.87 | 0.12 |
| unidepth_v2/native / night | 508 | 100% | 6% | 22% | 62% | 75% | 1.59 | -1.26 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / day_clear | 6102 | 100% | 16% | 32% | 62% | 85% | 1.62 | -0.99 | 0.11 |
| unidepth_v2/lidar / night | 508 | 100% | 8% | 19% | 64% | 76% | 1.70 | -1.51 | 0.12 |
| unidepth_v2/lidar / rain | 1300 | 100% | 10% | 23% | 56% | 82% | 1.81 | -1.51 | 0.18 |
| unidepth_v2/ground_plane / day_clear | 6102 | 100% | 15% | 29% | 58% | 84% | 1.70 | -1.05 | 0.11 |
| unidepth_v2/ground_plane / night | 508 | 100% | 7% | 17% | 55% | 74% | 1.89 | -1.60 | 0.12 |
| unidepth_v2/ground_plane / rain | 1300 | 100% | 8% | 22% | 51% | 80% | 1.96 | -1.68 | 0.18 |
| unidepth_v2/native / day_clear | 6102 | 100% | 16% | 33% | 64% | 85% | 1.53 | -0.84 | 0.11 |
| unidepth_v2/native / night | 508 | 100% | 6% | 22% | 62% | 75% | 1.59 | -1.26 | 0.12 |
| unidepth_v2/native / rain | 1300 | 100% | 14% | 32% | 65% | 84% | 1.52 | -1.02 | 0.18 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / boston-seaport | 4564 | 100% | 13% | 28% | 62% | 85% | 1.66 | -1.24 | 0.15 |
| unidepth_v2/lidar / singapore-hollandvillage | 508 | 100% | 8% | 19% | 64% | 76% | 1.70 | -1.51 | 0.12 |
| unidepth_v2/lidar / singapore-onenorth | 1768 | 100% | 20% | 38% | 63% | 85% | 1.47 | -0.50 | 0.08 |
| unidepth_v2/lidar / singapore-queenstown | 1070 | 100% | 13% | 25% | 56% | 83% | 1.82 | -1.30 | 0.12 |
| unidepth_v2/ground_plane / boston-seaport | 4564 | 100% | 12% | 27% | 57% | 83% | 1.77 | -1.34 | 0.15 |
| unidepth_v2/ground_plane / singapore-hollandvillage | 508 | 100% | 7% | 17% | 55% | 74% | 1.89 | -1.60 | 0.12 |
| unidepth_v2/ground_plane / singapore-onenorth | 1768 | 100% | 18% | 34% | 60% | 84% | 1.60 | -0.42 | 0.08 |
| unidepth_v2/ground_plane / singapore-queenstown | 1070 | 100% | 11% | 23% | 53% | 82% | 1.90 | -1.38 | 0.11 |
| unidepth_v2/native / boston-seaport | 4564 | 100% | 14% | 31% | 64% | 85% | 1.53 | -1.07 | 0.15 |
| unidepth_v2/native / singapore-hollandvillage | 508 | 100% | 6% | 22% | 62% | 75% | 1.59 | -1.26 | 0.12 |
| unidepth_v2/native / singapore-onenorth | 1768 | 100% | 22% | 41% | 66% | 85% | 1.33 | -0.15 | 0.08 |
| unidepth_v2/native / singapore-queenstown | 1070 | 100% | 14% | 27% | 59% | 83% | 1.70 | -1.07 | 0.12 |

## Surface median pushed along the ray by the class prior (`center_prior`)

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / car | 5767 | 100% | 18% | 45% | 73% | 86% | 1.11 | -0.55 | 0.19 |
| unidepth_v2/lidar / pedestrian | 2143 | 100% | 26% | 45% | 64% | 81% | 1.20 | +0.50 | 0.06 |
| unidepth_v2/ground_plane / car | 5767 | 100% | 16% | 40% | 69% | 85% | 1.23 | -0.61 | 0.19 |
| unidepth_v2/ground_plane / pedestrian | 2143 | 100% | 23% | 41% | 61% | 80% | 1.34 | +0.45 | 0.06 |
| unidepth_v2/native / car | 5767 | 100% | 19% | 46% | 73% | 86% | 1.09 | -0.32 | 0.19 |
| unidepth_v2/native / pedestrian | 2143 | 100% | 22% | 42% | 63% | 80% | 1.29 | +0.67 | 0.06 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| unidepth_v2/lidar / car | 45% [42%, 49%] | 73% [70%, 76%] | 86% [84%, 88%] | 1.11 [1.04, 1.17] |
| unidepth_v2/lidar / pedestrian | 45% [40%, 51%] | 64% [59%, 69%] | 81% [77%, 84%] | 1.20 [0.96, 1.46] |
| unidepth_v2/ground_plane / car | 40% [37%, 43%] | 69% [66%, 72%] | 85% [83%, 87%] | 1.23 [1.17, 1.31] |
| unidepth_v2/ground_plane / pedestrian | 41% [36%, 46%] | 61% [56%, 66%] | 80% [76%, 83%] | 1.34 [1.12, 1.59] |
| unidepth_v2/native / car | 46% [43%, 49%] | 73% [70%, 75%] | 86% [84%, 88%] | 1.09 [1.02, 1.18] |
| unidepth_v2/native / pedestrian | 42% [37%, 47%] | 63% [58%, 68%] | 80% [76%, 83%] | 1.29 [1.11, 1.50] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| unidepth_v2/lidar − unidepth_v2/ground_plane / car | +4 [+3, +5] | -0.13 [-0.17, -0.10] |
| unidepth_v2/lidar − unidepth_v2/ground_plane / pedestrian | +3 [+1, +4] | -0.14 [-0.22, -0.04] |
| unidepth_v2/lidar − unidepth_v2/native / car | +1 [-1, +2] | +0.01 [-0.04, +0.05] |
| unidepth_v2/lidar − unidepth_v2/native / pedestrian | +1 [-1, +3] | -0.09 [-0.19, +0.01] |
| unidepth_v2/ground_plane − unidepth_v2/native / car | -3 [-5, -2] | +0.14 [+0.08, +0.20] |
| unidepth_v2/ground_plane − unidepth_v2/native / pedestrian | -2 [-3, +0] | +0.05 [-0.06, +0.14] |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / 0–10 | 273 | 100% | 45% | 96% | 100% | 100% | 0.53 | -0.11 | 0.08 |
| unidepth_v2/lidar / 10–20 | 1633 | 100% | 27% | 66% | 93% | 96% | 0.79 | -0.54 | 0.11 |
| unidepth_v2/lidar / 20–30 | 2218 | 100% | 23% | 49% | 77% | 89% | 1.02 | -0.22 | 0.12 |
| unidepth_v2/lidar / 30–50 | 3786 | 100% | 14% | 31% | 55% | 77% | 1.75 | -0.07 | 0.14 |
| unidepth_v2/ground_plane / 0–10 | 273 | 100% | 44% | 92% | 100% | 100% | 0.53 | -0.11 | 0.08 |
| unidepth_v2/ground_plane / 10–20 | 1633 | 100% | 24% | 58% | 92% | 96% | 0.88 | -0.60 | 0.11 |
| unidepth_v2/ground_plane / 20–30 | 2218 | 100% | 19% | 44% | 72% | 89% | 1.16 | -0.32 | 0.12 |
| unidepth_v2/ground_plane / 30–50 | 3786 | 100% | 12% | 27% | 51% | 75% | 1.95 | -0.14 | 0.14 |
| unidepth_v2/native / 0–10 | 273 | 100% | 44% | 96% | 100% | 100% | 0.53 | -0.07 | 0.08 |
| unidepth_v2/native / 10–20 | 1633 | 100% | 29% | 69% | 93% | 96% | 0.74 | -0.38 | 0.11 |
| unidepth_v2/native / 20–30 | 2218 | 100% | 23% | 48% | 75% | 88% | 1.04 | -0.03 | 0.12 |
| unidepth_v2/native / 30–50 | 3786 | 100% | 13% | 29% | 55% | 76% | 1.76 | +0.28 | 0.14 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / 0–40% | 1231 | 100% | 6% | 17% | 32% | 54% | 3.53 | -1.54 | 0.18 |
| unidepth_v2/lidar / 40–60% | 892 | 100% | 12% | 30% | 56% | 80% | 1.68 | -0.29 | 0.23 |
| unidepth_v2/lidar / 60–80% | 1166 | 100% | 22% | 48% | 72% | 86% | 1.07 | -0.15 | 0.19 |
| unidepth_v2/lidar / 80–100% | 4621 | 100% | 25% | 55% | 84% | 94% | 0.89 | -0.17 | 0.10 |
| unidepth_v2/ground_plane / 0–40% | 1231 | 100% | 6% | 15% | 30% | 53% | 3.69 | -1.61 | 0.18 |
| unidepth_v2/ground_plane / 40–60% | 892 | 100% | 11% | 29% | 54% | 78% | 1.80 | -0.30 | 0.23 |
| unidepth_v2/ground_plane / 60–80% | 1166 | 100% | 19% | 41% | 68% | 84% | 1.21 | -0.25 | 0.19 |
| unidepth_v2/ground_plane / 80–100% | 4621 | 100% | 22% | 49% | 79% | 93% | 1.01 | -0.26 | 0.10 |
| unidepth_v2/native / 0–40% | 1231 | 100% | 6% | 14% | 31% | 54% | 3.54 | -1.35 | 0.18 |
| unidepth_v2/native / 40–60% | 892 | 100% | 12% | 32% | 57% | 79% | 1.66 | -0.02 | 0.24 |
| unidepth_v2/native / 60–80% | 1166 | 100% | 23% | 48% | 71% | 86% | 1.08 | +0.05 | 0.19 |
| unidepth_v2/native / 80–100% | 4621 | 100% | 24% | 55% | 82% | 93% | 0.91 | +0.04 | 0.10 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / car, static | 3468 | 100% | 15% | 41% | 69% | 84% | 1.19 | -0.60 | 0.26 |
| unidepth_v2/lidar / car, moving | 2285 | 100% | 22% | 52% | 79% | 90% | 0.96 | -0.47 | 0.13 |
| unidepth_v2/lidar / pedestrian, static | 822 | 100% | 27% | 45% | 65% | 79% | 1.21 | +0.54 | 0.06 |
| unidepth_v2/lidar / pedestrian, moving | 1320 | 100% | 26% | 45% | 64% | 82% | 1.20 | +0.49 | 0.06 |
| unidepth_v2/ground_plane / car, static | 3468 | 100% | 13% | 37% | 66% | 83% | 1.31 | -0.68 | 0.25 |
| unidepth_v2/ground_plane / car, moving | 2285 | 100% | 19% | 45% | 75% | 89% | 1.11 | -0.52 | 0.13 |
| unidepth_v2/ground_plane / pedestrian, static | 822 | 100% | 24% | 43% | 62% | 80% | 1.29 | +0.54 | 0.05 |
| unidepth_v2/ground_plane / pedestrian, moving | 1320 | 100% | 23% | 40% | 61% | 80% | 1.38 | +0.41 | 0.06 |
| unidepth_v2/native / car, static | 3468 | 100% | 16% | 42% | 69% | 84% | 1.18 | -0.40 | 0.26 |
| unidepth_v2/native / car, moving | 2285 | 100% | 24% | 52% | 78% | 89% | 0.96 | -0.21 | 0.13 |
| unidepth_v2/native / pedestrian, static | 822 | 100% | 23% | 42% | 62% | 80% | 1.30 | +0.64 | 0.06 |
| unidepth_v2/native / pedestrian, moving | 1320 | 100% | 21% | 42% | 64% | 80% | 1.28 | +0.69 | 0.06 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / under 0.5 m/s | 1338 | 100% | 18% | 46% | 72% | 82% | 1.08 | -0.51 | 0.12 |
| unidepth_v2/lidar / 0.5–5 m/s | 2076 | 100% | 22% | 47% | 72% | 86% | 1.08 | -0.15 | 0.12 |
| unidepth_v2/lidar / 5 m/s and more | 4496 | 100% | 20% | 44% | 70% | 85% | 1.16 | -0.26 | 0.13 |
| unidepth_v2/ground_plane / under 0.5 m/s | 1338 | 100% | 17% | 42% | 70% | 82% | 1.18 | -0.55 | 0.12 |
| unidepth_v2/ground_plane / 0.5–5 m/s | 2076 | 100% | 19% | 40% | 67% | 84% | 1.27 | -0.32 | 0.12 |
| unidepth_v2/ground_plane / 5 m/s and more | 4496 | 100% | 18% | 40% | 66% | 84% | 1.28 | -0.30 | 0.13 |
| unidepth_v2/native / under 0.5 m/s | 1338 | 100% | 18% | 44% | 72% | 82% | 1.09 | -0.44 | 0.13 |
| unidepth_v2/native / 0.5–5 m/s | 2076 | 100% | 21% | 47% | 71% | 86% | 1.06 | +0.07 | 0.12 |
| unidepth_v2/native / 5 m/s and more | 4496 | 100% | 20% | 44% | 69% | 85% | 1.18 | +0.01 | 0.13 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / none | 749 | 100% | 12% | 32% | 61% | 80% | 1.55 | -0.45 | 0.31 |
| unidepth_v2/lidar / up to 2% | 3149 | 100% | 22% | 45% | 71% | 87% | 1.14 | -0.15 | 0.11 |
| unidepth_v2/lidar / over 2% | 4012 | 100% | 21% | 48% | 72% | 84% | 1.05 | -0.34 | 0.12 |
| unidepth_v2/ground_plane / none | 749 | 100% | 10% | 28% | 55% | 79% | 1.75 | -0.59 | 0.31 |
| unidepth_v2/ground_plane / up to 2% | 3149 | 100% | 19% | 41% | 67% | 85% | 1.28 | -0.17 | 0.11 |
| unidepth_v2/ground_plane / over 2% | 4012 | 100% | 19% | 42% | 69% | 84% | 1.18 | -0.46 | 0.12 |
| unidepth_v2/native / none | 749 | 100% | 13% | 32% | 61% | 81% | 1.49 | -0.30 | 0.32 |
| unidepth_v2/native / up to 2% | 3149 | 100% | 20% | 44% | 69% | 86% | 1.17 | +0.13 | 0.11 |
| unidepth_v2/native / over 2% | 4012 | 100% | 21% | 48% | 72% | 84% | 1.04 | -0.13 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / day | 7402 | 100% | 20% | 45% | 71% | 85% | 1.13 | -0.22 | 0.13 |
| unidepth_v2/lidar / night | 508 | 100% | 21% | 52% | 68% | 76% | 0.95 | -0.54 | 0.13 |
| unidepth_v2/ground_plane / day | 7402 | 100% | 18% | 40% | 67% | 84% | 1.26 | -0.32 | 0.13 |
| unidepth_v2/ground_plane / night | 508 | 100% | 19% | 44% | 64% | 74% | 1.18 | -0.62 | 0.13 |
| unidepth_v2/native / day | 7402 | 100% | 20% | 45% | 70% | 85% | 1.13 | -0.02 | 0.13 |
| unidepth_v2/native / night | 508 | 100% | 27% | 49% | 63% | 73% | 1.03 | -0.28 | 0.13 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / day_clear | 6102 | 100% | 21% | 46% | 71% | 86% | 1.11 | -0.16 | 0.11 |
| unidepth_v2/lidar / night | 508 | 100% | 21% | 52% | 68% | 76% | 0.95 | -0.54 | 0.13 |
| unidepth_v2/lidar / rain | 1300 | 100% | 16% | 40% | 68% | 84% | 1.27 | -0.53 | 0.19 |
| unidepth_v2/ground_plane / day_clear | 6102 | 100% | 18% | 41% | 68% | 85% | 1.23 | -0.23 | 0.11 |
| unidepth_v2/ground_plane / night | 508 | 100% | 19% | 44% | 64% | 74% | 1.18 | -0.62 | 0.13 |
| unidepth_v2/ground_plane / rain | 1300 | 100% | 15% | 37% | 64% | 83% | 1.39 | -0.73 | 0.18 |
| unidepth_v2/native / day_clear | 6102 | 100% | 20% | 45% | 71% | 85% | 1.12 | -0.01 | 0.12 |
| unidepth_v2/native / night | 508 | 100% | 27% | 49% | 63% | 73% | 1.03 | -0.28 | 0.13 |
| unidepth_v2/native / rain | 1300 | 100% | 18% | 43% | 68% | 85% | 1.20 | -0.06 | 0.19 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `unidepth_v2/ground_plane`, `unidepth_v2/native`; LiDAR: `unidepth_v2/lidar`.

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / boston-seaport | 4564 | 100% | 20% | 46% | 72% | 86% | 1.11 | -0.31 | 0.15 |
| unidepth_v2/lidar / singapore-hollandvillage | 508 | 100% | 21% | 52% | 68% | 76% | 0.95 | -0.54 | 0.13 |
| unidepth_v2/lidar / singapore-onenorth | 1768 | 100% | 23% | 45% | 69% | 86% | 1.16 | +0.11 | 0.08 |
| unidepth_v2/lidar / singapore-queenstown | 1070 | 100% | 17% | 41% | 69% | 84% | 1.21 | -0.47 | 0.12 |
| unidepth_v2/ground_plane / boston-seaport | 4564 | 100% | 17% | 41% | 69% | 85% | 1.22 | -0.42 | 0.15 |
| unidepth_v2/ground_plane / singapore-hollandvillage | 508 | 100% | 19% | 44% | 64% | 74% | 1.18 | -0.62 | 0.13 |
| unidepth_v2/ground_plane / singapore-onenorth | 1768 | 100% | 20% | 41% | 65% | 84% | 1.32 | +0.11 | 0.08 |
| unidepth_v2/ground_plane / singapore-queenstown | 1070 | 100% | 15% | 36% | 65% | 82% | 1.37 | -0.56 | 0.12 |
| unidepth_v2/native / boston-seaport | 4564 | 100% | 19% | 46% | 72% | 86% | 1.10 | -0.17 | 0.15 |
| unidepth_v2/native / singapore-hollandvillage | 508 | 100% | 27% | 49% | 63% | 73% | 1.03 | -0.28 | 0.13 |
| unidepth_v2/native / singapore-onenorth | 1768 | 100% | 22% | 44% | 68% | 84% | 1.17 | +0.41 | 0.08 |
| unidepth_v2/native / singapore-queenstown | 1070 | 100% | 17% | 41% | 69% | 82% | 1.22 | -0.28 | 0.12 |
