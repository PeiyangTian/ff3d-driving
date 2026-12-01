# Localization, masks = oracle_gt, 47 clips from 5 scenes

`lifted`: share of scored ground-truth objects with a matched 3D centre (within 4 m when masks come from the detector). R@t: share within t metres in the ground plane. Error statistics are over those objects only. Radial < 0 means nearer to the camera than the box centre.

## Surface median (`center`)

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / car | 175 | 93% | 0% | 11% | 59% | 78% | 1.83 | -1.62 | 0.39 |
| lidar_oracle/native / pedestrian | 118 | 96% | 70% | 76% | 84% | 91% | 0.14 | -0.07 | 0.07 |
| vggt_n1/lidar / car | 175 | 100% | 3% | 10% | 29% | 53% | 3.77 | -3.12 | 0.25 |
| vggt_n1/lidar / pedestrian | 118 | 100% | 19% | 37% | 46% | 61% | 2.39 | +0.18 | 0.06 |
| vggt_n2/lidar / car | 175 | 100% | 2% | 12% | 30% | 52% | 3.54 | -3.07 | 0.25 |
| vggt_n2/lidar / pedestrian | 118 | 100% | 24% | 32% | 47% | 64% | 2.17 | +0.15 | 0.06 |
| vggt_n4/lidar / car | 175 | 100% | 3% | 12% | 31% | 58% | 3.33 | -2.80 | 0.27 |
| vggt_n4/lidar / pedestrian | 118 | 100% | 25% | 38% | 53% | 67% | 1.55 | +0.15 | 0.06 |
| vggt/lidar / car | 175 | 100% | 2% | 15% | 34% | 60% | 2.96 | -2.58 | 0.26 |
| vggt/lidar / pedestrian | 118 | 100% | 21% | 36% | 57% | 73% | 1.43 | +0.25 | 0.06 |

95% intervals from 1000 bootstrap resamples of the 47 clips. Objects in one clip are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| lidar_oracle/native / car | 11% [7%, 16%] | 59% [53%, 67%] | 78% [72%, 84%] | 1.83 [1.70, 1.94] |
| lidar_oracle/native / pedestrian | 76% [69%, 84%] | 84% [76%, 91%] | 91% [85%, 96%] | 0.14 [0.12, 0.17] |
| vggt_n1/lidar / car | 10% [7%, 13%] | 29% [22%, 35%] | 53% [45%, 61%] | 3.77 [3.08, 4.44] |
| vggt_n1/lidar / pedestrian | 37% [23%, 51%] | 46% [32%, 59%] | 61% [46%, 76%] | 2.39 [0.99, 4.46] |
| vggt_n2/lidar / car | 12% [9%, 16%] | 30% [24%, 36%] | 52% [45%, 60%] | 3.54 [2.90, 4.49] |
| vggt_n2/lidar / pedestrian | 32% [18%, 47%] | 47% [33%, 63%] | 64% [49%, 77%] | 2.17 [1.12, 4.38] |
| vggt_n4/lidar / car | 12% [8%, 17%] | 31% [24%, 38%] | 58% [50%, 67%] | 3.33 [2.71, 4.24] |
| vggt_n4/lidar / pedestrian | 38% [25%, 52%] | 53% [38%, 70%] | 67% [52%, 80%] | 1.55 [0.81, 3.10] |
| vggt/lidar / car | 15% [10%, 20%] | 34% [27%, 41%] | 60% [52%, 67%] | 2.96 [2.60, 3.76] |
| vggt/lidar / pedestrian | 36% [21%, 53%] | 57% [42%, 72%] | 73% [60%, 85%] | 1.43 [0.99, 2.60] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| vggt_n1/lidar − vggt_n2/lidar / car | -2 [-5, +2] | +0.23 [-0.44, +0.48] |
| vggt_n1/lidar − vggt_n2/lidar / pedestrian | -2 [-5, +1] | +0.22 [-0.50, +0.58] |
| vggt_n1/lidar − vggt_n4/lidar / car | -3 [-8, +3] | +0.44 [-0.24, +0.88] |
| vggt_n1/lidar − vggt_n4/lidar / pedestrian | -8 [-13, -3] | +0.85 [-0.04, +1.81] |
| vggt_n1/lidar − vggt/lidar / car | -6 [-12, +1] | +0.81 [-0.10, +1.36] |
| vggt_n1/lidar − vggt/lidar / pedestrian | -11 [-21, -3] | +0.96 [-0.03, +2.52] |
| vggt_n2/lidar − vggt_n4/lidar / car | -1 [-5, +3] | +0.21 [-0.25, +0.90] |
| vggt_n2/lidar − vggt_n4/lidar / pedestrian | -6 [-11, -1] | +0.62 [-0.03, +1.76] |
| vggt_n2/lidar − vggt/lidar / car | -4 [-10, +2] | +0.58 [-0.12, +1.40] |
| vggt_n2/lidar − vggt/lidar / pedestrian | -9 [-19, +0] | +0.73 [-0.01, +2.46] |
| vggt_n4/lidar − vggt/lidar / car | -3 [-6, +0] | +0.37 [-0.09, +0.70] |
| vggt_n4/lidar − vggt/lidar / pedestrian | -3 [-11, +3] | +0.11 [-0.36, +1.12] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / 0–10 | 23 | 100% | 78% | 87% | 100% | 100% | 0.12 | -0.09 | 0.07 |
| lidar_oracle/native / 10–20 | 72 | 100% | 38% | 50% | 86% | 99% | 0.99 | -0.89 | 0.15 |
| lidar_oracle/native / 20–30 | 106 | 97% | 26% | 38% | 73% | 85% | 1.39 | -0.97 | 0.17 |
| lidar_oracle/native / 30–50 | 92 | 84% | 11% | 15% | 45% | 64% | 1.97 | -1.58 | 0.35 |
| vggt_n1/lidar / 0–10 | 23 | 100% | 17% | 48% | 61% | 65% | 1.42 | +1.42 | 0.09 |
| vggt_n1/lidar / 10–20 | 72 | 100% | 18% | 40% | 69% | 82% | 1.46 | -0.42 | 0.12 |
| vggt_n1/lidar / 20–30 | 106 | 100% | 8% | 18% | 32% | 69% | 2.97 | -2.25 | 0.12 |
| vggt_n1/lidar / 30–50 | 92 | 100% | 2% | 3% | 7% | 18% | 6.45 | -5.89 | 0.14 |
| vggt_n2/lidar / 0–10 | 23 | 100% | 26% | 39% | 61% | 61% | 1.30 | +1.29 | 0.09 |
| vggt_n2/lidar / 10–20 | 72 | 100% | 19% | 38% | 71% | 82% | 1.41 | -0.43 | 0.12 |
| vggt_n2/lidar / 20–30 | 106 | 100% | 9% | 19% | 33% | 67% | 2.87 | -2.12 | 0.10 |
| vggt_n2/lidar / 30–50 | 92 | 100% | 2% | 3% | 10% | 25% | 5.77 | -5.72 | 0.14 |
| vggt_n4/lidar / 0–10 | 23 | 100% | 30% | 57% | 61% | 61% | 0.76 | +0.76 | 0.09 |
| vggt_n4/lidar / 10–20 | 72 | 100% | 22% | 40% | 75% | 88% | 1.15 | -0.43 | 0.12 |
| vggt_n4/lidar / 20–30 | 106 | 100% | 9% | 19% | 38% | 70% | 2.63 | -2.03 | 0.13 |
| vggt_n4/lidar / 30–50 | 92 | 100% | 1% | 4% | 11% | 32% | 5.38 | -5.29 | 0.15 |
| vggt/lidar / 0–10 | 23 | 100% | 39% | 61% | 74% | 74% | 0.58 | +0.58 | 0.08 |
| vggt/lidar / 10–20 | 72 | 100% | 21% | 40% | 79% | 88% | 1.21 | -0.50 | 0.13 |
| vggt/lidar / 20–30 | 106 | 100% | 3% | 19% | 37% | 70% | 2.61 | -1.87 | 0.12 |
| vggt/lidar / 30–50 | 92 | 100% | 2% | 7% | 15% | 40% | 5.19 | -4.78 | 0.17 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / 0–40% | 48 | 83% | 8% | 21% | 38% | 54% | 2.24 | -1.83 | 0.17 |
| lidar_oracle/native / 40–60% | 33 | 91% | 12% | 21% | 61% | 76% | 1.81 | -1.11 | 0.45 |
| lidar_oracle/native / 60–80% | 40 | 88% | 25% | 32% | 75% | 78% | 1.37 | -1.05 | 0.29 |
| lidar_oracle/native / 80–100% | 172 | 99% | 38% | 47% | 78% | 94% | 1.08 | -0.81 | 0.13 |
| vggt_n1/lidar / 0–40% | 48 | 100% | 6% | 8% | 10% | 35% | 5.38 | -4.61 | 0.12 |
| vggt_n1/lidar / 40–60% | 33 | 100% | 6% | 6% | 18% | 36% | 4.86 | -4.50 | 0.29 |
| vggt_n1/lidar / 60–80% | 40 | 100% | 8% | 22% | 42% | 70% | 2.49 | -2.18 | 0.23 |
| vggt_n1/lidar / 80–100% | 172 | 100% | 12% | 27% | 44% | 62% | 2.60 | -0.54 | 0.09 |
| vggt_n2/lidar / 0–40% | 48 | 100% | 6% | 12% | 19% | 35% | 5.53 | -4.43 | 0.13 |
| vggt_n2/lidar / 40–60% | 33 | 100% | 6% | 6% | 21% | 36% | 5.03 | -4.67 | 0.29 |
| vggt_n2/lidar / 60–80% | 40 | 100% | 15% | 20% | 42% | 65% | 2.29 | -2.08 | 0.23 |
| vggt_n2/lidar / 80–100% | 172 | 100% | 12% | 25% | 44% | 65% | 2.39 | -0.84 | 0.09 |
| vggt_n4/lidar / 0–40% | 48 | 100% | 6% | 12% | 21% | 33% | 5.30 | -4.84 | 0.14 |
| vggt_n4/lidar / 40–60% | 33 | 100% | 3% | 6% | 21% | 42% | 5.28 | -4.96 | 0.29 |
| vggt_n4/lidar / 60–80% | 40 | 100% | 18% | 22% | 45% | 68% | 2.23 | -2.02 | 0.23 |
| vggt_n4/lidar / 80–100% | 172 | 100% | 13% | 28% | 48% | 72% | 2.15 | -0.64 | 0.10 |
| vggt/lidar / 0–40% | 48 | 100% | 6% | 17% | 21% | 42% | 4.98 | -4.63 | 0.16 |
| vggt/lidar / 40–60% | 33 | 100% | 3% | 6% | 21% | 45% | 4.88 | -4.20 | 0.29 |
| vggt/lidar / 60–80% | 40 | 100% | 12% | 32% | 48% | 72% | 2.09 | -1.64 | 0.24 |
| vggt/lidar / 80–100% | 172 | 100% | 12% | 27% | 53% | 74% | 1.89 | -0.66 | 0.10 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / car, static | 133 | 92% | 0% | 10% | 59% | 73% | 1.79 | -1.58 | 0.40 |
| lidar_oracle/native / car, moving | 42 | 95% | 0% | 17% | 62% | 93% | 1.94 | -1.84 | 0.32 |
| lidar_oracle/native / pedestrian, static | 30 | 97% | 67% | 77% | 83% | 90% | 0.12 | -0.08 | 0.05 |
| lidar_oracle/native / pedestrian, moving | 88 | 95% | 72% | 76% | 84% | 91% | 0.15 | -0.06 | 0.08 |
| vggt_n1/lidar / car, static | 133 | 100% | 2% | 7% | 23% | 50% | 4.01 | -3.84 | 0.27 |
| vggt_n1/lidar / car, moving | 42 | 100% | 5% | 21% | 45% | 62% | 2.46 | -0.51 | 0.19 |
| vggt_n1/lidar / pedestrian, static | 30 | 100% | 30% | 53% | 67% | 70% | 0.71 | -0.13 | 0.04 |
| vggt_n1/lidar / pedestrian, moving | 88 | 100% | 16% | 32% | 39% | 58% | 3.10 | +0.39 | 0.07 |
| vggt_n2/lidar / car, static | 133 | 100% | 2% | 8% | 26% | 48% | 4.17 | -4.16 | 0.26 |
| vggt_n2/lidar / car, moving | 42 | 100% | 2% | 26% | 43% | 64% | 2.35 | -0.61 | 0.20 |
| vggt_n2/lidar / pedestrian, static | 30 | 100% | 40% | 47% | 67% | 70% | 1.09 | -0.00 | 0.04 |
| vggt_n2/lidar / pedestrian, moving | 88 | 100% | 18% | 27% | 41% | 62% | 3.15 | +0.25 | 0.07 |
| vggt_n4/lidar / car, static | 133 | 100% | 2% | 6% | 26% | 53% | 3.78 | -3.64 | 0.28 |
| vggt_n4/lidar / car, moving | 42 | 100% | 7% | 31% | 48% | 71% | 2.13 | -0.37 | 0.23 |
| vggt_n4/lidar / pedestrian, static | 30 | 100% | 40% | 53% | 67% | 70% | 0.86 | -0.19 | 0.05 |
| vggt_n4/lidar / pedestrian, moving | 88 | 100% | 19% | 33% | 49% | 66% | 2.15 | +0.31 | 0.06 |
| vggt/lidar / car, static | 133 | 100% | 0% | 10% | 29% | 57% | 3.47 | -3.15 | 0.28 |
| vggt/lidar / car, moving | 42 | 100% | 10% | 31% | 52% | 69% | 1.94 | -0.54 | 0.24 |
| vggt/lidar / pedestrian, static | 30 | 100% | 30% | 50% | 70% | 73% | 1.02 | +0.04 | 0.04 |
| vggt/lidar / pedestrian, moving | 88 | 100% | 18% | 32% | 52% | 73% | 1.77 | +0.38 | 0.07 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / under 0.5 m/s | 35 | 97% | 63% | 80% | 97% | 97% | 0.21 | -0.15 | 0.09 |
| lidar_oracle/native / 0.5–5 m/s | 130 | 93% | 25% | 32% | 71% | 82% | 1.44 | -1.07 | 0.19 |
| lidar_oracle/native / 5 m/s and more | 128 | 94% | 23% | 31% | 60% | 80% | 1.72 | -1.37 | 0.19 |
| vggt_n1/lidar / under 0.5 m/s | 35 | 100% | 11% | 37% | 46% | 57% | 2.49 | +1.16 | 0.11 |
| vggt_n1/lidar / 0.5–5 m/s | 130 | 100% | 12% | 23% | 41% | 70% | 2.60 | -1.62 | 0.15 |
| vggt_n1/lidar / 5 m/s and more | 128 | 100% | 7% | 15% | 27% | 41% | 4.63 | -3.86 | 0.10 |
| vggt_n2/lidar / under 0.5 m/s | 35 | 100% | 17% | 37% | 46% | 51% | 2.80 | +1.00 | 0.10 |
| vggt_n2/lidar / 0.5–5 m/s | 130 | 100% | 13% | 20% | 45% | 70% | 2.32 | -1.43 | 0.14 |
| vggt_n2/lidar / 5 m/s and more | 128 | 100% | 7% | 16% | 27% | 45% | 4.62 | -3.41 | 0.10 |
| vggt_n4/lidar / under 0.5 m/s | 35 | 100% | 23% | 49% | 54% | 63% | 1.19 | +0.53 | 0.11 |
| vggt_n4/lidar / 0.5–5 m/s | 130 | 100% | 15% | 25% | 48% | 71% | 2.16 | -1.42 | 0.15 |
| vggt_n4/lidar / 5 m/s and more | 128 | 100% | 5% | 13% | 29% | 52% | 3.87 | -2.89 | 0.10 |
| vggt/lidar / under 0.5 m/s | 35 | 100% | 34% | 57% | 66% | 71% | 0.67 | +0.32 | 0.11 |
| vggt/lidar / 0.5–5 m/s | 130 | 100% | 8% | 24% | 47% | 70% | 2.13 | -1.31 | 0.15 |
| vggt/lidar / 5 m/s and more | 128 | 100% | 5% | 14% | 34% | 59% | 3.11 | -2.61 | 0.12 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / none | 53 | 96% | 0% | 11% | 57% | 75% | 1.83 | -1.61 | 0.49 |
| lidar_oracle/native / up to 2% | 34 | 85% | 18% | 21% | 68% | 82% | 1.71 | -1.63 | 0.19 |
| lidar_oracle/native / over 2% | 206 | 95% | 37% | 47% | 73% | 85% | 1.00 | -0.24 | 0.13 |
| vggt_n1/lidar / none | 53 | 100% | 6% | 11% | 36% | 55% | 3.29 | -3.28 | 0.28 |
| vggt_n1/lidar / up to 2% | 34 | 100% | 3% | 18% | 26% | 50% | 4.02 | -3.78 | 0.14 |
| vggt_n1/lidar / over 2% | 206 | 100% | 12% | 24% | 37% | 57% | 3.10 | -0.72 | 0.09 |
| vggt_n2/lidar / none | 53 | 100% | 6% | 11% | 36% | 53% | 3.55 | -3.54 | 0.29 |
| vggt_n2/lidar / up to 2% | 34 | 100% | 9% | 12% | 32% | 50% | 4.07 | -3.75 | 0.13 |
| vggt_n2/lidar / over 2% | 206 | 100% | 13% | 24% | 38% | 59% | 2.98 | -0.76 | 0.09 |
| vggt_n4/lidar / none | 53 | 100% | 4% | 8% | 34% | 53% | 3.65 | -3.64 | 0.28 |
| vggt_n4/lidar / up to 2% | 34 | 100% | 12% | 21% | 35% | 74% | 2.54 | -2.51 | 0.15 |
| vggt_n4/lidar / over 2% | 206 | 100% | 14% | 27% | 43% | 62% | 2.51 | -0.80 | 0.10 |
| vggt/lidar / none | 53 | 100% | 0% | 11% | 36% | 55% | 3.66 | -3.66 | 0.29 |
| vggt/lidar / up to 2% | 34 | 100% | 9% | 21% | 38% | 71% | 2.62 | -2.35 | 0.16 |
| vggt/lidar / over 2% | 206 | 100% | 13% | 27% | 46% | 67% | 2.26 | -0.75 | 0.11 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / day | 234 | 93% | 27% | 37% | 69% | 82% | 1.47 | -1.03 | 0.17 |
| lidar_oracle/native / night | 59 | 97% | 32% | 39% | 71% | 85% | 1.35 | -0.26 | 0.13 |
| vggt_n1/lidar / day | 234 | 100% | 10% | 22% | 37% | 53% | 3.50 | -1.79 | 0.12 |
| vggt_n1/lidar / night | 59 | 100% | 7% | 17% | 31% | 66% | 2.74 | -1.42 | 0.12 |
| vggt_n2/lidar / day | 234 | 100% | 12% | 21% | 38% | 53% | 3.32 | -1.80 | 0.12 |
| vggt_n2/lidar / night | 59 | 100% | 5% | 17% | 36% | 73% | 3.07 | -1.92 | 0.11 |
| vggt_n4/lidar / day | 234 | 100% | 12% | 23% | 40% | 58% | 2.99 | -1.71 | 0.13 |
| vggt_n4/lidar / night | 59 | 100% | 10% | 20% | 41% | 75% | 2.28 | -1.45 | 0.11 |
| vggt/lidar / day | 234 | 100% | 11% | 25% | 43% | 62% | 2.61 | -1.45 | 0.14 |
| vggt/lidar / night | 59 | 100% | 5% | 19% | 44% | 78% | 2.29 | -1.25 | 0.11 |

## Surface median pushed along the ray by the class prior (`center_prior`)

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / car | 175 | 93% | 11% | 45% | 74% | 78% | 1.01 | -0.64 | 0.41 |
| lidar_oracle/native / pedestrian | 118 | 96% | 69% | 80% | 85% | 91% | 0.32 | +0.27 | 0.07 |
| vggt_n1/lidar / car | 175 | 100% | 6% | 21% | 38% | 63% | 2.81 | -2.14 | 0.26 |
| vggt_n1/lidar / pedestrian | 118 | 100% | 19% | 34% | 46% | 62% | 2.40 | +0.52 | 0.06 |
| vggt_n2/lidar / car | 175 | 100% | 7% | 19% | 39% | 62% | 2.93 | -2.09 | 0.26 |
| vggt_n2/lidar / pedestrian | 118 | 100% | 17% | 32% | 48% | 62% | 2.31 | +0.49 | 0.06 |
| vggt_n4/lidar / car | 175 | 100% | 6% | 21% | 42% | 64% | 2.46 | -1.82 | 0.29 |
| vggt_n4/lidar / pedestrian | 118 | 100% | 17% | 38% | 54% | 68% | 1.50 | +0.49 | 0.06 |
| vggt/lidar / car | 175 | 100% | 13% | 25% | 49% | 66% | 2.11 | -1.60 | 0.29 |
| vggt/lidar / pedestrian | 118 | 100% | 19% | 37% | 56% | 72% | 1.49 | +0.59 | 0.07 |

95% intervals from 1000 bootstrap resamples of the 47 clips. Objects in one clip are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| lidar_oracle/native / car | 45% [37%, 53%] | 74% [68%, 80%] | 78% [73%, 84%] | 1.01 [0.95, 1.06] |
| lidar_oracle/native / pedestrian | 80% [71%, 87%] | 85% [76%, 92%] | 91% [85%, 96%] | 0.32 [0.29, 0.37] |
| vggt_n1/lidar / car | 21% [16%, 27%] | 38% [32%, 45%] | 63% [55%, 71%] | 2.81 [2.22, 3.54] |
| vggt_n1/lidar / pedestrian | 34% [20%, 48%] | 46% [31%, 62%] | 62% [46%, 76%] | 2.40 [1.14, 4.56] |
| vggt_n2/lidar / car | 19% [14%, 26%] | 39% [33%, 47%] | 62% [55%, 70%] | 2.93 [2.22, 3.53] |
| vggt_n2/lidar / pedestrian | 32% [18%, 47%] | 48% [33%, 65%] | 62% [47%, 75%] | 2.31 [1.07, 4.55] |
| vggt_n4/lidar / car | 21% [15%, 26%] | 42% [35%, 49%] | 64% [56%, 72%] | 2.46 [2.03, 3.39] |
| vggt_n4/lidar / pedestrian | 38% [24%, 53%] | 54% [39%, 71%] | 68% [54%, 80%] | 1.50 [0.98, 3.20] |
| vggt/lidar / car | 25% [19%, 32%] | 49% [41%, 56%] | 66% [58%, 73%] | 2.11 [1.68, 2.79] |
| vggt/lidar / pedestrian | 37% [24%, 50%] | 56% [41%, 71%] | 72% [59%, 84%] | 1.49 [1.02, 2.73] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| vggt_n1/lidar − vggt_n2/lidar / car | -1 [-6, +3] | -0.12 [-0.40, +0.38] |
| vggt_n1/lidar − vggt_n2/lidar / pedestrian | -3 [-5, +0] | +0.08 [-0.38, +0.69] |
| vggt_n1/lidar − vggt_n4/lidar / car | -3 [-9, +2] | +0.35 [-0.21, +0.88] |
| vggt_n1/lidar − vggt_n4/lidar / pedestrian | -8 [-18, -1] | +0.89 [+0.06, +1.98] |
| vggt_n1/lidar − vggt/lidar / car | -10 [-17, -3] | +0.70 [+0.01, +1.36] |
| vggt_n1/lidar − vggt/lidar / pedestrian | -10 [-20, -2] | +0.91 [-0.07, +2.47] |
| vggt_n2/lidar − vggt_n4/lidar / car | -2 [-6, +2] | +0.47 [-0.15, +0.87] |
| vggt_n2/lidar − vggt_n4/lidar / pedestrian | -6 [-15, +3] | +0.81 [-0.03, +1.85] |
| vggt_n2/lidar − vggt/lidar / car | -9 [-16, -2] | +0.82 [+0.10, +1.30] |
| vggt_n2/lidar − vggt/lidar / pedestrian | -8 [-18, +0] | +0.83 [-0.12, +2.55] |
| vggt_n4/lidar − vggt/lidar / car | -7 [-11, -2] | +0.35 [-0.00, +0.72] |
| vggt_n4/lidar − vggt/lidar / pedestrian | -2 [-10, +7] | +0.02 [-0.49, +0.93] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / 0–10 | 23 | 100% | 78% | 96% | 100% | 100% | 0.30 | +0.24 | 0.08 |
| lidar_oracle/native / 10–20 | 72 | 100% | 47% | 79% | 93% | 99% | 0.53 | +0.01 | 0.16 |
| lidar_oracle/native / 20–30 | 106 | 97% | 35% | 58% | 81% | 86% | 0.81 | -0.03 | 0.18 |
| lidar_oracle/native / 30–50 | 92 | 84% | 14% | 34% | 59% | 64% | 1.19 | -0.60 | 0.36 |
| vggt_n1/lidar / 0–10 | 23 | 100% | 13% | 35% | 61% | 61% | 1.76 | +1.76 | 0.09 |
| vggt_n1/lidar / 10–20 | 72 | 100% | 25% | 60% | 69% | 82% | 0.83 | +0.23 | 0.13 |
| vggt_n1/lidar / 20–30 | 106 | 100% | 10% | 22% | 43% | 77% | 2.22 | -1.41 | 0.12 |
| vggt_n1/lidar / 30–50 | 92 | 100% | 0% | 3% | 12% | 30% | 5.59 | -4.96 | 0.15 |
| vggt_n2/lidar / 0–10 | 23 | 100% | 13% | 30% | 61% | 61% | 1.64 | +1.63 | 0.09 |
| vggt_n2/lidar / 10–20 | 72 | 100% | 25% | 54% | 71% | 82% | 0.91 | +0.18 | 0.13 |
| vggt_n2/lidar / 20–30 | 106 | 100% | 11% | 21% | 47% | 75% | 2.22 | -1.31 | 0.11 |
| vggt_n2/lidar / 30–50 | 92 | 100% | 0% | 4% | 12% | 33% | 4.89 | -4.76 | 0.15 |
| vggt_n4/lidar / 0–10 | 23 | 100% | 13% | 39% | 61% | 61% | 1.17 | +1.13 | 0.10 |
| vggt_n4/lidar / 10–20 | 72 | 100% | 29% | 64% | 78% | 86% | 0.78 | +0.15 | 0.12 |
| vggt_n4/lidar / 20–30 | 106 | 100% | 6% | 20% | 51% | 74% | 1.91 | -1.18 | 0.13 |
| vggt_n4/lidar / 30–50 | 92 | 100% | 1% | 5% | 14% | 41% | 4.58 | -4.33 | 0.15 |
| vggt/lidar / 0–10 | 23 | 100% | 22% | 48% | 74% | 74% | 1.09 | +1.09 | 0.08 |
| vggt/lidar / 10–20 | 72 | 100% | 33% | 67% | 78% | 86% | 0.78 | +0.29 | 0.13 |
| vggt/lidar / 20–30 | 106 | 100% | 11% | 18% | 50% | 74% | 2.01 | -0.89 | 0.12 |
| vggt/lidar / 30–50 | 92 | 100% | 4% | 11% | 27% | 47% | 4.41 | -3.80 | 0.17 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / 0–40% | 48 | 83% | 10% | 23% | 44% | 58% | 1.91 | -0.86 | 0.18 |
| lidar_oracle/native / 40–60% | 33 | 91% | 15% | 42% | 67% | 73% | 1.04 | -0.19 | 0.46 |
| lidar_oracle/native / 60–80% | 40 | 88% | 30% | 68% | 78% | 78% | 0.59 | -0.11 | 0.30 |
| lidar_oracle/native / 80–100% | 172 | 99% | 47% | 70% | 91% | 94% | 0.57 | +0.14 | 0.13 |
| vggt_n1/lidar / 0–40% | 48 | 100% | 4% | 6% | 19% | 42% | 5.11 | -3.72 | 0.13 |
| vggt_n1/lidar / 40–60% | 33 | 100% | 9% | 12% | 24% | 52% | 3.88 | -3.70 | 0.30 |
| vggt_n1/lidar / 60–80% | 40 | 100% | 12% | 38% | 57% | 72% | 1.57 | -1.20 | 0.24 |
| vggt_n1/lidar / 80–100% | 172 | 100% | 13% | 32% | 47% | 68% | 2.16 | -0.05 | 0.10 |
| vggt_n2/lidar / 0–40% | 48 | 100% | 6% | 12% | 21% | 42% | 4.89 | -3.45 | 0.13 |
| vggt_n2/lidar / 40–60% | 33 | 100% | 6% | 12% | 24% | 48% | 4.06 | -3.69 | 0.29 |
| vggt_n2/lidar / 60–80% | 40 | 100% | 12% | 38% | 52% | 70% | 1.81 | -1.27 | 0.24 |
| vggt_n2/lidar / 80–100% | 172 | 100% | 13% | 27% | 51% | 69% | 1.90 | -0.13 | 0.09 |
| vggt_n4/lidar / 0–40% | 48 | 100% | 2% | 6% | 21% | 44% | 4.68 | -3.94 | 0.15 |
| vggt_n4/lidar / 40–60% | 33 | 100% | 9% | 12% | 30% | 48% | 4.30 | -3.98 | 0.30 |
| vggt_n4/lidar / 60–80% | 40 | 100% | 18% | 40% | 57% | 72% | 1.51 | -1.13 | 0.23 |
| vggt_n4/lidar / 80–100% | 172 | 100% | 12% | 34% | 55% | 73% | 1.65 | +0.00 | 0.10 |
| vggt/lidar / 0–40% | 48 | 100% | 4% | 15% | 31% | 46% | 4.22 | -3.65 | 0.17 |
| vggt/lidar / 40–60% | 33 | 100% | 12% | 12% | 33% | 52% | 3.90 | -3.23 | 0.30 |
| vggt/lidar / 60–80% | 40 | 100% | 18% | 40% | 65% | 75% | 1.40 | -0.66 | 0.25 |
| vggt/lidar / 80–100% | 172 | 100% | 19% | 35% | 58% | 76% | 1.43 | +0.08 | 0.10 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / car, static | 133 | 92% | 11% | 45% | 69% | 74% | 1.01 | -0.60 | 0.41 |
| lidar_oracle/native / car, moving | 42 | 95% | 14% | 43% | 90% | 93% | 1.01 | -0.87 | 0.34 |
| lidar_oracle/native / pedestrian, static | 30 | 97% | 70% | 83% | 87% | 90% | 0.31 | +0.26 | 0.05 |
| lidar_oracle/native / pedestrian, moving | 88 | 95% | 69% | 78% | 84% | 91% | 0.32 | +0.28 | 0.08 |
| vggt_n1/lidar / car, static | 133 | 100% | 6% | 19% | 35% | 62% | 3.08 | -2.86 | 0.28 |
| vggt_n1/lidar / car, moving | 42 | 100% | 5% | 29% | 48% | 67% | 2.12 | +0.47 | 0.19 |
| vggt_n1/lidar / pedestrian, static | 30 | 100% | 30% | 57% | 67% | 70% | 0.92 | +0.21 | 0.04 |
| vggt_n1/lidar / pedestrian, moving | 88 | 100% | 15% | 26% | 39% | 59% | 2.94 | +0.73 | 0.07 |
| vggt_n2/lidar / car, static | 133 | 100% | 6% | 20% | 35% | 61% | 3.20 | -3.18 | 0.27 |
| vggt_n2/lidar / car, moving | 42 | 100% | 12% | 19% | 55% | 67% | 1.84 | +0.37 | 0.20 |
| vggt_n2/lidar / pedestrian, static | 30 | 100% | 20% | 50% | 63% | 70% | 0.92 | +0.34 | 0.04 |
| vggt_n2/lidar / pedestrian, moving | 88 | 100% | 16% | 26% | 43% | 59% | 2.85 | +0.59 | 0.07 |
| vggt_n4/lidar / car, static | 133 | 100% | 6% | 20% | 38% | 62% | 2.83 | -2.66 | 0.29 |
| vggt_n4/lidar / car, moving | 42 | 100% | 7% | 21% | 55% | 71% | 1.74 | +0.61 | 0.25 |
| vggt_n4/lidar / pedestrian, static | 30 | 100% | 30% | 60% | 67% | 70% | 0.82 | +0.15 | 0.05 |
| vggt_n4/lidar / pedestrian, moving | 88 | 100% | 12% | 31% | 50% | 67% | 1.95 | +0.65 | 0.06 |
| vggt/lidar / car, static | 133 | 100% | 13% | 25% | 44% | 64% | 2.49 | -2.17 | 0.30 |
| vggt/lidar / car, moving | 42 | 100% | 14% | 26% | 62% | 71% | 1.39 | +0.43 | 0.25 |
| vggt/lidar / pedestrian, static | 30 | 100% | 30% | 47% | 67% | 73% | 1.12 | +0.38 | 0.05 |
| vggt/lidar / pedestrian, moving | 88 | 100% | 15% | 34% | 52% | 72% | 1.88 | +0.72 | 0.07 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / under 0.5 m/s | 35 | 97% | 74% | 89% | 97% | 97% | 0.28 | +0.20 | 0.09 |
| lidar_oracle/native / 0.5–5 m/s | 130 | 93% | 32% | 59% | 76% | 82% | 0.74 | -0.18 | 0.20 |
| lidar_oracle/native / 5 m/s and more | 128 | 94% | 27% | 50% | 76% | 80% | 0.98 | -0.44 | 0.20 |
| vggt_n1/lidar / under 0.5 m/s | 35 | 100% | 9% | 23% | 46% | 57% | 2.22 | +1.76 | 0.12 |
| vggt_n1/lidar / 0.5–5 m/s | 130 | 100% | 14% | 32% | 49% | 75% | 2.04 | -0.71 | 0.15 |
| vggt_n1/lidar / 5 m/s and more | 128 | 100% | 9% | 21% | 32% | 51% | 3.98 | -3.14 | 0.10 |
| vggt_n2/lidar / under 0.5 m/s | 35 | 100% | 11% | 26% | 51% | 51% | 1.82 | +1.46 | 0.11 |
| vggt_n2/lidar / 0.5–5 m/s | 130 | 100% | 13% | 30% | 51% | 75% | 1.92 | -0.79 | 0.15 |
| vggt_n2/lidar / 5 m/s and more | 128 | 100% | 9% | 19% | 33% | 52% | 3.77 | -2.82 | 0.11 |
| vggt_n4/lidar / under 0.5 m/s | 35 | 100% | 11% | 37% | 60% | 63% | 1.43 | +1.10 | 0.12 |
| vggt_n4/lidar / 0.5–5 m/s | 130 | 100% | 15% | 33% | 54% | 74% | 1.55 | -0.73 | 0.16 |
| vggt_n4/lidar / 5 m/s and more | 128 | 100% | 6% | 20% | 36% | 58% | 3.35 | -2.09 | 0.11 |
| vggt/lidar / under 0.5 m/s | 35 | 100% | 17% | 46% | 71% | 71% | 1.22 | +0.73 | 0.11 |
| vggt/lidar / 0.5–5 m/s | 130 | 100% | 19% | 35% | 55% | 74% | 1.64 | -0.44 | 0.15 |
| vggt/lidar / 5 m/s and more | 128 | 100% | 11% | 21% | 42% | 62% | 2.47 | -1.63 | 0.12 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / none | 53 | 96% | 11% | 40% | 72% | 79% | 1.06 | -0.63 | 0.53 |
| lidar_oracle/native / up to 2% | 34 | 85% | 21% | 59% | 79% | 82% | 0.82 | -0.65 | 0.20 |
| lidar_oracle/native / over 2% | 206 | 95% | 43% | 64% | 80% | 84% | 0.59 | +0.20 | 0.13 |
| vggt_n1/lidar / none | 53 | 100% | 9% | 30% | 43% | 64% | 2.35 | -2.30 | 0.29 |
| vggt_n1/lidar / up to 2% | 34 | 100% | 9% | 26% | 41% | 68% | 3.05 | -2.80 | 0.14 |
| vggt_n1/lidar / over 2% | 206 | 100% | 12% | 25% | 41% | 61% | 2.60 | -0.22 | 0.10 |
| vggt_n2/lidar / none | 53 | 100% | 9% | 30% | 42% | 64% | 2.58 | -2.56 | 0.30 |
| vggt_n2/lidar / up to 2% | 34 | 100% | 9% | 29% | 41% | 68% | 3.09 | -2.77 | 0.14 |
| vggt_n2/lidar / over 2% | 206 | 100% | 12% | 22% | 44% | 61% | 2.47 | -0.21 | 0.09 |
| vggt_n4/lidar / none | 53 | 100% | 8% | 30% | 40% | 60% | 2.68 | -2.66 | 0.30 |
| vggt_n4/lidar / up to 2% | 34 | 100% | 12% | 26% | 53% | 79% | 1.62 | -1.53 | 0.16 |
| vggt_n4/lidar / over 2% | 206 | 100% | 11% | 27% | 48% | 65% | 2.13 | -0.11 | 0.10 |
| vggt/lidar / none | 53 | 100% | 13% | 32% | 45% | 62% | 2.68 | -2.68 | 0.30 |
| vggt/lidar / up to 2% | 34 | 100% | 24% | 35% | 50% | 76% | 2.02 | -1.37 | 0.17 |
| vggt/lidar / over 2% | 206 | 100% | 15% | 29% | 53% | 68% | 1.82 | -0.22 | 0.11 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / day | 234 | 93% | 35% | 58% | 78% | 83% | 0.73 | -0.14 | 0.18 |
| lidar_oracle/native / night | 59 | 97% | 36% | 61% | 81% | 85% | 0.79 | +0.30 | 0.14 |
| vggt_n1/lidar / day | 234 | 100% | 12% | 28% | 41% | 61% | 2.81 | -0.91 | 0.13 |
| vggt_n1/lidar / night | 59 | 100% | 7% | 20% | 42% | 69% | 2.42 | -0.72 | 0.12 |
| vggt_n2/lidar / day | 234 | 100% | 12% | 27% | 44% | 60% | 2.79 | -0.89 | 0.13 |
| vggt_n2/lidar / night | 59 | 100% | 10% | 15% | 39% | 71% | 2.30 | -1.01 | 0.12 |
| vggt_n4/lidar / day | 234 | 100% | 12% | 29% | 47% | 63% | 2.24 | -0.87 | 0.14 |
| vggt_n4/lidar / night | 59 | 100% | 5% | 20% | 46% | 75% | 2.09 | -0.88 | 0.11 |
| vggt/lidar / day | 234 | 100% | 16% | 31% | 50% | 66% | 1.98 | -0.70 | 0.14 |
| vggt/lidar / night | 59 | 100% | 12% | 25% | 56% | 76% | 1.86 | -0.52 | 0.11 |

