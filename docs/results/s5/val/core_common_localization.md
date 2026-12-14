<!-- s5-reporting-set -->
**Set:** val; PARTIAL: 128 / 2887 clips, 7 / 150 scenes.

PARTIAL: 128 official val clips, 7 scenes. Provenance `$ROOT/cs543/runs/s5/core_milestone/joint_record.json`.

# Localization, masks = oracle_gt, 128 clips from 7 scenes

`lifted`: share of scored ground-truth objects with a matched 3D centre (within 4 m when masks come from the detector). R@t: share within t metres in the ground plane. Error statistics are over those objects only. Radial < 0 means nearer to the camera than the box centre.

## Surface median (`center`)

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / car | 109 | 100% | 9% | 22% | 56% | 83% | 1.74 | -1.27 | 0.20 |
| unidepth_v2/lidar / pedestrian | 188 | 100% | 34% | 49% | 70% | 84% | 1.02 | -0.02 | 0.05 |
| pi3/lidar / car | 109 | 100% | 6% | 25% | 59% | 79% | 1.74 | -1.33 | 0.21 |
| pi3/lidar / pedestrian | 188 | 100% | 25% | 45% | 65% | 82% | 1.21 | -0.41 | 0.05 |
| vggt/lidar / car | 109 | 100% | 3% | 7% | 25% | 44% | 4.35 | -3.45 | 0.17 |
| vggt/lidar / pedestrian | 188 | 100% | 18% | 26% | 45% | 69% | 2.26 | -0.71 | 0.05 |
| cut3r/lidar / car | 109 | 100% | 6% | 13% | 35% | 49% | 4.24 | -3.44 | 0.14 |
| cut3r/lidar / pedestrian | 188 | 100% | 13% | 25% | 43% | 63% | 2.44 | -1.16 | 0.04 |

95% intervals from 1000 bootstrap resamples of the 7 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| unidepth_v2/lidar / car | 22% [5%, 29%] | 56% [33%, 65%] | 83% [70%, 94%] | 1.74 [1.57, 2.50] |
| unidepth_v2/lidar / pedestrian | 49% [37%, 56%] | 70% [62%, 77%] | 84% [74%, 87%] | 1.02 [0.77, 1.55] |
| pi3/lidar / car | 25% [14%, 37%] | 59% [43%, 85%] | 79% [65%, 96%] | 1.74 [1.21, 2.60] |
| pi3/lidar / pedestrian | 45% [32%, 61%] | 65% [53%, 80%] | 82% [64%, 96%] | 1.21 [0.67, 1.97] |
| vggt/lidar / car | 7% [4%, 11%] | 25% [14%, 31%] | 44% [33%, 52%] | 4.35 [3.34, 4.67] |
| vggt/lidar / pedestrian | 26% [20%, 43%] | 45% [39%, 60%] | 69% [62%, 81%] | 2.26 [1.41, 2.71] |
| cut3r/lidar / car | 13% [4%, 22%] | 35% [17%, 48%] | 49% [28%, 65%] | 4.24 [2.19, 8.75] |
| cut3r/lidar / pedestrian | 25% [21%, 31%] | 43% [35%, 49%] | 63% [54%, 70%] | 2.44 [2.25, 3.67] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| unidepth_v2/lidar − pi3/lidar / car | -3 [-46, +16] | -0.01 [-0.78, +1.17] |
| unidepth_v2/lidar − pi3/lidar / pedestrian | +5 [-4, +11] | -0.19 [-0.66, +0.14] |
| unidepth_v2/lidar − vggt/lidar / car | +31 [+13, +40] | -2.62 [-2.85, -1.36] |
| unidepth_v2/lidar − vggt/lidar / pedestrian | +26 [+5, +39] | -1.24 [-1.94, -0.38] |
| unidepth_v2/lidar − cut3r/lidar / car | +21 [+7, +30] | -2.50 [-5.79, -0.63] |
| unidepth_v2/lidar − cut3r/lidar / pedestrian | +28 [+18, +30] | -1.42 [-2.14, -1.21] |
| pi3/lidar − vggt/lidar / car | +34 [+15, +64] | -2.61 [-3.31, -1.67] |
| pi3/lidar − vggt/lidar / pedestrian | +21 [+0, +42] | -1.04 [-2.04, +0.01] |
| pi3/lidar − cut3r/lidar / car | +24 [+9, +63] | -2.49 [-7.37, -0.72] |
| pi3/lidar − cut3r/lidar / pedestrian | +23 [+13, +32] | -1.23 [-1.72, -1.04] |
| vggt/lidar − cut3r/lidar / car | -10 [-27, +3] | +0.12 [-4.05, +1.83] |
| vggt/lidar − cut3r/lidar / pedestrian | +2 [-9, +14] | -0.19 [-1.19, +0.46] |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / 0–10 | 6 | 100% | 50% | 50% | 100% | 100% | 0.58 | -0.49 | 0.02 |
| unidepth_v2/lidar / 10–20 | 55 | 100% | 51% | 64% | 89% | 91% | 0.49 | -0.26 | 0.04 |
| unidepth_v2/lidar / 20–30 | 111 | 100% | 20% | 36% | 67% | 86% | 1.26 | -0.56 | 0.06 |
| unidepth_v2/lidar / 30–50 | 125 | 100% | 16% | 31% | 51% | 78% | 1.93 | -0.44 | 0.12 |
| pi3/lidar / 0–10 | 6 | 100% | 50% | 50% | 100% | 100% | 0.66 | -0.62 | 0.04 |
| pi3/lidar / 10–20 | 55 | 100% | 42% | 65% | 87% | 95% | 0.60 | -0.38 | 0.04 |
| pi3/lidar / 20–30 | 111 | 100% | 17% | 38% | 67% | 89% | 1.43 | -0.77 | 0.06 |
| pi3/lidar / 30–50 | 125 | 100% | 6% | 25% | 47% | 66% | 2.29 | -0.93 | 0.12 |
| vggt/lidar / 0–10 | 6 | 100% | 0% | 33% | 83% | 83% | 1.20 | +0.76 | 0.05 |
| vggt/lidar / 10–20 | 55 | 100% | 29% | 47% | 80% | 89% | 1.12 | -0.02 | 0.05 |
| vggt/lidar / 20–30 | 111 | 100% | 13% | 19% | 41% | 72% | 2.27 | -1.51 | 0.07 |
| vggt/lidar / 30–50 | 125 | 100% | 5% | 6% | 13% | 35% | 4.91 | -4.55 | 0.10 |
| cut3r/lidar / 0–10 | 6 | 100% | 0% | 33% | 100% | 100% | 1.13 | -0.05 | 0.03 |
| cut3r/lidar / 10–20 | 55 | 100% | 33% | 53% | 89% | 93% | 0.78 | -0.38 | 0.04 |
| cut3r/lidar / 20–30 | 111 | 100% | 8% | 21% | 40% | 73% | 2.46 | -1.69 | 0.06 |
| cut3r/lidar / 30–50 | 125 | 100% | 2% | 6% | 15% | 26% | 7.03 | -6.52 | 0.09 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / 0–40% | 45 | 100% | 11% | 18% | 33% | 58% | 3.13 | -1.22 | 0.07 |
| unidepth_v2/lidar / 40–60% | 43 | 100% | 9% | 28% | 65% | 88% | 1.59 | -0.81 | 0.09 |
| unidepth_v2/lidar / 60–80% | 30 | 100% | 13% | 23% | 47% | 70% | 2.19 | -1.35 | 0.09 |
| unidepth_v2/lidar / 80–100% | 179 | 100% | 34% | 50% | 76% | 92% | 0.99 | -0.11 | 0.06 |
| pi3/lidar / 0–40% | 45 | 100% | 11% | 18% | 27% | 62% | 3.39 | -3.04 | 0.06 |
| pi3/lidar / 40–60% | 43 | 100% | 16% | 26% | 58% | 79% | 1.49 | -1.16 | 0.11 |
| pi3/lidar / 60–80% | 30 | 100% | 10% | 23% | 50% | 70% | 2.01 | -1.63 | 0.12 |
| pi3/lidar / 80–100% | 179 | 100% | 21% | 48% | 75% | 88% | 1.09 | -0.41 | 0.06 |
| vggt/lidar / 0–40% | 45 | 100% | 7% | 11% | 27% | 44% | 4.42 | -3.97 | 0.07 |
| vggt/lidar / 40–60% | 43 | 100% | 5% | 9% | 26% | 51% | 3.60 | -2.57 | 0.12 |
| vggt/lidar / 60–80% | 30 | 100% | 0% | 7% | 13% | 47% | 4.26 | -4.01 | 0.09 |
| vggt/lidar / 80–100% | 179 | 100% | 17% | 25% | 47% | 68% | 2.20 | -1.11 | 0.07 |
| cut3r/lidar / 0–40% | 45 | 100% | 4% | 9% | 22% | 42% | 4.33 | -4.33 | 0.05 |
| cut3r/lidar / 40–60% | 43 | 100% | 7% | 9% | 23% | 42% | 6.07 | -5.90 | 0.11 |
| cut3r/lidar / 60–80% | 30 | 100% | 7% | 7% | 23% | 37% | 6.57 | -6.56 | 0.10 |
| cut3r/lidar / 80–100% | 179 | 100% | 13% | 28% | 51% | 69% | 1.79 | -0.88 | 0.06 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / car, static | 71 | 100% | 10% | 21% | 51% | 87% | 1.96 | -1.32 | 0.26 |
| unidepth_v2/lidar / car, moving | 38 | 100% | 8% | 24% | 66% | 76% | 1.66 | -1.25 | 0.10 |
| unidepth_v2/lidar / pedestrian, static | 61 | 100% | 33% | 54% | 77% | 89% | 0.80 | -0.10 | 0.04 |
| unidepth_v2/lidar / pedestrian, moving | 127 | 100% | 34% | 47% | 67% | 82% | 1.07 | +0.01 | 0.05 |
| pi3/lidar / car, static | 71 | 100% | 8% | 32% | 69% | 86% | 1.49 | -0.91 | 0.27 |
| pi3/lidar / car, moving | 38 | 100% | 0% | 11% | 39% | 66% | 2.48 | -1.82 | 0.08 |
| pi3/lidar / pedestrian, static | 61 | 100% | 33% | 61% | 80% | 97% | 0.69 | -0.05 | 0.05 |
| pi3/lidar / pedestrian, moving | 127 | 100% | 21% | 38% | 58% | 75% | 1.53 | -0.52 | 0.06 |
| vggt/lidar / car, static | 71 | 100% | 1% | 7% | 21% | 44% | 4.43 | -3.41 | 0.19 |
| vggt/lidar / car, moving | 38 | 100% | 5% | 8% | 32% | 45% | 4.18 | -4.08 | 0.11 |
| vggt/lidar / pedestrian, static | 61 | 100% | 16% | 23% | 43% | 67% | 2.25 | -1.49 | 0.04 |
| vggt/lidar / pedestrian, moving | 127 | 100% | 18% | 27% | 46% | 70% | 2.27 | -0.37 | 0.06 |
| cut3r/lidar / car, static | 71 | 100% | 6% | 14% | 31% | 45% | 4.73 | -4.73 | 0.27 |
| cut3r/lidar / car, moving | 38 | 100% | 5% | 11% | 42% | 55% | 2.98 | -2.78 | 0.08 |
| cut3r/lidar / pedestrian, static | 61 | 100% | 13% | 25% | 44% | 69% | 2.33 | -0.60 | 0.04 |
| cut3r/lidar / pedestrian, moving | 127 | 100% | 13% | 25% | 42% | 60% | 2.74 | -1.71 | 0.05 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / under 0.5 m/s | 15 | 100% | 20% | 20% | 53% | 60% | 1.76 | -1.67 | 0.04 |
| unidepth_v2/lidar / 0.5–5 m/s | 117 | 100% | 23% | 40% | 70% | 86% | 1.26 | -0.56 | 0.09 |
| unidepth_v2/lidar / 5 m/s and more | 165 | 100% | 26% | 41% | 62% | 84% | 1.24 | -0.26 | 0.06 |
| pi3/lidar / under 0.5 m/s | 15 | 100% | 0% | 13% | 53% | 53% | 1.93 | -1.89 | 0.03 |
| pi3/lidar / 0.5–5 m/s | 117 | 100% | 17% | 28% | 51% | 74% | 1.96 | -1.64 | 0.07 |
| pi3/lidar / 5 m/s and more | 165 | 100% | 20% | 47% | 72% | 88% | 1.10 | -0.22 | 0.07 |
| vggt/lidar / under 0.5 m/s | 15 | 100% | 20% | 20% | 40% | 53% | 2.60 | -1.34 | 0.04 |
| vggt/lidar / 0.5–5 m/s | 117 | 100% | 10% | 18% | 41% | 59% | 2.77 | -2.39 | 0.09 |
| vggt/lidar / 5 m/s and more | 165 | 100% | 13% | 19% | 35% | 61% | 2.87 | -1.68 | 0.07 |
| cut3r/lidar / under 0.5 m/s | 15 | 100% | 0% | 7% | 47% | 53% | 2.27 | -1.66 | 0.02 |
| cut3r/lidar / 0.5–5 m/s | 117 | 100% | 12% | 21% | 41% | 56% | 3.04 | -3.02 | 0.07 |
| cut3r/lidar / 5 m/s and more | 165 | 100% | 10% | 22% | 38% | 59% | 2.95 | -1.35 | 0.06 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / none | 12 | 100% | 8% | 8% | 33% | 75% | 2.28 | +2.01 | 0.21 |
| unidepth_v2/lidar / up to 2% | 140 | 100% | 25% | 43% | 65% | 86% | 1.21 | -0.53 | 0.07 |
| unidepth_v2/lidar / over 2% | 145 | 100% | 26% | 39% | 68% | 82% | 1.29 | -0.44 | 0.07 |
| pi3/lidar / none | 12 | 100% | 8% | 42% | 50% | 83% | 1.84 | +0.37 | 0.21 |
| pi3/lidar / up to 2% | 140 | 100% | 16% | 39% | 66% | 85% | 1.44 | -0.49 | 0.07 |
| pi3/lidar / over 2% | 145 | 100% | 20% | 37% | 61% | 77% | 1.65 | -1.08 | 0.06 |
| vggt/lidar / none | 12 | 100% | 17% | 17% | 42% | 67% | 2.40 | -1.70 | 0.21 |
| vggt/lidar / up to 2% | 140 | 100% | 14% | 20% | 36% | 59% | 2.87 | -0.97 | 0.07 |
| vggt/lidar / over 2% | 145 | 100% | 10% | 18% | 38% | 60% | 3.04 | -2.39 | 0.08 |
| cut3r/lidar / none | 12 | 100% | 33% | 33% | 42% | 58% | 3.27 | -3.13 | 0.19 |
| cut3r/lidar / up to 2% | 140 | 100% | 7% | 18% | 33% | 50% | 4.02 | -3.00 | 0.06 |
| cut3r/lidar / over 2% | 145 | 100% | 11% | 22% | 46% | 65% | 2.33 | -1.12 | 0.07 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / day | 297 | 100% | 25% | 39% | 65% | 84% | 1.30 | -0.48 | 0.07 |
| unidepth_v2/lidar / night | 0 | – | – | – | – | – | – | – | – |
| pi3/lidar / day | 297 | 100% | 18% | 38% | 63% | 81% | 1.49 | -0.68 | 0.07 |
| pi3/lidar / night | 0 | – | – | – | – | – | – | – | – |
| vggt/lidar / day | 297 | 100% | 12% | 19% | 37% | 60% | 2.80 | -1.83 | 0.07 |
| vggt/lidar / night | 0 | – | – | – | – | – | – | – | – |
| cut3r/lidar / day | 297 | 100% | 10% | 21% | 40% | 58% | 2.96 | -2.02 | 0.07 |
| cut3r/lidar / night | 0 | – | – | – | – | – | – | – | – |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / day_clear | 297 | 100% | 25% | 39% | 65% | 84% | 1.30 | -0.48 | 0.07 |
| unidepth_v2/lidar / night | 0 | – | – | – | – | – | – | – | – |
| unidepth_v2/lidar / rain | 0 | – | – | – | – | – | – | – | – |
| pi3/lidar / day_clear | 297 | 100% | 18% | 38% | 63% | 81% | 1.49 | -0.68 | 0.07 |
| pi3/lidar / night | 0 | – | – | – | – | – | – | – | – |
| pi3/lidar / rain | 0 | – | – | – | – | – | – | – | – |
| vggt/lidar / day_clear | 297 | 100% | 12% | 19% | 37% | 60% | 2.80 | -1.83 | 0.07 |
| vggt/lidar / night | 0 | – | – | – | – | – | – | – | – |
| vggt/lidar / rain | 0 | – | – | – | – | – | – | – | – |
| cut3r/lidar / day_clear | 297 | 100% | 10% | 21% | 40% | 58% | 2.96 | -2.02 | 0.07 |
| cut3r/lidar / night | 0 | – | – | – | – | – | – | – | – |
| cut3r/lidar / rain | 0 | – | – | – | – | – | – | – | – |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / singapore-onenorth | 297 | 100% | 25% | 39% | 65% | 84% | 1.30 | -0.48 | 0.07 |
| pi3/lidar / singapore-onenorth | 297 | 100% | 18% | 38% | 63% | 81% | 1.49 | -0.68 | 0.07 |
| vggt/lidar / singapore-onenorth | 297 | 100% | 12% | 19% | 37% | 60% | 2.80 | -1.83 | 0.07 |
| cut3r/lidar / singapore-onenorth | 297 | 100% | 10% | 21% | 40% | 58% | 2.96 | -2.02 | 0.07 |

## Surface median pushed along the ray by the class prior (`center_prior`)

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / car | 109 | 100% | 20% | 46% | 67% | 85% | 1.10 | -0.29 | 0.21 |
| unidepth_v2/lidar / pedestrian | 188 | 100% | 37% | 52% | 71% | 86% | 0.87 | +0.32 | 0.05 |
| pi3/lidar / car | 109 | 100% | 18% | 42% | 60% | 79% | 1.16 | -0.35 | 0.21 |
| pi3/lidar / pedestrian | 188 | 100% | 27% | 47% | 65% | 82% | 1.11 | -0.07 | 0.05 |
| vggt/lidar / car | 109 | 100% | 6% | 19% | 34% | 59% | 3.65 | -2.47 | 0.17 |
| vggt/lidar / pedestrian | 188 | 100% | 14% | 22% | 46% | 70% | 2.17 | -0.37 | 0.06 |
| cut3r/lidar / car | 109 | 100% | 12% | 25% | 37% | 55% | 3.33 | -2.46 | 0.15 |
| cut3r/lidar / pedestrian | 188 | 100% | 13% | 25% | 44% | 63% | 2.57 | -0.82 | 0.05 |

95% intervals from 1000 bootstrap resamples of the 7 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| unidepth_v2/lidar / car | 46% [24%, 54%] | 67% [42%, 79%] | 85% [76%, 95%] | 1.10 [0.91, 2.54] |
| unidepth_v2/lidar / pedestrian | 52% [40%, 60%] | 71% [63%, 77%] | 86% [75%, 90%] | 0.87 [0.70, 1.39] |
| pi3/lidar / car | 42% [34%, 54%] | 60% [48%, 78%] | 79% [70%, 94%] | 1.16 [0.92, 2.07] |
| pi3/lidar / pedestrian | 47% [30%, 61%] | 65% [53%, 81%] | 82% [67%, 94%] | 1.11 [0.80, 1.92] |
| vggt/lidar / car | 19% [9%, 27%] | 34% [24%, 41%] | 59% [53%, 69%] | 3.65 [3.18, 3.89] |
| vggt/lidar / pedestrian | 22% [18%, 35%] | 46% [41%, 58%] | 70% [64%, 83%] | 2.17 [1.75, 2.58] |
| cut3r/lidar / car | 25% [11%, 33%] | 37% [22%, 49%] | 55% [32%, 70%] | 3.33 [2.02, 7.77] |
| cut3r/lidar / pedestrian | 25% [20%, 30%] | 44% [34%, 52%] | 63% [54%, 70%] | 2.57 [1.98, 3.40] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| unidepth_v2/lidar − pi3/lidar / car | +7 [-31, +21] | -0.06 [-0.99, +1.42] |
| unidepth_v2/lidar − pi3/lidar / pedestrian | +5 [-5, +14] | -0.24 [-0.66, +0.19] |
| unidepth_v2/lidar − vggt/lidar / car | +33 [+11, +42] | -2.55 [-2.82, -1.00] |
| unidepth_v2/lidar − vggt/lidar / pedestrian | +25 [+5, +33] | -1.30 [-1.86, -0.38] |
| unidepth_v2/lidar − cut3r/lidar / car | +30 [+13, +37] | -2.23 [-5.34, -0.98] |
| unidepth_v2/lidar − cut3r/lidar / pedestrian | +27 [+16, +33] | -1.70 [-2.13, -0.95] |
| pi3/lidar − vggt/lidar / car | +26 [+13, +51] | -2.49 [-2.80, -1.54] |
| pi3/lidar − vggt/lidar / pedestrian | +20 [+0, +38] | -1.06 [-1.78, -0.33] |
| pi3/lidar − cut3r/lidar / car | +23 [+12, +51] | -2.17 [-6.52, -0.98] |
| pi3/lidar − cut3r/lidar / pedestrian | +22 [+11, +30] | -1.47 [-1.57, -0.97] |
| vggt/lidar − cut3r/lidar / car | -3 [-10, +4] | +0.32 [-3.91, +1.49] |
| vggt/lidar − cut3r/lidar / pedestrian | +2 [-8, +12] | -0.41 [-1.01, +0.60] |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / 0–10 | 6 | 100% | 67% | 100% | 100% | 100% | 0.45 | +0.16 | 0.03 |
| unidepth_v2/lidar / 10–20 | 55 | 100% | 53% | 78% | 91% | 93% | 0.44 | +0.22 | 0.04 |
| unidepth_v2/lidar / 20–30 | 111 | 100% | 28% | 50% | 71% | 86% | 1.04 | -0.08 | 0.07 |
| unidepth_v2/lidar / 30–50 | 125 | 100% | 22% | 34% | 57% | 81% | 1.60 | +0.32 | 0.12 |
| pi3/lidar / 0–10 | 6 | 100% | 67% | 100% | 100% | 100% | 0.45 | +0.03 | 0.05 |
| pi3/lidar / 10–20 | 55 | 100% | 36% | 78% | 91% | 93% | 0.70 | +0.11 | 0.04 |
| pi3/lidar / 20–30 | 111 | 100% | 23% | 42% | 68% | 89% | 1.20 | -0.20 | 0.06 |
| pi3/lidar / 30–50 | 125 | 100% | 16% | 30% | 45% | 67% | 2.29 | -0.32 | 0.12 |
| vggt/lidar / 0–10 | 6 | 100% | 33% | 33% | 83% | 83% | 1.10 | +1.10 | 0.05 |
| vggt/lidar / 10–20 | 55 | 100% | 27% | 49% | 76% | 89% | 1.01 | +0.44 | 0.05 |
| vggt/lidar / 20–30 | 111 | 100% | 9% | 22% | 51% | 75% | 1.94 | -0.77 | 0.07 |
| vggt/lidar / 30–50 | 125 | 100% | 5% | 8% | 15% | 47% | 4.43 | -3.65 | 0.10 |
| cut3r/lidar / 0–10 | 6 | 100% | 50% | 50% | 100% | 100% | 0.75 | +0.61 | 0.03 |
| cut3r/lidar / 10–20 | 55 | 100% | 40% | 69% | 85% | 93% | 0.69 | +0.00 | 0.04 |
| cut3r/lidar / 20–30 | 111 | 100% | 7% | 22% | 44% | 76% | 2.18 | -1.27 | 0.06 |
| cut3r/lidar / 30–50 | 125 | 100% | 3% | 7% | 16% | 30% | 6.89 | -5.89 | 0.09 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / 0–40% | 45 | 100% | 13% | 24% | 36% | 64% | 2.72 | -0.88 | 0.07 |
| unidepth_v2/lidar / 40–60% | 43 | 100% | 26% | 42% | 65% | 86% | 1.20 | -0.24 | 0.09 |
| unidepth_v2/lidar / 60–80% | 30 | 100% | 10% | 30% | 60% | 77% | 1.69 | -0.77 | 0.09 |
| unidepth_v2/lidar / 80–100% | 179 | 100% | 40% | 61% | 80% | 92% | 0.70 | +0.34 | 0.06 |
| pi3/lidar / 0–40% | 45 | 100% | 9% | 20% | 29% | 67% | 2.91 | -2.44 | 0.06 |
| pi3/lidar / 40–60% | 43 | 100% | 21% | 40% | 60% | 77% | 1.49 | -0.33 | 0.11 |
| pi3/lidar / 60–80% | 30 | 100% | 10% | 23% | 53% | 70% | 1.89 | -0.84 | 0.12 |
| pi3/lidar / 80–100% | 179 | 100% | 30% | 56% | 74% | 87% | 0.91 | +0.12 | 0.07 |
| vggt/lidar / 0–40% | 45 | 100% | 4% | 9% | 29% | 51% | 3.91 | -3.41 | 0.07 |
| vggt/lidar / 40–60% | 43 | 100% | 7% | 14% | 33% | 56% | 3.77 | -2.14 | 0.12 |
| vggt/lidar / 60–80% | 30 | 100% | 7% | 7% | 23% | 57% | 3.59 | -3.24 | 0.09 |
| vggt/lidar / 80–100% | 179 | 100% | 15% | 28% | 50% | 74% | 2.06 | -0.39 | 0.07 |
| cut3r/lidar / 0–40% | 45 | 100% | 7% | 9% | 20% | 47% | 4.29 | -3.63 | 0.05 |
| cut3r/lidar / 40–60% | 43 | 100% | 9% | 16% | 26% | 44% | 5.73 | -5.17 | 0.12 |
| cut3r/lidar / 60–80% | 30 | 100% | 0% | 10% | 23% | 43% | 5.91 | -5.90 | 0.10 |
| cut3r/lidar / 80–100% | 179 | 100% | 17% | 34% | 53% | 70% | 1.96 | -0.24 | 0.07 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / car, static | 71 | 100% | 20% | 42% | 69% | 87% | 1.11 | -0.34 | 0.26 |
| unidepth_v2/lidar / car, moving | 38 | 100% | 21% | 53% | 63% | 82% | 0.96 | -0.28 | 0.11 |
| unidepth_v2/lidar / pedestrian, static | 61 | 100% | 44% | 56% | 77% | 93% | 0.72 | +0.24 | 0.04 |
| unidepth_v2/lidar / pedestrian, moving | 127 | 100% | 33% | 50% | 68% | 82% | 1.10 | +0.35 | 0.05 |
| pi3/lidar / car, static | 71 | 100% | 23% | 48% | 66% | 86% | 1.04 | +0.07 | 0.28 |
| pi3/lidar / car, moving | 38 | 100% | 11% | 32% | 47% | 66% | 2.39 | -0.85 | 0.08 |
| pi3/lidar / pedestrian, static | 61 | 100% | 30% | 57% | 80% | 95% | 0.90 | +0.29 | 0.05 |
| pi3/lidar / pedestrian, moving | 127 | 100% | 25% | 42% | 58% | 76% | 1.32 | -0.18 | 0.06 |
| vggt/lidar / car, static | 71 | 100% | 6% | 13% | 31% | 56% | 3.77 | -2.43 | 0.21 |
| vggt/lidar / car, moving | 38 | 100% | 8% | 32% | 39% | 63% | 3.21 | -3.10 | 0.12 |
| vggt/lidar / pedestrian, static | 61 | 100% | 11% | 20% | 48% | 67% | 2.12 | -1.15 | 0.04 |
| vggt/lidar / pedestrian, moving | 127 | 100% | 15% | 24% | 45% | 72% | 2.20 | -0.03 | 0.06 |
| cut3r/lidar / car, static | 71 | 100% | 6% | 21% | 34% | 52% | 3.97 | -3.75 | 0.27 |
| cut3r/lidar / car, moving | 38 | 100% | 24% | 32% | 42% | 61% | 2.54 | -1.80 | 0.08 |
| cut3r/lidar / pedestrian, static | 61 | 100% | 13% | 26% | 48% | 69% | 2.56 | -0.26 | 0.04 |
| cut3r/lidar / pedestrian, moving | 127 | 100% | 13% | 24% | 42% | 61% | 2.61 | -1.37 | 0.05 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / under 0.5 m/s | 15 | 100% | 20% | 40% | 47% | 60% | 2.10 | -0.70 | 0.04 |
| unidepth_v2/lidar / 0.5–5 m/s | 117 | 100% | 32% | 51% | 76% | 86% | 0.95 | -0.07 | 0.09 |
| unidepth_v2/lidar / 5 m/s and more | 165 | 100% | 30% | 49% | 67% | 87% | 1.08 | +0.24 | 0.06 |
| pi3/lidar / under 0.5 m/s | 15 | 100% | 7% | 40% | 40% | 53% | 2.21 | -0.93 | 0.03 |
| pi3/lidar / 0.5–5 m/s | 117 | 100% | 24% | 40% | 57% | 78% | 1.48 | -0.91 | 0.07 |
| pi3/lidar / 5 m/s and more | 165 | 100% | 25% | 49% | 70% | 85% | 1.03 | +0.36 | 0.07 |
| vggt/lidar / under 0.5 m/s | 15 | 100% | 33% | 40% | 40% | 53% | 2.94 | -0.38 | 0.04 |
| vggt/lidar / 0.5–5 m/s | 117 | 100% | 9% | 22% | 42% | 66% | 2.43 | -1.78 | 0.09 |
| vggt/lidar / 5 m/s and more | 165 | 100% | 11% | 19% | 41% | 67% | 3.00 | -1.10 | 0.07 |
| cut3r/lidar / under 0.5 m/s | 15 | 100% | 27% | 33% | 47% | 53% | 2.61 | -1.32 | 0.02 |
| cut3r/lidar / 0.5–5 m/s | 117 | 100% | 12% | 26% | 43% | 61% | 2.75 | -2.33 | 0.08 |
| cut3r/lidar / 5 m/s and more | 165 | 100% | 12% | 24% | 39% | 61% | 2.76 | -0.78 | 0.06 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / none | 12 | 100% | 0% | 17% | 33% | 83% | 3.25 | +2.99 | 0.21 |
| unidepth_v2/lidar / up to 2% | 140 | 100% | 34% | 51% | 72% | 89% | 0.93 | +0.07 | 0.07 |
| unidepth_v2/lidar / over 2% | 145 | 100% | 30% | 51% | 70% | 83% | 0.95 | +0.15 | 0.07 |
| pi3/lidar / none | 12 | 100% | 8% | 25% | 50% | 83% | 2.19 | +0.93 | 0.22 |
| pi3/lidar / up to 2% | 140 | 100% | 22% | 41% | 63% | 84% | 1.19 | +0.06 | 0.07 |
| pi3/lidar / over 2% | 145 | 100% | 26% | 50% | 65% | 78% | 0.99 | -0.46 | 0.06 |
| vggt/lidar / none | 12 | 100% | 17% | 42% | 50% | 83% | 1.84 | -0.72 | 0.22 |
| vggt/lidar / up to 2% | 140 | 100% | 12% | 20% | 40% | 64% | 3.03 | -0.45 | 0.07 |
| vggt/lidar / over 2% | 145 | 100% | 10% | 21% | 42% | 66% | 2.58 | -1.82 | 0.08 |
| cut3r/lidar / none | 12 | 100% | 8% | 42% | 42% | 67% | 2.36 | -2.15 | 0.20 |
| cut3r/lidar / up to 2% | 140 | 100% | 11% | 21% | 35% | 54% | 3.54 | -2.66 | 0.06 |
| cut3r/lidar / over 2% | 145 | 100% | 14% | 28% | 47% | 66% | 2.34 | -0.37 | 0.08 |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / day | 297 | 100% | 31% | 49% | 69% | 86% | 1.05 | +0.11 | 0.07 |
| unidepth_v2/lidar / night | 0 | – | – | – | – | – | – | – | – |
| pi3/lidar / day | 297 | 100% | 24% | 45% | 63% | 81% | 1.15 | -0.10 | 0.07 |
| pi3/lidar / night | 0 | – | – | – | – | – | – | – | – |
| vggt/lidar / day | 297 | 100% | 11% | 21% | 41% | 66% | 2.71 | -1.24 | 0.07 |
| vggt/lidar / night | 0 | – | – | – | – | – | – | – | – |
| cut3r/lidar / day | 297 | 100% | 12% | 25% | 41% | 60% | 2.75 | -1.59 | 0.07 |
| cut3r/lidar / night | 0 | – | – | – | – | – | – | – | – |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / day_clear | 297 | 100% | 31% | 49% | 69% | 86% | 1.05 | +0.11 | 0.07 |
| unidepth_v2/lidar / night | 0 | – | – | – | – | – | – | – | – |
| unidepth_v2/lidar / rain | 0 | – | – | – | – | – | – | – | – |
| pi3/lidar / day_clear | 297 | 100% | 24% | 45% | 63% | 81% | 1.15 | -0.10 | 0.07 |
| pi3/lidar / night | 0 | – | – | – | – | – | – | – | – |
| pi3/lidar / rain | 0 | – | – | – | – | – | – | – | – |
| vggt/lidar / day_clear | 297 | 100% | 11% | 21% | 41% | 66% | 2.71 | -1.24 | 0.07 |
| vggt/lidar / night | 0 | – | – | – | – | – | – | – | – |
| vggt/lidar / rain | 0 | – | – | – | – | – | – | – | – |
| cut3r/lidar / day_clear | 297 | 100% | 12% | 25% | 41% | 60% | 2.75 | -1.59 | 0.07 |
| cut3r/lidar / night | 0 | – | – | – | – | – | – | – | – |
| cut3r/lidar / rain | 0 | – | – | – | – | – | – | – | – |

<!-- s5-scale-tier -->
**Scale tier / diagnostic reference:** LiDAR: `cut3r/lidar`, `pi3/lidar`, `unidepth_v2/lidar`, `vggt/lidar`.

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| unidepth_v2/lidar / singapore-onenorth | 297 | 100% | 31% | 49% | 69% | 86% | 1.05 | +0.11 | 0.07 |
| pi3/lidar / singapore-onenorth | 297 | 100% | 24% | 45% | 63% | 81% | 1.15 | -0.10 | 0.07 |
| vggt/lidar / singapore-onenorth | 297 | 100% | 11% | 21% | 41% | 66% | 2.71 | -1.24 | 0.07 |
| cut3r/lidar / singapore-onenorth | 297 | 100% | 12% | 25% | 41% | 60% | 2.75 | -1.59 | 0.07 |
