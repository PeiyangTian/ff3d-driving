Scale tier: **LiDAR-free**. Ego-pose-derived metadata: **odometry upper bound**.

Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; other class/key combinations in these scorer tables are supplemental.

# Localization, masks = oracle_gt, 2587 clips from 150 scenes

`lifted`: share of scored ground-truth objects with a matched 3D centre (within 4 m when masks come from the detector). R@t: share within t metres in the ground plane. Error statistics are over those objects only. Radial < 0 means nearer to the camera than the box centre.

## Surface median pushed along the ray by the class prior (`center_prior`)

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / car | 5207 | 100% | 7% | 18% | 36% | 56% | 3.31 | -2.41 | 0.17 |
| cut3r_n1/mono_depth_focal / pedestrian | 1833 | 100% | 12% | 24% | 43% | 62% | 2.63 | -0.38 | 0.05 |
| cut3r_n2/mono_depth_focal / car | 5207 | 100% | 7% | 18% | 34% | 53% | 3.60 | -2.95 | 0.17 |
| cut3r_n2/mono_depth_focal / pedestrian | 1833 | 100% | 10% | 23% | 43% | 62% | 2.62 | -0.70 | 0.05 |
| cut3r_n4/mono_depth_focal / car | 5207 | 100% | 7% | 17% | 33% | 52% | 3.77 | -3.24 | 0.17 |
| cut3r_n4/mono_depth_focal / pedestrian | 1833 | 100% | 12% | 23% | 43% | 63% | 2.54 | -0.90 | 0.05 |
| cut3r_n8/mono_depth_focal / car | 5207 | 100% | 7% | 17% | 33% | 51% | 3.89 | -3.45 | 0.17 |
| cut3r_n8/mono_depth_focal / pedestrian | 1833 | 100% | 12% | 24% | 43% | 63% | 2.55 | -0.99 | 0.05 |
| cut3r_s2/mono_depth_focal / car | 5207 | 100% | 6% | 17% | 33% | 51% | 3.89 | -3.44 | 0.17 |
| cut3r_s2/mono_depth_focal / pedestrian | 1833 | 100% | 13% | 24% | 44% | 63% | 2.47 | -1.08 | 0.05 |
| cut3r_s4/mono_depth_focal / car | 5207 | 100% | 6% | 17% | 33% | 51% | 3.83 | -3.43 | 0.17 |
| cut3r_s4/mono_depth_focal / pedestrian | 1833 | 100% | 12% | 24% | 42% | 63% | 2.61 | -1.01 | 0.05 |
| cut3r_shuf/mono_depth_focal / car | 5207 | 100% | 6% | 17% | 33% | 52% | 3.68 | -3.24 | 0.17 |
| cut3r_shuf/mono_depth_focal / pedestrian | 1833 | 100% | 11% | 24% | 44% | 64% | 2.52 | -0.83 | 0.05 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / car | 18% [16%, 21%] | 36% [33%, 39%] | 56% [53%, 60%] | 3.31 [2.93, 3.65] |
| cut3r_n1/mono_depth_focal / pedestrian | 24% [20%, 29%] | 43% [36%, 49%] | 62% [55%, 69%] | 2.63 [2.07, 3.41] |
| cut3r_n2/mono_depth_focal / car | 18% [16%, 20%] | 34% [31%, 37%] | 53% [50%, 57%] | 3.60 [3.20, 4.01] |
| cut3r_n2/mono_depth_focal / pedestrian | 23% [18%, 27%] | 43% [36%, 50%] | 62% [56%, 69%] | 2.62 [1.99, 3.38] |
| cut3r_n4/mono_depth_focal / car | 17% [15%, 19%] | 33% [30%, 37%] | 52% [49%, 55%] | 3.77 [3.34, 4.24] |
| cut3r_n4/mono_depth_focal / pedestrian | 23% [19%, 28%] | 43% [37%, 50%] | 63% [57%, 69%] | 2.54 [2.00, 3.16] |
| cut3r_n8/mono_depth_focal / car | 17% [15%, 20%] | 33% [29%, 36%] | 51% [48%, 54%] | 3.89 [3.44, 4.32] |
| cut3r_n8/mono_depth_focal / pedestrian | 24% [20%, 28%] | 43% [37%, 50%] | 63% [57%, 69%] | 2.55 [1.99, 3.24] |
| cut3r_s2/mono_depth_focal / car | 17% [15%, 20%] | 33% [29%, 36%] | 51% [48%, 55%] | 3.89 [3.41, 4.38] |
| cut3r_s2/mono_depth_focal / pedestrian | 24% [20%, 29%] | 44% [37%, 51%] | 63% [57%, 69%] | 2.47 [1.94, 3.18] |
| cut3r_s4/mono_depth_focal / car | 17% [15%, 20%] | 33% [30%, 37%] | 51% [48%, 55%] | 3.83 [3.41, 4.27] |
| cut3r_s4/mono_depth_focal / pedestrian | 24% [19%, 29%] | 42% [35%, 49%] | 63% [57%, 69%] | 2.61 [2.05, 3.27] |
| cut3r_shuf/mono_depth_focal / car | 17% [15%, 19%] | 33% [30%, 37%] | 52% [49%, 56%] | 3.68 [3.32, 4.11] |
| cut3r_shuf/mono_depth_focal / pedestrian | 24% [20%, 28%] | 44% [38%, 50%] | 64% [58%, 70%] | 2.52 [1.98, 3.14] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / 0–10 | 242 | 100% | 25% | 65% | 95% | 99% | 0.83 | +0.54 | 0.09 |
| cut3r_n1/mono_depth_focal / 10–20 | 1433 | 100% | 18% | 43% | 76% | 89% | 1.13 | -0.15 | 0.12 |
| cut3r_n1/mono_depth_focal / 20–30 | 1964 | 100% | 9% | 20% | 43% | 75% | 2.35 | -1.46 | 0.11 |
| cut3r_n1/mono_depth_focal / 30–50 | 3401 | 100% | 3% | 7% | 14% | 31% | 6.01 | -5.36 | 0.12 |
| cut3r_n2/mono_depth_focal / 0–10 | 242 | 100% | 28% | 60% | 91% | 100% | 0.80 | +0.59 | 0.10 |
| cut3r_n2/mono_depth_focal / 10–20 | 1433 | 100% | 17% | 45% | 76% | 90% | 1.10 | -0.13 | 0.12 |
| cut3r_n2/mono_depth_focal / 20–30 | 1964 | 100% | 9% | 20% | 43% | 76% | 2.37 | -1.59 | 0.11 |
| cut3r_n2/mono_depth_focal / 30–50 | 3401 | 100% | 2% | 5% | 12% | 26% | 6.58 | -6.11 | 0.11 |
| cut3r_n4/mono_depth_focal / 0–10 | 242 | 100% | 29% | 64% | 92% | 100% | 0.78 | +0.56 | 0.10 |
| cut3r_n4/mono_depth_focal / 10–20 | 1433 | 100% | 17% | 44% | 78% | 92% | 1.10 | -0.21 | 0.12 |
| cut3r_n4/mono_depth_focal / 20–30 | 1964 | 100% | 10% | 20% | 43% | 76% | 2.38 | -1.75 | 0.11 |
| cut3r_n4/mono_depth_focal / 30–50 | 3401 | 100% | 2% | 4% | 10% | 24% | 6.92 | -6.59 | 0.12 |
| cut3r_n8/mono_depth_focal / 0–10 | 242 | 100% | 29% | 66% | 93% | 100% | 0.75 | +0.61 | 0.10 |
| cut3r_n8/mono_depth_focal / 10–20 | 1433 | 100% | 18% | 45% | 79% | 92% | 1.09 | -0.26 | 0.12 |
| cut3r_n8/mono_depth_focal / 20–30 | 1964 | 100% | 9% | 20% | 41% | 76% | 2.41 | -1.83 | 0.11 |
| cut3r_n8/mono_depth_focal / 30–50 | 3401 | 100% | 1% | 4% | 9% | 22% | 7.08 | -6.86 | 0.11 |
| cut3r_s2/mono_depth_focal / 0–10 | 242 | 100% | 28% | 64% | 94% | 100% | 0.77 | +0.58 | 0.10 |
| cut3r_s2/mono_depth_focal / 10–20 | 1433 | 100% | 18% | 45% | 80% | 92% | 1.09 | -0.31 | 0.12 |
| cut3r_s2/mono_depth_focal / 20–30 | 1964 | 100% | 8% | 19% | 41% | 76% | 2.40 | -1.91 | 0.11 |
| cut3r_s2/mono_depth_focal / 30–50 | 3401 | 100% | 2% | 4% | 10% | 22% | 7.05 | -6.85 | 0.11 |
| cut3r_s4/mono_depth_focal / 0–10 | 242 | 100% | 27% | 64% | 92% | 100% | 0.78 | +0.63 | 0.10 |
| cut3r_s4/mono_depth_focal / 10–20 | 1433 | 100% | 18% | 46% | 79% | 91% | 1.07 | -0.25 | 0.12 |
| cut3r_s4/mono_depth_focal / 20–30 | 1964 | 100% | 8% | 19% | 41% | 76% | 2.43 | -1.91 | 0.11 |
| cut3r_s4/mono_depth_focal / 30–50 | 3401 | 100% | 2% | 4% | 10% | 23% | 6.88 | -6.67 | 0.11 |
| cut3r_shuf/mono_depth_focal / 0–10 | 242 | 100% | 29% | 65% | 93% | 100% | 0.78 | +0.49 | 0.10 |
| cut3r_shuf/mono_depth_focal / 10–20 | 1433 | 100% | 16% | 44% | 78% | 92% | 1.10 | -0.32 | 0.12 |
| cut3r_shuf/mono_depth_focal / 20–30 | 1964 | 100% | 10% | 19% | 42% | 76% | 2.42 | -1.78 | 0.11 |
| cut3r_shuf/mono_depth_focal / 30–50 | 3401 | 100% | 2% | 5% | 11% | 25% | 6.80 | -6.45 | 0.12 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / 0–40% | 1107 | 100% | 3% | 6% | 15% | 33% | 6.74 | -5.35 | 0.15 |
| cut3r_n1/mono_depth_focal / 40–60% | 802 | 100% | 4% | 11% | 23% | 42% | 5.10 | -3.61 | 0.20 |
| cut3r_n1/mono_depth_focal / 60–80% | 1039 | 100% | 9% | 20% | 37% | 58% | 3.11 | -1.80 | 0.18 |
| cut3r_n1/mono_depth_focal / 80–100% | 4092 | 100% | 10% | 25% | 46% | 68% | 2.28 | -1.27 | 0.09 |
| cut3r_n2/mono_depth_focal / 0–40% | 1107 | 100% | 3% | 6% | 15% | 30% | 7.09 | -5.95 | 0.15 |
| cut3r_n2/mono_depth_focal / 40–60% | 802 | 100% | 4% | 9% | 22% | 40% | 5.39 | -4.28 | 0.19 |
| cut3r_n2/mono_depth_focal / 60–80% | 1039 | 100% | 9% | 20% | 34% | 55% | 3.45 | -2.30 | 0.17 |
| cut3r_n2/mono_depth_focal / 80–100% | 4092 | 100% | 9% | 24% | 45% | 66% | 2.40 | -1.55 | 0.09 |
| cut3r_n4/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 6% | 15% | 31% | 7.17 | -6.27 | 0.15 |
| cut3r_n4/mono_depth_focal / 40–60% | 802 | 100% | 3% | 9% | 22% | 39% | 5.49 | -4.62 | 0.19 |
| cut3r_n4/mono_depth_focal / 60–80% | 1039 | 100% | 10% | 20% | 34% | 53% | 3.64 | -2.59 | 0.18 |
| cut3r_n4/mono_depth_focal / 80–100% | 4092 | 100% | 10% | 23% | 45% | 65% | 2.43 | -1.67 | 0.09 |
| cut3r_n8/mono_depth_focal / 0–40% | 1107 | 100% | 3% | 7% | 14% | 28% | 7.26 | -6.61 | 0.15 |
| cut3r_n8/mono_depth_focal / 40–60% | 802 | 100% | 4% | 10% | 22% | 38% | 5.45 | -4.62 | 0.19 |
| cut3r_n8/mono_depth_focal / 60–80% | 1039 | 100% | 9% | 21% | 35% | 54% | 3.58 | -2.68 | 0.18 |
| cut3r_n8/mono_depth_focal / 80–100% | 4092 | 100% | 10% | 24% | 44% | 64% | 2.49 | -1.81 | 0.09 |
| cut3r_s2/mono_depth_focal / 0–40% | 1107 | 100% | 3% | 6% | 15% | 30% | 7.19 | -6.43 | 0.15 |
| cut3r_s2/mono_depth_focal / 40–60% | 802 | 100% | 3% | 9% | 21% | 38% | 5.69 | -4.81 | 0.18 |
| cut3r_s2/mono_depth_focal / 60–80% | 1039 | 100% | 7% | 20% | 36% | 54% | 3.51 | -2.73 | 0.17 |
| cut3r_s2/mono_depth_focal / 80–100% | 4092 | 100% | 10% | 24% | 44% | 64% | 2.46 | -1.90 | 0.09 |
| cut3r_s4/mono_depth_focal / 0–40% | 1107 | 100% | 3% | 7% | 14% | 30% | 7.06 | -6.32 | 0.15 |
| cut3r_s4/mono_depth_focal / 40–60% | 802 | 100% | 2% | 9% | 21% | 37% | 5.66 | -4.75 | 0.18 |
| cut3r_s4/mono_depth_focal / 60–80% | 1039 | 100% | 9% | 20% | 35% | 54% | 3.50 | -2.66 | 0.17 |
| cut3r_s4/mono_depth_focal / 80–100% | 4092 | 100% | 10% | 24% | 44% | 64% | 2.47 | -1.91 | 0.09 |
| cut3r_shuf/mono_depth_focal / 0–40% | 1107 | 100% | 3% | 6% | 14% | 31% | 7.15 | -6.19 | 0.15 |
| cut3r_shuf/mono_depth_focal / 40–60% | 802 | 100% | 3% | 9% | 23% | 41% | 5.21 | -4.30 | 0.19 |
| cut3r_shuf/mono_depth_focal / 60–80% | 1039 | 100% | 9% | 20% | 35% | 54% | 3.45 | -2.53 | 0.18 |
| cut3r_shuf/mono_depth_focal / 80–100% | 4092 | 100% | 10% | 24% | 45% | 65% | 2.44 | -1.72 | 0.09 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / car, static | 3162 | 100% | 5% | 16% | 34% | 54% | 3.48 | -2.59 | 0.24 |
| cut3r_n1/mono_depth_focal / car, moving | 2032 | 100% | 10% | 21% | 38% | 59% | 2.98 | -2.04 | 0.11 |
| cut3r_n1/mono_depth_focal / pedestrian, static | 679 | 100% | 15% | 25% | 44% | 66% | 2.43 | -0.38 | 0.05 |
| cut3r_n1/mono_depth_focal / pedestrian, moving | 1153 | 100% | 11% | 23% | 42% | 60% | 2.81 | -0.37 | 0.06 |
| cut3r_n2/mono_depth_focal / car, static | 3162 | 100% | 5% | 16% | 33% | 52% | 3.80 | -3.10 | 0.23 |
| cut3r_n2/mono_depth_focal / car, moving | 2032 | 100% | 9% | 20% | 36% | 56% | 3.27 | -2.64 | 0.10 |
| cut3r_n2/mono_depth_focal / pedestrian, static | 679 | 100% | 14% | 25% | 46% | 65% | 2.43 | -0.55 | 0.05 |
| cut3r_n2/mono_depth_focal / pedestrian, moving | 1153 | 100% | 9% | 21% | 41% | 61% | 2.72 | -0.81 | 0.05 |
| cut3r_n4/mono_depth_focal / car, static | 3162 | 100% | 5% | 15% | 32% | 50% | 3.93 | -3.39 | 0.23 |
| cut3r_n4/mono_depth_focal / car, moving | 2032 | 100% | 9% | 19% | 36% | 54% | 3.43 | -3.01 | 0.10 |
| cut3r_n4/mono_depth_focal / pedestrian, static | 679 | 100% | 15% | 27% | 45% | 65% | 2.54 | -0.82 | 0.05 |
| cut3r_n4/mono_depth_focal / pedestrian, moving | 1153 | 100% | 10% | 22% | 42% | 62% | 2.54 | -0.98 | 0.05 |
| cut3r_n8/mono_depth_focal / car, static | 3162 | 100% | 5% | 16% | 32% | 49% | 4.07 | -3.61 | 0.23 |
| cut3r_n8/mono_depth_focal / car, moving | 2032 | 100% | 9% | 20% | 34% | 54% | 3.54 | -3.19 | 0.10 |
| cut3r_n8/mono_depth_focal / pedestrian, static | 679 | 100% | 14% | 26% | 44% | 66% | 2.59 | -0.94 | 0.05 |
| cut3r_n8/mono_depth_focal / pedestrian, moving | 1153 | 100% | 10% | 22% | 43% | 62% | 2.54 | -1.05 | 0.05 |
| cut3r_s2/mono_depth_focal / car, static | 3162 | 100% | 5% | 16% | 32% | 50% | 3.97 | -3.52 | 0.23 |
| cut3r_s2/mono_depth_focal / car, moving | 2032 | 100% | 8% | 19% | 34% | 52% | 3.68 | -3.32 | 0.10 |
| cut3r_s2/mono_depth_focal / pedestrian, static | 679 | 100% | 13% | 25% | 45% | 65% | 2.48 | -1.09 | 0.05 |
| cut3r_s2/mono_depth_focal / pedestrian, moving | 1153 | 100% | 12% | 23% | 43% | 62% | 2.46 | -1.06 | 0.05 |
| cut3r_s4/mono_depth_focal / car, static | 3162 | 100% | 5% | 16% | 32% | 50% | 3.92 | -3.53 | 0.24 |
| cut3r_s4/mono_depth_focal / car, moving | 2032 | 100% | 9% | 19% | 34% | 53% | 3.66 | -3.31 | 0.10 |
| cut3r_s4/mono_depth_focal / pedestrian, static | 679 | 100% | 12% | 24% | 43% | 65% | 2.61 | -0.99 | 0.05 |
| cut3r_s4/mono_depth_focal / pedestrian, moving | 1153 | 100% | 11% | 24% | 42% | 62% | 2.59 | -1.03 | 0.05 |
| cut3r_shuf/mono_depth_focal / car, static | 3162 | 100% | 5% | 16% | 32% | 51% | 3.81 | -3.31 | 0.24 |
| cut3r_shuf/mono_depth_focal / car, moving | 2032 | 100% | 9% | 19% | 35% | 54% | 3.51 | -3.09 | 0.10 |
| cut3r_shuf/mono_depth_focal / pedestrian, static | 679 | 100% | 12% | 25% | 44% | 66% | 2.56 | -0.90 | 0.05 |
| cut3r_shuf/mono_depth_focal / pedestrian, moving | 1153 | 100% | 11% | 23% | 43% | 63% | 2.48 | -0.80 | 0.05 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 9% | 23% | 42% | 58% | 2.88 | -1.26 | 0.11 |
| cut3r_n1/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 9% | 22% | 41% | 60% | 2.73 | -1.49 | 0.12 |
| cut3r_n1/mono_depth_focal / 5 m/s and more | 4067 | 100% | 8% | 18% | 35% | 56% | 3.32 | -2.29 | 0.12 |
| cut3r_n2/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 8% | 24% | 41% | 57% | 3.07 | -1.32 | 0.12 |
| cut3r_n2/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 8% | 20% | 40% | 59% | 2.88 | -1.81 | 0.11 |
| cut3r_n2/mono_depth_focal / 5 m/s and more | 4067 | 100% | 7% | 17% | 33% | 54% | 3.56 | -2.77 | 0.12 |
| cut3r_n4/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 9% | 23% | 41% | 57% | 3.01 | -1.35 | 0.12 |
| cut3r_n4/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 9% | 20% | 39% | 58% | 2.99 | -1.89 | 0.11 |
| cut3r_n4/mono_depth_focal / 5 m/s and more | 4067 | 100% | 8% | 16% | 33% | 53% | 3.70 | -3.09 | 0.11 |
| cut3r_n8/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 8% | 23% | 41% | 57% | 3.05 | -1.42 | 0.12 |
| cut3r_n8/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 9% | 21% | 39% | 58% | 2.93 | -2.05 | 0.11 |
| cut3r_n8/mono_depth_focal / 5 m/s and more | 4067 | 100% | 7% | 17% | 32% | 52% | 3.82 | -3.34 | 0.11 |
| cut3r_s2/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 8% | 23% | 42% | 57% | 3.02 | -1.36 | 0.12 |
| cut3r_s2/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 9% | 21% | 40% | 58% | 2.98 | -2.14 | 0.11 |
| cut3r_s2/mono_depth_focal / 5 m/s and more | 4067 | 100% | 7% | 17% | 32% | 52% | 3.81 | -3.34 | 0.11 |
| cut3r_s4/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 8% | 22% | 41% | 57% | 2.94 | -1.43 | 0.12 |
| cut3r_s4/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 9% | 22% | 39% | 58% | 3.06 | -2.21 | 0.11 |
| cut3r_s4/mono_depth_focal / 5 m/s and more | 4067 | 100% | 7% | 17% | 32% | 52% | 3.78 | -3.23 | 0.11 |
| cut3r_shuf/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 8% | 23% | 42% | 58% | 2.92 | -1.37 | 0.12 |
| cut3r_shuf/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 8% | 21% | 40% | 59% | 2.98 | -1.85 | 0.11 |
| cut3r_shuf/mono_depth_focal / 5 m/s and more | 4067 | 100% | 7% | 17% | 33% | 53% | 3.65 | -3.11 | 0.11 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / none | 717 | 100% | 5% | 12% | 30% | 51% | 3.89 | -3.33 | 0.31 |
| cut3r_n1/mono_depth_focal / up to 2% | 2801 | 100% | 8% | 18% | 33% | 55% | 3.42 | -2.37 | 0.10 |
| cut3r_n1/mono_depth_focal / over 2% | 3522 | 100% | 10% | 23% | 42% | 61% | 2.65 | -1.38 | 0.11 |
| cut3r_n2/mono_depth_focal / none | 717 | 100% | 5% | 12% | 28% | 48% | 4.25 | -3.75 | 0.29 |
| cut3r_n2/mono_depth_focal / up to 2% | 2801 | 100% | 7% | 17% | 32% | 53% | 3.64 | -2.91 | 0.10 |
| cut3r_n2/mono_depth_focal / over 2% | 3522 | 100% | 9% | 22% | 41% | 59% | 2.84 | -1.62 | 0.11 |
| cut3r_n4/mono_depth_focal / none | 717 | 100% | 4% | 12% | 28% | 47% | 4.46 | -3.92 | 0.29 |
| cut3r_n4/mono_depth_focal / up to 2% | 2801 | 100% | 7% | 15% | 31% | 52% | 3.80 | -3.22 | 0.10 |
| cut3r_n4/mono_depth_focal / over 2% | 3522 | 100% | 10% | 22% | 41% | 59% | 2.83 | -1.75 | 0.11 |
| cut3r_n8/mono_depth_focal / none | 717 | 100% | 5% | 13% | 27% | 47% | 4.45 | -4.07 | 0.29 |
| cut3r_n8/mono_depth_focal / up to 2% | 2801 | 100% | 7% | 16% | 30% | 50% | 3.95 | -3.43 | 0.10 |
| cut3r_n8/mono_depth_focal / over 2% | 3522 | 100% | 9% | 23% | 41% | 59% | 2.89 | -1.88 | 0.11 |
| cut3r_s2/mono_depth_focal / none | 717 | 100% | 4% | 12% | 28% | 48% | 4.35 | -4.09 | 0.29 |
| cut3r_s2/mono_depth_focal / up to 2% | 2801 | 100% | 7% | 16% | 30% | 50% | 3.97 | -3.42 | 0.10 |
| cut3r_s2/mono_depth_focal / over 2% | 3522 | 100% | 10% | 23% | 42% | 58% | 2.87 | -1.95 | 0.11 |
| cut3r_s4/mono_depth_focal / none | 717 | 100% | 4% | 12% | 27% | 46% | 4.41 | -4.11 | 0.29 |
| cut3r_s4/mono_depth_focal / up to 2% | 2801 | 100% | 7% | 16% | 30% | 51% | 3.88 | -3.36 | 0.10 |
| cut3r_s4/mono_depth_focal / over 2% | 3522 | 100% | 9% | 23% | 41% | 59% | 2.91 | -1.95 | 0.11 |
| cut3r_shuf/mono_depth_focal / none | 717 | 100% | 4% | 11% | 28% | 48% | 4.19 | -3.74 | 0.29 |
| cut3r_shuf/mono_depth_focal / up to 2% | 2801 | 100% | 7% | 16% | 32% | 52% | 3.76 | -3.15 | 0.10 |
| cut3r_shuf/mono_depth_focal / over 2% | 3522 | 100% | 9% | 23% | 41% | 60% | 2.88 | -1.78 | 0.11 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / day | 6589 | 100% | 8% | 19% | 37% | 58% | 3.13 | -2.08 | 0.12 |
| cut3r_n1/mono_depth_focal / night | 451 | 100% | 14% | 26% | 41% | 55% | 2.97 | +0.46 | 0.14 |
| cut3r_n2/mono_depth_focal / day | 6589 | 100% | 7% | 19% | 36% | 55% | 3.35 | -2.49 | 0.11 |
| cut3r_n2/mono_depth_focal / night | 451 | 100% | 14% | 26% | 41% | 59% | 2.78 | +0.24 | 0.14 |
| cut3r_n4/mono_depth_focal / day | 6589 | 100% | 8% | 18% | 35% | 54% | 3.47 | -2.73 | 0.11 |
| cut3r_n4/mono_depth_focal / night | 451 | 100% | 15% | 27% | 45% | 62% | 2.57 | +0.09 | 0.14 |
| cut3r_n8/mono_depth_focal / day | 6589 | 100% | 7% | 18% | 35% | 54% | 3.58 | -2.88 | 0.11 |
| cut3r_n8/mono_depth_focal / night | 451 | 100% | 16% | 29% | 47% | 62% | 2.36 | -0.14 | 0.14 |
| cut3r_s2/mono_depth_focal / day | 6589 | 100% | 7% | 18% | 35% | 54% | 3.55 | -2.93 | 0.11 |
| cut3r_s2/mono_depth_focal / night | 451 | 100% | 15% | 30% | 46% | 63% | 2.33 | -0.26 | 0.13 |
| cut3r_s4/mono_depth_focal / day | 6589 | 100% | 7% | 18% | 35% | 54% | 3.53 | -2.92 | 0.11 |
| cut3r_s4/mono_depth_focal / night | 451 | 100% | 16% | 30% | 43% | 63% | 2.52 | -0.17 | 0.13 |
| cut3r_shuf/mono_depth_focal / day | 6589 | 100% | 7% | 18% | 35% | 55% | 3.44 | -2.69 | 0.11 |
| cut3r_shuf/mono_depth_focal / night | 451 | 100% | 14% | 27% | 43% | 60% | 2.50 | -0.37 | 0.14 |

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / day_clear | 5403 | 100% | 9% | 20% | 39% | 60% | 2.96 | -1.84 | 0.11 |
| cut3r_n1/mono_depth_focal / night | 451 | 100% | 14% | 26% | 41% | 55% | 2.97 | +0.46 | 0.14 |
| cut3r_n1/mono_depth_focal / rain | 1186 | 100% | 6% | 15% | 29% | 49% | 4.09 | -3.17 | 0.17 |
| cut3r_n2/mono_depth_focal / day_clear | 5403 | 100% | 8% | 20% | 38% | 57% | 3.20 | -2.21 | 0.10 |
| cut3r_n2/mono_depth_focal / night | 451 | 100% | 14% | 26% | 41% | 59% | 2.78 | +0.24 | 0.14 |
| cut3r_n2/mono_depth_focal / rain | 1186 | 100% | 6% | 14% | 28% | 48% | 4.39 | -3.85 | 0.17 |
| cut3r_n4/mono_depth_focal / day_clear | 5403 | 100% | 8% | 19% | 37% | 56% | 3.30 | -2.43 | 0.11 |
| cut3r_n4/mono_depth_focal / night | 451 | 100% | 15% | 27% | 45% | 62% | 2.57 | +0.09 | 0.14 |
| cut3r_n4/mono_depth_focal / rain | 1186 | 100% | 5% | 13% | 28% | 46% | 4.68 | -4.36 | 0.16 |
| cut3r_n8/mono_depth_focal / day_clear | 5403 | 100% | 8% | 19% | 36% | 55% | 3.37 | -2.56 | 0.10 |
| cut3r_n8/mono_depth_focal / night | 451 | 100% | 16% | 29% | 47% | 62% | 2.36 | -0.14 | 0.14 |
| cut3r_n8/mono_depth_focal / rain | 1186 | 100% | 5% | 14% | 27% | 45% | 4.83 | -4.56 | 0.16 |
| cut3r_s2/mono_depth_focal / day_clear | 5403 | 100% | 8% | 19% | 37% | 55% | 3.35 | -2.60 | 0.10 |
| cut3r_s2/mono_depth_focal / night | 451 | 100% | 15% | 30% | 46% | 63% | 2.33 | -0.26 | 0.13 |
| cut3r_s2/mono_depth_focal / rain | 1186 | 100% | 5% | 13% | 28% | 45% | 4.78 | -4.59 | 0.16 |
| cut3r_s4/mono_depth_focal / day_clear | 5403 | 100% | 8% | 20% | 37% | 56% | 3.30 | -2.60 | 0.11 |
| cut3r_s4/mono_depth_focal / night | 451 | 100% | 16% | 30% | 43% | 63% | 2.52 | -0.17 | 0.13 |
| cut3r_s4/mono_depth_focal / rain | 1186 | 100% | 5% | 13% | 26% | 45% | 4.74 | -4.47 | 0.16 |
| cut3r_shuf/mono_depth_focal / day_clear | 5403 | 100% | 8% | 19% | 37% | 57% | 3.28 | -2.39 | 0.10 |
| cut3r_shuf/mono_depth_focal / night | 451 | 100% | 14% | 27% | 43% | 60% | 2.50 | -0.37 | 0.14 |
| cut3r_shuf/mono_depth_focal / rain | 1186 | 100% | 5% | 13% | 28% | 47% | 4.49 | -4.16 | 0.16 |

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / boston-seaport | 4093 | 100% | 6% | 17% | 33% | 55% | 3.49 | -2.47 | 0.14 |
| cut3r_n1/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 14% | 26% | 41% | 55% | 2.97 | +0.46 | 0.14 |
| cut3r_n1/mono_depth_focal / singapore-onenorth | 1564 | 100% | 10% | 21% | 41% | 63% | 2.71 | -1.74 | 0.08 |
| cut3r_n1/mono_depth_focal / singapore-queenstown | 932 | 100% | 11% | 27% | 48% | 63% | 2.24 | -0.72 | 0.11 |
| cut3r_n2/mono_depth_focal / boston-seaport | 4093 | 100% | 5% | 16% | 32% | 52% | 3.77 | -2.97 | 0.14 |
| cut3r_n2/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 14% | 26% | 41% | 59% | 2.78 | +0.24 | 0.14 |
| cut3r_n2/mono_depth_focal / singapore-onenorth | 1564 | 100% | 9% | 21% | 41% | 60% | 2.93 | -2.03 | 0.07 |
| cut3r_n2/mono_depth_focal / singapore-queenstown | 932 | 100% | 12% | 25% | 46% | 62% | 2.27 | -0.78 | 0.11 |
| cut3r_n4/mono_depth_focal / boston-seaport | 4093 | 100% | 6% | 15% | 31% | 51% | 3.91 | -3.21 | 0.14 |
| cut3r_n4/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 15% | 27% | 45% | 62% | 2.57 | +0.09 | 0.14 |
| cut3r_n4/mono_depth_focal / singapore-onenorth | 1564 | 100% | 10% | 21% | 41% | 60% | 2.95 | -2.11 | 0.07 |
| cut3r_n4/mono_depth_focal / singapore-queenstown | 932 | 100% | 11% | 25% | 44% | 61% | 2.52 | -1.08 | 0.11 |
| cut3r_n8/mono_depth_focal / boston-seaport | 4093 | 100% | 5% | 15% | 30% | 50% | 4.04 | -3.43 | 0.14 |
| cut3r_n8/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 16% | 29% | 47% | 62% | 2.36 | -0.14 | 0.14 |
| cut3r_n8/mono_depth_focal / singapore-onenorth | 1564 | 100% | 10% | 22% | 41% | 60% | 2.88 | -2.26 | 0.07 |
| cut3r_n8/mono_depth_focal / singapore-queenstown | 932 | 100% | 12% | 26% | 44% | 60% | 2.46 | -1.07 | 0.12 |
| cut3r_s2/mono_depth_focal / boston-seaport | 4093 | 100% | 5% | 15% | 31% | 50% | 4.02 | -3.39 | 0.13 |
| cut3r_s2/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 15% | 30% | 46% | 63% | 2.33 | -0.26 | 0.13 |
| cut3r_s2/mono_depth_focal / singapore-onenorth | 1564 | 100% | 10% | 22% | 41% | 59% | 2.92 | -2.40 | 0.07 |
| cut3r_s2/mono_depth_focal / singapore-queenstown | 932 | 100% | 11% | 25% | 44% | 60% | 2.47 | -1.27 | 0.11 |
| cut3r_s4/mono_depth_focal / boston-seaport | 4093 | 100% | 5% | 15% | 31% | 51% | 3.92 | -3.33 | 0.14 |
| cut3r_s4/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 16% | 30% | 43% | 63% | 2.52 | -0.17 | 0.13 |
| cut3r_s4/mono_depth_focal / singapore-onenorth | 1564 | 100% | 10% | 22% | 40% | 59% | 2.96 | -2.43 | 0.07 |
| cut3r_s4/mono_depth_focal / singapore-queenstown | 932 | 100% | 10% | 26% | 45% | 59% | 2.43 | -1.33 | 0.12 |
| cut3r_shuf/mono_depth_focal / boston-seaport | 4093 | 100% | 6% | 15% | 31% | 52% | 3.79 | -3.18 | 0.14 |
| cut3r_shuf/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 14% | 27% | 43% | 60% | 2.50 | -0.37 | 0.14 |
| cut3r_shuf/mono_depth_focal / singapore-onenorth | 1564 | 100% | 9% | 21% | 41% | 60% | 2.89 | -2.20 | 0.07 |
| cut3r_shuf/mono_depth_focal / singapore-queenstown | 932 | 100% | 11% | 26% | 45% | 61% | 2.47 | -1.11 | 0.12 |

## `center_extent`

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / car | 5207 | 100% | 12% | 23% | 40% | 61% | 2.79 | -1.51 | 0.12 |
| cut3r_n1/mono_depth_focal / pedestrian | 1833 | 100% | 12% | 24% | 42% | 62% | 2.64 | -0.45 | 0.05 |
| cut3r_n2/mono_depth_focal / car | 5207 | 100% | 11% | 22% | 38% | 59% | 3.06 | -1.97 | 0.11 |
| cut3r_n2/mono_depth_focal / pedestrian | 1833 | 100% | 11% | 23% | 43% | 62% | 2.62 | -0.80 | 0.05 |
| cut3r_n4/mono_depth_focal / car | 5207 | 100% | 11% | 21% | 37% | 57% | 3.18 | -2.28 | 0.11 |
| cut3r_n4/mono_depth_focal / pedestrian | 1833 | 100% | 12% | 24% | 43% | 63% | 2.56 | -0.94 | 0.05 |
| cut3r_n8/mono_depth_focal / car | 5207 | 100% | 11% | 21% | 37% | 56% | 3.25 | -2.50 | 0.11 |
| cut3r_n8/mono_depth_focal / pedestrian | 1833 | 100% | 12% | 23% | 43% | 63% | 2.60 | -1.11 | 0.05 |
| cut3r_s2/mono_depth_focal / car | 5207 | 100% | 11% | 21% | 37% | 56% | 3.23 | -2.51 | 0.11 |
| cut3r_s2/mono_depth_focal / pedestrian | 1833 | 100% | 13% | 24% | 44% | 63% | 2.50 | -1.11 | 0.05 |
| cut3r_s4/mono_depth_focal / car | 5207 | 100% | 11% | 22% | 37% | 57% | 3.15 | -2.45 | 0.11 |
| cut3r_s4/mono_depth_focal / pedestrian | 1833 | 100% | 12% | 24% | 43% | 63% | 2.63 | -1.11 | 0.05 |
| cut3r_shuf/mono_depth_focal / car | 5207 | 100% | 11% | 22% | 37% | 58% | 3.08 | -2.27 | 0.11 |
| cut3r_shuf/mono_depth_focal / pedestrian | 1833 | 100% | 12% | 24% | 43% | 64% | 2.54 | -0.91 | 0.05 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / car | 23% [20%, 26%] | 40% [37%, 43%] | 61% [58%, 64%] | 2.79 [2.51, 3.13] |
| cut3r_n1/mono_depth_focal / pedestrian | 24% [20%, 29%] | 42% [36%, 49%] | 62% [55%, 69%] | 2.64 [2.05, 3.41] |
| cut3r_n2/mono_depth_focal / car | 22% [19%, 25%] | 38% [35%, 40%] | 59% [56%, 62%] | 3.06 [2.77, 3.35] |
| cut3r_n2/mono_depth_focal / pedestrian | 23% [18%, 28%] | 43% [36%, 50%] | 62% [55%, 69%] | 2.62 [2.00, 3.37] |
| cut3r_n4/mono_depth_focal / car | 21% [18%, 24%] | 37% [34%, 40%] | 57% [54%, 60%] | 3.18 [2.85, 3.54] |
| cut3r_n4/mono_depth_focal / pedestrian | 24% [20%, 29%] | 43% [37%, 50%] | 63% [57%, 69%] | 2.56 [1.99, 3.21] |
| cut3r_n8/mono_depth_focal / car | 21% [18%, 24%] | 37% [34%, 40%] | 56% [53%, 60%] | 3.25 [2.90, 3.62] |
| cut3r_n8/mono_depth_focal / pedestrian | 23% [19%, 28%] | 43% [37%, 50%] | 63% [57%, 69%] | 2.60 [2.04, 3.25] |
| cut3r_s2/mono_depth_focal / car | 21% [18%, 24%] | 37% [34%, 40%] | 56% [53%, 60%] | 3.23 [2.88, 3.61] |
| cut3r_s2/mono_depth_focal / pedestrian | 24% [19%, 29%] | 44% [37%, 51%] | 63% [57%, 69%] | 2.50 [1.93, 3.21] |
| cut3r_s4/mono_depth_focal / car | 22% [19%, 25%] | 37% [34%, 41%] | 57% [53%, 60%] | 3.15 [2.81, 3.52] |
| cut3r_s4/mono_depth_focal / pedestrian | 24% [19%, 29%] | 43% [36%, 50%] | 63% [57%, 69%] | 2.63 [2.02, 3.28] |
| cut3r_shuf/mono_depth_focal / car | 22% [19%, 25%] | 37% [34%, 40%] | 58% [54%, 61%] | 3.08 [2.76, 3.48] |
| cut3r_shuf/mono_depth_focal / pedestrian | 24% [20%, 29%] | 43% [37%, 50%] | 64% [58%, 70%] | 2.54 [2.01, 3.18] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / 0–10 | 242 | 100% | 26% | 57% | 86% | 99% | 0.92 | +0.77 | 0.11 |
| cut3r_n1/mono_depth_focal / 10–20 | 1433 | 100% | 27% | 47% | 73% | 89% | 1.08 | +0.55 | 0.11 |
| cut3r_n1/mono_depth_focal / 20–30 | 1964 | 100% | 13% | 26% | 51% | 78% | 1.96 | -0.70 | 0.09 |
| cut3r_n1/mono_depth_focal / 30–50 | 3401 | 100% | 4% | 9% | 18% | 37% | 5.37 | -4.53 | 0.08 |
| cut3r_n2/mono_depth_focal / 0–10 | 242 | 100% | 18% | 50% | 84% | 100% | 1.00 | +0.91 | 0.11 |
| cut3r_n2/mono_depth_focal / 10–20 | 1433 | 100% | 25% | 47% | 72% | 90% | 1.10 | +0.60 | 0.11 |
| cut3r_n2/mono_depth_focal / 20–30 | 1964 | 100% | 13% | 27% | 51% | 79% | 1.97 | -0.91 | 0.09 |
| cut3r_n2/mono_depth_focal / 30–50 | 3401 | 100% | 3% | 7% | 15% | 33% | 5.90 | -5.37 | 0.08 |
| cut3r_n4/mono_depth_focal / 0–10 | 242 | 100% | 17% | 52% | 83% | 100% | 0.98 | +0.84 | 0.11 |
| cut3r_n4/mono_depth_focal / 10–20 | 1433 | 100% | 28% | 49% | 73% | 91% | 1.03 | +0.49 | 0.11 |
| cut3r_n4/mono_depth_focal / 20–30 | 1964 | 100% | 12% | 26% | 51% | 80% | 1.97 | -1.07 | 0.09 |
| cut3r_n4/mono_depth_focal / 30–50 | 3401 | 100% | 3% | 6% | 13% | 30% | 6.24 | -5.79 | 0.08 |
| cut3r_n8/mono_depth_focal / 0–10 | 242 | 100% | 17% | 52% | 86% | 99% | 0.95 | +0.81 | 0.11 |
| cut3r_n8/mono_depth_focal / 10–20 | 1433 | 100% | 28% | 50% | 74% | 92% | 1.01 | +0.45 | 0.11 |
| cut3r_n8/mono_depth_focal / 20–30 | 1964 | 100% | 12% | 26% | 52% | 80% | 1.95 | -1.18 | 0.09 |
| cut3r_n8/mono_depth_focal / 30–50 | 3401 | 100% | 3% | 5% | 12% | 28% | 6.36 | -6.04 | 0.08 |
| cut3r_s2/mono_depth_focal / 0–10 | 242 | 100% | 18% | 50% | 85% | 100% | 0.99 | +0.81 | 0.11 |
| cut3r_s2/mono_depth_focal / 10–20 | 1433 | 100% | 29% | 50% | 76% | 92% | 0.98 | +0.45 | 0.11 |
| cut3r_s2/mono_depth_focal / 20–30 | 1964 | 100% | 12% | 25% | 51% | 80% | 1.95 | -1.21 | 0.09 |
| cut3r_s2/mono_depth_focal / 30–50 | 3401 | 100% | 3% | 6% | 13% | 28% | 6.28 | -6.00 | 0.08 |
| cut3r_s4/mono_depth_focal / 0–10 | 242 | 100% | 19% | 52% | 84% | 99% | 0.98 | +0.85 | 0.11 |
| cut3r_s4/mono_depth_focal / 10–20 | 1433 | 100% | 28% | 51% | 75% | 91% | 0.98 | +0.48 | 0.11 |
| cut3r_s4/mono_depth_focal / 20–30 | 1964 | 100% | 12% | 26% | 51% | 80% | 1.96 | -1.22 | 0.09 |
| cut3r_s4/mono_depth_focal / 30–50 | 3401 | 100% | 3% | 6% | 13% | 29% | 6.15 | -5.87 | 0.08 |
| cut3r_shuf/mono_depth_focal / 0–10 | 242 | 100% | 18% | 55% | 86% | 100% | 0.93 | +0.78 | 0.11 |
| cut3r_shuf/mono_depth_focal / 10–20 | 1433 | 100% | 28% | 50% | 75% | 92% | 0.99 | +0.44 | 0.11 |
| cut3r_shuf/mono_depth_focal / 20–30 | 1964 | 100% | 12% | 25% | 51% | 80% | 1.97 | -1.12 | 0.09 |
| cut3r_shuf/mono_depth_focal / 30–50 | 3401 | 100% | 3% | 7% | 13% | 31% | 6.07 | -5.66 | 0.08 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / 0–40% | 1107 | 100% | 3% | 8% | 19% | 35% | 6.33 | -4.82 | 0.10 |
| cut3r_n1/mono_depth_focal / 40–60% | 802 | 100% | 7% | 14% | 26% | 44% | 4.61 | -3.08 | 0.11 |
| cut3r_n1/mono_depth_focal / 60–80% | 1039 | 100% | 10% | 20% | 40% | 61% | 2.77 | -1.18 | 0.10 |
| cut3r_n1/mono_depth_focal / 80–100% | 4092 | 100% | 16% | 30% | 50% | 72% | 2.03 | -0.44 | 0.08 |
| cut3r_n2/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 8% | 18% | 34% | 6.69 | -5.38 | 0.09 |
| cut3r_n2/mono_depth_focal / 40–60% | 802 | 100% | 6% | 12% | 25% | 44% | 4.90 | -3.65 | 0.11 |
| cut3r_n2/mono_depth_focal / 60–80% | 1039 | 100% | 10% | 20% | 36% | 58% | 2.99 | -1.74 | 0.10 |
| cut3r_n2/mono_depth_focal / 80–100% | 4092 | 100% | 14% | 29% | 48% | 70% | 2.15 | -0.75 | 0.08 |
| cut3r_n4/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 8% | 18% | 34% | 6.71 | -5.57 | 0.09 |
| cut3r_n4/mono_depth_focal / 40–60% | 802 | 100% | 5% | 13% | 24% | 43% | 4.93 | -3.93 | 0.11 |
| cut3r_n4/mono_depth_focal / 60–80% | 1039 | 100% | 10% | 19% | 36% | 56% | 3.24 | -1.91 | 0.10 |
| cut3r_n4/mono_depth_focal / 80–100% | 4092 | 100% | 14% | 28% | 47% | 69% | 2.18 | -0.92 | 0.08 |
| cut3r_n8/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 8% | 16% | 32% | 6.82 | -5.97 | 0.09 |
| cut3r_n8/mono_depth_focal / 40–60% | 802 | 100% | 6% | 13% | 24% | 41% | 5.09 | -4.15 | 0.11 |
| cut3r_n8/mono_depth_focal / 60–80% | 1039 | 100% | 10% | 18% | 36% | 56% | 3.24 | -2.01 | 0.10 |
| cut3r_n8/mono_depth_focal / 80–100% | 4092 | 100% | 14% | 28% | 47% | 69% | 2.18 | -1.11 | 0.08 |
| cut3r_s2/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 8% | 17% | 32% | 6.67 | -5.75 | 0.09 |
| cut3r_s2/mono_depth_focal / 40–60% | 802 | 100% | 6% | 11% | 23% | 42% | 5.28 | -4.09 | 0.11 |
| cut3r_s2/mono_depth_focal / 60–80% | 1039 | 100% | 9% | 19% | 37% | 57% | 3.23 | -2.05 | 0.10 |
| cut3r_s2/mono_depth_focal / 80–100% | 4092 | 100% | 15% | 29% | 48% | 69% | 2.12 | -1.15 | 0.08 |
| cut3r_s4/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 8% | 16% | 33% | 6.64 | -5.73 | 0.09 |
| cut3r_s4/mono_depth_focal / 40–60% | 802 | 100% | 5% | 11% | 25% | 41% | 5.23 | -4.24 | 0.11 |
| cut3r_s4/mono_depth_focal / 60–80% | 1039 | 100% | 11% | 19% | 37% | 58% | 3.05 | -2.12 | 0.10 |
| cut3r_s4/mono_depth_focal / 80–100% | 4092 | 100% | 14% | 29% | 48% | 69% | 2.14 | -1.13 | 0.08 |
| cut3r_shuf/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 8% | 17% | 33% | 6.68 | -5.54 | 0.09 |
| cut3r_shuf/mono_depth_focal / 40–60% | 802 | 100% | 6% | 13% | 25% | 44% | 4.74 | -3.84 | 0.11 |
| cut3r_shuf/mono_depth_focal / 60–80% | 1039 | 100% | 10% | 20% | 37% | 58% | 3.08 | -1.85 | 0.10 |
| cut3r_shuf/mono_depth_focal / 80–100% | 4092 | 100% | 14% | 29% | 48% | 70% | 2.13 | -0.97 | 0.08 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / car, static | 3162 | 100% | 11% | 23% | 39% | 59% | 3.00 | -1.76 | 0.13 |
| cut3r_n1/mono_depth_focal / car, moving | 2032 | 100% | 12% | 23% | 42% | 65% | 2.54 | -0.98 | 0.10 |
| cut3r_n1/mono_depth_focal / pedestrian, static | 679 | 100% | 14% | 26% | 44% | 66% | 2.43 | -0.52 | 0.04 |
| cut3r_n1/mono_depth_focal / pedestrian, moving | 1153 | 100% | 11% | 24% | 41% | 60% | 2.78 | -0.41 | 0.05 |
| cut3r_n2/mono_depth_focal / car, static | 3162 | 100% | 11% | 22% | 36% | 57% | 3.23 | -2.29 | 0.13 |
| cut3r_n2/mono_depth_focal / car, moving | 2032 | 100% | 11% | 22% | 40% | 62% | 2.79 | -1.50 | 0.10 |
| cut3r_n2/mono_depth_focal / pedestrian, static | 679 | 100% | 14% | 26% | 46% | 65% | 2.45 | -0.67 | 0.04 |
| cut3r_n2/mono_depth_focal / pedestrian, moving | 1153 | 100% | 10% | 21% | 41% | 61% | 2.69 | -0.87 | 0.05 |
| cut3r_n4/mono_depth_focal / car, static | 3162 | 100% | 11% | 21% | 35% | 56% | 3.37 | -2.57 | 0.13 |
| cut3r_n4/mono_depth_focal / car, moving | 2032 | 100% | 11% | 21% | 39% | 60% | 2.90 | -1.86 | 0.09 |
| cut3r_n4/mono_depth_focal / pedestrian, static | 679 | 100% | 14% | 26% | 45% | 65% | 2.55 | -0.87 | 0.04 |
| cut3r_n4/mono_depth_focal / pedestrian, moving | 1153 | 100% | 11% | 23% | 42% | 61% | 2.57 | -0.99 | 0.05 |
| cut3r_n8/mono_depth_focal / car, static | 3162 | 100% | 11% | 21% | 35% | 55% | 3.37 | -2.76 | 0.13 |
| cut3r_n8/mono_depth_focal / car, moving | 2032 | 100% | 11% | 22% | 39% | 59% | 2.95 | -2.05 | 0.09 |
| cut3r_n8/mono_depth_focal / pedestrian, static | 679 | 100% | 14% | 25% | 44% | 66% | 2.64 | -1.06 | 0.04 |
| cut3r_n8/mono_depth_focal / pedestrian, moving | 1153 | 100% | 11% | 22% | 42% | 61% | 2.54 | -1.14 | 0.05 |
| cut3r_s2/mono_depth_focal / car, static | 3162 | 100% | 10% | 21% | 36% | 55% | 3.33 | -2.71 | 0.13 |
| cut3r_s2/mono_depth_focal / car, moving | 2032 | 100% | 11% | 22% | 39% | 59% | 3.00 | -2.23 | 0.09 |
| cut3r_s2/mono_depth_focal / pedestrian, static | 679 | 100% | 13% | 25% | 45% | 65% | 2.50 | -1.18 | 0.04 |
| cut3r_s2/mono_depth_focal / pedestrian, moving | 1153 | 100% | 12% | 23% | 43% | 62% | 2.50 | -1.08 | 0.05 |
| cut3r_s4/mono_depth_focal / car, static | 3162 | 100% | 10% | 21% | 36% | 55% | 3.30 | -2.63 | 0.13 |
| cut3r_s4/mono_depth_focal / car, moving | 2032 | 100% | 11% | 22% | 39% | 59% | 2.91 | -2.23 | 0.09 |
| cut3r_s4/mono_depth_focal / pedestrian, static | 679 | 100% | 13% | 23% | 43% | 65% | 2.67 | -1.14 | 0.04 |
| cut3r_s4/mono_depth_focal / pedestrian, moving | 1153 | 100% | 12% | 24% | 42% | 62% | 2.62 | -1.09 | 0.05 |
| cut3r_shuf/mono_depth_focal / car, static | 3162 | 100% | 11% | 21% | 36% | 56% | 3.24 | -2.49 | 0.13 |
| cut3r_shuf/mono_depth_focal / car, moving | 2032 | 100% | 11% | 22% | 40% | 60% | 2.81 | -2.00 | 0.09 |
| cut3r_shuf/mono_depth_focal / pedestrian, static | 679 | 100% | 13% | 25% | 43% | 66% | 2.58 | -1.02 | 0.04 |
| cut3r_shuf/mono_depth_focal / pedestrian, moving | 1153 | 100% | 11% | 24% | 43% | 63% | 2.49 | -0.82 | 0.05 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 17% | 30% | 43% | 59% | 2.67 | -0.56 | 0.10 |
| cut3r_n1/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 12% | 24% | 42% | 63% | 2.52 | -0.91 | 0.09 |
| cut3r_n1/mono_depth_focal / 5 m/s and more | 4067 | 100% | 10% | 21% | 39% | 61% | 2.89 | -1.48 | 0.09 |
| cut3r_n2/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 14% | 28% | 42% | 61% | 2.91 | -0.69 | 0.09 |
| cut3r_n2/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 11% | 23% | 41% | 61% | 2.71 | -1.28 | 0.09 |
| cut3r_n2/mono_depth_focal / 5 m/s and more | 4067 | 100% | 10% | 20% | 37% | 59% | 3.08 | -1.99 | 0.09 |
| cut3r_n4/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 15% | 28% | 41% | 59% | 2.78 | -0.69 | 0.09 |
| cut3r_n4/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 12% | 23% | 41% | 61% | 2.76 | -1.42 | 0.09 |
| cut3r_n4/mono_depth_focal / 5 m/s and more | 4067 | 100% | 9% | 20% | 36% | 57% | 3.24 | -2.33 | 0.08 |
| cut3r_n8/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 15% | 28% | 40% | 59% | 2.88 | -0.73 | 0.09 |
| cut3r_n8/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 12% | 23% | 41% | 61% | 2.75 | -1.53 | 0.09 |
| cut3r_n8/mono_depth_focal / 5 m/s and more | 4067 | 100% | 10% | 19% | 36% | 57% | 3.30 | -2.57 | 0.08 |
| cut3r_s2/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 16% | 28% | 42% | 60% | 2.81 | -0.64 | 0.09 |
| cut3r_s2/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 12% | 23% | 41% | 61% | 2.72 | -1.57 | 0.09 |
| cut3r_s2/mono_depth_focal / 5 m/s and more | 4067 | 100% | 10% | 19% | 37% | 56% | 3.28 | -2.59 | 0.08 |
| cut3r_s4/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 15% | 29% | 40% | 60% | 2.83 | -0.70 | 0.09 |
| cut3r_s4/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 12% | 24% | 41% | 61% | 2.69 | -1.64 | 0.09 |
| cut3r_s4/mono_depth_focal / 5 m/s and more | 4067 | 100% | 10% | 20% | 37% | 57% | 3.17 | -2.50 | 0.08 |
| cut3r_shuf/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 15% | 29% | 41% | 60% | 2.77 | -0.67 | 0.09 |
| cut3r_shuf/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 13% | 24% | 41% | 61% | 2.65 | -1.34 | 0.09 |
| cut3r_shuf/mono_depth_focal / 5 m/s and more | 4067 | 100% | 9% | 20% | 37% | 58% | 3.13 | -2.30 | 0.08 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / none | 717 | 100% | 4% | 14% | 31% | 55% | 3.40 | -2.67 | 0.16 |
| cut3r_n1/mono_depth_focal / up to 2% | 2801 | 100% | 11% | 22% | 38% | 59% | 3.00 | -1.67 | 0.08 |
| cut3r_n1/mono_depth_focal / over 2% | 3522 | 100% | 14% | 27% | 45% | 64% | 2.41 | -0.59 | 0.09 |
| cut3r_n2/mono_depth_focal / none | 717 | 100% | 5% | 13% | 30% | 54% | 3.57 | -3.09 | 0.15 |
| cut3r_n2/mono_depth_focal / up to 2% | 2801 | 100% | 10% | 20% | 36% | 58% | 3.23 | -2.22 | 0.08 |
| cut3r_n2/mono_depth_focal / over 2% | 3522 | 100% | 13% | 26% | 43% | 63% | 2.58 | -0.93 | 0.09 |
| cut3r_n4/mono_depth_focal / none | 717 | 100% | 5% | 13% | 30% | 52% | 3.78 | -3.37 | 0.15 |
| cut3r_n4/mono_depth_focal / up to 2% | 2801 | 100% | 10% | 19% | 34% | 56% | 3.38 | -2.56 | 0.08 |
| cut3r_n4/mono_depth_focal / over 2% | 3522 | 100% | 13% | 26% | 43% | 62% | 2.57 | -1.09 | 0.09 |
| cut3r_n8/mono_depth_focal / none | 717 | 100% | 6% | 14% | 29% | 53% | 3.71 | -3.37 | 0.16 |
| cut3r_n8/mono_depth_focal / up to 2% | 2801 | 100% | 10% | 18% | 34% | 55% | 3.40 | -2.75 | 0.07 |
| cut3r_n8/mono_depth_focal / over 2% | 3522 | 100% | 13% | 26% | 44% | 61% | 2.57 | -1.27 | 0.09 |
| cut3r_s2/mono_depth_focal / none | 717 | 100% | 6% | 13% | 30% | 51% | 3.78 | -3.26 | 0.16 |
| cut3r_s2/mono_depth_focal / up to 2% | 2801 | 100% | 10% | 19% | 34% | 55% | 3.44 | -2.73 | 0.07 |
| cut3r_s2/mono_depth_focal / over 2% | 3522 | 100% | 13% | 26% | 44% | 62% | 2.48 | -1.28 | 0.09 |
| cut3r_s4/mono_depth_focal / none | 717 | 100% | 4% | 14% | 30% | 52% | 3.74 | -3.41 | 0.16 |
| cut3r_s4/mono_depth_focal / up to 2% | 2801 | 100% | 10% | 19% | 34% | 56% | 3.36 | -2.70 | 0.07 |
| cut3r_s4/mono_depth_focal / over 2% | 3522 | 100% | 13% | 27% | 44% | 62% | 2.50 | -1.29 | 0.09 |
| cut3r_shuf/mono_depth_focal / none | 717 | 100% | 5% | 14% | 31% | 53% | 3.65 | -3.22 | 0.16 |
| cut3r_shuf/mono_depth_focal / up to 2% | 2801 | 100% | 10% | 19% | 35% | 57% | 3.27 | -2.48 | 0.07 |
| cut3r_shuf/mono_depth_focal / over 2% | 3522 | 100% | 13% | 27% | 44% | 62% | 2.48 | -1.10 | 0.09 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / day | 6589 | 100% | 12% | 24% | 41% | 62% | 2.73 | -1.38 | 0.09 |
| cut3r_n1/mono_depth_focal / night | 451 | 100% | 5% | 13% | 35% | 55% | 3.44 | +1.49 | 0.12 |
| cut3r_n2/mono_depth_focal / day | 6589 | 100% | 11% | 23% | 39% | 60% | 2.92 | -1.77 | 0.08 |
| cut3r_n2/mono_depth_focal / night | 451 | 100% | 5% | 12% | 33% | 58% | 3.20 | +1.31 | 0.12 |
| cut3r_n4/mono_depth_focal / day | 6589 | 100% | 11% | 22% | 39% | 58% | 3.03 | -2.02 | 0.08 |
| cut3r_n4/mono_depth_focal / night | 451 | 100% | 4% | 13% | 34% | 60% | 2.93 | +1.10 | 0.11 |
| cut3r_n8/mono_depth_focal / day | 6589 | 100% | 11% | 22% | 38% | 58% | 3.09 | -2.17 | 0.08 |
| cut3r_n8/mono_depth_focal / night | 451 | 100% | 6% | 16% | 37% | 62% | 2.69 | +0.80 | 0.11 |
| cut3r_s2/mono_depth_focal / day | 6589 | 100% | 12% | 22% | 39% | 58% | 3.08 | -2.24 | 0.08 |
| cut3r_s2/mono_depth_focal / night | 451 | 100% | 6% | 15% | 40% | 63% | 2.72 | +0.89 | 0.11 |
| cut3r_s4/mono_depth_focal / day | 6589 | 100% | 12% | 23% | 39% | 58% | 3.03 | -2.25 | 0.08 |
| cut3r_s4/mono_depth_focal / night | 451 | 100% | 5% | 13% | 37% | 62% | 2.75 | +0.97 | 0.11 |
| cut3r_shuf/mono_depth_focal / day | 6589 | 100% | 11% | 23% | 39% | 59% | 2.93 | -2.01 | 0.08 |
| cut3r_shuf/mono_depth_focal / night | 451 | 100% | 7% | 18% | 37% | 60% | 2.98 | +0.80 | 0.11 |

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / day_clear | 5403 | 100% | 13% | 25% | 43% | 63% | 2.55 | -1.19 | 0.08 |
| cut3r_n1/mono_depth_focal / night | 451 | 100% | 5% | 13% | 35% | 55% | 3.44 | +1.49 | 0.12 |
| cut3r_n1/mono_depth_focal / rain | 1186 | 100% | 8% | 18% | 33% | 53% | 3.52 | -2.34 | 0.10 |
| cut3r_n2/mono_depth_focal / day_clear | 5403 | 100% | 12% | 24% | 41% | 62% | 2.78 | -1.56 | 0.08 |
| cut3r_n2/mono_depth_focal / night | 451 | 100% | 5% | 12% | 33% | 58% | 3.20 | +1.31 | 0.12 |
| cut3r_n2/mono_depth_focal / rain | 1186 | 100% | 10% | 19% | 32% | 52% | 3.68 | -3.00 | 0.10 |
| cut3r_n4/mono_depth_focal / day_clear | 5403 | 100% | 12% | 23% | 40% | 60% | 2.85 | -1.81 | 0.08 |
| cut3r_n4/mono_depth_focal / night | 451 | 100% | 4% | 13% | 34% | 60% | 2.93 | +1.10 | 0.11 |
| cut3r_n4/mono_depth_focal / rain | 1186 | 100% | 9% | 18% | 33% | 51% | 3.90 | -3.50 | 0.10 |
| cut3r_n8/mono_depth_focal / day_clear | 5403 | 100% | 12% | 23% | 40% | 59% | 2.94 | -1.90 | 0.08 |
| cut3r_n8/mono_depth_focal / night | 451 | 100% | 6% | 16% | 37% | 62% | 2.69 | +0.80 | 0.11 |
| cut3r_n8/mono_depth_focal / rain | 1186 | 100% | 10% | 17% | 32% | 50% | 3.95 | -3.66 | 0.10 |
| cut3r_s2/mono_depth_focal / day_clear | 5403 | 100% | 12% | 23% | 40% | 59% | 2.90 | -1.96 | 0.08 |
| cut3r_s2/mono_depth_focal / night | 451 | 100% | 6% | 15% | 40% | 63% | 2.72 | +0.89 | 0.11 |
| cut3r_s2/mono_depth_focal / rain | 1186 | 100% | 9% | 19% | 33% | 51% | 3.91 | -3.63 | 0.10 |
| cut3r_s4/mono_depth_focal / day_clear | 5403 | 100% | 12% | 24% | 40% | 60% | 2.88 | -1.95 | 0.08 |
| cut3r_s4/mono_depth_focal / night | 451 | 100% | 5% | 13% | 37% | 62% | 2.75 | +0.97 | 0.11 |
| cut3r_s4/mono_depth_focal / rain | 1186 | 100% | 9% | 17% | 32% | 50% | 4.00 | -3.62 | 0.10 |
| cut3r_shuf/mono_depth_focal / day_clear | 5403 | 100% | 12% | 24% | 40% | 61% | 2.79 | -1.73 | 0.08 |
| cut3r_shuf/mono_depth_focal / night | 451 | 100% | 7% | 18% | 37% | 60% | 2.98 | +0.80 | 0.11 |
| cut3r_shuf/mono_depth_focal / rain | 1186 | 100% | 8% | 19% | 33% | 52% | 3.72 | -3.33 | 0.10 |

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / boston-seaport | 4093 | 100% | 13% | 25% | 40% | 60% | 2.95 | -1.65 | 0.10 |
| cut3r_n1/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 5% | 13% | 35% | 55% | 3.44 | +1.49 | 0.12 |
| cut3r_n1/mono_depth_focal / singapore-onenorth | 1564 | 100% | 12% | 23% | 42% | 65% | 2.47 | -1.38 | 0.06 |
| cut3r_n1/mono_depth_focal / singapore-queenstown | 932 | 100% | 10% | 22% | 45% | 64% | 2.36 | +0.12 | 0.08 |
| cut3r_n2/mono_depth_focal / boston-seaport | 4093 | 100% | 12% | 23% | 38% | 58% | 3.18 | -2.16 | 0.10 |
| cut3r_n2/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 5% | 12% | 33% | 58% | 3.20 | +1.31 | 0.12 |
| cut3r_n2/mono_depth_focal / singapore-onenorth | 1564 | 100% | 11% | 23% | 41% | 63% | 2.70 | -1.68 | 0.06 |
| cut3r_n2/mono_depth_focal / singapore-queenstown | 932 | 100% | 8% | 21% | 43% | 64% | 2.40 | -0.12 | 0.08 |
| cut3r_n4/mono_depth_focal / boston-seaport | 4093 | 100% | 12% | 23% | 37% | 56% | 3.30 | -2.40 | 0.10 |
| cut3r_n4/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 4% | 13% | 34% | 60% | 2.93 | +1.10 | 0.11 |
| cut3r_n4/mono_depth_focal / singapore-onenorth | 1564 | 100% | 12% | 23% | 41% | 62% | 2.66 | -1.85 | 0.06 |
| cut3r_n4/mono_depth_focal / singapore-queenstown | 932 | 100% | 8% | 21% | 41% | 63% | 2.59 | -0.36 | 0.08 |
| cut3r_n8/mono_depth_focal / boston-seaport | 4093 | 100% | 12% | 22% | 36% | 55% | 3.39 | -2.63 | 0.10 |
| cut3r_n8/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 6% | 16% | 37% | 62% | 2.69 | +0.80 | 0.11 |
| cut3r_n8/mono_depth_focal / singapore-onenorth | 1564 | 100% | 11% | 23% | 41% | 62% | 2.71 | -1.91 | 0.06 |
| cut3r_n8/mono_depth_focal / singapore-queenstown | 932 | 100% | 8% | 22% | 42% | 62% | 2.55 | -0.38 | 0.08 |
| cut3r_s2/mono_depth_focal / boston-seaport | 4093 | 100% | 12% | 22% | 36% | 55% | 3.38 | -2.60 | 0.10 |
| cut3r_s2/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 6% | 15% | 40% | 63% | 2.72 | +0.89 | 0.11 |
| cut3r_s2/mono_depth_focal / singapore-onenorth | 1564 | 100% | 12% | 22% | 42% | 62% | 2.69 | -2.03 | 0.06 |
| cut3r_s2/mono_depth_focal / singapore-queenstown | 932 | 100% | 9% | 23% | 43% | 62% | 2.54 | -0.55 | 0.08 |
| cut3r_s4/mono_depth_focal / boston-seaport | 4093 | 100% | 12% | 23% | 37% | 56% | 3.28 | -2.56 | 0.10 |
| cut3r_s4/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 5% | 13% | 37% | 62% | 2.75 | +0.97 | 0.11 |
| cut3r_s4/mono_depth_focal / singapore-onenorth | 1564 | 100% | 11% | 23% | 41% | 62% | 2.80 | -2.03 | 0.06 |
| cut3r_s4/mono_depth_focal / singapore-queenstown | 932 | 100% | 8% | 23% | 44% | 62% | 2.52 | -0.58 | 0.08 |
| cut3r_shuf/mono_depth_focal / boston-seaport | 4093 | 100% | 12% | 23% | 37% | 57% | 3.19 | -2.35 | 0.10 |
| cut3r_shuf/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 7% | 18% | 37% | 60% | 2.98 | +0.80 | 0.11 |
| cut3r_shuf/mono_depth_focal / singapore-onenorth | 1564 | 100% | 11% | 23% | 41% | 62% | 2.68 | -1.83 | 0.06 |
| cut3r_shuf/mono_depth_focal / singapore-queenstown | 932 | 100% | 8% | 23% | 43% | 63% | 2.46 | -0.34 | 0.08 |

## `center_core`

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / car | 5207 | 100% | 11% | 22% | 41% | 63% | 2.67 | -0.54 | 0.12 |
| cut3r_n1/mono_depth_focal / pedestrian | 1833 | 100% | 11% | 22% | 41% | 61% | 2.77 | +0.35 | 0.05 |
| cut3r_n2/mono_depth_focal / car | 5207 | 100% | 9% | 21% | 39% | 61% | 2.87 | -1.04 | 0.12 |
| cut3r_n2/mono_depth_focal / pedestrian | 1833 | 100% | 11% | 22% | 42% | 61% | 2.71 | +0.05 | 0.05 |
| cut3r_n4/mono_depth_focal / car | 5207 | 100% | 9% | 21% | 38% | 60% | 3.01 | -1.36 | 0.12 |
| cut3r_n4/mono_depth_focal / pedestrian | 1833 | 100% | 11% | 24% | 43% | 61% | 2.57 | -0.10 | 0.05 |
| cut3r_n8/mono_depth_focal / car | 5207 | 100% | 10% | 21% | 38% | 60% | 3.03 | -1.56 | 0.12 |
| cut3r_n8/mono_depth_focal / pedestrian | 1833 | 100% | 11% | 24% | 44% | 62% | 2.52 | -0.26 | 0.05 |
| cut3r_s2/mono_depth_focal / car | 5207 | 100% | 10% | 21% | 38% | 59% | 2.99 | -1.61 | 0.12 |
| cut3r_s2/mono_depth_focal / pedestrian | 1833 | 100% | 13% | 24% | 43% | 63% | 2.56 | -0.26 | 0.05 |
| cut3r_s4/mono_depth_focal / car | 5207 | 100% | 10% | 21% | 39% | 60% | 2.91 | -1.58 | 0.12 |
| cut3r_s4/mono_depth_focal / pedestrian | 1833 | 100% | 10% | 23% | 42% | 63% | 2.65 | -0.25 | 0.05 |
| cut3r_shuf/mono_depth_focal / car | 5207 | 100% | 10% | 21% | 39% | 61% | 2.91 | -1.34 | 0.12 |
| cut3r_shuf/mono_depth_focal / pedestrian | 1833 | 100% | 12% | 25% | 43% | 62% | 2.57 | -0.04 | 0.05 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / car | 22% [19%, 25%] | 41% [37%, 44%] | 63% [59%, 66%] | 2.67 [2.37, 3.00] |
| cut3r_n1/mono_depth_focal / pedestrian | 22% [18%, 27%] | 41% [35%, 47%] | 61% [53%, 67%] | 2.77 [2.18, 3.65] |
| cut3r_n2/mono_depth_focal / car | 21% [19%, 24%] | 39% [36%, 42%] | 61% [58%, 64%] | 2.87 [2.60, 3.14] |
| cut3r_n2/mono_depth_focal / pedestrian | 22% [19%, 26%] | 42% [36%, 49%] | 61% [54%, 68%] | 2.71 [2.12, 3.43] |
| cut3r_n4/mono_depth_focal / car | 21% [18%, 23%] | 38% [34%, 41%] | 60% [57%, 63%] | 3.01 [2.72, 3.28] |
| cut3r_n4/mono_depth_focal / pedestrian | 24% [20%, 28%] | 43% [37%, 49%] | 61% [54%, 67%] | 2.57 [2.07, 3.38] |
| cut3r_n8/mono_depth_focal / car | 21% [18%, 23%] | 38% [35%, 41%] | 60% [56%, 63%] | 3.03 [2.74, 3.31] |
| cut3r_n8/mono_depth_focal / pedestrian | 24% [20%, 29%] | 44% [38%, 50%] | 62% [56%, 68%] | 2.52 [1.98, 3.26] |
| cut3r_s2/mono_depth_focal / car | 21% [18%, 24%] | 38% [35%, 42%] | 59% [56%, 63%] | 2.99 [2.69, 3.31] |
| cut3r_s2/mono_depth_focal / pedestrian | 24% [20%, 29%] | 43% [37%, 50%] | 63% [56%, 69%] | 2.56 [1.99, 3.30] |
| cut3r_s4/mono_depth_focal / car | 21% [18%, 24%] | 39% [36%, 42%] | 60% [57%, 63%] | 2.91 [2.62, 3.21] |
| cut3r_s4/mono_depth_focal / pedestrian | 23% [19%, 28%] | 42% [36%, 49%] | 63% [56%, 69%] | 2.65 [2.10, 3.33] |
| cut3r_shuf/mono_depth_focal / car | 21% [19%, 24%] | 39% [36%, 42%] | 61% [58%, 64%] | 2.91 [2.63, 3.19] |
| cut3r_shuf/mono_depth_focal / pedestrian | 25% [21%, 29%] | 43% [37%, 50%] | 62% [55%, 68%] | 2.57 [2.02, 3.27] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / 0–10 | 242 | 100% | 14% | 40% | 79% | 94% | 1.20 | +1.17 | 0.11 |
| cut3r_n1/mono_depth_focal / 10–20 | 1433 | 100% | 19% | 40% | 65% | 85% | 1.30 | +1.09 | 0.11 |
| cut3r_n1/mono_depth_focal / 20–30 | 1964 | 100% | 13% | 27% | 50% | 75% | 2.02 | +0.10 | 0.09 |
| cut3r_n1/mono_depth_focal / 30–50 | 3401 | 100% | 5% | 11% | 23% | 43% | 4.76 | -3.25 | 0.09 |
| cut3r_n2/mono_depth_focal / 0–10 | 242 | 100% | 9% | 33% | 78% | 94% | 1.30 | +1.25 | 0.11 |
| cut3r_n2/mono_depth_focal / 10–20 | 1433 | 100% | 17% | 38% | 65% | 85% | 1.34 | +1.09 | 0.11 |
| cut3r_n2/mono_depth_focal / 20–30 | 1964 | 100% | 13% | 29% | 53% | 78% | 1.87 | -0.15 | 0.09 |
| cut3r_n2/mono_depth_focal / 30–50 | 3401 | 100% | 5% | 9% | 19% | 39% | 5.21 | -4.23 | 0.08 |
| cut3r_n4/mono_depth_focal / 0–10 | 242 | 100% | 9% | 36% | 78% | 95% | 1.29 | +1.25 | 0.11 |
| cut3r_n4/mono_depth_focal / 10–20 | 1433 | 100% | 19% | 41% | 66% | 88% | 1.30 | +0.98 | 0.11 |
| cut3r_n4/mono_depth_focal / 20–30 | 1964 | 100% | 13% | 28% | 53% | 79% | 1.85 | -0.32 | 0.09 |
| cut3r_n4/mono_depth_focal / 30–50 | 3401 | 100% | 4% | 8% | 17% | 35% | 5.48 | -4.73 | 0.08 |
| cut3r_n8/mono_depth_focal / 0–10 | 242 | 100% | 10% | 38% | 81% | 96% | 1.30 | +1.27 | 0.11 |
| cut3r_n8/mono_depth_focal / 10–20 | 1433 | 100% | 21% | 41% | 68% | 89% | 1.28 | +0.92 | 0.11 |
| cut3r_n8/mono_depth_focal / 20–30 | 1964 | 100% | 13% | 29% | 53% | 80% | 1.84 | -0.48 | 0.09 |
| cut3r_n8/mono_depth_focal / 30–50 | 3401 | 100% | 4% | 8% | 16% | 35% | 5.62 | -5.01 | 0.08 |
| cut3r_s2/mono_depth_focal / 0–10 | 242 | 100% | 11% | 37% | 80% | 96% | 1.27 | +1.24 | 0.11 |
| cut3r_s2/mono_depth_focal / 10–20 | 1433 | 100% | 22% | 41% | 69% | 89% | 1.27 | +0.93 | 0.11 |
| cut3r_s2/mono_depth_focal / 20–30 | 1964 | 100% | 14% | 30% | 53% | 80% | 1.87 | -0.50 | 0.09 |
| cut3r_s2/mono_depth_focal / 30–50 | 3401 | 100% | 4% | 8% | 17% | 34% | 5.56 | -4.95 | 0.08 |
| cut3r_s4/mono_depth_focal / 0–10 | 242 | 100% | 12% | 37% | 80% | 95% | 1.28 | +1.24 | 0.11 |
| cut3r_s4/mono_depth_focal / 10–20 | 1433 | 100% | 21% | 41% | 68% | 89% | 1.27 | +0.96 | 0.11 |
| cut3r_s4/mono_depth_focal / 20–30 | 1964 | 100% | 12% | 28% | 54% | 80% | 1.86 | -0.50 | 0.09 |
| cut3r_s4/mono_depth_focal / 30–50 | 3401 | 100% | 4% | 8% | 17% | 35% | 5.37 | -4.76 | 0.08 |
| cut3r_shuf/mono_depth_focal / 0–10 | 242 | 100% | 10% | 40% | 82% | 95% | 1.24 | +1.20 | 0.11 |
| cut3r_shuf/mono_depth_focal / 10–20 | 1433 | 100% | 21% | 42% | 68% | 89% | 1.24 | +0.90 | 0.11 |
| cut3r_shuf/mono_depth_focal / 20–30 | 1964 | 100% | 13% | 28% | 53% | 78% | 1.86 | -0.38 | 0.09 |
| cut3r_shuf/mono_depth_focal / 30–50 | 3401 | 100% | 4% | 9% | 18% | 37% | 5.36 | -4.58 | 0.08 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 12% | 23% | 39% | 5.45 | -3.05 | 0.11 |
| cut3r_n1/mono_depth_focal / 40–60% | 802 | 100% | 8% | 16% | 29% | 49% | 4.07 | -1.52 | 0.12 |
| cut3r_n1/mono_depth_focal / 60–80% | 1039 | 100% | 9% | 20% | 38% | 61% | 2.81 | -0.18 | 0.10 |
| cut3r_n1/mono_depth_focal / 80–100% | 4092 | 100% | 13% | 27% | 49% | 71% | 2.06 | +0.21 | 0.08 |
| cut3r_n2/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 10% | 22% | 39% | 5.82 | -3.65 | 0.10 |
| cut3r_n2/mono_depth_focal / 40–60% | 802 | 100% | 6% | 15% | 27% | 47% | 4.42 | -2.30 | 0.12 |
| cut3r_n2/mono_depth_focal / 60–80% | 1039 | 100% | 9% | 19% | 36% | 59% | 3.10 | -0.73 | 0.10 |
| cut3r_n2/mono_depth_focal / 80–100% | 4092 | 100% | 12% | 26% | 48% | 70% | 2.11 | -0.07 | 0.08 |
| cut3r_n4/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 11% | 22% | 38% | 6.08 | -4.00 | 0.10 |
| cut3r_n4/mono_depth_focal / 40–60% | 802 | 100% | 6% | 14% | 27% | 47% | 4.33 | -2.59 | 0.11 |
| cut3r_n4/mono_depth_focal / 60–80% | 1039 | 100% | 10% | 20% | 35% | 58% | 3.17 | -0.94 | 0.10 |
| cut3r_n4/mono_depth_focal / 80–100% | 4092 | 100% | 12% | 26% | 47% | 70% | 2.20 | -0.27 | 0.08 |
| cut3r_n8/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 10% | 20% | 36% | 5.85 | -4.49 | 0.10 |
| cut3r_n8/mono_depth_focal / 40–60% | 802 | 100% | 7% | 14% | 26% | 46% | 4.52 | -2.77 | 0.11 |
| cut3r_n8/mono_depth_focal / 60–80% | 1039 | 100% | 8% | 20% | 36% | 59% | 3.14 | -1.10 | 0.10 |
| cut3r_n8/mono_depth_focal / 80–100% | 4092 | 100% | 12% | 27% | 48% | 70% | 2.15 | -0.43 | 0.08 |
| cut3r_s2/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 11% | 21% | 36% | 5.95 | -4.33 | 0.10 |
| cut3r_s2/mono_depth_focal / 40–60% | 802 | 100% | 6% | 14% | 28% | 46% | 4.57 | -2.80 | 0.11 |
| cut3r_s2/mono_depth_focal / 60–80% | 1039 | 100% | 10% | 20% | 35% | 58% | 3.10 | -1.06 | 0.10 |
| cut3r_s2/mono_depth_focal / 80–100% | 4092 | 100% | 13% | 27% | 48% | 70% | 2.12 | -0.46 | 0.08 |
| cut3r_s4/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 10% | 20% | 37% | 5.76 | -4.40 | 0.10 |
| cut3r_s4/mono_depth_focal / 40–60% | 802 | 100% | 6% | 14% | 27% | 47% | 4.41 | -2.84 | 0.11 |
| cut3r_s4/mono_depth_focal / 60–80% | 1039 | 100% | 9% | 19% | 37% | 58% | 3.02 | -1.03 | 0.10 |
| cut3r_s4/mono_depth_focal / 80–100% | 4092 | 100% | 13% | 27% | 49% | 71% | 2.10 | -0.45 | 0.08 |
| cut3r_shuf/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 10% | 21% | 38% | 5.81 | -3.93 | 0.10 |
| cut3r_shuf/mono_depth_focal / 40–60% | 802 | 100% | 8% | 16% | 29% | 48% | 4.19 | -2.52 | 0.11 |
| cut3r_shuf/mono_depth_focal / 60–80% | 1039 | 100% | 10% | 20% | 36% | 59% | 3.00 | -0.85 | 0.10 |
| cut3r_shuf/mono_depth_focal / 80–100% | 4092 | 100% | 13% | 27% | 49% | 70% | 2.09 | -0.30 | 0.08 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / car, static | 3162 | 100% | 11% | 23% | 41% | 62% | 2.74 | -0.76 | 0.14 |
| cut3r_n1/mono_depth_focal / car, moving | 2032 | 100% | 10% | 21% | 41% | 65% | 2.55 | -0.07 | 0.10 |
| cut3r_n1/mono_depth_focal / pedestrian, static | 679 | 100% | 11% | 24% | 43% | 64% | 2.61 | +0.40 | 0.05 |
| cut3r_n1/mono_depth_focal / pedestrian, moving | 1153 | 100% | 10% | 21% | 40% | 59% | 2.82 | +0.34 | 0.05 |
| cut3r_n2/mono_depth_focal / car, static | 3162 | 100% | 9% | 21% | 39% | 59% | 2.97 | -1.21 | 0.14 |
| cut3r_n2/mono_depth_focal / car, moving | 2032 | 100% | 10% | 21% | 39% | 64% | 2.70 | -0.69 | 0.10 |
| cut3r_n2/mono_depth_focal / pedestrian, static | 679 | 100% | 14% | 25% | 45% | 63% | 2.46 | +0.10 | 0.04 |
| cut3r_n2/mono_depth_focal / pedestrian, moving | 1153 | 100% | 9% | 20% | 41% | 60% | 2.85 | -0.02 | 0.05 |
| cut3r_n4/mono_depth_focal / car, static | 3162 | 100% | 9% | 21% | 37% | 59% | 3.08 | -1.53 | 0.13 |
| cut3r_n4/mono_depth_focal / car, moving | 2032 | 100% | 10% | 21% | 38% | 62% | 2.89 | -1.07 | 0.10 |
| cut3r_n4/mono_depth_focal / pedestrian, static | 679 | 100% | 13% | 27% | 45% | 63% | 2.48 | -0.10 | 0.04 |
| cut3r_n4/mono_depth_focal / pedestrian, moving | 1153 | 100% | 10% | 22% | 41% | 60% | 2.69 | -0.09 | 0.05 |
| cut3r_n8/mono_depth_focal / car, static | 3162 | 100% | 9% | 20% | 37% | 59% | 3.09 | -1.73 | 0.14 |
| cut3r_n8/mono_depth_focal / car, moving | 2032 | 100% | 10% | 21% | 39% | 62% | 2.88 | -1.33 | 0.10 |
| cut3r_n8/mono_depth_focal / pedestrian, static | 679 | 100% | 13% | 26% | 45% | 64% | 2.42 | -0.23 | 0.04 |
| cut3r_n8/mono_depth_focal / pedestrian, moving | 1153 | 100% | 10% | 23% | 43% | 61% | 2.60 | -0.28 | 0.05 |
| cut3r_s2/mono_depth_focal / car, static | 3162 | 100% | 10% | 21% | 38% | 58% | 3.09 | -1.70 | 0.13 |
| cut3r_s2/mono_depth_focal / car, moving | 2032 | 100% | 10% | 21% | 40% | 61% | 2.86 | -1.45 | 0.10 |
| cut3r_s2/mono_depth_focal / pedestrian, static | 679 | 100% | 15% | 27% | 44% | 64% | 2.35 | -0.31 | 0.04 |
| cut3r_s2/mono_depth_focal / pedestrian, moving | 1153 | 100% | 12% | 23% | 43% | 62% | 2.66 | -0.22 | 0.05 |
| cut3r_s4/mono_depth_focal / car, static | 3162 | 100% | 9% | 21% | 38% | 59% | 2.99 | -1.65 | 0.14 |
| cut3r_s4/mono_depth_focal / car, moving | 2032 | 100% | 11% | 21% | 41% | 62% | 2.78 | -1.42 | 0.10 |
| cut3r_s4/mono_depth_focal / pedestrian, static | 679 | 100% | 12% | 23% | 44% | 65% | 2.50 | -0.32 | 0.04 |
| cut3r_s4/mono_depth_focal / pedestrian, moving | 1153 | 100% | 9% | 23% | 41% | 62% | 2.73 | -0.16 | 0.05 |
| cut3r_shuf/mono_depth_focal / car, static | 3162 | 100% | 10% | 22% | 38% | 60% | 3.00 | -1.37 | 0.14 |
| cut3r_shuf/mono_depth_focal / car, moving | 2032 | 100% | 10% | 21% | 41% | 62% | 2.76 | -1.21 | 0.10 |
| cut3r_shuf/mono_depth_focal / pedestrian, static | 679 | 100% | 14% | 26% | 44% | 64% | 2.39 | -0.18 | 0.04 |
| cut3r_shuf/mono_depth_focal / pedestrian, moving | 1153 | 100% | 11% | 24% | 43% | 61% | 2.67 | +0.01 | 0.05 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 14% | 28% | 45% | 59% | 2.52 | +0.17 | 0.10 |
| cut3r_n1/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 11% | 23% | 42% | 64% | 2.60 | -0.05 | 0.09 |
| cut3r_n1/mono_depth_focal / 5 m/s and more | 4067 | 100% | 10% | 21% | 39% | 63% | 2.77 | -0.52 | 0.09 |
| cut3r_n2/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 10% | 26% | 43% | 59% | 2.81 | +0.03 | 0.10 |
| cut3r_n2/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 10% | 22% | 42% | 62% | 2.70 | -0.43 | 0.09 |
| cut3r_n2/mono_depth_focal / 5 m/s and more | 4067 | 100% | 10% | 20% | 38% | 61% | 2.91 | -1.04 | 0.09 |
| cut3r_n4/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 11% | 26% | 42% | 58% | 2.91 | -0.01 | 0.10 |
| cut3r_n4/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 9% | 22% | 41% | 61% | 2.74 | -0.65 | 0.09 |
| cut3r_n4/mono_depth_focal / 5 m/s and more | 4067 | 100% | 10% | 20% | 37% | 60% | 2.97 | -1.41 | 0.09 |
| cut3r_n8/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 13% | 27% | 42% | 59% | 2.88 | -0.04 | 0.10 |
| cut3r_n8/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 10% | 22% | 41% | 61% | 2.78 | -0.75 | 0.09 |
| cut3r_n8/mono_depth_focal / 5 m/s and more | 4067 | 100% | 9% | 20% | 38% | 60% | 2.95 | -1.62 | 0.09 |
| cut3r_s2/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 13% | 27% | 42% | 58% | 2.84 | +0.02 | 0.10 |
| cut3r_s2/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 11% | 23% | 41% | 62% | 2.74 | -0.79 | 0.09 |
| cut3r_s2/mono_depth_focal / 5 m/s and more | 4067 | 100% | 10% | 20% | 38% | 60% | 2.99 | -1.70 | 0.09 |
| cut3r_s4/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 13% | 26% | 42% | 58% | 2.90 | -0.05 | 0.10 |
| cut3r_s4/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 10% | 22% | 41% | 63% | 2.72 | -0.87 | 0.09 |
| cut3r_s4/mono_depth_focal / 5 m/s and more | 4067 | 100% | 9% | 20% | 39% | 60% | 2.88 | -1.59 | 0.09 |
| cut3r_shuf/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 12% | 27% | 42% | 59% | 2.76 | +0.02 | 0.10 |
| cut3r_shuf/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 11% | 24% | 42% | 62% | 2.71 | -0.54 | 0.09 |
| cut3r_shuf/mono_depth_focal / 5 m/s and more | 4067 | 100% | 10% | 20% | 39% | 61% | 2.88 | -1.37 | 0.09 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / none | 717 | 100% | 6% | 15% | 32% | 58% | 3.20 | -1.53 | 0.16 |
| cut3r_n1/mono_depth_focal / up to 2% | 2801 | 100% | 11% | 22% | 39% | 61% | 2.82 | -0.65 | 0.08 |
| cut3r_n1/mono_depth_focal / over 2% | 3522 | 100% | 11% | 24% | 44% | 64% | 2.46 | +0.19 | 0.10 |
| cut3r_n2/mono_depth_focal / none | 717 | 100% | 5% | 16% | 31% | 56% | 3.42 | -1.94 | 0.16 |
| cut3r_n2/mono_depth_focal / up to 2% | 2801 | 100% | 10% | 20% | 38% | 60% | 2.99 | -1.29 | 0.08 |
| cut3r_n2/mono_depth_focal / over 2% | 3522 | 100% | 11% | 24% | 43% | 63% | 2.56 | -0.11 | 0.09 |
| cut3r_n4/mono_depth_focal / none | 717 | 100% | 6% | 15% | 30% | 54% | 3.56 | -2.39 | 0.16 |
| cut3r_n4/mono_depth_focal / up to 2% | 2801 | 100% | 9% | 20% | 36% | 59% | 3.08 | -1.57 | 0.08 |
| cut3r_n4/mono_depth_focal / over 2% | 3522 | 100% | 11% | 24% | 43% | 63% | 2.56 | -0.28 | 0.09 |
| cut3r_n8/mono_depth_focal / none | 717 | 100% | 7% | 13% | 29% | 54% | 3.47 | -2.32 | 0.16 |
| cut3r_n8/mono_depth_focal / up to 2% | 2801 | 100% | 9% | 20% | 35% | 58% | 3.18 | -1.88 | 0.08 |
| cut3r_n8/mono_depth_focal / over 2% | 3522 | 100% | 11% | 25% | 44% | 63% | 2.51 | -0.45 | 0.09 |
| cut3r_s2/mono_depth_focal / none | 717 | 100% | 5% | 13% | 31% | 54% | 3.52 | -2.39 | 0.16 |
| cut3r_s2/mono_depth_focal / up to 2% | 2801 | 100% | 10% | 20% | 36% | 58% | 3.19 | -1.88 | 0.08 |
| cut3r_s2/mono_depth_focal / over 2% | 3522 | 100% | 12% | 25% | 45% | 63% | 2.48 | -0.48 | 0.09 |
| cut3r_s4/mono_depth_focal / none | 717 | 100% | 6% | 14% | 31% | 56% | 3.45 | -2.38 | 0.16 |
| cut3r_s4/mono_depth_focal / up to 2% | 2801 | 100% | 10% | 20% | 37% | 59% | 3.10 | -1.77 | 0.08 |
| cut3r_s4/mono_depth_focal / over 2% | 3522 | 100% | 11% | 24% | 44% | 63% | 2.46 | -0.51 | 0.09 |
| cut3r_shuf/mono_depth_focal / none | 717 | 100% | 8% | 15% | 32% | 56% | 3.38 | -2.14 | 0.16 |
| cut3r_shuf/mono_depth_focal / up to 2% | 2801 | 100% | 10% | 21% | 37% | 59% | 3.03 | -1.58 | 0.08 |
| cut3r_shuf/mono_depth_focal / over 2% | 3522 | 100% | 12% | 25% | 44% | 63% | 2.51 | -0.32 | 0.09 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / day | 6589 | 100% | 11% | 23% | 42% | 64% | 2.58 | -0.44 | 0.09 |
| cut3r_n1/mono_depth_focal / night | 451 | 100% | 3% | 9% | 22% | 43% | 4.82 | +2.64 | 0.12 |
| cut3r_n2/mono_depth_focal / day | 6589 | 100% | 10% | 22% | 41% | 62% | 2.73 | -0.87 | 0.09 |
| cut3r_n2/mono_depth_focal / night | 451 | 100% | 3% | 8% | 24% | 48% | 4.26 | +2.04 | 0.12 |
| cut3r_n4/mono_depth_focal / day | 6589 | 100% | 10% | 22% | 40% | 61% | 2.84 | -1.14 | 0.09 |
| cut3r_n4/mono_depth_focal / night | 451 | 100% | 4% | 10% | 24% | 52% | 3.81 | +1.85 | 0.12 |
| cut3r_n8/mono_depth_focal / day | 6589 | 100% | 10% | 22% | 40% | 61% | 2.86 | -1.29 | 0.09 |
| cut3r_n8/mono_depth_focal / night | 451 | 100% | 4% | 9% | 27% | 56% | 3.47 | +1.56 | 0.12 |
| cut3r_s2/mono_depth_focal / day | 6589 | 100% | 11% | 23% | 40% | 60% | 2.86 | -1.34 | 0.09 |
| cut3r_s2/mono_depth_focal / night | 451 | 100% | 5% | 12% | 29% | 57% | 3.36 | +1.62 | 0.12 |
| cut3r_s4/mono_depth_focal / day | 6589 | 100% | 10% | 22% | 40% | 61% | 2.81 | -1.33 | 0.09 |
| cut3r_s4/mono_depth_focal / night | 451 | 100% | 5% | 10% | 31% | 55% | 3.40 | +1.58 | 0.12 |
| cut3r_shuf/mono_depth_focal / day | 6589 | 100% | 11% | 23% | 41% | 62% | 2.76 | -1.10 | 0.09 |
| cut3r_shuf/mono_depth_focal / night | 451 | 100% | 5% | 11% | 29% | 53% | 3.70 | +1.47 | 0.12 |

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / day_clear | 5403 | 100% | 12% | 25% | 44% | 65% | 2.43 | -0.31 | 0.09 |
| cut3r_n1/mono_depth_focal / night | 451 | 100% | 3% | 9% | 22% | 43% | 4.82 | +2.64 | 0.12 |
| cut3r_n1/mono_depth_focal / rain | 1186 | 100% | 8% | 17% | 34% | 58% | 3.24 | -1.12 | 0.11 |
| cut3r_n2/mono_depth_focal / day_clear | 5403 | 100% | 11% | 23% | 42% | 63% | 2.62 | -0.72 | 0.09 |
| cut3r_n2/mono_depth_focal / night | 451 | 100% | 3% | 8% | 24% | 48% | 4.26 | +2.04 | 0.12 |
| cut3r_n2/mono_depth_focal / rain | 1186 | 100% | 9% | 18% | 34% | 56% | 3.43 | -1.78 | 0.11 |
| cut3r_n4/mono_depth_focal / day_clear | 5403 | 100% | 11% | 23% | 41% | 62% | 2.70 | -0.93 | 0.08 |
| cut3r_n4/mono_depth_focal / night | 451 | 100% | 4% | 10% | 24% | 52% | 3.81 | +1.85 | 0.12 |
| cut3r_n4/mono_depth_focal / rain | 1186 | 100% | 8% | 18% | 33% | 55% | 3.33 | -2.37 | 0.10 |
| cut3r_n8/mono_depth_focal / day_clear | 5403 | 100% | 11% | 23% | 41% | 62% | 2.75 | -1.05 | 0.08 |
| cut3r_n8/mono_depth_focal / night | 451 | 100% | 4% | 9% | 27% | 56% | 3.47 | +1.56 | 0.12 |
| cut3r_n8/mono_depth_focal / rain | 1186 | 100% | 8% | 19% | 34% | 55% | 3.34 | -2.59 | 0.10 |
| cut3r_s2/mono_depth_focal / day_clear | 5403 | 100% | 11% | 23% | 41% | 62% | 2.73 | -1.09 | 0.08 |
| cut3r_s2/mono_depth_focal / night | 451 | 100% | 5% | 12% | 29% | 57% | 3.36 | +1.62 | 0.12 |
| cut3r_s2/mono_depth_focal / rain | 1186 | 100% | 10% | 19% | 36% | 55% | 3.35 | -2.61 | 0.10 |
| cut3r_s4/mono_depth_focal / day_clear | 5403 | 100% | 11% | 23% | 42% | 62% | 2.71 | -1.07 | 0.08 |
| cut3r_s4/mono_depth_focal / night | 451 | 100% | 5% | 10% | 31% | 55% | 3.40 | +1.58 | 0.12 |
| cut3r_s4/mono_depth_focal / rain | 1186 | 100% | 9% | 19% | 35% | 56% | 3.28 | -2.56 | 0.10 |
| cut3r_shuf/mono_depth_focal / day_clear | 5403 | 100% | 11% | 24% | 42% | 63% | 2.65 | -0.90 | 0.08 |
| cut3r_shuf/mono_depth_focal / night | 451 | 100% | 5% | 11% | 29% | 53% | 3.70 | +1.47 | 0.12 |
| cut3r_shuf/mono_depth_focal / rain | 1186 | 100% | 8% | 19% | 35% | 56% | 3.29 | -2.14 | 0.10 |

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth_focal / boston-seaport | 4093 | 100% | 12% | 24% | 43% | 63% | 2.59 | -0.64 | 0.11 |
| cut3r_n1/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 3% | 9% | 22% | 43% | 4.82 | +2.64 | 0.12 |
| cut3r_n1/mono_depth_focal / singapore-onenorth | 1564 | 100% | 11% | 23% | 42% | 66% | 2.50 | -0.58 | 0.06 |
| cut3r_n1/mono_depth_focal / singapore-queenstown | 932 | 100% | 9% | 19% | 39% | 63% | 2.60 | +0.62 | 0.09 |
| cut3r_n2/mono_depth_focal / boston-seaport | 4093 | 100% | 11% | 23% | 41% | 61% | 2.84 | -1.12 | 0.10 |
| cut3r_n2/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 3% | 8% | 24% | 48% | 4.26 | +2.04 | 0.12 |
| cut3r_n2/mono_depth_focal / singapore-onenorth | 1564 | 100% | 11% | 22% | 43% | 64% | 2.62 | -0.95 | 0.06 |
| cut3r_n2/mono_depth_focal / singapore-queenstown | 932 | 100% | 7% | 19% | 39% | 64% | 2.68 | +0.54 | 0.09 |
| cut3r_n4/mono_depth_focal / boston-seaport | 4093 | 100% | 11% | 23% | 40% | 60% | 2.95 | -1.42 | 0.10 |
| cut3r_n4/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 4% | 10% | 24% | 52% | 3.81 | +1.85 | 0.12 |
| cut3r_n4/mono_depth_focal / singapore-onenorth | 1564 | 100% | 11% | 23% | 41% | 63% | 2.61 | -1.17 | 0.06 |
| cut3r_n4/mono_depth_focal / singapore-queenstown | 932 | 100% | 7% | 18% | 37% | 62% | 2.73 | +0.28 | 0.08 |
| cut3r_n8/mono_depth_focal / boston-seaport | 4093 | 100% | 11% | 23% | 39% | 59% | 2.99 | -1.63 | 0.10 |
| cut3r_n8/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 4% | 9% | 27% | 56% | 3.47 | +1.56 | 0.12 |
| cut3r_n8/mono_depth_focal / singapore-onenorth | 1564 | 100% | 12% | 24% | 43% | 64% | 2.60 | -1.20 | 0.06 |
| cut3r_n8/mono_depth_focal / singapore-queenstown | 932 | 100% | 8% | 18% | 38% | 63% | 2.77 | +0.21 | 0.08 |
| cut3r_s2/mono_depth_focal / boston-seaport | 4093 | 100% | 12% | 23% | 40% | 59% | 2.98 | -1.68 | 0.10 |
| cut3r_s2/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 5% | 12% | 29% | 57% | 3.36 | +1.62 | 0.12 |
| cut3r_s2/mono_depth_focal / singapore-onenorth | 1564 | 100% | 11% | 23% | 42% | 64% | 2.65 | -1.30 | 0.06 |
| cut3r_s2/mono_depth_focal / singapore-queenstown | 932 | 100% | 8% | 21% | 39% | 62% | 2.71 | +0.07 | 0.08 |
| cut3r_s4/mono_depth_focal / boston-seaport | 4093 | 100% | 11% | 23% | 40% | 60% | 2.91 | -1.59 | 0.10 |
| cut3r_s4/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 5% | 10% | 31% | 55% | 3.40 | +1.58 | 0.12 |
| cut3r_s4/mono_depth_focal / singapore-onenorth | 1564 | 100% | 10% | 23% | 42% | 64% | 2.60 | -1.30 | 0.06 |
| cut3r_s4/mono_depth_focal / singapore-queenstown | 932 | 100% | 8% | 21% | 40% | 64% | 2.72 | +0.03 | 0.08 |
| cut3r_shuf/mono_depth_focal / boston-seaport | 4093 | 100% | 11% | 23% | 41% | 60% | 2.87 | -1.33 | 0.10 |
| cut3r_shuf/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 5% | 11% | 29% | 53% | 3.70 | +1.47 | 0.12 |
| cut3r_shuf/mono_depth_focal / singapore-onenorth | 1564 | 100% | 12% | 24% | 43% | 64% | 2.53 | -1.15 | 0.06 |
| cut3r_shuf/mono_depth_focal / singapore-queenstown | 932 | 100% | 8% | 20% | 39% | 63% | 2.74 | +0.27 | 0.08 |

