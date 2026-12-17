Ego-pose-derived geometry / ego-speed metadata: **odometry upper bound** (dataset LiDAR-map localization).

# Localization, masks = oracle_gt, 2587 clips from 150 scenes

`lifted`: share of scored ground-truth objects with a matched 3D centre (within 4 m when masks come from the detector). R@t: share within t metres in the ground plane. Error statistics are over those objects only. Radial < 0 means nearer to the camera than the box centre.

## Surface median pushed along the ray by the class prior (`center_prior`)

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / car | 5207 | 100% | 8% | 20% | 35% | 55% | 3.38 | -2.06 | 0.18 |
| vggt_n1/mono_depth_focal / pedestrian | 1833 | 100% | 10% | 20% | 38% | 62% | 2.85 | -0.13 | 0.06 |
| vggt_n2/mono_depth_focal / car | 5207 | 100% | 8% | 20% | 35% | 56% | 3.38 | -2.03 | 0.19 |
| vggt_n2/mono_depth_focal / pedestrian | 1833 | 100% | 11% | 20% | 40% | 63% | 2.70 | -0.27 | 0.06 |
| vggt_n4/mono_depth_focal / car | 5207 | 100% | 9% | 21% | 37% | 58% | 3.16 | -1.80 | 0.19 |
| vggt_n4/mono_depth_focal / pedestrian | 1833 | 100% | 11% | 22% | 42% | 64% | 2.52 | -0.21 | 0.06 |
| vggt_n8/mono_depth_focal / car | 5207 | 100% | 9% | 22% | 38% | 60% | 2.98 | -1.48 | 0.19 |
| vggt_n8/mono_depth_focal / pedestrian | 1833 | 100% | 11% | 24% | 44% | 66% | 2.40 | -0.05 | 0.06 |
| vggt_s2/mono_depth_focal / car | 5207 | 100% | 10% | 23% | 40% | 60% | 2.84 | -1.19 | 0.19 |
| vggt_s2/mono_depth_focal / pedestrian | 1833 | 100% | 11% | 24% | 44% | 66% | 2.40 | +0.18 | 0.06 |
| vggt_s4/mono_depth_focal / car | 5207 | 100% | 10% | 24% | 41% | 62% | 2.68 | -0.93 | 0.20 |
| vggt_s4/mono_depth_focal / pedestrian | 1833 | 100% | 12% | 24% | 45% | 65% | 2.31 | +0.31 | 0.06 |
| vggt_shuf/mono_depth_focal / car | 5207 | 100% | 9% | 22% | 38% | 60% | 2.96 | -1.47 | 0.19 |
| vggt_shuf/mono_depth_focal / pedestrian | 1833 | 100% | 11% | 24% | 44% | 66% | 2.41 | -0.04 | 0.06 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| vggt_n1/mono_depth_focal / car | 20% [17%, 24%] | 35% [31%, 38%] | 55% [52%, 59%] | 3.38 [2.98, 3.75] |
| vggt_n1/mono_depth_focal / pedestrian | 20% [17%, 24%] | 38% [33%, 43%] | 62% [57%, 67%] | 2.85 [2.50, 3.26] |
| vggt_n2/mono_depth_focal / car | 20% [17%, 24%] | 35% [32%, 39%] | 56% [52%, 59%] | 3.38 [3.02, 3.76] |
| vggt_n2/mono_depth_focal / pedestrian | 20% [17%, 23%] | 40% [35%, 45%] | 63% [58%, 67%] | 2.70 [2.36, 3.18] |
| vggt_n4/mono_depth_focal / car | 21% [18%, 24%] | 37% [33%, 40%] | 58% [55%, 61%] | 3.16 [2.80, 3.55] |
| vggt_n4/mono_depth_focal / pedestrian | 22% [19%, 25%] | 42% [37%, 47%] | 64% [59%, 68%] | 2.52 [2.20, 3.00] |
| vggt_n8/mono_depth_focal / car | 22% [19%, 25%] | 38% [35%, 41%] | 60% [57%, 63%] | 2.98 [2.67, 3.27] |
| vggt_n8/mono_depth_focal / pedestrian | 24% [20%, 27%] | 44% [38%, 49%] | 66% [61%, 71%] | 2.40 [2.09, 2.92] |
| vggt_s2/mono_depth_focal / car | 23% [20%, 26%] | 40% [36%, 43%] | 60% [57%, 64%] | 2.84 [2.51, 3.16] |
| vggt_s2/mono_depth_focal / pedestrian | 24% [19%, 28%] | 44% [38%, 48%] | 66% [60%, 70%] | 2.40 [2.07, 2.84] |
| vggt_s4/mono_depth_focal / car | 24% [21%, 26%] | 41% [38%, 45%] | 62% [58%, 66%] | 2.68 [2.40, 3.00] |
| vggt_s4/mono_depth_focal / pedestrian | 24% [19%, 28%] | 45% [40%, 50%] | 65% [60%, 70%] | 2.31 [2.01, 2.80] |
| vggt_shuf/mono_depth_focal / car | 22% [19%, 25%] | 38% [35%, 41%] | 60% [57%, 64%] | 2.96 [2.66, 3.29] |
| vggt_shuf/mono_depth_focal / pedestrian | 24% [20%, 28%] | 44% [38%, 49%] | 66% [61%, 70%] | 2.41 [2.09, 2.94] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / 0–10 | 242 | 100% | 26% | 50% | 71% | 80% | 0.99 | +0.94 | 0.11 |
| vggt_n1/mono_depth_focal / 10–20 | 1433 | 100% | 20% | 48% | 73% | 85% | 1.03 | +0.15 | 0.12 |
| vggt_n1/mono_depth_focal / 20–30 | 1964 | 100% | 8% | 18% | 38% | 70% | 2.58 | -1.12 | 0.13 |
| vggt_n1/mono_depth_focal / 30–50 | 3401 | 100% | 3% | 7% | 16% | 36% | 5.34 | -4.45 | 0.13 |
| vggt_n2/mono_depth_focal / 0–10 | 242 | 100% | 27% | 50% | 73% | 79% | 1.01 | +0.95 | 0.11 |
| vggt_n2/mono_depth_focal / 10–20 | 1433 | 100% | 22% | 50% | 74% | 86% | 1.00 | +0.02 | 0.12 |
| vggt_n2/mono_depth_focal / 20–30 | 1964 | 100% | 8% | 18% | 39% | 70% | 2.59 | -1.23 | 0.13 |
| vggt_n2/mono_depth_focal / 30–50 | 3401 | 100% | 3% | 7% | 17% | 37% | 5.35 | -4.47 | 0.13 |
| vggt_n4/mono_depth_focal / 0–10 | 242 | 100% | 30% | 50% | 72% | 79% | 1.00 | +0.95 | 0.12 |
| vggt_n4/mono_depth_focal / 10–20 | 1433 | 100% | 21% | 50% | 75% | 86% | 1.00 | +0.01 | 0.12 |
| vggt_n4/mono_depth_focal / 20–30 | 1964 | 100% | 9% | 20% | 41% | 71% | 2.44 | -1.04 | 0.13 |
| vggt_n4/mono_depth_focal / 30–50 | 3401 | 100% | 3% | 8% | 18% | 40% | 5.03 | -3.94 | 0.13 |
| vggt_n8/mono_depth_focal / 0–10 | 242 | 100% | 27% | 52% | 76% | 80% | 0.96 | +0.91 | 0.12 |
| vggt_n8/mono_depth_focal / 10–20 | 1433 | 100% | 21% | 49% | 74% | 87% | 1.03 | +0.04 | 0.12 |
| vggt_n8/mono_depth_focal / 20–30 | 1964 | 100% | 9% | 21% | 42% | 72% | 2.39 | -0.86 | 0.13 |
| vggt_n8/mono_depth_focal / 30–50 | 3401 | 100% | 4% | 10% | 20% | 43% | 4.70 | -3.38 | 0.13 |
| vggt_s2/mono_depth_focal / 0–10 | 242 | 100% | 27% | 51% | 73% | 79% | 0.98 | +0.88 | 0.12 |
| vggt_s2/mono_depth_focal / 10–20 | 1433 | 100% | 22% | 49% | 74% | 87% | 1.02 | +0.07 | 0.12 |
| vggt_s2/mono_depth_focal / 20–30 | 1964 | 100% | 9% | 23% | 44% | 70% | 2.34 | -0.60 | 0.13 |
| vggt_s2/mono_depth_focal / 30–50 | 3401 | 100% | 4% | 11% | 23% | 45% | 4.49 | -2.91 | 0.14 |
| vggt_s4/mono_depth_focal / 0–10 | 242 | 100% | 31% | 51% | 71% | 78% | 0.94 | +0.87 | 0.12 |
| vggt_s4/mono_depth_focal / 10–20 | 1433 | 100% | 21% | 48% | 73% | 86% | 1.03 | +0.10 | 0.12 |
| vggt_s4/mono_depth_focal / 20–30 | 1964 | 100% | 10% | 23% | 45% | 70% | 2.27 | -0.37 | 0.14 |
| vggt_s4/mono_depth_focal / 30–50 | 3401 | 100% | 5% | 11% | 26% | 48% | 4.24 | -2.39 | 0.14 |
| vggt_shuf/mono_depth_focal / 0–10 | 242 | 100% | 27% | 52% | 76% | 80% | 0.96 | +0.91 | 0.12 |
| vggt_shuf/mono_depth_focal / 10–20 | 1433 | 100% | 21% | 49% | 75% | 87% | 1.02 | +0.04 | 0.12 |
| vggt_shuf/mono_depth_focal / 20–30 | 1964 | 100% | 9% | 21% | 42% | 72% | 2.38 | -0.85 | 0.13 |
| vggt_shuf/mono_depth_focal / 30–50 | 3401 | 100% | 4% | 9% | 20% | 44% | 4.72 | -3.38 | 0.13 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / 0–40% | 1107 | 100% | 3% | 7% | 16% | 37% | 5.77 | -4.76 | 0.16 |
| vggt_n1/mono_depth_focal / 40–60% | 802 | 100% | 4% | 12% | 25% | 46% | 4.27 | -3.49 | 0.20 |
| vggt_n1/mono_depth_focal / 60–80% | 1039 | 100% | 10% | 21% | 37% | 60% | 2.92 | -1.92 | 0.20 |
| vggt_n1/mono_depth_focal / 80–100% | 4092 | 100% | 11% | 25% | 43% | 64% | 2.55 | -0.72 | 0.10 |
| vggt_n2/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 7% | 17% | 37% | 5.74 | -4.67 | 0.17 |
| vggt_n2/mono_depth_focal / 40–60% | 802 | 100% | 4% | 13% | 26% | 47% | 4.34 | -3.50 | 0.20 |
| vggt_n2/mono_depth_focal / 60–80% | 1039 | 100% | 10% | 22% | 38% | 60% | 3.01 | -1.93 | 0.19 |
| vggt_n2/mono_depth_focal / 80–100% | 4092 | 100% | 11% | 25% | 44% | 65% | 2.51 | -0.76 | 0.10 |
| vggt_n4/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 9% | 18% | 38% | 5.54 | -4.43 | 0.16 |
| vggt_n4/mono_depth_focal / 40–60% | 802 | 100% | 5% | 12% | 27% | 48% | 4.13 | -3.24 | 0.21 |
| vggt_n4/mono_depth_focal / 60–80% | 1039 | 100% | 11% | 23% | 39% | 63% | 2.84 | -1.69 | 0.19 |
| vggt_n4/mono_depth_focal / 80–100% | 4092 | 100% | 11% | 26% | 45% | 66% | 2.35 | -0.63 | 0.10 |
| vggt_n8/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 9% | 19% | 41% | 5.30 | -4.10 | 0.16 |
| vggt_n8/mono_depth_focal / 40–60% | 802 | 100% | 5% | 13% | 27% | 50% | 3.97 | -3.04 | 0.22 |
| vggt_n8/mono_depth_focal / 60–80% | 1039 | 100% | 10% | 23% | 41% | 65% | 2.67 | -1.42 | 0.19 |
| vggt_n8/mono_depth_focal / 80–100% | 4092 | 100% | 12% | 28% | 47% | 69% | 2.23 | -0.47 | 0.10 |
| vggt_s2/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 9% | 20% | 41% | 5.04 | -3.98 | 0.16 |
| vggt_s2/mono_depth_focal / 40–60% | 802 | 100% | 6% | 14% | 30% | 54% | 3.70 | -2.63 | 0.22 |
| vggt_s2/mono_depth_focal / 60–80% | 1039 | 100% | 11% | 24% | 42% | 64% | 2.50 | -1.13 | 0.19 |
| vggt_s2/mono_depth_focal / 80–100% | 4092 | 100% | 12% | 29% | 48% | 68% | 2.13 | -0.24 | 0.11 |
| vggt_s4/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 10% | 21% | 42% | 4.90 | -3.89 | 0.17 |
| vggt_s4/mono_depth_focal / 40–60% | 802 | 100% | 5% | 13% | 33% | 55% | 3.45 | -2.13 | 0.22 |
| vggt_s4/mono_depth_focal / 60–80% | 1039 | 100% | 11% | 26% | 44% | 68% | 2.36 | -0.82 | 0.19 |
| vggt_s4/mono_depth_focal / 80–100% | 4092 | 100% | 13% | 29% | 50% | 69% | 2.03 | -0.03 | 0.11 |
| vggt_shuf/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 9% | 19% | 41% | 5.26 | -4.07 | 0.16 |
| vggt_shuf/mono_depth_focal / 40–60% | 802 | 100% | 5% | 13% | 27% | 50% | 3.98 | -3.03 | 0.22 |
| vggt_shuf/mono_depth_focal / 60–80% | 1039 | 100% | 10% | 23% | 41% | 65% | 2.70 | -1.41 | 0.19 |
| vggt_shuf/mono_depth_focal / 80–100% | 4092 | 100% | 12% | 28% | 47% | 68% | 2.23 | -0.48 | 0.11 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / car, static | 3162 | 100% | 7% | 19% | 33% | 55% | 3.42 | -2.92 | 0.24 |
| vggt_n1/mono_depth_focal / car, moving | 2032 | 100% | 10% | 23% | 37% | 56% | 3.25 | -0.55 | 0.13 |
| vggt_n1/mono_depth_focal / pedestrian, static | 679 | 100% | 14% | 26% | 46% | 72% | 2.20 | -0.26 | 0.06 |
| vggt_n1/mono_depth_focal / pedestrian, moving | 1153 | 100% | 8% | 17% | 34% | 57% | 3.33 | -0.02 | 0.06 |
| vggt_n2/mono_depth_focal / car, static | 3162 | 100% | 7% | 20% | 35% | 56% | 3.41 | -2.96 | 0.23 |
| vggt_n2/mono_depth_focal / car, moving | 2032 | 100% | 11% | 22% | 36% | 56% | 3.31 | -0.65 | 0.13 |
| vggt_n2/mono_depth_focal / pedestrian, static | 679 | 100% | 13% | 26% | 49% | 73% | 2.02 | -0.50 | 0.05 |
| vggt_n2/mono_depth_focal / pedestrian, moving | 1153 | 100% | 9% | 17% | 35% | 57% | 3.29 | -0.07 | 0.06 |
| vggt_n4/mono_depth_focal / car, static | 3162 | 100% | 7% | 21% | 38% | 59% | 3.05 | -2.57 | 0.24 |
| vggt_n4/mono_depth_focal / car, moving | 2032 | 100% | 11% | 22% | 36% | 56% | 3.36 | -0.48 | 0.13 |
| vggt_n4/mono_depth_focal / pedestrian, static | 679 | 100% | 14% | 29% | 50% | 75% | 1.98 | -0.40 | 0.05 |
| vggt_n4/mono_depth_focal / pedestrian, moving | 1153 | 100% | 9% | 19% | 37% | 58% | 3.11 | +0.06 | 0.06 |
| vggt_n8/mono_depth_focal / car, static | 3162 | 100% | 9% | 22% | 39% | 63% | 2.74 | -2.24 | 0.24 |
| vggt_n8/mono_depth_focal / car, moving | 2032 | 100% | 10% | 22% | 35% | 56% | 3.34 | -0.33 | 0.13 |
| vggt_n8/mono_depth_focal / pedestrian, static | 679 | 100% | 14% | 31% | 54% | 76% | 1.81 | -0.47 | 0.05 |
| vggt_n8/mono_depth_focal / pedestrian, moving | 1153 | 100% | 9% | 20% | 38% | 60% | 2.95 | +0.26 | 0.07 |
| vggt_s2/mono_depth_focal / car, static | 3162 | 100% | 9% | 24% | 42% | 64% | 2.52 | -1.91 | 0.24 |
| vggt_s2/mono_depth_focal / car, moving | 2032 | 100% | 11% | 22% | 36% | 55% | 3.36 | -0.12 | 0.14 |
| vggt_s2/mono_depth_focal / pedestrian, static | 679 | 100% | 15% | 30% | 53% | 77% | 1.85 | -0.27 | 0.05 |
| vggt_s2/mono_depth_focal / pedestrian, moving | 1153 | 100% | 9% | 20% | 38% | 59% | 2.92 | +0.47 | 0.06 |
| vggt_s4/mono_depth_focal / car, static | 3162 | 100% | 10% | 25% | 44% | 67% | 2.36 | -1.55 | 0.24 |
| vggt_s4/mono_depth_focal / car, moving | 2032 | 100% | 10% | 22% | 37% | 55% | 3.35 | +0.15 | 0.14 |
| vggt_s4/mono_depth_focal / pedestrian, static | 679 | 100% | 15% | 30% | 55% | 76% | 1.75 | -0.04 | 0.05 |
| vggt_s4/mono_depth_focal / pedestrian, moving | 1153 | 100% | 10% | 21% | 39% | 59% | 2.90 | +0.67 | 0.07 |
| vggt_shuf/mono_depth_focal / car, static | 3162 | 100% | 8% | 22% | 40% | 63% | 2.74 | -2.24 | 0.24 |
| vggt_shuf/mono_depth_focal / car, moving | 2032 | 100% | 10% | 21% | 35% | 56% | 3.36 | -0.33 | 0.13 |
| vggt_shuf/mono_depth_focal / pedestrian, static | 679 | 100% | 14% | 31% | 54% | 76% | 1.81 | -0.47 | 0.05 |
| vggt_shuf/mono_depth_focal / pedestrian, moving | 1153 | 100% | 9% | 20% | 38% | 60% | 2.99 | +0.26 | 0.06 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 11% | 26% | 39% | 60% | 2.81 | -1.03 | 0.13 |
| vggt_n1/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 10% | 22% | 39% | 59% | 2.98 | -1.14 | 0.12 |
| vggt_n1/mono_depth_focal / 5 m/s and more | 4067 | 100% | 7% | 18% | 33% | 56% | 3.41 | -1.82 | 0.13 |
| vggt_n2/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 11% | 26% | 40% | 60% | 2.69 | -1.03 | 0.13 |
| vggt_n2/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 10% | 23% | 41% | 59% | 2.99 | -1.17 | 0.12 |
| vggt_n2/mono_depth_focal / 5 m/s and more | 4067 | 100% | 8% | 17% | 34% | 56% | 3.37 | -1.80 | 0.13 |
| vggt_n4/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 11% | 26% | 41% | 60% | 2.69 | -1.00 | 0.13 |
| vggt_n4/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 10% | 23% | 41% | 60% | 2.85 | -1.00 | 0.12 |
| vggt_n4/mono_depth_focal / 5 m/s and more | 4067 | 100% | 8% | 19% | 36% | 59% | 3.10 | -1.53 | 0.13 |
| vggt_n8/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 11% | 27% | 42% | 62% | 2.61 | -0.98 | 0.13 |
| vggt_n8/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 10% | 23% | 41% | 62% | 2.70 | -0.97 | 0.12 |
| vggt_n8/mono_depth_focal / 5 m/s and more | 4067 | 100% | 9% | 21% | 38% | 61% | 2.93 | -1.23 | 0.13 |
| vggt_s2/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 11% | 26% | 42% | 61% | 2.58 | -0.96 | 0.13 |
| vggt_s2/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 10% | 23% | 42% | 62% | 2.61 | -0.75 | 0.12 |
| vggt_s2/mono_depth_focal / 5 m/s and more | 4067 | 100% | 10% | 22% | 40% | 62% | 2.76 | -0.88 | 0.14 |
| vggt_s4/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 11% | 25% | 42% | 60% | 2.61 | -1.02 | 0.13 |
| vggt_s4/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 10% | 24% | 43% | 64% | 2.55 | -0.68 | 0.12 |
| vggt_s4/mono_depth_focal / 5 m/s and more | 4067 | 100% | 10% | 23% | 42% | 63% | 2.57 | -0.54 | 0.14 |
| vggt_shuf/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 11% | 26% | 42% | 62% | 2.61 | -0.97 | 0.13 |
| vggt_shuf/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 9% | 23% | 41% | 62% | 2.70 | -0.96 | 0.12 |
| vggt_shuf/mono_depth_focal / 5 m/s and more | 4067 | 100% | 9% | 21% | 38% | 61% | 2.94 | -1.22 | 0.13 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / none | 717 | 100% | 6% | 14% | 29% | 52% | 3.75 | -3.04 | 0.29 |
| vggt_n1/mono_depth_focal / up to 2% | 2801 | 100% | 8% | 19% | 35% | 57% | 3.18 | -1.73 | 0.11 |
| vggt_n1/mono_depth_focal / over 2% | 3522 | 100% | 10% | 22% | 38% | 58% | 3.09 | -1.01 | 0.12 |
| vggt_n2/mono_depth_focal / none | 717 | 100% | 5% | 16% | 31% | 55% | 3.59 | -2.99 | 0.30 |
| vggt_n2/mono_depth_focal / up to 2% | 2801 | 100% | 8% | 19% | 36% | 58% | 3.23 | -1.67 | 0.11 |
| vggt_n2/mono_depth_focal / over 2% | 3522 | 100% | 11% | 22% | 38% | 58% | 3.11 | -1.10 | 0.12 |
| vggt_n4/mono_depth_focal / none | 717 | 100% | 4% | 16% | 34% | 56% | 3.30 | -2.81 | 0.30 |
| vggt_n4/mono_depth_focal / up to 2% | 2801 | 100% | 9% | 21% | 39% | 61% | 2.88 | -1.38 | 0.11 |
| vggt_n4/mono_depth_focal / over 2% | 3522 | 100% | 10% | 23% | 39% | 59% | 3.01 | -0.99 | 0.12 |
| vggt_n8/mono_depth_focal / none | 717 | 100% | 6% | 16% | 34% | 58% | 3.16 | -2.76 | 0.30 |
| vggt_n8/mono_depth_focal / up to 2% | 2801 | 100% | 10% | 23% | 40% | 64% | 2.70 | -1.03 | 0.12 |
| vggt_n8/mono_depth_focal / over 2% | 3522 | 100% | 10% | 23% | 40% | 61% | 2.86 | -0.88 | 0.12 |
| vggt_s2/mono_depth_focal / none | 717 | 100% | 6% | 16% | 36% | 59% | 2.93 | -2.54 | 0.30 |
| vggt_s2/mono_depth_focal / up to 2% | 2801 | 100% | 10% | 24% | 41% | 64% | 2.59 | -0.78 | 0.12 |
| vggt_s2/mono_depth_focal / over 2% | 3522 | 100% | 11% | 24% | 41% | 60% | 2.70 | -0.72 | 0.12 |
| vggt_s4/mono_depth_focal / none | 717 | 100% | 6% | 18% | 39% | 63% | 2.69 | -2.20 | 0.30 |
| vggt_s4/mono_depth_focal / up to 2% | 2801 | 100% | 11% | 24% | 43% | 64% | 2.51 | -0.54 | 0.12 |
| vggt_s4/mono_depth_focal / over 2% | 3522 | 100% | 11% | 25% | 42% | 61% | 2.61 | -0.54 | 0.12 |
| vggt_shuf/mono_depth_focal / none | 717 | 100% | 5% | 15% | 34% | 58% | 3.15 | -2.77 | 0.30 |
| vggt_shuf/mono_depth_focal / up to 2% | 2801 | 100% | 10% | 23% | 40% | 64% | 2.71 | -1.04 | 0.12 |
| vggt_shuf/mono_depth_focal / over 2% | 3522 | 100% | 10% | 23% | 40% | 61% | 2.84 | -0.88 | 0.12 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / day | 6589 | 100% | 8% | 19% | 34% | 56% | 3.30 | -1.73 | 0.13 |
| vggt_n1/mono_depth_focal / night | 451 | 100% | 18% | 37% | 54% | 68% | 1.66 | +0.17 | 0.14 |
| vggt_n2/mono_depth_focal / day | 6589 | 100% | 8% | 19% | 35% | 57% | 3.29 | -1.68 | 0.13 |
| vggt_n2/mono_depth_focal / night | 451 | 100% | 19% | 36% | 54% | 68% | 1.65 | +0.02 | 0.14 |
| vggt_n4/mono_depth_focal / day | 6589 | 100% | 9% | 20% | 37% | 59% | 3.08 | -1.47 | 0.13 |
| vggt_n4/mono_depth_focal / night | 451 | 100% | 19% | 35% | 55% | 69% | 1.69 | -0.03 | 0.14 |
| vggt_n8/mono_depth_focal / day | 6589 | 100% | 9% | 22% | 38% | 61% | 2.91 | -1.21 | 0.13 |
| vggt_n8/mono_depth_focal / night | 451 | 100% | 19% | 35% | 55% | 69% | 1.69 | +0.03 | 0.13 |
| vggt_s2/mono_depth_focal / day | 6589 | 100% | 9% | 22% | 40% | 61% | 2.77 | -0.97 | 0.13 |
| vggt_s2/mono_depth_focal / night | 451 | 100% | 21% | 36% | 55% | 70% | 1.61 | +0.10 | 0.13 |
| vggt_s4/mono_depth_focal / day | 6589 | 100% | 10% | 23% | 42% | 62% | 2.63 | -0.76 | 0.13 |
| vggt_s4/mono_depth_focal / night | 451 | 100% | 20% | 36% | 53% | 68% | 1.70 | +0.07 | 0.14 |
| vggt_shuf/mono_depth_focal / day | 6589 | 100% | 9% | 22% | 38% | 61% | 2.90 | -1.21 | 0.13 |
| vggt_shuf/mono_depth_focal / night | 451 | 100% | 20% | 35% | 55% | 70% | 1.68 | +0.02 | 0.13 |

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / day_clear | 5403 | 100% | 8% | 20% | 35% | 57% | 3.20 | -1.45 | 0.12 |
| vggt_n1/mono_depth_focal / night | 451 | 100% | 18% | 37% | 54% | 68% | 1.66 | +0.17 | 0.14 |
| vggt_n1/mono_depth_focal / rain | 1186 | 100% | 7% | 17% | 31% | 53% | 3.66 | -2.89 | 0.17 |
| vggt_n2/mono_depth_focal / day_clear | 5403 | 100% | 9% | 20% | 36% | 58% | 3.21 | -1.45 | 0.12 |
| vggt_n2/mono_depth_focal / night | 451 | 100% | 19% | 36% | 54% | 68% | 1.65 | +0.02 | 0.14 |
| vggt_n2/mono_depth_focal / rain | 1186 | 100% | 7% | 16% | 33% | 54% | 3.67 | -2.80 | 0.18 |
| vggt_n4/mono_depth_focal / day_clear | 5403 | 100% | 9% | 21% | 38% | 59% | 3.02 | -1.24 | 0.12 |
| vggt_n4/mono_depth_focal / night | 451 | 100% | 19% | 35% | 55% | 69% | 1.69 | -0.03 | 0.14 |
| vggt_n4/mono_depth_focal / rain | 1186 | 100% | 6% | 18% | 34% | 56% | 3.37 | -2.50 | 0.17 |
| vggt_n8/mono_depth_focal / day_clear | 5403 | 100% | 9% | 22% | 39% | 61% | 2.87 | -1.03 | 0.12 |
| vggt_n8/mono_depth_focal / night | 451 | 100% | 19% | 35% | 55% | 69% | 1.69 | +0.03 | 0.13 |
| vggt_n8/mono_depth_focal / rain | 1186 | 100% | 8% | 20% | 37% | 59% | 3.11 | -2.12 | 0.18 |
| vggt_s2/mono_depth_focal / day_clear | 5403 | 100% | 10% | 23% | 40% | 61% | 2.77 | -0.83 | 0.12 |
| vggt_s2/mono_depth_focal / night | 451 | 100% | 21% | 36% | 55% | 70% | 1.61 | +0.10 | 0.13 |
| vggt_s2/mono_depth_focal / rain | 1186 | 100% | 8% | 22% | 40% | 61% | 2.80 | -1.75 | 0.18 |
| vggt_s4/mono_depth_focal / day_clear | 5403 | 100% | 10% | 23% | 41% | 62% | 2.66 | -0.62 | 0.12 |
| vggt_s4/mono_depth_focal / night | 451 | 100% | 20% | 36% | 53% | 68% | 1.70 | +0.07 | 0.14 |
| vggt_s4/mono_depth_focal / rain | 1186 | 100% | 9% | 22% | 42% | 64% | 2.51 | -1.36 | 0.18 |
| vggt_shuf/mono_depth_focal / day_clear | 5403 | 100% | 9% | 22% | 39% | 61% | 2.87 | -1.04 | 0.12 |
| vggt_shuf/mono_depth_focal / night | 451 | 100% | 20% | 35% | 55% | 70% | 1.68 | +0.02 | 0.13 |
| vggt_shuf/mono_depth_focal / rain | 1186 | 100% | 7% | 20% | 37% | 59% | 3.07 | -2.11 | 0.18 |

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / boston-seaport | 4093 | 100% | 7% | 18% | 32% | 55% | 3.48 | -2.43 | 0.15 |
| vggt_n1/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 18% | 37% | 54% | 68% | 1.66 | +0.17 | 0.14 |
| vggt_n1/mono_depth_focal / singapore-onenorth | 1564 | 100% | 12% | 24% | 43% | 64% | 2.61 | -0.50 | 0.09 |
| vggt_n1/mono_depth_focal / singapore-queenstown | 932 | 100% | 7% | 17% | 30% | 51% | 3.85 | +0.13 | 0.15 |
| vggt_n2/mono_depth_focal / boston-seaport | 4093 | 100% | 7% | 18% | 33% | 55% | 3.50 | -2.45 | 0.15 |
| vggt_n2/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 19% | 36% | 54% | 68% | 1.65 | +0.02 | 0.14 |
| vggt_n2/mono_depth_focal / singapore-onenorth | 1564 | 100% | 12% | 24% | 44% | 64% | 2.47 | -0.60 | 0.08 |
| vggt_n2/mono_depth_focal / singapore-queenstown | 932 | 100% | 8% | 18% | 32% | 52% | 3.61 | -0.10 | 0.15 |
| vggt_n4/mono_depth_focal / boston-seaport | 4093 | 100% | 7% | 19% | 34% | 58% | 3.23 | -2.14 | 0.15 |
| vggt_n4/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 19% | 35% | 55% | 69% | 1.69 | -0.03 | 0.14 |
| vggt_n4/mono_depth_focal / singapore-onenorth | 1564 | 100% | 13% | 26% | 45% | 65% | 2.37 | -0.49 | 0.08 |
| vggt_n4/mono_depth_focal / singapore-queenstown | 932 | 100% | 8% | 19% | 34% | 52% | 3.72 | -0.08 | 0.15 |
| vggt_n8/mono_depth_focal / boston-seaport | 4093 | 100% | 8% | 20% | 37% | 61% | 2.97 | -1.81 | 0.15 |
| vggt_n8/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 19% | 35% | 55% | 69% | 1.69 | +0.03 | 0.13 |
| vggt_n8/mono_depth_focal / singapore-onenorth | 1564 | 100% | 12% | 28% | 46% | 67% | 2.25 | -0.44 | 0.09 |
| vggt_n8/mono_depth_focal / singapore-queenstown | 932 | 100% | 8% | 19% | 32% | 52% | 3.77 | +0.00 | 0.15 |
| vggt_s2/mono_depth_focal / boston-seaport | 4093 | 100% | 9% | 21% | 39% | 61% | 2.78 | -1.44 | 0.15 |
| vggt_s2/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 21% | 36% | 55% | 70% | 1.61 | +0.10 | 0.13 |
| vggt_s2/mono_depth_focal / singapore-onenorth | 1564 | 100% | 12% | 28% | 47% | 67% | 2.24 | -0.30 | 0.09 |
| vggt_s2/mono_depth_focal / singapore-queenstown | 932 | 100% | 8% | 17% | 32% | 51% | 3.94 | +0.15 | 0.15 |
| vggt_s4/mono_depth_focal / boston-seaport | 4093 | 100% | 9% | 22% | 41% | 63% | 2.58 | -1.09 | 0.16 |
| vggt_s4/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 20% | 36% | 53% | 68% | 1.70 | +0.07 | 0.14 |
| vggt_s4/mono_depth_focal / singapore-onenorth | 1564 | 100% | 12% | 28% | 48% | 67% | 2.18 | -0.02 | 0.09 |
| vggt_s4/mono_depth_focal / singapore-queenstown | 932 | 100% | 7% | 16% | 32% | 51% | 3.95 | +0.33 | 0.15 |
| vggt_shuf/mono_depth_focal / boston-seaport | 4093 | 100% | 8% | 20% | 37% | 61% | 2.97 | -1.78 | 0.15 |
| vggt_shuf/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 20% | 35% | 55% | 70% | 1.68 | +0.02 | 0.13 |
| vggt_shuf/mono_depth_focal / singapore-onenorth | 1564 | 100% | 12% | 27% | 46% | 67% | 2.26 | -0.43 | 0.09 |
| vggt_shuf/mono_depth_focal / singapore-queenstown | 932 | 100% | 8% | 19% | 32% | 52% | 3.72 | -0.01 | 0.15 |

