<!-- s5-reporting-set -->
**Set:** val; FULL: 2887 / 2887 clips, 150 / 150 scenes.

S5 official val reporting, FULL cohort: 2887/2887 clips, 150/150 scenes. Code `3bcc7caa8c17454dbb6f008763ee72ffe094022e`; seed 0. Clip SHA256 `c1afa19643e55501f763bf055d861a07e4b599a8735f27f12e9b89618ddcbeed`. Weights `$ROOT/cs543/root/weights/s5_da3_metric`, SHA256 `bbea5b0b3ee389849cffa7ddae89de064a90abd2b055fc5aa99aac68db324776`. Auditable command/dependency record: `$ROOT/cs543/runs/s5/progressive_batches/val_da3_metric_2887_20261211T224217_cpu/evaluation/run.json`.

# Localization, masks = oracle_gt, 2887 clips from 150 scenes

`lifted`: share of scored ground-truth objects with a matched 3D centre (within 4 m when masks come from the detector). R@t: share within t metres in the ground plane. Error statistics are over those objects only. Radial < 0 means nearer to the camera than the box centre.

## Surface median (`center`)

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| da3_metric/lidar / car | 5767 | 100% | 3% | 8% | 30% | 58% | 3.33 | -3.26 | 0.16 |
| da3_metric/lidar / pedestrian | 2143 | 100% | 20% | 38% | 58% | 78% | 1.57 | -0.20 | 0.06 |
| da3_metric/ground_plane / car | 5767 | 100% | 1% | 4% | 15% | 38% | 5.20 | -5.12 | 0.15 |
| da3_metric/ground_plane / pedestrian | 2143 | 100% | 10% | 23% | 40% | 64% | 2.77 | -1.88 | 0.05 |
| da3_metric/native / car | 5767 | 100% | 6% | 17% | 43% | 69% | 2.41 | -2.21 | 0.17 |
| da3_metric/native / pedestrian | 2143 | 100% | 18% | 35% | 55% | 77% | 1.67 | +0.27 | 0.06 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| da3_metric/lidar / car | 8% [7%, 10%] | 30% [26%, 33%] | 58% [54%, 61%] | 3.33 [3.02, 3.63] |
| da3_metric/lidar / pedestrian | 38% [33%, 42%] | 58% [53%, 62%] | 78% [75%, 81%] | 1.57 [1.31, 1.84] |
| da3_metric/ground_plane / car | 4% [3%, 5%] | 15% [12%, 18%] | 38% [34%, 42%] | 5.20 [4.83, 5.68] |
| da3_metric/ground_plane / pedestrian | 23% [19%, 27%] | 40% [35%, 44%] | 64% [60%, 68%] | 2.77 [2.41, 3.16] |
| da3_metric/native / car | 17% [15%, 20%] | 43% [40%, 46%] | 69% [66%, 72%] | 2.41 [2.22, 2.64] |
| da3_metric/native / pedestrian | 35% [30%, 40%] | 55% [50%, 60%] | 77% [74%, 81%] | 1.67 [1.45, 1.97] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| da3_metric/lidar − da3_metric/ground_plane / car | +15 [+12, +18] | -1.87 [-2.14, -1.69] |
| da3_metric/lidar − da3_metric/ground_plane / pedestrian | +18 [+14, +22] | -1.20 [-1.48, -0.94] |
| da3_metric/lidar − da3_metric/native / car | -13 [-16, -11] | +0.92 [+0.74, +1.12] |
| da3_metric/lidar − da3_metric/native / pedestrian | +2 [-0, +5] | -0.10 [-0.28, +0.03] |
| da3_metric/ground_plane − da3_metric/native / car | -28 [-32, -25] | +2.79 [+2.50, +3.17] |
| da3_metric/ground_plane − da3_metric/native / pedestrian | -15 [-21, -11] | +1.10 [+0.78, +1.40] |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| da3_metric/lidar / 0–10 | 273 | 100% | 28% | 54% | 99% | 100% | 0.91 | -0.82 | 0.08 |
| da3_metric/lidar / 10–20 | 1633 | 100% | 12% | 29% | 74% | 95% | 1.54 | -1.41 | 0.11 |
| da3_metric/lidar / 20–30 | 2218 | 100% | 8% | 17% | 40% | 80% | 2.41 | -2.10 | 0.11 |
| da3_metric/lidar / 30–50 | 3786 | 100% | 3% | 7% | 15% | 37% | 5.17 | -4.92 | 0.11 |
| da3_metric/ground_plane / 0–10 | 273 | 100% | 17% | 40% | 84% | 100% | 1.19 | -1.15 | 0.07 |
| da3_metric/ground_plane / 10–20 | 1633 | 100% | 6% | 16% | 41% | 83% | 2.30 | -2.19 | 0.10 |
| da3_metric/ground_plane / 20–30 | 2218 | 100% | 4% | 9% | 21% | 51% | 3.92 | -3.73 | 0.10 |
| da3_metric/ground_plane / 30–50 | 3786 | 100% | 1% | 4% | 9% | 21% | 7.44 | -7.17 | 0.11 |
| da3_metric/native / 0–10 | 273 | 100% | 24% | 64% | 99% | 100% | 0.82 | -0.56 | 0.08 |
| da3_metric/native / 10–20 | 1633 | 100% | 16% | 40% | 80% | 95% | 1.22 | -0.85 | 0.11 |
| da3_metric/native / 20–30 | 2218 | 100% | 10% | 24% | 55% | 86% | 1.83 | -1.32 | 0.11 |
| da3_metric/native / 30–50 | 3786 | 100% | 4% | 10% | 23% | 50% | 4.02 | -3.56 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| da3_metric/lidar / 0–40% | 1231 | 100% | 3% | 8% | 18% | 36% | 5.81 | -5.23 | 0.15 |
| da3_metric/lidar / 40–60% | 892 | 100% | 6% | 11% | 26% | 51% | 3.95 | -3.60 | 0.18 |
| da3_metric/lidar / 60–80% | 1166 | 100% | 8% | 16% | 34% | 63% | 2.90 | -2.66 | 0.16 |
| da3_metric/lidar / 80–100% | 4621 | 100% | 9% | 19% | 45% | 73% | 2.23 | -2.02 | 0.09 |
| da3_metric/ground_plane / 0–40% | 1231 | 100% | 3% | 5% | 11% | 25% | 7.93 | -7.22 | 0.14 |
| da3_metric/ground_plane / 40–60% | 892 | 100% | 3% | 8% | 17% | 36% | 6.04 | -5.61 | 0.17 |
| da3_metric/ground_plane / 60–80% | 1166 | 100% | 3% | 8% | 19% | 41% | 4.83 | -4.67 | 0.14 |
| da3_metric/ground_plane / 80–100% | 4621 | 100% | 4% | 11% | 26% | 53% | 3.70 | -3.51 | 0.08 |
| da3_metric/native / 0–40% | 1231 | 100% | 5% | 10% | 22% | 42% | 4.96 | -3.95 | 0.15 |
| da3_metric/native / 40–60% | 892 | 100% | 6% | 14% | 33% | 59% | 3.20 | -2.50 | 0.19 |
| da3_metric/native / 60–80% | 1166 | 100% | 9% | 22% | 46% | 72% | 2.23 | -1.72 | 0.16 |
| da3_metric/native / 80–100% | 4621 | 100% | 11% | 27% | 55% | 81% | 1.75 | -1.37 | 0.09 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| da3_metric/lidar / car, static | 3468 | 100% | 2% | 8% | 29% | 55% | 3.51 | -3.44 | 0.22 |
| da3_metric/lidar / car, moving | 2285 | 100% | 3% | 9% | 31% | 62% | 3.06 | -2.97 | 0.11 |
| da3_metric/lidar / pedestrian, static | 822 | 100% | 22% | 40% | 61% | 81% | 1.38 | +0.03 | 0.06 |
| da3_metric/lidar / pedestrian, moving | 1320 | 100% | 19% | 36% | 55% | 77% | 1.72 | -0.35 | 0.05 |
| da3_metric/ground_plane / car, static | 3468 | 100% | 1% | 4% | 14% | 36% | 5.53 | -5.44 | 0.20 |
| da3_metric/ground_plane / car, moving | 2285 | 100% | 1% | 5% | 16% | 41% | 4.80 | -4.72 | 0.10 |
| da3_metric/ground_plane / pedestrian, static | 822 | 100% | 11% | 24% | 42% | 66% | 2.60 | -1.35 | 0.05 |
| da3_metric/ground_plane / pedestrian, moving | 1320 | 100% | 10% | 22% | 38% | 63% | 2.92 | -2.20 | 0.05 |
| da3_metric/native / car, static | 3468 | 100% | 5% | 15% | 40% | 67% | 2.57 | -2.33 | 0.23 |
| da3_metric/native / car, moving | 2285 | 100% | 7% | 21% | 47% | 73% | 2.17 | -1.95 | 0.11 |
| da3_metric/native / pedestrian, static | 822 | 100% | 19% | 37% | 58% | 80% | 1.56 | +0.43 | 0.06 |
| da3_metric/native / pedestrian, moving | 1320 | 100% | 16% | 33% | 54% | 76% | 1.77 | +0.13 | 0.06 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| da3_metric/lidar / under 0.5 m/s | 1338 | 100% | 9% | 16% | 42% | 62% | 2.60 | -2.13 | 0.11 |
| da3_metric/lidar / 0.5–5 m/s | 2076 | 100% | 10% | 22% | 44% | 68% | 2.37 | -2.04 | 0.11 |
| da3_metric/lidar / 5 m/s and more | 4496 | 100% | 6% | 14% | 33% | 61% | 3.03 | -2.79 | 0.11 |
| da3_metric/ground_plane / under 0.5 m/s | 1338 | 100% | 3% | 9% | 24% | 48% | 4.30 | -3.34 | 0.10 |
| da3_metric/ground_plane / 0.5–5 m/s | 2076 | 100% | 4% | 11% | 24% | 49% | 4.09 | -3.91 | 0.10 |
| da3_metric/ground_plane / 5 m/s and more | 4496 | 100% | 3% | 8% | 20% | 43% | 4.69 | -4.53 | 0.10 |
| da3_metric/native / under 0.5 m/s | 1338 | 100% | 8% | 18% | 43% | 67% | 2.40 | -1.78 | 0.11 |
| da3_metric/native / 0.5–5 m/s | 2076 | 100% | 12% | 26% | 52% | 76% | 1.88 | -1.42 | 0.12 |
| da3_metric/native / 5 m/s and more | 4496 | 100% | 8% | 21% | 44% | 70% | 2.31 | -1.80 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| da3_metric/lidar / none | 749 | 100% | 5% | 12% | 29% | 55% | 3.61 | -3.42 | 0.26 |
| da3_metric/lidar / up to 2% | 3149 | 100% | 7% | 14% | 34% | 62% | 3.05 | -2.80 | 0.10 |
| da3_metric/lidar / over 2% | 4012 | 100% | 8% | 18% | 42% | 66% | 2.49 | -2.16 | 0.11 |
| da3_metric/ground_plane / none | 749 | 100% | 1% | 4% | 13% | 33% | 6.04 | -5.54 | 0.24 |
| da3_metric/ground_plane / up to 2% | 3149 | 100% | 3% | 8% | 19% | 42% | 4.83 | -4.57 | 0.09 |
| da3_metric/ground_plane / over 2% | 4012 | 100% | 4% | 11% | 25% | 50% | 4.00 | -3.76 | 0.10 |
| da3_metric/native / none | 749 | 100% | 7% | 16% | 38% | 66% | 2.73 | -2.21 | 0.27 |
| da3_metric/native / up to 2% | 3149 | 100% | 8% | 20% | 43% | 71% | 2.34 | -1.83 | 0.10 |
| da3_metric/native / over 2% | 4012 | 100% | 10% | 25% | 50% | 73% | 1.97 | -1.52 | 0.11 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| da3_metric/lidar / day | 7402 | 100% | 8% | 17% | 37% | 63% | 2.82 | -2.49 | 0.11 |
| da3_metric/lidar / night | 508 | 100% | 2% | 8% | 37% | 64% | 2.66 | -2.55 | 0.10 |
| da3_metric/ground_plane / day | 7402 | 100% | 4% | 10% | 22% | 45% | 4.46 | -4.16 | 0.10 |
| da3_metric/ground_plane / night | 508 | 100% | 1% | 3% | 9% | 40% | 5.00 | -4.91 | 0.09 |
| da3_metric/native / day | 7402 | 100% | 9% | 21% | 46% | 71% | 2.24 | -1.73 | 0.11 |
| da3_metric/native / night | 508 | 100% | 11% | 36% | 58% | 70% | 1.44 | -0.99 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| da3_metric/lidar / day_clear | 6102 | 100% | 9% | 18% | 40% | 67% | 2.60 | -2.26 | 0.10 |
| da3_metric/lidar / night | 508 | 100% | 2% | 8% | 37% | 64% | 2.66 | -2.55 | 0.10 |
| da3_metric/lidar / rain | 1300 | 100% | 4% | 9% | 26% | 47% | 4.22 | -4.08 | 0.15 |
| da3_metric/ground_plane / day_clear | 6102 | 100% | 4% | 11% | 24% | 48% | 4.17 | -3.90 | 0.09 |
| da3_metric/ground_plane / night | 508 | 100% | 1% | 3% | 9% | 40% | 5.00 | -4.91 | 0.09 |
| da3_metric/ground_plane / rain | 1300 | 100% | 2% | 5% | 16% | 34% | 6.00 | -5.85 | 0.14 |
| da3_metric/native / day_clear | 6102 | 100% | 10% | 22% | 47% | 73% | 2.18 | -1.62 | 0.11 |
| da3_metric/native / night | 508 | 100% | 11% | 36% | 58% | 70% | 1.44 | -0.99 | 0.12 |
| da3_metric/native / rain | 1300 | 100% | 5% | 16% | 40% | 63% | 2.79 | -2.37 | 0.16 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| da3_metric/lidar / boston-seaport | 4564 | 100% | 6% | 13% | 34% | 60% | 3.11 | -2.88 | 0.13 |
| da3_metric/lidar / singapore-hollandvillage | 508 | 100% | 2% | 8% | 37% | 64% | 2.66 | -2.55 | 0.10 |
| da3_metric/lidar / singapore-onenorth | 1768 | 100% | 13% | 26% | 48% | 73% | 2.09 | -1.50 | 0.08 |
| da3_metric/lidar / singapore-queenstown | 1070 | 100% | 7% | 16% | 35% | 63% | 2.98 | -2.84 | 0.10 |
| da3_metric/ground_plane / boston-seaport | 4564 | 100% | 3% | 8% | 19% | 42% | 4.91 | -4.73 | 0.12 |
| da3_metric/ground_plane / singapore-hollandvillage | 508 | 100% | 1% | 3% | 9% | 40% | 5.00 | -4.91 | 0.09 |
| da3_metric/ground_plane / singapore-onenorth | 1768 | 100% | 7% | 17% | 33% | 58% | 3.23 | -2.46 | 0.08 |
| da3_metric/ground_plane / singapore-queenstown | 1070 | 100% | 3% | 6% | 18% | 39% | 5.12 | -5.07 | 0.09 |
| da3_metric/native / boston-seaport | 4564 | 100% | 7% | 18% | 43% | 70% | 2.34 | -2.01 | 0.14 |
| da3_metric/native / singapore-hollandvillage | 508 | 100% | 11% | 36% | 58% | 70% | 1.44 | -0.99 | 0.12 |
| da3_metric/native / singapore-onenorth | 1768 | 100% | 15% | 30% | 54% | 77% | 1.81 | -0.76 | 0.08 |
| da3_metric/native / singapore-queenstown | 1070 | 100% | 7% | 19% | 41% | 69% | 2.47 | -2.17 | 0.11 |

## Surface median pushed along the ray by the class prior (`center_prior`)

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| da3_metric/lidar / car | 5767 | 100% | 9% | 25% | 44% | 66% | 2.48 | -2.28 | 0.17 |
| da3_metric/lidar / pedestrian | 2143 | 100% | 17% | 34% | 58% | 79% | 1.53 | +0.14 | 0.06 |
| da3_metric/ground_plane / car | 5767 | 100% | 4% | 12% | 25% | 47% | 4.28 | -4.14 | 0.16 |
| da3_metric/ground_plane / pedestrian | 2143 | 100% | 13% | 24% | 42% | 67% | 2.56 | -1.54 | 0.05 |
| da3_metric/native / car | 5767 | 100% | 16% | 34% | 55% | 75% | 1.72 | -1.23 | 0.18 |
| da3_metric/native / pedestrian | 2143 | 100% | 14% | 30% | 55% | 77% | 1.76 | +0.61 | 0.06 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| da3_metric/lidar / car | 25% [22%, 28%] | 44% [40%, 47%] | 66% [63%, 70%] | 2.48 [2.22, 2.77] |
| da3_metric/lidar / pedestrian | 34% [30%, 38%] | 58% [54%, 62%] | 79% [75%, 82%] | 1.53 [1.35, 1.79] |
| da3_metric/ground_plane / car | 12% [9%, 14%] | 25% [22%, 29%] | 47% [43%, 51%] | 4.28 [3.95, 4.76] |
| da3_metric/ground_plane / pedestrian | 24% [21%, 29%] | 42% [38%, 47%] | 67% [62%, 71%] | 2.56 [2.23, 2.94] |
| da3_metric/native / car | 34% [31%, 37%] | 55% [52%, 58%] | 75% [71%, 78%] | 1.72 [1.55, 1.89] |
| da3_metric/native / pedestrian | 30% [26%, 35%] | 55% [50%, 61%] | 77% [73%, 80%] | 1.76 [1.47, 1.99] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| da3_metric/lidar − da3_metric/ground_plane / car | +18 [+16, +20] | -1.81 [-2.08, -1.60] |
| da3_metric/lidar − da3_metric/ground_plane / pedestrian | +16 [+12, +20] | -1.03 [-1.33, -0.78] |
| da3_metric/lidar − da3_metric/native / car | -11 [-14, -9] | +0.76 [+0.61, +0.95] |
| da3_metric/lidar − da3_metric/native / pedestrian | +3 [-0, +5] | -0.23 [-0.35, -0.05] |
| da3_metric/ground_plane − da3_metric/native / car | -29 [-33, -26] | +2.56 [+2.30, +2.93] |
| da3_metric/ground_plane − da3_metric/native / pedestrian | -13 [-18, -8] | +0.80 [+0.54, +1.18] |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| da3_metric/lidar / 0–10 | 273 | 100% | 43% | 89% | 100% | 100% | 0.53 | +0.06 | 0.09 |
| da3_metric/lidar / 10–20 | 1633 | 100% | 22% | 59% | 86% | 96% | 0.87 | -0.49 | 0.11 |
| da3_metric/lidar / 20–30 | 2218 | 100% | 12% | 28% | 56% | 86% | 1.73 | -1.26 | 0.11 |
| da3_metric/lidar / 30–50 | 3786 | 100% | 4% | 9% | 22% | 46% | 4.32 | -4.00 | 0.12 |
| da3_metric/ground_plane / 0–10 | 273 | 100% | 37% | 78% | 99% | 100% | 0.59 | -0.41 | 0.08 |
| da3_metric/ground_plane / 10–20 | 1633 | 100% | 12% | 29% | 62% | 90% | 1.60 | -1.37 | 0.10 |
| da3_metric/ground_plane / 20–30 | 2218 | 100% | 6% | 14% | 30% | 63% | 3.26 | -2.95 | 0.10 |
| da3_metric/ground_plane / 30–50 | 3786 | 100% | 3% | 5% | 11% | 26% | 6.62 | -6.25 | 0.11 |
| da3_metric/native / 0–10 | 273 | 100% | 48% | 82% | 99% | 100% | 0.52 | +0.29 | 0.09 |
| da3_metric/native / 10–20 | 1633 | 100% | 31% | 61% | 86% | 95% | 0.76 | +0.04 | 0.12 |
| da3_metric/native / 20–30 | 2218 | 100% | 17% | 38% | 66% | 88% | 1.36 | -0.44 | 0.12 |
| da3_metric/native / 30–50 | 3786 | 100% | 6% | 15% | 32% | 58% | 3.28 | -2.66 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| da3_metric/lidar / 0–40% | 1231 | 100% | 5% | 11% | 22% | 41% | 5.19 | -4.33 | 0.15 |
| da3_metric/lidar / 40–60% | 892 | 100% | 7% | 16% | 32% | 58% | 3.36 | -2.78 | 0.19 |
| da3_metric/lidar / 60–80% | 1166 | 100% | 10% | 25% | 46% | 71% | 2.25 | -1.78 | 0.16 |
| da3_metric/lidar / 80–100% | 4621 | 100% | 15% | 35% | 58% | 79% | 1.57 | -1.14 | 0.09 |
| da3_metric/ground_plane / 0–40% | 1231 | 100% | 3% | 6% | 13% | 29% | 7.13 | -6.43 | 0.15 |
| da3_metric/ground_plane / 40–60% | 892 | 100% | 5% | 11% | 22% | 40% | 5.28 | -4.74 | 0.18 |
| da3_metric/ground_plane / 60–80% | 1166 | 100% | 5% | 13% | 26% | 50% | 3.96 | -3.78 | 0.15 |
| da3_metric/ground_plane / 80–100% | 4621 | 100% | 9% | 19% | 37% | 61% | 3.01 | -2.67 | 0.08 |
| da3_metric/native / 0–40% | 1231 | 100% | 5% | 13% | 26% | 46% | 4.37 | -3.07 | 0.16 |
| da3_metric/native / 40–60% | 892 | 100% | 7% | 19% | 40% | 65% | 2.65 | -1.75 | 0.20 |
| da3_metric/native / 60–80% | 1166 | 100% | 13% | 31% | 55% | 76% | 1.64 | -0.88 | 0.17 |
| da3_metric/native / 80–100% | 4621 | 100% | 21% | 42% | 65% | 85% | 1.25 | -0.47 | 0.09 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| da3_metric/lidar / car, static | 3468 | 100% | 9% | 24% | 41% | 63% | 2.71 | -2.46 | 0.23 |
| da3_metric/lidar / car, moving | 2285 | 100% | 11% | 27% | 47% | 71% | 2.23 | -1.99 | 0.11 |
| da3_metric/lidar / pedestrian, static | 822 | 100% | 17% | 37% | 61% | 81% | 1.41 | +0.37 | 0.06 |
| da3_metric/lidar / pedestrian, moving | 1320 | 100% | 16% | 32% | 56% | 77% | 1.65 | -0.01 | 0.06 |
| da3_metric/ground_plane / car, static | 3468 | 100% | 4% | 11% | 25% | 44% | 4.58 | -4.46 | 0.21 |
| da3_metric/ground_plane / car, moving | 2285 | 100% | 5% | 12% | 26% | 51% | 3.87 | -3.74 | 0.10 |
| da3_metric/ground_plane / pedestrian, static | 822 | 100% | 14% | 27% | 44% | 68% | 2.39 | -1.01 | 0.05 |
| da3_metric/ground_plane / pedestrian, moving | 1320 | 100% | 13% | 23% | 41% | 66% | 2.76 | -1.86 | 0.05 |
| da3_metric/native / car, static | 3468 | 100% | 14% | 31% | 52% | 72% | 1.85 | -1.35 | 0.24 |
| da3_metric/native / car, moving | 2285 | 100% | 20% | 39% | 59% | 79% | 1.49 | -0.98 | 0.12 |
| da3_metric/native / pedestrian, static | 822 | 100% | 15% | 33% | 57% | 79% | 1.63 | +0.77 | 0.06 |
| da3_metric/native / pedestrian, moving | 1320 | 100% | 14% | 29% | 54% | 75% | 1.81 | +0.46 | 0.06 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| da3_metric/lidar / under 0.5 m/s | 1338 | 100% | 13% | 33% | 50% | 67% | 2.03 | -1.26 | 0.11 |
| da3_metric/lidar / 0.5–5 m/s | 2076 | 100% | 13% | 31% | 53% | 74% | 1.77 | -1.20 | 0.11 |
| da3_metric/lidar / 5 m/s and more | 4496 | 100% | 10% | 24% | 44% | 68% | 2.37 | -1.91 | 0.11 |
| da3_metric/ground_plane / under 0.5 m/s | 1338 | 100% | 8% | 19% | 36% | 53% | 3.66 | -2.45 | 0.10 |
| da3_metric/ground_plane / 0.5–5 m/s | 2076 | 100% | 8% | 16% | 33% | 54% | 3.52 | -3.12 | 0.11 |
| da3_metric/ground_plane / 5 m/s and more | 4496 | 100% | 6% | 13% | 27% | 51% | 3.93 | -3.68 | 0.10 |
| da3_metric/native / under 0.5 m/s | 1338 | 100% | 17% | 34% | 52% | 68% | 1.84 | -0.87 | 0.11 |
| da3_metric/native / 0.5–5 m/s | 2076 | 100% | 17% | 37% | 60% | 79% | 1.51 | -0.54 | 0.12 |
| da3_metric/native / 5 m/s and more | 4496 | 100% | 15% | 31% | 53% | 76% | 1.81 | -0.91 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| da3_metric/lidar / none | 749 | 100% | 7% | 19% | 38% | 63% | 2.88 | -2.48 | 0.28 |
| da3_metric/lidar / up to 2% | 3149 | 100% | 10% | 24% | 43% | 69% | 2.40 | -1.97 | 0.10 |
| da3_metric/lidar / over 2% | 4012 | 100% | 14% | 32% | 52% | 72% | 1.85 | -1.28 | 0.11 |
| da3_metric/ground_plane / none | 749 | 100% | 3% | 9% | 19% | 38% | 5.25 | -4.56 | 0.25 |
| da3_metric/ground_plane / up to 2% | 3149 | 100% | 6% | 13% | 26% | 50% | 3.99 | -3.75 | 0.09 |
| da3_metric/ground_plane / over 2% | 4012 | 100% | 8% | 18% | 35% | 57% | 3.28 | -2.95 | 0.10 |
| da3_metric/native / none | 749 | 100% | 10% | 25% | 46% | 71% | 2.28 | -1.23 | 0.29 |
| da3_metric/native / up to 2% | 3149 | 100% | 14% | 31% | 53% | 75% | 1.84 | -0.98 | 0.10 |
| da3_metric/native / over 2% | 4012 | 100% | 18% | 37% | 58% | 76% | 1.54 | -0.62 | 0.11 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| da3_metric/lidar / day | 7402 | 100% | 11% | 27% | 47% | 70% | 2.22 | -1.63 | 0.11 |
| da3_metric/lidar / night | 508 | 100% | 11% | 31% | 52% | 67% | 1.90 | -1.57 | 0.11 |
| da3_metric/ground_plane / day | 7402 | 100% | 7% | 16% | 30% | 52% | 3.77 | -3.36 | 0.11 |
| da3_metric/ground_plane / night | 508 | 100% | 3% | 6% | 24% | 50% | 4.02 | -3.93 | 0.10 |
| da3_metric/native / day | 7402 | 100% | 15% | 33% | 55% | 76% | 1.75 | -0.86 | 0.12 |
| da3_metric/native / night | 508 | 100% | 29% | 44% | 59% | 71% | 1.33 | -0.02 | 0.12 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| da3_metric/lidar / day_clear | 6102 | 100% | 12% | 29% | 50% | 73% | 2.02 | -1.42 | 0.11 |
| da3_metric/lidar / night | 508 | 100% | 11% | 31% | 52% | 67% | 1.90 | -1.57 | 0.11 |
| da3_metric/lidar / rain | 1300 | 100% | 7% | 20% | 35% | 56% | 3.34 | -3.17 | 0.16 |
| da3_metric/ground_plane / day_clear | 6102 | 100% | 8% | 16% | 32% | 55% | 3.55 | -3.10 | 0.10 |
| da3_metric/ground_plane / night | 508 | 100% | 3% | 6% | 24% | 50% | 4.02 | -3.93 | 0.10 |
| da3_metric/ground_plane / rain | 1300 | 100% | 5% | 12% | 24% | 41% | 5.09 | -4.94 | 0.15 |
| da3_metric/native / day_clear | 6102 | 100% | 15% | 33% | 56% | 77% | 1.69 | -0.75 | 0.11 |
| da3_metric/native / night | 508 | 100% | 29% | 44% | 59% | 71% | 1.33 | -0.02 | 0.12 |
| da3_metric/native / rain | 1300 | 100% | 13% | 31% | 48% | 69% | 2.14 | -1.43 | 0.17 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR-free: `da3_metric/ground_plane`, `da3_metric/native`; LiDAR: `da3_metric/lidar`.

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| da3_metric/lidar / boston-seaport | 4564 | 100% | 11% | 27% | 45% | 67% | 2.41 | -1.94 | 0.14 |
| da3_metric/lidar / singapore-hollandvillage | 508 | 100% | 11% | 31% | 52% | 67% | 1.90 | -1.57 | 0.11 |
| da3_metric/lidar / singapore-onenorth | 1768 | 100% | 14% | 31% | 54% | 77% | 1.72 | -0.78 | 0.08 |
| da3_metric/lidar / singapore-queenstown | 1070 | 100% | 11% | 24% | 46% | 68% | 2.29 | -1.95 | 0.11 |
| da3_metric/ground_plane / boston-seaport | 4564 | 100% | 6% | 15% | 28% | 49% | 4.06 | -3.83 | 0.13 |
| da3_metric/ground_plane / singapore-hollandvillage | 508 | 100% | 3% | 6% | 24% | 50% | 4.02 | -3.93 | 0.10 |
| da3_metric/ground_plane / singapore-onenorth | 1768 | 100% | 10% | 21% | 39% | 64% | 2.86 | -1.83 | 0.08 |
| da3_metric/ground_plane / singapore-queenstown | 1070 | 100% | 5% | 12% | 24% | 47% | 4.40 | -4.23 | 0.10 |
| da3_metric/native / boston-seaport | 4564 | 100% | 14% | 33% | 54% | 75% | 1.75 | -1.08 | 0.14 |
| da3_metric/native / singapore-hollandvillage | 508 | 100% | 29% | 44% | 59% | 71% | 1.33 | -0.02 | 0.12 |
| da3_metric/native / singapore-onenorth | 1768 | 100% | 16% | 33% | 57% | 78% | 1.65 | -0.04 | 0.08 |
| da3_metric/native / singapore-queenstown | 1070 | 100% | 14% | 31% | 53% | 73% | 1.89 | -1.32 | 0.11 |
