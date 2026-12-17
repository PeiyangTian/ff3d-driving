Scale tier: **LiDAR-free**. Ego-pose-derived metadata: **odometry upper bound**.

Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; other class/key combinations in these scorer tables are supplemental.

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

## `center_core`

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / car | 5207 | 100% | 9% | 20% | 38% | 59% | 2.99 | -1.10 | 0.12 |
| vggt_n1/mono_depth_focal / pedestrian | 1833 | 100% | 11% | 22% | 39% | 64% | 2.74 | -1.17 | 0.05 |
| vggt_n2/mono_depth_focal / car | 5207 | 100% | 10% | 21% | 39% | 60% | 3.01 | -1.06 | 0.12 |
| vggt_n2/mono_depth_focal / pedestrian | 1833 | 100% | 11% | 23% | 41% | 64% | 2.69 | -1.34 | 0.05 |
| vggt_n4/mono_depth_focal / car | 5207 | 100% | 11% | 22% | 41% | 62% | 2.76 | -0.82 | 0.12 |
| vggt_n4/mono_depth_focal / pedestrian | 1833 | 100% | 11% | 24% | 42% | 65% | 2.53 | -1.19 | 0.05 |
| vggt_n8/mono_depth_focal / car | 5207 | 100% | 11% | 23% | 42% | 63% | 2.56 | -0.53 | 0.13 |
| vggt_n8/mono_depth_focal / pedestrian | 1833 | 100% | 12% | 24% | 43% | 66% | 2.52 | -1.05 | 0.05 |
| vggt_s2/mono_depth_focal / car | 5207 | 100% | 11% | 24% | 43% | 64% | 2.50 | -0.22 | 0.13 |
| vggt_s2/mono_depth_focal / pedestrian | 1833 | 100% | 13% | 25% | 44% | 66% | 2.44 | -0.85 | 0.05 |
| vggt_s4/mono_depth_focal / car | 5207 | 100% | 12% | 24% | 44% | 64% | 2.47 | +0.03 | 0.13 |
| vggt_s4/mono_depth_focal / pedestrian | 1833 | 100% | 13% | 26% | 44% | 68% | 2.39 | -0.68 | 0.05 |
| vggt_shuf/mono_depth_focal / car | 5207 | 100% | 11% | 23% | 42% | 63% | 2.56 | -0.55 | 0.13 |
| vggt_shuf/mono_depth_focal / pedestrian | 1833 | 100% | 12% | 25% | 43% | 66% | 2.51 | -1.05 | 0.05 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| vggt_n1/mono_depth_focal / car | 20% [17%, 22%] | 38% [35%, 42%] | 59% [56%, 62%] | 2.99 [2.66, 3.26] |
| vggt_n1/mono_depth_focal / pedestrian | 22% [19%, 26%] | 39% [34%, 44%] | 64% [59%, 68%] | 2.74 [2.39, 3.14] |
| vggt_n2/mono_depth_focal / car | 21% [18%, 23%] | 39% [36%, 42%] | 60% [57%, 63%] | 3.01 [2.66, 3.29] |
| vggt_n2/mono_depth_focal / pedestrian | 23% [19%, 26%] | 41% [36%, 45%] | 64% [59%, 68%] | 2.69 [2.36, 3.08] |
| vggt_n4/mono_depth_focal / car | 22% [20%, 25%] | 41% [38%, 44%] | 62% [59%, 65%] | 2.76 [2.44, 3.07] |
| vggt_n4/mono_depth_focal / pedestrian | 24% [19%, 28%] | 42% [37%, 47%] | 65% [60%, 69%] | 2.53 [2.15, 2.95] |
| vggt_n8/mono_depth_focal / car | 23% [20%, 26%] | 42% [39%, 45%] | 63% [59%, 66%] | 2.56 [2.28, 2.85] |
| vggt_n8/mono_depth_focal / pedestrian | 24% [20%, 29%] | 43% [37%, 49%] | 66% [61%, 70%] | 2.52 [2.05, 2.97] |
| vggt_s2/mono_depth_focal / car | 24% [21%, 27%] | 43% [40%, 47%] | 64% [60%, 67%] | 2.50 [2.23, 2.82] |
| vggt_s2/mono_depth_focal / pedestrian | 25% [21%, 29%] | 44% [39%, 49%] | 66% [62%, 70%] | 2.44 [2.07, 2.89] |
| vggt_s4/mono_depth_focal / car | 24% [21%, 27%] | 44% [40%, 47%] | 64% [60%, 67%] | 2.47 [2.18, 2.78] |
| vggt_s4/mono_depth_focal / pedestrian | 26% [21%, 30%] | 44% [39%, 50%] | 68% [63%, 72%] | 2.39 [2.02, 2.85] |
| vggt_shuf/mono_depth_focal / car | 23% [21%, 26%] | 42% [39%, 45%] | 63% [59%, 66%] | 2.56 [2.27, 2.84] |
| vggt_shuf/mono_depth_focal / pedestrian | 25% [20%, 29%] | 43% [37%, 49%] | 66% [61%, 70%] | 2.51 [2.07, 2.98] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / 0–10 | 242 | 100% | 13% | 25% | 71% | 81% | 1.47 | +1.40 | 0.12 |
| vggt_n1/mono_depth_focal / 10–20 | 1433 | 100% | 21% | 43% | 70% | 87% | 1.17 | +0.79 | 0.11 |
| vggt_n1/mono_depth_focal / 20–30 | 1964 | 100% | 11% | 22% | 44% | 73% | 2.32 | -0.70 | 0.09 |
| vggt_n1/mono_depth_focal / 30–50 | 3401 | 100% | 4% | 9% | 20% | 41% | 4.85 | -3.94 | 0.08 |
| vggt_n2/mono_depth_focal / 0–10 | 242 | 100% | 12% | 26% | 73% | 81% | 1.40 | +1.34 | 0.12 |
| vggt_n2/mono_depth_focal / 10–20 | 1433 | 100% | 23% | 46% | 73% | 88% | 1.12 | +0.68 | 0.11 |
| vggt_n2/mono_depth_focal / 20–30 | 1964 | 100% | 11% | 24% | 45% | 73% | 2.29 | -0.81 | 0.09 |
| vggt_n2/mono_depth_focal / 30–50 | 3401 | 100% | 5% | 9% | 19% | 41% | 4.95 | -3.91 | 0.08 |
| vggt_n4/mono_depth_focal / 0–10 | 242 | 100% | 13% | 27% | 69% | 81% | 1.39 | +1.32 | 0.12 |
| vggt_n4/mono_depth_focal / 10–20 | 1433 | 100% | 24% | 47% | 73% | 88% | 1.08 | +0.64 | 0.11 |
| vggt_n4/mono_depth_focal / 20–30 | 1964 | 100% | 12% | 25% | 47% | 74% | 2.12 | -0.68 | 0.09 |
| vggt_n4/mono_depth_focal / 30–50 | 3401 | 100% | 5% | 10% | 22% | 44% | 4.64 | -3.47 | 0.09 |
| vggt_n8/mono_depth_focal / 0–10 | 242 | 100% | 15% | 32% | 71% | 83% | 1.33 | +1.28 | 0.12 |
| vggt_n8/mono_depth_focal / 10–20 | 1433 | 100% | 23% | 47% | 72% | 88% | 1.10 | +0.65 | 0.11 |
| vggt_n8/mono_depth_focal / 20–30 | 1964 | 100% | 12% | 26% | 48% | 73% | 2.09 | -0.51 | 0.09 |
| vggt_n8/mono_depth_focal / 30–50 | 3401 | 100% | 5% | 12% | 25% | 46% | 4.39 | -2.90 | 0.09 |
| vggt_s2/mono_depth_focal / 0–10 | 242 | 100% | 14% | 29% | 69% | 81% | 1.35 | +1.28 | 0.12 |
| vggt_s2/mono_depth_focal / 10–20 | 1433 | 100% | 24% | 46% | 72% | 88% | 1.11 | +0.68 | 0.11 |
| vggt_s2/mono_depth_focal / 20–30 | 1964 | 100% | 13% | 26% | 49% | 73% | 2.07 | -0.25 | 0.09 |
| vggt_s2/mono_depth_focal / 30–50 | 3401 | 100% | 6% | 13% | 27% | 49% | 4.18 | -2.51 | 0.09 |
| vggt_s4/mono_depth_focal / 0–10 | 242 | 100% | 15% | 28% | 69% | 78% | 1.36 | +1.31 | 0.12 |
| vggt_s4/mono_depth_focal / 10–20 | 1433 | 100% | 24% | 47% | 70% | 86% | 1.12 | +0.71 | 0.11 |
| vggt_s4/mono_depth_focal / 20–30 | 1964 | 100% | 12% | 27% | 48% | 72% | 2.09 | -0.07 | 0.09 |
| vggt_s4/mono_depth_focal / 30–50 | 3401 | 100% | 7% | 14% | 28% | 50% | 3.95 | -1.95 | 0.09 |
| vggt_shuf/mono_depth_focal / 0–10 | 242 | 100% | 15% | 32% | 71% | 83% | 1.33 | +1.27 | 0.12 |
| vggt_shuf/mono_depth_focal / 10–20 | 1433 | 100% | 23% | 47% | 72% | 88% | 1.10 | +0.66 | 0.11 |
| vggt_shuf/mono_depth_focal / 20–30 | 1964 | 100% | 12% | 26% | 48% | 73% | 2.09 | -0.51 | 0.09 |
| vggt_shuf/mono_depth_focal / 30–50 | 3401 | 100% | 5% | 12% | 25% | 46% | 4.37 | -2.90 | 0.09 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / 0–40% | 1107 | 100% | 3% | 9% | 18% | 38% | 5.47 | -4.52 | 0.10 |
| vggt_n1/mono_depth_focal / 40–60% | 802 | 100% | 7% | 14% | 28% | 51% | 3.95 | -3.10 | 0.11 |
| vggt_n1/mono_depth_focal / 60–80% | 1039 | 100% | 10% | 20% | 41% | 63% | 2.69 | -1.52 | 0.10 |
| vggt_n1/mono_depth_focal / 80–100% | 4092 | 100% | 12% | 25% | 45% | 68% | 2.28 | -0.06 | 0.09 |
| vggt_n2/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 9% | 20% | 39% | 5.35 | -4.62 | 0.10 |
| vggt_n2/mono_depth_focal / 40–60% | 802 | 100% | 7% | 16% | 30% | 50% | 3.93 | -3.13 | 0.11 |
| vggt_n2/mono_depth_focal / 60–80% | 1039 | 100% | 9% | 20% | 40% | 63% | 2.62 | -1.63 | 0.10 |
| vggt_n2/mono_depth_focal / 80–100% | 4092 | 100% | 13% | 26% | 46% | 68% | 2.26 | -0.08 | 0.09 |
| vggt_n4/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 11% | 21% | 41% | 5.07 | -4.35 | 0.10 |
| vggt_n4/mono_depth_focal / 40–60% | 802 | 100% | 7% | 15% | 30% | 52% | 3.73 | -2.98 | 0.11 |
| vggt_n4/mono_depth_focal / 60–80% | 1039 | 100% | 11% | 22% | 43% | 66% | 2.52 | -1.37 | 0.10 |
| vggt_n4/mono_depth_focal / 80–100% | 4092 | 100% | 14% | 27% | 49% | 70% | 2.09 | +0.07 | 0.09 |
| vggt_n8/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 11% | 22% | 41% | 4.92 | -4.20 | 0.10 |
| vggt_n8/mono_depth_focal / 40–60% | 802 | 100% | 7% | 15% | 30% | 55% | 3.58 | -2.80 | 0.11 |
| vggt_n8/mono_depth_focal / 60–80% | 1039 | 100% | 12% | 23% | 46% | 67% | 2.24 | -1.14 | 0.10 |
| vggt_n8/mono_depth_focal / 80–100% | 4092 | 100% | 13% | 28% | 50% | 70% | 2.01 | +0.24 | 0.09 |
| vggt_s2/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 11% | 22% | 43% | 4.70 | -3.99 | 0.10 |
| vggt_s2/mono_depth_focal / 40–60% | 802 | 100% | 8% | 17% | 33% | 58% | 3.30 | -2.44 | 0.11 |
| vggt_s2/mono_depth_focal / 60–80% | 1039 | 100% | 12% | 24% | 47% | 69% | 2.19 | -0.87 | 0.10 |
| vggt_s2/mono_depth_focal / 80–100% | 4092 | 100% | 15% | 29% | 51% | 70% | 1.97 | +0.41 | 0.09 |
| vggt_s4/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 10% | 23% | 44% | 4.52 | -3.79 | 0.10 |
| vggt_s4/mono_depth_focal / 40–60% | 802 | 100% | 10% | 19% | 34% | 59% | 3.23 | -2.13 | 0.11 |
| vggt_s4/mono_depth_focal / 60–80% | 1039 | 100% | 12% | 24% | 49% | 70% | 2.10 | -0.58 | 0.10 |
| vggt_s4/mono_depth_focal / 80–100% | 4092 | 100% | 15% | 29% | 50% | 70% | 1.98 | +0.57 | 0.09 |
| vggt_shuf/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 12% | 22% | 42% | 4.91 | -4.20 | 0.10 |
| vggt_shuf/mono_depth_focal / 40–60% | 802 | 100% | 7% | 15% | 30% | 55% | 3.61 | -2.78 | 0.11 |
| vggt_shuf/mono_depth_focal / 60–80% | 1039 | 100% | 12% | 23% | 45% | 67% | 2.22 | -1.15 | 0.10 |
| vggt_shuf/mono_depth_focal / 80–100% | 4092 | 100% | 13% | 29% | 50% | 70% | 2.01 | +0.25 | 0.09 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / car, static | 3162 | 100% | 10% | 21% | 40% | 61% | 2.88 | -2.07 | 0.13 |
| vggt_n1/mono_depth_focal / car, moving | 2032 | 100% | 8% | 18% | 36% | 57% | 3.14 | +0.63 | 0.11 |
| vggt_n1/mono_depth_focal / pedestrian, static | 679 | 100% | 14% | 28% | 45% | 72% | 2.25 | -1.08 | 0.04 |
| vggt_n1/mono_depth_focal / pedestrian, moving | 1153 | 100% | 10% | 19% | 35% | 59% | 3.16 | -1.22 | 0.05 |
| vggt_n2/mono_depth_focal / car, static | 3162 | 100% | 11% | 22% | 40% | 62% | 2.86 | -2.02 | 0.13 |
| vggt_n2/mono_depth_focal / car, moving | 2032 | 100% | 9% | 19% | 37% | 57% | 3.24 | +0.50 | 0.11 |
| vggt_n2/mono_depth_focal / pedestrian, static | 679 | 100% | 14% | 26% | 46% | 71% | 2.22 | -1.30 | 0.04 |
| vggt_n2/mono_depth_focal / pedestrian, moving | 1153 | 100% | 10% | 20% | 37% | 59% | 3.06 | -1.34 | 0.05 |
| vggt_n4/mono_depth_focal / car, static | 3162 | 100% | 12% | 25% | 43% | 65% | 2.52 | -1.69 | 0.14 |
| vggt_n4/mono_depth_focal / car, moving | 2032 | 100% | 9% | 19% | 37% | 57% | 3.16 | +0.64 | 0.11 |
| vggt_n4/mono_depth_focal / pedestrian, static | 679 | 100% | 15% | 29% | 48% | 72% | 2.09 | -1.20 | 0.04 |
| vggt_n4/mono_depth_focal / pedestrian, moving | 1153 | 100% | 10% | 20% | 39% | 60% | 2.89 | -1.18 | 0.05 |
| vggt_n8/mono_depth_focal / car, static | 3162 | 100% | 12% | 25% | 46% | 67% | 2.26 | -1.35 | 0.14 |
| vggt_n8/mono_depth_focal / car, moving | 2032 | 100% | 9% | 20% | 37% | 56% | 3.27 | +0.81 | 0.11 |
| vggt_n8/mono_depth_focal / pedestrian, static | 679 | 100% | 16% | 31% | 50% | 74% | 2.00 | -1.08 | 0.04 |
| vggt_n8/mono_depth_focal / pedestrian, moving | 1153 | 100% | 10% | 21% | 39% | 61% | 2.89 | -1.02 | 0.05 |
| vggt_s2/mono_depth_focal / car, static | 3162 | 100% | 13% | 27% | 47% | 69% | 2.17 | -1.01 | 0.14 |
| vggt_s2/mono_depth_focal / car, moving | 2032 | 100% | 9% | 19% | 37% | 55% | 3.28 | +1.06 | 0.12 |
| vggt_s2/mono_depth_focal / pedestrian, static | 679 | 100% | 17% | 30% | 51% | 75% | 1.97 | -1.00 | 0.04 |
| vggt_s2/mono_depth_focal / pedestrian, moving | 1153 | 100% | 11% | 22% | 40% | 61% | 2.93 | -0.69 | 0.05 |
| vggt_s4/mono_depth_focal / car, static | 3162 | 100% | 14% | 27% | 49% | 70% | 2.08 | -0.66 | 0.14 |
| vggt_s4/mono_depth_focal / car, moving | 2032 | 100% | 9% | 19% | 36% | 54% | 3.41 | +1.29 | 0.12 |
| vggt_s4/mono_depth_focal / pedestrian, static | 679 | 100% | 17% | 31% | 53% | 76% | 1.87 | -0.87 | 0.04 |
| vggt_s4/mono_depth_focal / pedestrian, moving | 1153 | 100% | 10% | 23% | 40% | 63% | 2.86 | -0.55 | 0.05 |
| vggt_shuf/mono_depth_focal / car, static | 3162 | 100% | 12% | 25% | 46% | 67% | 2.27 | -1.35 | 0.14 |
| vggt_shuf/mono_depth_focal / car, moving | 2032 | 100% | 9% | 20% | 37% | 56% | 3.28 | +0.81 | 0.11 |
| vggt_shuf/mono_depth_focal / pedestrian, static | 679 | 100% | 15% | 31% | 50% | 74% | 1.99 | -1.10 | 0.04 |
| vggt_shuf/mono_depth_focal / pedestrian, moving | 1153 | 100% | 10% | 21% | 39% | 62% | 2.90 | -1.00 | 0.05 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 12% | 23% | 45% | 63% | 2.49 | -0.65 | 0.10 |
| vggt_n1/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 11% | 22% | 41% | 61% | 2.70 | -0.77 | 0.09 |
| vggt_n1/mono_depth_focal / 5 m/s and more | 4067 | 100% | 9% | 19% | 36% | 60% | 3.09 | -1.35 | 0.09 |
| vggt_n2/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 13% | 23% | 44% | 63% | 2.52 | -0.73 | 0.10 |
| vggt_n2/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 12% | 24% | 42% | 61% | 2.72 | -0.76 | 0.09 |
| vggt_n2/mono_depth_focal / 5 m/s and more | 4067 | 100% | 9% | 20% | 37% | 60% | 3.08 | -1.40 | 0.09 |
| vggt_n4/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 13% | 24% | 44% | 63% | 2.42 | -0.62 | 0.10 |
| vggt_n4/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 12% | 26% | 43% | 63% | 2.60 | -0.63 | 0.09 |
| vggt_n4/mono_depth_focal / 5 m/s and more | 4067 | 100% | 10% | 21% | 40% | 62% | 2.76 | -1.11 | 0.09 |
| vggt_n8/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 13% | 26% | 45% | 64% | 2.35 | -0.48 | 0.10 |
| vggt_n8/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 11% | 25% | 44% | 64% | 2.52 | -0.63 | 0.09 |
| vggt_n8/mono_depth_focal / 5 m/s and more | 4067 | 100% | 10% | 22% | 41% | 63% | 2.60 | -0.77 | 0.09 |
| vggt_s2/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 14% | 25% | 44% | 63% | 2.38 | -0.43 | 0.10 |
| vggt_s2/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 12% | 24% | 45% | 65% | 2.41 | -0.39 | 0.09 |
| vggt_s2/mono_depth_focal / 5 m/s and more | 4067 | 100% | 11% | 23% | 43% | 65% | 2.55 | -0.37 | 0.10 |
| vggt_s4/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 13% | 25% | 44% | 62% | 2.49 | -0.56 | 0.10 |
| vggt_s4/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 13% | 25% | 46% | 67% | 2.27 | -0.22 | 0.09 |
| vggt_s4/mono_depth_focal / 5 m/s and more | 4067 | 100% | 11% | 24% | 43% | 65% | 2.50 | -0.06 | 0.10 |
| vggt_shuf/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 14% | 26% | 44% | 64% | 2.34 | -0.46 | 0.10 |
| vggt_shuf/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 11% | 25% | 44% | 64% | 2.53 | -0.62 | 0.09 |
| vggt_shuf/mono_depth_focal / 5 m/s and more | 4067 | 100% | 10% | 22% | 41% | 63% | 2.60 | -0.77 | 0.09 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / none | 717 | 100% | 6% | 15% | 32% | 57% | 3.23 | -2.42 | 0.16 |
| vggt_n1/mono_depth_focal / up to 2% | 2801 | 100% | 10% | 21% | 38% | 61% | 2.96 | -1.34 | 0.08 |
| vggt_n1/mono_depth_focal / over 2% | 3522 | 100% | 10% | 21% | 40% | 61% | 2.81 | -0.60 | 0.09 |
| vggt_n2/mono_depth_focal / none | 717 | 100% | 7% | 17% | 35% | 59% | 3.19 | -2.34 | 0.16 |
| vggt_n2/mono_depth_focal / up to 2% | 2801 | 100% | 11% | 22% | 38% | 61% | 2.90 | -1.32 | 0.08 |
| vggt_n2/mono_depth_focal / over 2% | 3522 | 100% | 10% | 22% | 41% | 61% | 2.80 | -0.73 | 0.09 |
| vggt_n4/mono_depth_focal / none | 717 | 100% | 8% | 19% | 37% | 62% | 2.94 | -2.18 | 0.16 |
| vggt_n4/mono_depth_focal / up to 2% | 2801 | 100% | 12% | 23% | 41% | 64% | 2.65 | -1.03 | 0.08 |
| vggt_n4/mono_depth_focal / over 2% | 3522 | 100% | 11% | 23% | 42% | 62% | 2.68 | -0.59 | 0.09 |
| vggt_n8/mono_depth_focal / none | 717 | 100% | 6% | 18% | 37% | 63% | 2.70 | -2.09 | 0.16 |
| vggt_n8/mono_depth_focal / up to 2% | 2801 | 100% | 12% | 25% | 43% | 65% | 2.46 | -0.71 | 0.08 |
| vggt_n8/mono_depth_focal / over 2% | 3522 | 100% | 11% | 23% | 43% | 63% | 2.58 | -0.41 | 0.09 |
| vggt_s2/mono_depth_focal / none | 717 | 100% | 7% | 17% | 38% | 66% | 2.62 | -1.97 | 0.16 |
| vggt_s2/mono_depth_focal / up to 2% | 2801 | 100% | 13% | 25% | 45% | 66% | 2.42 | -0.31 | 0.08 |
| vggt_s2/mono_depth_focal / over 2% | 3522 | 100% | 12% | 24% | 44% | 63% | 2.51 | -0.16 | 0.10 |
| vggt_s4/mono_depth_focal / none | 717 | 100% | 8% | 19% | 42% | 67% | 2.44 | -1.55 | 0.16 |
| vggt_s4/mono_depth_focal / up to 2% | 2801 | 100% | 13% | 26% | 44% | 66% | 2.41 | -0.08 | 0.09 |
| vggt_s4/mono_depth_focal / over 2% | 3522 | 100% | 12% | 25% | 44% | 63% | 2.48 | -0.01 | 0.10 |
| vggt_shuf/mono_depth_focal / none | 717 | 100% | 6% | 18% | 37% | 63% | 2.73 | -2.11 | 0.16 |
| vggt_shuf/mono_depth_focal / up to 2% | 2801 | 100% | 12% | 25% | 43% | 65% | 2.47 | -0.69 | 0.08 |
| vggt_shuf/mono_depth_focal / over 2% | 3522 | 100% | 11% | 24% | 43% | 63% | 2.58 | -0.40 | 0.09 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / day | 6589 | 100% | 10% | 20% | 38% | 60% | 2.97 | -1.30 | 0.09 |
| vggt_n1/mono_depth_focal / night | 451 | 100% | 6% | 17% | 47% | 68% | 2.32 | +1.22 | 0.11 |
| vggt_n2/mono_depth_focal / day | 6589 | 100% | 11% | 21% | 39% | 60% | 2.96 | -1.31 | 0.09 |
| vggt_n2/mono_depth_focal / night | 451 | 100% | 5% | 19% | 46% | 68% | 2.22 | +1.13 | 0.11 |
| vggt_n4/mono_depth_focal / day | 6589 | 100% | 11% | 23% | 41% | 62% | 2.72 | -1.09 | 0.09 |
| vggt_n4/mono_depth_focal / night | 451 | 100% | 7% | 17% | 47% | 69% | 2.13 | +1.12 | 0.11 |
| vggt_n8/mono_depth_focal / day | 6589 | 100% | 11% | 24% | 42% | 63% | 2.58 | -0.85 | 0.09 |
| vggt_n8/mono_depth_focal / night | 451 | 100% | 8% | 19% | 46% | 69% | 2.11 | +1.16 | 0.11 |
| vggt_s2/mono_depth_focal / day | 6589 | 100% | 12% | 24% | 43% | 64% | 2.52 | -0.52 | 0.09 |
| vggt_s2/mono_depth_focal / night | 451 | 100% | 8% | 19% | 48% | 69% | 2.10 | +1.21 | 0.12 |
| vggt_s4/mono_depth_focal / day | 6589 | 100% | 12% | 25% | 44% | 65% | 2.47 | -0.26 | 0.10 |
| vggt_s4/mono_depth_focal / night | 451 | 100% | 8% | 20% | 47% | 66% | 2.18 | +1.20 | 0.12 |
| vggt_shuf/mono_depth_focal / day | 6589 | 100% | 11% | 24% | 42% | 63% | 2.58 | -0.86 | 0.09 |
| vggt_shuf/mono_depth_focal / night | 451 | 100% | 8% | 19% | 47% | 69% | 2.11 | +1.15 | 0.11 |

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / day_clear | 5403 | 100% | 10% | 20% | 38% | 61% | 2.93 | -1.15 | 0.09 |
| vggt_n1/mono_depth_focal / night | 451 | 100% | 6% | 17% | 47% | 68% | 2.32 | +1.22 | 0.11 |
| vggt_n1/mono_depth_focal / rain | 1186 | 100% | 10% | 21% | 37% | 56% | 3.17 | -2.07 | 0.11 |
| vggt_n2/mono_depth_focal / day_clear | 5403 | 100% | 11% | 21% | 39% | 61% | 2.91 | -1.18 | 0.09 |
| vggt_n2/mono_depth_focal / night | 451 | 100% | 5% | 19% | 46% | 68% | 2.22 | +1.13 | 0.11 |
| vggt_n2/mono_depth_focal / rain | 1186 | 100% | 10% | 23% | 37% | 58% | 3.18 | -2.03 | 0.11 |
| vggt_n4/mono_depth_focal / day_clear | 5403 | 100% | 11% | 23% | 41% | 62% | 2.70 | -0.96 | 0.09 |
| vggt_n4/mono_depth_focal / night | 451 | 100% | 7% | 17% | 47% | 69% | 2.13 | +1.12 | 0.11 |
| vggt_n4/mono_depth_focal / rain | 1186 | 100% | 12% | 24% | 40% | 60% | 2.92 | -1.65 | 0.11 |
| vggt_n8/mono_depth_focal / day_clear | 5403 | 100% | 11% | 24% | 42% | 63% | 2.60 | -0.74 | 0.09 |
| vggt_n8/mono_depth_focal / night | 451 | 100% | 8% | 19% | 46% | 69% | 2.11 | +1.16 | 0.11 |
| vggt_n8/mono_depth_focal / rain | 1186 | 100% | 12% | 24% | 43% | 62% | 2.51 | -1.26 | 0.11 |
| vggt_s2/mono_depth_focal / day_clear | 5403 | 100% | 12% | 24% | 43% | 64% | 2.56 | -0.42 | 0.09 |
| vggt_s2/mono_depth_focal / night | 451 | 100% | 8% | 19% | 48% | 69% | 2.10 | +1.21 | 0.12 |
| vggt_s2/mono_depth_focal / rain | 1186 | 100% | 12% | 25% | 44% | 65% | 2.40 | -0.88 | 0.11 |
| vggt_s4/mono_depth_focal / day_clear | 5403 | 100% | 12% | 25% | 43% | 64% | 2.50 | -0.19 | 0.09 |
| vggt_s4/mono_depth_focal / night | 451 | 100% | 8% | 20% | 47% | 66% | 2.18 | +1.20 | 0.12 |
| vggt_s4/mono_depth_focal / rain | 1186 | 100% | 11% | 26% | 45% | 67% | 2.31 | -0.58 | 0.12 |
| vggt_shuf/mono_depth_focal / day_clear | 5403 | 100% | 11% | 24% | 42% | 63% | 2.61 | -0.75 | 0.09 |
| vggt_shuf/mono_depth_focal / night | 451 | 100% | 8% | 19% | 47% | 69% | 2.11 | +1.15 | 0.11 |
| vggt_shuf/mono_depth_focal / rain | 1186 | 100% | 12% | 24% | 43% | 62% | 2.52 | -1.25 | 0.11 |

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / boston-seaport | 4093 | 100% | 11% | 21% | 38% | 59% | 2.97 | -1.79 | 0.10 |
| vggt_n1/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 6% | 17% | 47% | 68% | 2.32 | +1.22 | 0.11 |
| vggt_n1/mono_depth_focal / singapore-onenorth | 1564 | 100% | 10% | 24% | 42% | 65% | 2.55 | -0.65 | 0.06 |
| vggt_n1/mono_depth_focal / singapore-queenstown | 932 | 100% | 7% | 12% | 29% | 54% | 3.58 | +0.27 | 0.10 |
| vggt_n2/mono_depth_focal / boston-seaport | 4093 | 100% | 11% | 22% | 38% | 60% | 3.01 | -1.79 | 0.10 |
| vggt_n2/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 5% | 19% | 46% | 68% | 2.22 | +1.13 | 0.11 |
| vggt_n2/mono_depth_focal / singapore-onenorth | 1564 | 100% | 12% | 25% | 44% | 65% | 2.50 | -0.70 | 0.06 |
| vggt_n2/mono_depth_focal / singapore-queenstown | 932 | 100% | 7% | 15% | 33% | 54% | 3.50 | +0.29 | 0.10 |
| vggt_n4/mono_depth_focal / boston-seaport | 4093 | 100% | 12% | 24% | 40% | 62% | 2.76 | -1.50 | 0.10 |
| vggt_n4/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 7% | 17% | 47% | 69% | 2.13 | +1.12 | 0.11 |
| vggt_n4/mono_depth_focal / singapore-onenorth | 1564 | 100% | 12% | 25% | 45% | 65% | 2.35 | -0.66 | 0.06 |
| vggt_n4/mono_depth_focal / singapore-queenstown | 932 | 100% | 7% | 17% | 36% | 55% | 3.45 | +0.25 | 0.10 |
| vggt_n8/mono_depth_focal / boston-seaport | 4093 | 100% | 12% | 25% | 42% | 64% | 2.52 | -1.13 | 0.10 |
| vggt_n8/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 8% | 19% | 46% | 69% | 2.11 | +1.16 | 0.11 |
| vggt_n8/mono_depth_focal / singapore-onenorth | 1564 | 100% | 12% | 26% | 46% | 67% | 2.31 | -0.55 | 0.06 |
| vggt_n8/mono_depth_focal / singapore-queenstown | 932 | 100% | 7% | 16% | 36% | 55% | 3.30 | +0.20 | 0.10 |
| vggt_s2/mono_depth_focal / boston-seaport | 4093 | 100% | 13% | 26% | 45% | 65% | 2.39 | -0.74 | 0.11 |
| vggt_s2/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 8% | 19% | 48% | 69% | 2.10 | +1.21 | 0.12 |
| vggt_s2/mono_depth_focal / singapore-onenorth | 1564 | 100% | 13% | 26% | 46% | 67% | 2.33 | -0.41 | 0.06 |
| vggt_s2/mono_depth_focal / singapore-queenstown | 932 | 100% | 6% | 14% | 33% | 54% | 3.43 | +0.55 | 0.10 |
| vggt_s4/mono_depth_focal / boston-seaport | 4093 | 100% | 13% | 26% | 45% | 66% | 2.35 | -0.36 | 0.11 |
| vggt_s4/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 8% | 20% | 47% | 66% | 2.18 | +1.20 | 0.12 |
| vggt_s4/mono_depth_focal / singapore-onenorth | 1564 | 100% | 13% | 27% | 46% | 67% | 2.23 | -0.27 | 0.06 |
| vggt_s4/mono_depth_focal / singapore-queenstown | 932 | 100% | 7% | 13% | 32% | 54% | 3.56 | +0.78 | 0.10 |
| vggt_shuf/mono_depth_focal / boston-seaport | 4093 | 100% | 12% | 25% | 42% | 64% | 2.54 | -1.13 | 0.10 |
| vggt_shuf/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 8% | 19% | 47% | 69% | 2.11 | +1.15 | 0.11 |
| vggt_shuf/mono_depth_focal / singapore-onenorth | 1564 | 100% | 12% | 26% | 46% | 67% | 2.30 | -0.56 | 0.06 |
| vggt_shuf/mono_depth_focal / singapore-queenstown | 932 | 100% | 7% | 17% | 35% | 55% | 3.30 | +0.21 | 0.10 |

## `surface_q`

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / car | 5207 | 100% | 6% | 15% | 30% | 51% | 3.92 | -2.78 | 0.11 |
| vggt_n1/mono_depth_focal / pedestrian | 1833 | 100% | 12% | 22% | 41% | 65% | 2.67 | -1.60 | 0.04 |
| vggt_n2/mono_depth_focal / car | 5207 | 100% | 6% | 14% | 30% | 50% | 3.97 | -2.73 | 0.11 |
| vggt_n2/mono_depth_focal / pedestrian | 1833 | 100% | 12% | 23% | 40% | 64% | 2.64 | -1.71 | 0.04 |
| vggt_n4/mono_depth_focal / car | 5207 | 100% | 6% | 14% | 31% | 53% | 3.72 | -2.51 | 0.11 |
| vggt_n4/mono_depth_focal / pedestrian | 1833 | 100% | 13% | 24% | 43% | 65% | 2.43 | -1.59 | 0.04 |
| vggt_n8/mono_depth_focal / car | 5207 | 100% | 6% | 16% | 33% | 55% | 3.51 | -2.22 | 0.12 |
| vggt_n8/mono_depth_focal / pedestrian | 1833 | 100% | 13% | 25% | 44% | 66% | 2.37 | -1.46 | 0.04 |
| vggt_s2/mono_depth_focal / car | 5207 | 100% | 7% | 16% | 35% | 57% | 3.32 | -1.93 | 0.12 |
| vggt_s2/mono_depth_focal / pedestrian | 1833 | 100% | 14% | 27% | 45% | 68% | 2.29 | -1.27 | 0.04 |
| vggt_s4/mono_depth_focal / car | 5207 | 100% | 7% | 18% | 37% | 58% | 3.15 | -1.69 | 0.12 |
| vggt_s4/mono_depth_focal / pedestrian | 1833 | 100% | 13% | 27% | 46% | 70% | 2.23 | -1.08 | 0.05 |
| vggt_shuf/mono_depth_focal / car | 5207 | 100% | 6% | 15% | 33% | 55% | 3.50 | -2.22 | 0.12 |
| vggt_shuf/mono_depth_focal / pedestrian | 1833 | 100% | 13% | 25% | 44% | 66% | 2.38 | -1.47 | 0.04 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| vggt_n1/mono_depth_focal / car | 15% [12%, 17%] | 30% [27%, 34%] | 51% [47%, 55%] | 3.92 [3.50, 4.28] |
| vggt_n1/mono_depth_focal / pedestrian | 22% [18%, 26%] | 41% [35%, 47%] | 65% [60%, 70%] | 2.67 [2.21, 3.05] |
| vggt_n2/mono_depth_focal / car | 14% [12%, 17%] | 30% [27%, 34%] | 50% [47%, 54%] | 3.97 [3.54, 4.37] |
| vggt_n2/mono_depth_focal / pedestrian | 23% [19%, 26%] | 40% [35%, 46%] | 64% [60%, 69%] | 2.64 [2.23, 3.03] |
| vggt_n4/mono_depth_focal / car | 14% [12%, 17%] | 31% [28%, 35%] | 53% [49%, 56%] | 3.72 [3.38, 4.07] |
| vggt_n4/mono_depth_focal / pedestrian | 24% [20%, 28%] | 43% [37%, 48%] | 65% [60%, 70%] | 2.43 [2.09, 2.88] |
| vggt_n8/mono_depth_focal / car | 16% [13%, 18%] | 33% [30%, 37%] | 55% [52%, 58%] | 3.51 [3.19, 3.85] |
| vggt_n8/mono_depth_focal / pedestrian | 25% [21%, 30%] | 44% [37%, 50%] | 66% [61%, 71%] | 2.37 [2.05, 2.86] |
| vggt_s2/mono_depth_focal / car | 16% [14%, 19%] | 35% [31%, 38%] | 57% [53%, 60%] | 3.32 [3.00, 3.65] |
| vggt_s2/mono_depth_focal / pedestrian | 27% [22%, 31%] | 45% [39%, 50%] | 68% [63%, 72%] | 2.29 [1.98, 2.75] |
| vggt_s4/mono_depth_focal / car | 18% [15%, 20%] | 37% [33%, 40%] | 58% [55%, 62%] | 3.15 [2.79, 3.47] |
| vggt_s4/mono_depth_focal / pedestrian | 27% [22%, 31%] | 46% [40%, 51%] | 70% [65%, 74%] | 2.23 [1.93, 2.60] |
| vggt_shuf/mono_depth_focal / car | 15% [13%, 18%] | 33% [30%, 37%] | 55% [52%, 58%] | 3.50 [3.20, 3.86] |
| vggt_shuf/mono_depth_focal / pedestrian | 25% [21%, 30%] | 44% [38%, 50%] | 66% [61%, 71%] | 2.38 [2.03, 2.86] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / 0–10 | 242 | 100% | 20% | 59% | 84% | 93% | 0.87 | +0.15 | 0.10 |
| vggt_n1/mono_depth_focal / 10–20 | 1433 | 100% | 17% | 36% | 73% | 89% | 1.35 | -0.68 | 0.10 |
| vggt_n1/mono_depth_focal / 20–30 | 1964 | 100% | 7% | 15% | 32% | 65% | 3.04 | -2.15 | 0.09 |
| vggt_n1/mono_depth_focal / 30–50 | 3401 | 100% | 3% | 6% | 13% | 31% | 6.00 | -5.41 | 0.08 |
| vggt_n2/mono_depth_focal / 0–10 | 242 | 100% | 20% | 61% | 85% | 93% | 0.88 | +0.18 | 0.10 |
| vggt_n2/mono_depth_focal / 10–20 | 1433 | 100% | 16% | 35% | 73% | 89% | 1.37 | -0.77 | 0.10 |
| vggt_n2/mono_depth_focal / 20–30 | 1964 | 100% | 7% | 15% | 31% | 65% | 3.10 | -2.16 | 0.09 |
| vggt_n2/mono_depth_focal / 30–50 | 3401 | 100% | 3% | 7% | 13% | 30% | 6.06 | -5.41 | 0.08 |
| vggt_n4/mono_depth_focal / 0–10 | 242 | 100% | 20% | 62% | 84% | 93% | 0.87 | +0.17 | 0.10 |
| vggt_n4/mono_depth_focal / 10–20 | 1433 | 100% | 17% | 35% | 73% | 89% | 1.35 | -0.76 | 0.10 |
| vggt_n4/mono_depth_focal / 20–30 | 1964 | 100% | 7% | 16% | 34% | 66% | 2.93 | -2.00 | 0.09 |
| vggt_n4/mono_depth_focal / 30–50 | 3401 | 100% | 3% | 7% | 14% | 33% | 5.73 | -4.87 | 0.08 |
| vggt_n8/mono_depth_focal / 0–10 | 242 | 100% | 21% | 63% | 85% | 94% | 0.88 | +0.11 | 0.10 |
| vggt_n8/mono_depth_focal / 10–20 | 1433 | 100% | 18% | 36% | 74% | 88% | 1.33 | -0.74 | 0.10 |
| vggt_n8/mono_depth_focal / 20–30 | 1964 | 100% | 7% | 16% | 36% | 67% | 2.85 | -1.77 | 0.09 |
| vggt_n8/mono_depth_focal / 30–50 | 3401 | 100% | 3% | 8% | 16% | 37% | 5.37 | -4.32 | 0.08 |
| vggt_s2/mono_depth_focal / 0–10 | 242 | 100% | 21% | 62% | 84% | 95% | 0.89 | +0.14 | 0.10 |
| vggt_s2/mono_depth_focal / 10–20 | 1433 | 100% | 17% | 36% | 74% | 89% | 1.34 | -0.73 | 0.10 |
| vggt_s2/mono_depth_focal / 20–30 | 1964 | 100% | 8% | 18% | 37% | 68% | 2.72 | -1.51 | 0.09 |
| vggt_s2/mono_depth_focal / 30–50 | 3401 | 100% | 5% | 9% | 19% | 40% | 5.05 | -3.83 | 0.08 |
| vggt_s4/mono_depth_focal / 0–10 | 242 | 100% | 19% | 59% | 85% | 95% | 0.90 | +0.03 | 0.10 |
| vggt_s4/mono_depth_focal / 10–20 | 1433 | 100% | 17% | 37% | 73% | 88% | 1.34 | -0.70 | 0.10 |
| vggt_s4/mono_depth_focal / 20–30 | 1964 | 100% | 9% | 20% | 39% | 68% | 2.62 | -1.30 | 0.09 |
| vggt_s4/mono_depth_focal / 30–50 | 3401 | 100% | 4% | 10% | 21% | 43% | 4.77 | -3.29 | 0.09 |
| vggt_shuf/mono_depth_focal / 0–10 | 242 | 100% | 21% | 63% | 85% | 94% | 0.88 | +0.10 | 0.10 |
| vggt_shuf/mono_depth_focal / 10–20 | 1433 | 100% | 18% | 36% | 74% | 88% | 1.34 | -0.73 | 0.10 |
| vggt_shuf/mono_depth_focal / 20–30 | 1964 | 100% | 7% | 16% | 36% | 67% | 2.85 | -1.77 | 0.09 |
| vggt_shuf/mono_depth_focal / 30–50 | 3401 | 100% | 3% | 8% | 16% | 37% | 5.37 | -4.31 | 0.08 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / 0–40% | 1107 | 100% | 3% | 8% | 15% | 30% | 6.48 | -5.91 | 0.09 |
| vggt_n1/mono_depth_focal / 40–60% | 802 | 100% | 6% | 11% | 21% | 41% | 4.89 | -4.55 | 0.10 |
| vggt_n1/mono_depth_focal / 60–80% | 1039 | 100% | 8% | 17% | 33% | 55% | 3.46 | -2.92 | 0.09 |
| vggt_n1/mono_depth_focal / 80–100% | 4092 | 100% | 9% | 20% | 40% | 63% | 2.74 | -1.54 | 0.08 |
| vggt_n2/mono_depth_focal / 0–40% | 1107 | 100% | 3% | 8% | 16% | 31% | 6.47 | -5.86 | 0.09 |
| vggt_n2/mono_depth_focal / 40–60% | 802 | 100% | 5% | 11% | 21% | 41% | 5.04 | -4.59 | 0.10 |
| vggt_n2/mono_depth_focal / 60–80% | 1039 | 100% | 9% | 17% | 33% | 55% | 3.48 | -2.95 | 0.09 |
| vggt_n2/mono_depth_focal / 80–100% | 4092 | 100% | 9% | 20% | 40% | 63% | 2.70 | -1.59 | 0.08 |
| vggt_n4/mono_depth_focal / 0–40% | 1107 | 100% | 3% | 7% | 16% | 32% | 6.11 | -5.59 | 0.09 |
| vggt_n4/mono_depth_focal / 40–60% | 802 | 100% | 5% | 10% | 21% | 41% | 4.82 | -4.44 | 0.10 |
| vggt_n4/mono_depth_focal / 60–80% | 1039 | 100% | 8% | 17% | 34% | 57% | 3.23 | -2.68 | 0.09 |
| vggt_n4/mono_depth_focal / 80–100% | 4092 | 100% | 9% | 21% | 42% | 65% | 2.56 | -1.45 | 0.08 |
| vggt_n8/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 8% | 17% | 33% | 5.85 | -5.23 | 0.09 |
| vggt_n8/mono_depth_focal / 40–60% | 802 | 100% | 5% | 11% | 23% | 44% | 4.60 | -4.12 | 0.10 |
| vggt_n8/mono_depth_focal / 60–80% | 1039 | 100% | 8% | 19% | 36% | 61% | 3.10 | -2.42 | 0.09 |
| vggt_n8/mono_depth_focal / 80–100% | 4092 | 100% | 10% | 22% | 44% | 67% | 2.43 | -1.27 | 0.08 |
| vggt_s2/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 8% | 18% | 35% | 5.67 | -5.05 | 0.09 |
| vggt_s2/mono_depth_focal / 40–60% | 802 | 100% | 4% | 12% | 24% | 46% | 4.31 | -3.80 | 0.11 |
| vggt_s2/mono_depth_focal / 60–80% | 1039 | 100% | 9% | 20% | 38% | 62% | 2.99 | -2.08 | 0.09 |
| vggt_s2/mono_depth_focal / 80–100% | 4092 | 100% | 11% | 23% | 45% | 68% | 2.30 | -1.05 | 0.08 |
| vggt_s4/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 10% | 19% | 35% | 5.45 | -4.92 | 0.09 |
| vggt_s4/mono_depth_focal / 40–60% | 802 | 100% | 5% | 14% | 26% | 50% | 3.99 | -3.20 | 0.11 |
| vggt_s4/mono_depth_focal / 60–80% | 1039 | 100% | 9% | 21% | 41% | 65% | 2.71 | -1.80 | 0.10 |
| vggt_s4/mono_depth_focal / 80–100% | 4092 | 100% | 10% | 24% | 47% | 69% | 2.20 | -0.85 | 0.08 |
| vggt_shuf/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 8% | 17% | 33% | 5.86 | -5.25 | 0.09 |
| vggt_shuf/mono_depth_focal / 40–60% | 802 | 100% | 5% | 11% | 23% | 44% | 4.59 | -4.13 | 0.10 |
| vggt_shuf/mono_depth_focal / 60–80% | 1039 | 100% | 9% | 19% | 36% | 61% | 3.11 | -2.42 | 0.09 |
| vggt_shuf/mono_depth_focal / 80–100% | 4092 | 100% | 10% | 22% | 44% | 67% | 2.43 | -1.28 | 0.08 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / car, static | 3162 | 100% | 5% | 13% | 28% | 50% | 4.03 | -3.72 | 0.13 |
| vggt_n1/mono_depth_focal / car, moving | 2032 | 100% | 8% | 18% | 34% | 53% | 3.68 | -1.19 | 0.10 |
| vggt_n1/mono_depth_focal / pedestrian, static | 679 | 100% | 15% | 28% | 45% | 71% | 2.38 | -1.41 | 0.04 |
| vggt_n1/mono_depth_focal / pedestrian, moving | 1153 | 100% | 10% | 19% | 39% | 61% | 2.87 | -1.74 | 0.05 |
| vggt_n2/mono_depth_focal / car, static | 3162 | 100% | 5% | 13% | 29% | 50% | 4.03 | -3.70 | 0.13 |
| vggt_n2/mono_depth_focal / car, moving | 2032 | 100% | 7% | 16% | 32% | 51% | 3.83 | -1.29 | 0.10 |
| vggt_n2/mono_depth_focal / pedestrian, static | 679 | 100% | 15% | 27% | 44% | 70% | 2.32 | -1.63 | 0.04 |
| vggt_n2/mono_depth_focal / pedestrian, moving | 1153 | 100% | 11% | 20% | 38% | 61% | 2.89 | -1.77 | 0.05 |
| vggt_n4/mono_depth_focal / car, static | 3162 | 100% | 5% | 13% | 31% | 53% | 3.66 | -3.38 | 0.13 |
| vggt_n4/mono_depth_focal / car, moving | 2032 | 100% | 7% | 16% | 32% | 52% | 3.78 | -1.14 | 0.10 |
| vggt_n4/mono_depth_focal / pedestrian, static | 679 | 100% | 16% | 29% | 46% | 70% | 2.23 | -1.59 | 0.04 |
| vggt_n4/mono_depth_focal / pedestrian, moving | 1153 | 100% | 11% | 21% | 41% | 63% | 2.56 | -1.60 | 0.05 |
| vggt_n8/mono_depth_focal / car, static | 3162 | 100% | 6% | 15% | 34% | 57% | 3.34 | -3.05 | 0.13 |
| vggt_n8/mono_depth_focal / car, moving | 2032 | 100% | 7% | 17% | 32% | 52% | 3.80 | -0.97 | 0.10 |
| vggt_n8/mono_depth_focal / pedestrian, static | 679 | 100% | 18% | 29% | 48% | 72% | 2.15 | -1.47 | 0.04 |
| vggt_n8/mono_depth_focal / pedestrian, moving | 1153 | 100% | 11% | 23% | 41% | 63% | 2.62 | -1.45 | 0.05 |
| vggt_s2/mono_depth_focal / car, static | 3162 | 100% | 6% | 16% | 37% | 60% | 3.10 | -2.66 | 0.13 |
| vggt_s2/mono_depth_focal / car, moving | 2032 | 100% | 7% | 16% | 32% | 52% | 3.77 | -0.77 | 0.11 |
| vggt_s2/mono_depth_focal / pedestrian, static | 679 | 100% | 18% | 30% | 47% | 73% | 2.16 | -1.40 | 0.04 |
| vggt_s2/mono_depth_focal / pedestrian, moving | 1153 | 100% | 12% | 25% | 43% | 65% | 2.51 | -1.19 | 0.05 |
| vggt_s4/mono_depth_focal / car, static | 3162 | 100% | 7% | 18% | 39% | 62% | 2.82 | -2.33 | 0.13 |
| vggt_s4/mono_depth_focal / car, moving | 2032 | 100% | 7% | 17% | 33% | 52% | 3.71 | -0.43 | 0.11 |
| vggt_s4/mono_depth_focal / pedestrian, static | 679 | 100% | 17% | 31% | 49% | 75% | 2.02 | -1.22 | 0.04 |
| vggt_s4/mono_depth_focal / pedestrian, moving | 1153 | 100% | 11% | 24% | 44% | 66% | 2.39 | -0.98 | 0.05 |
| vggt_shuf/mono_depth_focal / car, static | 3162 | 100% | 6% | 15% | 34% | 57% | 3.34 | -3.02 | 0.13 |
| vggt_shuf/mono_depth_focal / car, moving | 2032 | 100% | 7% | 16% | 32% | 52% | 3.83 | -0.97 | 0.10 |
| vggt_shuf/mono_depth_focal / pedestrian, static | 679 | 100% | 18% | 29% | 48% | 72% | 2.15 | -1.47 | 0.04 |
| vggt_shuf/mono_depth_focal / pedestrian, moving | 1153 | 100% | 11% | 23% | 41% | 63% | 2.62 | -1.46 | 0.05 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 8% | 19% | 40% | 60% | 2.96 | -1.96 | 0.09 |
| vggt_n1/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 10% | 20% | 38% | 57% | 3.24 | -2.05 | 0.08 |
| vggt_n1/mono_depth_focal / 5 m/s and more | 4067 | 100% | 7% | 14% | 29% | 52% | 3.82 | -2.78 | 0.08 |
| vggt_n2/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 7% | 18% | 41% | 59% | 2.98 | -1.95 | 0.09 |
| vggt_n2/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 10% | 20% | 37% | 56% | 3.11 | -2.05 | 0.08 |
| vggt_n2/mono_depth_focal / 5 m/s and more | 4067 | 100% | 6% | 14% | 29% | 52% | 3.86 | -2.76 | 0.09 |
| vggt_n4/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 7% | 17% | 41% | 59% | 2.90 | -1.94 | 0.09 |
| vggt_n4/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 10% | 21% | 38% | 58% | 2.98 | -1.88 | 0.08 |
| vggt_n4/mono_depth_focal / 5 m/s and more | 4067 | 100% | 6% | 15% | 31% | 54% | 3.60 | -2.46 | 0.09 |
| vggt_n8/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 8% | 19% | 41% | 61% | 2.79 | -1.92 | 0.09 |
| vggt_n8/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 11% | 21% | 39% | 59% | 3.02 | -1.84 | 0.08 |
| vggt_n8/mono_depth_focal / 5 m/s and more | 4067 | 100% | 7% | 16% | 33% | 57% | 3.39 | -2.15 | 0.09 |
| vggt_s2/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 7% | 19% | 42% | 61% | 2.71 | -1.93 | 0.09 |
| vggt_s2/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 11% | 21% | 40% | 60% | 2.87 | -1.68 | 0.09 |
| vggt_s2/mono_depth_focal / 5 m/s and more | 4067 | 100% | 8% | 18% | 35% | 59% | 3.15 | -1.77 | 0.09 |
| vggt_s4/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 7% | 19% | 41% | 60% | 2.75 | -1.95 | 0.09 |
| vggt_s4/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 11% | 22% | 41% | 62% | 2.70 | -1.54 | 0.09 |
| vggt_s4/mono_depth_focal / 5 m/s and more | 4067 | 100% | 8% | 19% | 38% | 61% | 2.92 | -1.43 | 0.09 |
| vggt_shuf/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 8% | 19% | 42% | 60% | 2.80 | -1.92 | 0.09 |
| vggt_shuf/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 11% | 22% | 39% | 59% | 3.00 | -1.83 | 0.08 |
| vggt_shuf/mono_depth_focal / 5 m/s and more | 4067 | 100% | 7% | 16% | 33% | 57% | 3.37 | -2.15 | 0.09 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / none | 717 | 100% | 5% | 13% | 26% | 47% | 4.26 | -3.94 | 0.15 |
| vggt_n1/mono_depth_focal / up to 2% | 2801 | 100% | 7% | 15% | 30% | 54% | 3.60 | -2.67 | 0.08 |
| vggt_n1/mono_depth_focal / over 2% | 3522 | 100% | 9% | 19% | 37% | 56% | 3.33 | -1.96 | 0.09 |
| vggt_n2/mono_depth_focal / none | 717 | 100% | 5% | 13% | 27% | 49% | 4.15 | -3.82 | 0.15 |
| vggt_n2/mono_depth_focal / up to 2% | 2801 | 100% | 7% | 15% | 30% | 53% | 3.67 | -2.57 | 0.08 |
| vggt_n2/mono_depth_focal / over 2% | 3522 | 100% | 8% | 18% | 36% | 56% | 3.33 | -2.07 | 0.09 |
| vggt_n4/mono_depth_focal / none | 717 | 100% | 6% | 14% | 28% | 50% | 4.01 | -3.66 | 0.15 |
| vggt_n4/mono_depth_focal / up to 2% | 2801 | 100% | 7% | 16% | 33% | 56% | 3.35 | -2.29 | 0.08 |
| vggt_n4/mono_depth_focal / over 2% | 3522 | 100% | 8% | 18% | 37% | 57% | 3.26 | -1.92 | 0.09 |
| vggt_n8/mono_depth_focal / none | 717 | 100% | 7% | 15% | 30% | 53% | 3.79 | -3.67 | 0.15 |
| vggt_n8/mono_depth_focal / up to 2% | 2801 | 100% | 8% | 17% | 35% | 59% | 3.10 | -1.98 | 0.08 |
| vggt_n8/mono_depth_focal / over 2% | 3522 | 100% | 8% | 20% | 38% | 58% | 3.12 | -1.77 | 0.09 |
| vggt_s2/mono_depth_focal / none | 717 | 100% | 7% | 16% | 31% | 55% | 3.56 | -3.36 | 0.15 |
| vggt_s2/mono_depth_focal / up to 2% | 2801 | 100% | 9% | 19% | 38% | 61% | 2.94 | -1.66 | 0.08 |
| vggt_s2/mono_depth_focal / over 2% | 3522 | 100% | 9% | 20% | 38% | 60% | 2.98 | -1.65 | 0.09 |
| vggt_s4/mono_depth_focal / none | 717 | 100% | 8% | 19% | 34% | 57% | 3.31 | -2.96 | 0.15 |
| vggt_s4/mono_depth_focal / up to 2% | 2801 | 100% | 9% | 19% | 39% | 63% | 2.73 | -1.40 | 0.08 |
| vggt_s4/mono_depth_focal / over 2% | 3522 | 100% | 9% | 20% | 40% | 61% | 2.84 | -1.46 | 0.09 |
| vggt_shuf/mono_depth_focal / none | 717 | 100% | 7% | 15% | 30% | 53% | 3.79 | -3.67 | 0.15 |
| vggt_shuf/mono_depth_focal / up to 2% | 2801 | 100% | 8% | 17% | 35% | 59% | 3.09 | -1.97 | 0.08 |
| vggt_shuf/mono_depth_focal / over 2% | 3522 | 100% | 9% | 20% | 38% | 58% | 3.12 | -1.77 | 0.09 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / day | 6589 | 100% | 7% | 15% | 32% | 53% | 3.66 | -2.67 | 0.08 |
| vggt_n1/mono_depth_focal / night | 451 | 100% | 20% | 35% | 55% | 69% | 1.59 | -0.53 | 0.10 |
| vggt_n2/mono_depth_focal / day | 6589 | 100% | 7% | 15% | 31% | 53% | 3.67 | -2.64 | 0.08 |
| vggt_n2/mono_depth_focal / night | 451 | 100% | 18% | 33% | 54% | 68% | 1.70 | -0.75 | 0.10 |
| vggt_n4/mono_depth_focal / day | 6589 | 100% | 7% | 16% | 33% | 55% | 3.47 | -2.38 | 0.09 |
| vggt_n4/mono_depth_focal / night | 451 | 100% | 16% | 32% | 53% | 70% | 1.76 | -0.83 | 0.10 |
| vggt_n8/mono_depth_focal / day | 6589 | 100% | 8% | 17% | 35% | 57% | 3.30 | -2.16 | 0.09 |
| vggt_n8/mono_depth_focal / night | 451 | 100% | 15% | 33% | 55% | 69% | 1.67 | -0.78 | 0.10 |
| vggt_s2/mono_depth_focal / day | 6589 | 100% | 8% | 18% | 36% | 59% | 3.11 | -1.90 | 0.09 |
| vggt_s2/mono_depth_focal / night | 451 | 100% | 16% | 33% | 55% | 70% | 1.65 | -0.72 | 0.10 |
| vggt_s4/mono_depth_focal / day | 6589 | 100% | 8% | 19% | 38% | 61% | 2.93 | -1.66 | 0.09 |
| vggt_s4/mono_depth_focal / night | 451 | 100% | 14% | 33% | 54% | 69% | 1.74 | -0.74 | 0.10 |
| vggt_shuf/mono_depth_focal / day | 6589 | 100% | 8% | 17% | 35% | 57% | 3.30 | -2.15 | 0.09 |
| vggt_shuf/mono_depth_focal / night | 451 | 100% | 16% | 33% | 55% | 69% | 1.66 | -0.81 | 0.10 |

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / day_clear | 5403 | 100% | 7% | 16% | 33% | 55% | 3.51 | -2.45 | 0.08 |
| vggt_n1/mono_depth_focal / night | 451 | 100% | 20% | 35% | 55% | 69% | 1.59 | -0.53 | 0.10 |
| vggt_n1/mono_depth_focal / rain | 1186 | 100% | 4% | 11% | 26% | 47% | 4.35 | -3.68 | 0.10 |
| vggt_n2/mono_depth_focal / day_clear | 5403 | 100% | 7% | 16% | 33% | 54% | 3.52 | -2.46 | 0.08 |
| vggt_n2/mono_depth_focal / night | 451 | 100% | 18% | 33% | 54% | 68% | 1.70 | -0.75 | 0.10 |
| vggt_n2/mono_depth_focal / rain | 1186 | 100% | 4% | 11% | 26% | 46% | 4.37 | -3.64 | 0.10 |
| vggt_n4/mono_depth_focal / day_clear | 5403 | 100% | 8% | 17% | 34% | 56% | 3.36 | -2.20 | 0.08 |
| vggt_n4/mono_depth_focal / night | 451 | 100% | 16% | 32% | 53% | 70% | 1.76 | -0.83 | 0.10 |
| vggt_n4/mono_depth_focal / rain | 1186 | 100% | 4% | 12% | 28% | 50% | 4.03 | -3.32 | 0.10 |
| vggt_n8/mono_depth_focal / day_clear | 5403 | 100% | 8% | 18% | 35% | 58% | 3.20 | -1.98 | 0.08 |
| vggt_n8/mono_depth_focal / night | 451 | 100% | 15% | 33% | 55% | 69% | 1.67 | -0.78 | 0.10 |
| vggt_n8/mono_depth_focal / rain | 1186 | 100% | 6% | 14% | 31% | 53% | 3.71 | -2.87 | 0.10 |
| vggt_s2/mono_depth_focal / day_clear | 5403 | 100% | 9% | 18% | 37% | 60% | 3.06 | -1.77 | 0.08 |
| vggt_s2/mono_depth_focal / night | 451 | 100% | 16% | 33% | 55% | 70% | 1.65 | -0.72 | 0.10 |
| vggt_s2/mono_depth_focal / rain | 1186 | 100% | 6% | 16% | 34% | 56% | 3.33 | -2.50 | 0.11 |
| vggt_s4/mono_depth_focal / day_clear | 5403 | 100% | 8% | 19% | 38% | 61% | 2.91 | -1.53 | 0.08 |
| vggt_s4/mono_depth_focal / night | 451 | 100% | 14% | 33% | 54% | 69% | 1.74 | -0.74 | 0.10 |
| vggt_s4/mono_depth_focal / rain | 1186 | 100% | 7% | 18% | 36% | 60% | 3.04 | -2.13 | 0.11 |
| vggt_shuf/mono_depth_focal / day_clear | 5403 | 100% | 8% | 18% | 35% | 58% | 3.21 | -1.98 | 0.08 |
| vggt_shuf/mono_depth_focal / night | 451 | 100% | 16% | 33% | 55% | 69% | 1.66 | -0.81 | 0.10 |
| vggt_shuf/mono_depth_focal / rain | 1186 | 100% | 6% | 14% | 31% | 53% | 3.73 | -2.86 | 0.10 |

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth_focal / boston-seaport | 4093 | 100% | 5% | 12% | 28% | 50% | 3.98 | -3.33 | 0.10 |
| vggt_n1/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 20% | 35% | 55% | 69% | 1.59 | -0.53 | 0.10 |
| vggt_n1/mono_depth_focal / singapore-onenorth | 1564 | 100% | 12% | 24% | 41% | 63% | 2.72 | -1.52 | 0.06 |
| vggt_n1/mono_depth_focal / singapore-queenstown | 932 | 100% | 8% | 17% | 33% | 52% | 3.89 | -0.93 | 0.09 |
| vggt_n2/mono_depth_focal / boston-seaport | 4093 | 100% | 4% | 11% | 28% | 50% | 4.03 | -3.32 | 0.10 |
| vggt_n2/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 18% | 33% | 54% | 68% | 1.70 | -0.75 | 0.10 |
| vggt_n2/mono_depth_focal / singapore-onenorth | 1564 | 100% | 12% | 24% | 40% | 62% | 2.72 | -1.57 | 0.06 |
| vggt_n2/mono_depth_focal / singapore-queenstown | 932 | 100% | 9% | 18% | 34% | 52% | 3.69 | -1.09 | 0.08 |
| vggt_n4/mono_depth_focal / boston-seaport | 4093 | 100% | 4% | 12% | 29% | 53% | 3.73 | -3.01 | 0.10 |
| vggt_n4/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 16% | 32% | 53% | 70% | 1.76 | -0.83 | 0.10 |
| vggt_n4/mono_depth_focal / singapore-onenorth | 1564 | 100% | 13% | 24% | 41% | 62% | 2.54 | -1.48 | 0.06 |
| vggt_n4/mono_depth_focal / singapore-queenstown | 932 | 100% | 8% | 20% | 35% | 54% | 3.65 | -1.15 | 0.09 |
| vggt_n8/mono_depth_focal / boston-seaport | 4093 | 100% | 5% | 14% | 32% | 56% | 3.49 | -2.68 | 0.10 |
| vggt_n8/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 15% | 33% | 55% | 69% | 1.67 | -0.78 | 0.10 |
| vggt_n8/mono_depth_focal / singapore-onenorth | 1564 | 100% | 13% | 24% | 42% | 63% | 2.56 | -1.33 | 0.06 |
| vggt_n8/mono_depth_focal / singapore-queenstown | 932 | 100% | 9% | 19% | 35% | 53% | 3.61 | -1.09 | 0.08 |
| vggt_s2/mono_depth_focal / boston-seaport | 4093 | 100% | 6% | 15% | 34% | 59% | 3.21 | -2.29 | 0.10 |
| vggt_s2/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 16% | 33% | 55% | 70% | 1.65 | -0.72 | 0.10 |
| vggt_s2/mono_depth_focal / singapore-onenorth | 1564 | 100% | 14% | 25% | 42% | 64% | 2.49 | -1.25 | 0.06 |
| vggt_s2/mono_depth_focal / singapore-queenstown | 932 | 100% | 8% | 18% | 35% | 52% | 3.75 | -0.90 | 0.09 |
| vggt_s4/mono_depth_focal / boston-seaport | 4093 | 100% | 6% | 16% | 37% | 61% | 2.99 | -1.93 | 0.10 |
| vggt_s4/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 14% | 33% | 54% | 69% | 1.74 | -0.74 | 0.10 |
| vggt_s4/mono_depth_focal / singapore-onenorth | 1564 | 100% | 14% | 26% | 44% | 65% | 2.43 | -1.08 | 0.06 |
| vggt_s4/mono_depth_focal / singapore-queenstown | 932 | 100% | 7% | 19% | 34% | 52% | 3.67 | -0.77 | 0.09 |
| vggt_shuf/mono_depth_focal / boston-seaport | 4093 | 100% | 5% | 14% | 32% | 56% | 3.48 | -2.67 | 0.10 |
| vggt_shuf/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 16% | 33% | 55% | 69% | 1.66 | -0.81 | 0.10 |
| vggt_shuf/mono_depth_focal / singapore-onenorth | 1564 | 100% | 13% | 24% | 42% | 63% | 2.57 | -1.33 | 0.06 |
| vggt_shuf/mono_depth_focal / singapore-queenstown | 932 | 100% | 9% | 19% | 35% | 53% | 3.63 | -1.11 | 0.08 |

