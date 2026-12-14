Scale tier: **LiDAR-free**. Ego-pose-derived metadata: **odometry upper bound**.

Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; other class/key combinations in these scorer tables are supplemental.

# Localization, masks = oracle_gt, 2587 clips from 150 scenes

`lifted`: share of scored ground-truth objects with a matched 3D centre (within 4 m when masks come from the detector). R@t: share within t metres in the ground plane. Error statistics are over those objects only. Radial < 0 means nearer to the camera than the box centre.

## Surface median pushed along the ray by the class prior (`center_prior`)

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / car | 5207 | 100% | 11% | 27% | 49% | 74% | 2.04 | -0.82 | 0.19 |
| pi3_n1/mono_depth_focal / pedestrian | 1833 | 100% | 18% | 32% | 52% | 74% | 1.88 | -0.29 | 0.05 |
| pi3_n2/mono_depth_focal / car | 5207 | 100% | 11% | 28% | 51% | 75% | 1.96 | -0.72 | 0.19 |
| pi3_n2/mono_depth_focal / pedestrian | 1833 | 100% | 17% | 33% | 54% | 76% | 1.81 | -0.21 | 0.06 |
| pi3_n4/mono_depth_focal / car | 5207 | 100% | 12% | 29% | 53% | 76% | 1.82 | -0.52 | 0.19 |
| pi3_n4/mono_depth_focal / pedestrian | 1833 | 100% | 18% | 34% | 55% | 77% | 1.73 | -0.12 | 0.06 |
| pi3_n8/mono_depth_focal / car | 5207 | 100% | 12% | 29% | 54% | 76% | 1.77 | -0.37 | 0.19 |
| pi3_n8/mono_depth_focal / pedestrian | 1833 | 100% | 18% | 34% | 55% | 76% | 1.71 | -0.05 | 0.06 |
| pi3_s2/mono_depth_focal / car | 5207 | 100% | 12% | 30% | 54% | 76% | 1.77 | -0.31 | 0.19 |
| pi3_s2/mono_depth_focal / pedestrian | 1833 | 100% | 18% | 33% | 54% | 76% | 1.77 | +0.05 | 0.06 |
| pi3_s4/mono_depth_focal / car | 5207 | 100% | 12% | 29% | 54% | 77% | 1.77 | -0.28 | 0.19 |
| pi3_s4/mono_depth_focal / pedestrian | 1833 | 100% | 19% | 33% | 54% | 76% | 1.81 | +0.07 | 0.06 |
| pi3_shuf/mono_depth_focal / car | 5207 | 100% | 12% | 29% | 54% | 76% | 1.76 | -0.38 | 0.19 |
| pi3_shuf/mono_depth_focal / pedestrian | 1833 | 100% | 18% | 34% | 55% | 76% | 1.70 | -0.06 | 0.06 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| pi3_n1/mono_depth_focal / car | 27% [24%, 29%] | 49% [46%, 53%] | 74% [71%, 77%] | 2.04 [1.84, 2.22] |
| pi3_n1/mono_depth_focal / pedestrian | 32% [26%, 38%] | 52% [46%, 58%] | 74% [70%, 78%] | 1.88 [1.53, 2.28] |
| pi3_n2/mono_depth_focal / car | 28% [25%, 30%] | 51% [48%, 54%] | 75% [72%, 78%] | 1.96 [1.76, 2.16] |
| pi3_n2/mono_depth_focal / pedestrian | 33% [27%, 39%] | 54% [47%, 61%] | 76% [71%, 80%] | 1.81 [1.43, 2.14] |
| pi3_n4/mono_depth_focal / car | 29% [26%, 32%] | 53% [49%, 57%] | 76% [73%, 79%] | 1.82 [1.66, 2.05] |
| pi3_n4/mono_depth_focal / pedestrian | 34% [28%, 39%] | 55% [48%, 61%] | 77% [72%, 81%] | 1.73 [1.40, 2.07] |
| pi3_n8/mono_depth_focal / car | 29% [26%, 32%] | 54% [50%, 57%] | 76% [73%, 79%] | 1.77 [1.61, 2.01] |
| pi3_n8/mono_depth_focal / pedestrian | 34% [28%, 40%] | 55% [49%, 61%] | 76% [71%, 80%] | 1.71 [1.39, 2.07] |
| pi3_s2/mono_depth_focal / car | 30% [27%, 33%] | 54% [50%, 58%] | 76% [73%, 79%] | 1.77 [1.62, 1.99] |
| pi3_s2/mono_depth_focal / pedestrian | 33% [27%, 38%] | 54% [48%, 60%] | 76% [71%, 80%] | 1.77 [1.48, 2.12] |
| pi3_s4/mono_depth_focal / car | 29% [26%, 32%] | 54% [50%, 58%] | 77% [74%, 80%] | 1.77 [1.61, 1.97] |
| pi3_s4/mono_depth_focal / pedestrian | 33% [28%, 39%] | 54% [48%, 60%] | 76% [71%, 80%] | 1.81 [1.45, 2.10] |
| pi3_shuf/mono_depth_focal / car | 29% [26%, 32%] | 54% [50%, 57%] | 76% [73%, 79%] | 1.76 [1.62, 2.01] |
| pi3_shuf/mono_depth_focal / pedestrian | 34% [28%, 40%] | 55% [48%, 60%] | 76% [71%, 80%] | 1.70 [1.39, 2.07] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / 0–10 | 242 | 100% | 35% | 83% | 98% | 100% | 0.59 | -0.24 | 0.08 |
| pi3_n1/mono_depth_focal / 10–20 | 1433 | 100% | 21% | 49% | 79% | 94% | 1.02 | -0.54 | 0.11 |
| pi3_n1/mono_depth_focal / 20–30 | 1964 | 100% | 13% | 29% | 52% | 81% | 1.87 | -0.58 | 0.12 |
| pi3_n1/mono_depth_focal / 30–50 | 3401 | 100% | 7% | 15% | 33% | 60% | 3.17 | -1.24 | 0.13 |
| pi3_n2/mono_depth_focal / 0–10 | 242 | 100% | 36% | 83% | 99% | 100% | 0.59 | -0.24 | 0.08 |
| pi3_n2/mono_depth_focal / 10–20 | 1433 | 100% | 21% | 49% | 80% | 94% | 1.02 | -0.50 | 0.11 |
| pi3_n2/mono_depth_focal / 20–30 | 1964 | 100% | 13% | 30% | 56% | 82% | 1.78 | -0.48 | 0.12 |
| pi3_n2/mono_depth_focal / 30–50 | 3401 | 100% | 7% | 16% | 34% | 61% | 3.06 | -1.07 | 0.13 |
| pi3_n4/mono_depth_focal / 0–10 | 242 | 100% | 38% | 81% | 99% | 100% | 0.59 | -0.23 | 0.08 |
| pi3_n4/mono_depth_focal / 10–20 | 1433 | 100% | 23% | 51% | 81% | 93% | 0.97 | -0.41 | 0.11 |
| pi3_n4/mono_depth_focal / 20–30 | 1964 | 100% | 14% | 31% | 58% | 83% | 1.67 | -0.25 | 0.12 |
| pi3_n4/mono_depth_focal / 30–50 | 3401 | 100% | 8% | 18% | 36% | 63% | 2.86 | -0.64 | 0.14 |
| pi3_n8/mono_depth_focal / 0–10 | 242 | 100% | 37% | 81% | 99% | 100% | 0.59 | -0.22 | 0.08 |
| pi3_n8/mono_depth_focal / 10–20 | 1433 | 100% | 23% | 52% | 80% | 94% | 0.97 | -0.36 | 0.11 |
| pi3_n8/mono_depth_focal / 20–30 | 1964 | 100% | 14% | 31% | 57% | 83% | 1.67 | -0.12 | 0.12 |
| pi3_n8/mono_depth_focal / 30–50 | 3401 | 100% | 8% | 18% | 38% | 63% | 2.82 | -0.41 | 0.14 |
| pi3_s2/mono_depth_focal / 0–10 | 242 | 100% | 37% | 83% | 99% | 100% | 0.59 | -0.17 | 0.08 |
| pi3_s2/mono_depth_focal / 10–20 | 1433 | 100% | 24% | 52% | 81% | 94% | 0.96 | -0.35 | 0.11 |
| pi3_s2/mono_depth_focal / 20–30 | 1964 | 100% | 14% | 31% | 58% | 83% | 1.66 | -0.07 | 0.12 |
| pi3_s2/mono_depth_focal / 30–50 | 3401 | 100% | 7% | 18% | 38% | 63% | 2.81 | -0.28 | 0.14 |
| pi3_s4/mono_depth_focal / 0–10 | 242 | 100% | 39% | 83% | 99% | 100% | 0.58 | -0.18 | 0.09 |
| pi3_s4/mono_depth_focal / 10–20 | 1433 | 100% | 25% | 51% | 80% | 94% | 0.97 | -0.31 | 0.12 |
| pi3_s4/mono_depth_focal / 20–30 | 1964 | 100% | 14% | 32% | 59% | 84% | 1.65 | -0.03 | 0.13 |
| pi3_s4/mono_depth_focal / 30–50 | 3401 | 100% | 7% | 17% | 38% | 64% | 2.83 | -0.21 | 0.14 |
| pi3_shuf/mono_depth_focal / 0–10 | 242 | 100% | 37% | 81% | 99% | 100% | 0.59 | -0.22 | 0.08 |
| pi3_shuf/mono_depth_focal / 10–20 | 1433 | 100% | 24% | 51% | 80% | 94% | 0.98 | -0.37 | 0.11 |
| pi3_shuf/mono_depth_focal / 20–30 | 1964 | 100% | 14% | 31% | 57% | 83% | 1.65 | -0.12 | 0.12 |
| pi3_shuf/mono_depth_focal / 30–50 | 3401 | 100% | 8% | 18% | 38% | 63% | 2.83 | -0.39 | 0.14 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 10% | 25% | 48% | 4.23 | -2.81 | 0.17 |
| pi3_n1/mono_depth_focal / 40–60% | 802 | 100% | 8% | 17% | 39% | 65% | 2.73 | -1.15 | 0.22 |
| pi3_n1/mono_depth_focal / 60–80% | 1039 | 100% | 11% | 26% | 46% | 73% | 2.24 | -0.62 | 0.19 |
| pi3_n1/mono_depth_focal / 80–100% | 4092 | 100% | 17% | 36% | 60% | 83% | 1.53 | -0.44 | 0.10 |
| pi3_n2/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 11% | 25% | 48% | 4.20 | -2.82 | 0.16 |
| pi3_n2/mono_depth_focal / 40–60% | 802 | 100% | 7% | 19% | 40% | 67% | 2.65 | -0.91 | 0.22 |
| pi3_n2/mono_depth_focal / 60–80% | 1039 | 100% | 11% | 26% | 49% | 75% | 2.11 | -0.46 | 0.19 |
| pi3_n2/mono_depth_focal / 80–100% | 4092 | 100% | 16% | 37% | 62% | 84% | 1.48 | -0.38 | 0.10 |
| pi3_n4/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 12% | 27% | 50% | 3.99 | -2.59 | 0.16 |
| pi3_n4/mono_depth_focal / 40–60% | 802 | 100% | 7% | 18% | 41% | 70% | 2.42 | -0.89 | 0.22 |
| pi3_n4/mono_depth_focal / 60–80% | 1039 | 100% | 13% | 30% | 52% | 77% | 1.86 | -0.16 | 0.18 |
| pi3_n4/mono_depth_focal / 80–100% | 4092 | 100% | 18% | 38% | 64% | 84% | 1.40 | -0.20 | 0.10 |
| pi3_n8/mono_depth_focal / 0–40% | 1107 | 100% | 6% | 12% | 28% | 52% | 3.73 | -2.40 | 0.15 |
| pi3_n8/mono_depth_focal / 40–60% | 802 | 100% | 8% | 18% | 44% | 70% | 2.35 | -0.50 | 0.23 |
| pi3_n8/mono_depth_focal / 60–80% | 1039 | 100% | 13% | 31% | 53% | 78% | 1.73 | -0.08 | 0.19 |
| pi3_n8/mono_depth_focal / 80–100% | 4092 | 100% | 17% | 38% | 63% | 84% | 1.42 | -0.06 | 0.10 |
| pi3_s2/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 12% | 28% | 53% | 3.69 | -2.26 | 0.16 |
| pi3_s2/mono_depth_focal / 40–60% | 802 | 100% | 8% | 20% | 42% | 70% | 2.43 | -0.32 | 0.23 |
| pi3_s2/mono_depth_focal / 60–80% | 1039 | 100% | 13% | 30% | 54% | 78% | 1.77 | -0.04 | 0.19 |
| pi3_s2/mono_depth_focal / 80–100% | 4092 | 100% | 17% | 38% | 64% | 84% | 1.43 | -0.01 | 0.10 |
| pi3_s4/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 11% | 28% | 53% | 3.63 | -2.41 | 0.17 |
| pi3_s4/mono_depth_focal / 40–60% | 802 | 100% | 8% | 19% | 43% | 70% | 2.32 | -0.32 | 0.23 |
| pi3_s4/mono_depth_focal / 60–80% | 1039 | 100% | 11% | 29% | 54% | 78% | 1.81 | -0.04 | 0.19 |
| pi3_s4/mono_depth_focal / 80–100% | 4092 | 100% | 18% | 38% | 64% | 84% | 1.42 | +0.01 | 0.10 |
| pi3_shuf/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 12% | 28% | 52% | 3.78 | -2.39 | 0.16 |
| pi3_shuf/mono_depth_focal / 40–60% | 802 | 100% | 8% | 18% | 44% | 70% | 2.36 | -0.50 | 0.23 |
| pi3_shuf/mono_depth_focal / 60–80% | 1039 | 100% | 13% | 31% | 53% | 78% | 1.72 | -0.08 | 0.19 |
| pi3_shuf/mono_depth_focal / 80–100% | 4092 | 100% | 17% | 38% | 63% | 84% | 1.41 | -0.06 | 0.10 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / car, static | 3162 | 100% | 9% | 25% | 48% | 73% | 2.12 | -1.05 | 0.25 |
| pi3_n1/mono_depth_focal / car, moving | 2032 | 100% | 14% | 29% | 52% | 76% | 1.91 | -0.57 | 0.12 |
| pi3_n1/mono_depth_focal / pedestrian, static | 679 | 100% | 21% | 35% | 55% | 77% | 1.76 | -0.15 | 0.05 |
| pi3_n1/mono_depth_focal / pedestrian, moving | 1153 | 100% | 17% | 31% | 50% | 72% | 1.99 | -0.38 | 0.06 |
| pi3_n2/mono_depth_focal / car, static | 3162 | 100% | 9% | 26% | 50% | 74% | 2.00 | -0.87 | 0.25 |
| pi3_n2/mono_depth_focal / car, moving | 2032 | 100% | 14% | 30% | 52% | 76% | 1.84 | -0.54 | 0.12 |
| pi3_n2/mono_depth_focal / pedestrian, static | 679 | 100% | 18% | 34% | 56% | 79% | 1.76 | -0.10 | 0.05 |
| pi3_n2/mono_depth_focal / pedestrian, moving | 1153 | 100% | 16% | 33% | 53% | 74% | 1.84 | -0.27 | 0.06 |
| pi3_n4/mono_depth_focal / car, static | 3162 | 100% | 10% | 28% | 53% | 76% | 1.84 | -0.61 | 0.26 |
| pi3_n4/mono_depth_focal / car, moving | 2032 | 100% | 16% | 31% | 54% | 76% | 1.77 | -0.39 | 0.12 |
| pi3_n4/mono_depth_focal / pedestrian, static | 679 | 100% | 20% | 35% | 57% | 79% | 1.63 | -0.07 | 0.05 |
| pi3_n4/mono_depth_focal / pedestrian, moving | 1153 | 100% | 17% | 33% | 54% | 75% | 1.77 | -0.14 | 0.06 |
| pi3_n8/mono_depth_focal / car, static | 3162 | 100% | 10% | 28% | 54% | 77% | 1.77 | -0.47 | 0.26 |
| pi3_n8/mono_depth_focal / car, moving | 2032 | 100% | 15% | 31% | 54% | 75% | 1.76 | -0.25 | 0.12 |
| pi3_n8/mono_depth_focal / pedestrian, static | 679 | 100% | 20% | 34% | 56% | 80% | 1.67 | -0.02 | 0.05 |
| pi3_n8/mono_depth_focal / pedestrian, moving | 1153 | 100% | 17% | 34% | 54% | 74% | 1.75 | -0.07 | 0.06 |
| pi3_s2/mono_depth_focal / car, static | 3162 | 100% | 10% | 28% | 55% | 77% | 1.75 | -0.40 | 0.26 |
| pi3_s2/mono_depth_focal / car, moving | 2032 | 100% | 14% | 32% | 54% | 76% | 1.79 | -0.18 | 0.12 |
| pi3_s2/mono_depth_focal / pedestrian, static | 679 | 100% | 19% | 32% | 56% | 79% | 1.80 | +0.08 | 0.05 |
| pi3_s2/mono_depth_focal / pedestrian, moving | 1153 | 100% | 17% | 33% | 53% | 74% | 1.76 | +0.01 | 0.06 |
| pi3_s4/mono_depth_focal / car, static | 3162 | 100% | 11% | 28% | 54% | 78% | 1.75 | -0.36 | 0.26 |
| pi3_s4/mono_depth_focal / car, moving | 2032 | 100% | 14% | 32% | 54% | 76% | 1.79 | -0.16 | 0.12 |
| pi3_s4/mono_depth_focal / pedestrian, static | 679 | 100% | 19% | 33% | 56% | 79% | 1.74 | +0.12 | 0.05 |
| pi3_s4/mono_depth_focal / pedestrian, moving | 1153 | 100% | 18% | 34% | 53% | 75% | 1.84 | +0.06 | 0.06 |
| pi3_shuf/mono_depth_focal / car, static | 3162 | 100% | 10% | 28% | 54% | 77% | 1.75 | -0.47 | 0.26 |
| pi3_shuf/mono_depth_focal / car, moving | 2032 | 100% | 15% | 31% | 54% | 75% | 1.76 | -0.25 | 0.12 |
| pi3_shuf/mono_depth_focal / pedestrian, static | 679 | 100% | 20% | 34% | 56% | 80% | 1.68 | -0.04 | 0.05 |
| pi3_shuf/mono_depth_focal / pedestrian, moving | 1153 | 100% | 17% | 33% | 54% | 74% | 1.74 | -0.08 | 0.06 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 13% | 33% | 58% | 77% | 1.60 | -0.73 | 0.12 |
| pi3_n1/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 14% | 32% | 54% | 76% | 1.78 | -0.68 | 0.12 |
| pi3_n1/mono_depth_focal / 5 m/s and more | 4067 | 100% | 12% | 25% | 46% | 73% | 2.19 | -0.67 | 0.13 |
| pi3_n2/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 13% | 33% | 58% | 77% | 1.58 | -0.71 | 0.12 |
| pi3_n2/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 15% | 32% | 55% | 76% | 1.75 | -0.64 | 0.12 |
| pi3_n2/mono_depth_focal / 5 m/s and more | 4067 | 100% | 12% | 27% | 48% | 74% | 2.08 | -0.53 | 0.13 |
| pi3_n4/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 13% | 33% | 58% | 77% | 1.56 | -0.72 | 0.12 |
| pi3_n4/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 16% | 33% | 56% | 77% | 1.73 | -0.55 | 0.12 |
| pi3_n4/mono_depth_focal / 5 m/s and more | 4067 | 100% | 13% | 28% | 51% | 76% | 1.92 | -0.21 | 0.13 |
| pi3_n8/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 13% | 33% | 58% | 77% | 1.60 | -0.73 | 0.12 |
| pi3_n8/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 16% | 34% | 56% | 77% | 1.62 | -0.46 | 0.12 |
| pi3_n8/mono_depth_focal / 5 m/s and more | 4067 | 100% | 12% | 28% | 52% | 76% | 1.88 | +0.01 | 0.13 |
| pi3_s2/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 12% | 33% | 59% | 77% | 1.61 | -0.77 | 0.12 |
| pi3_s2/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 16% | 34% | 56% | 77% | 1.67 | -0.35 | 0.12 |
| pi3_s2/mono_depth_focal / 5 m/s and more | 4067 | 100% | 13% | 28% | 52% | 76% | 1.90 | +0.07 | 0.13 |
| pi3_s4/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 13% | 33% | 59% | 78% | 1.60 | -0.80 | 0.12 |
| pi3_s4/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 16% | 33% | 56% | 78% | 1.64 | -0.29 | 0.12 |
| pi3_s4/mono_depth_focal / 5 m/s and more | 4067 | 100% | 13% | 28% | 52% | 76% | 1.91 | +0.09 | 0.13 |
| pi3_shuf/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 13% | 33% | 58% | 76% | 1.59 | -0.73 | 0.12 |
| pi3_shuf/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 16% | 34% | 56% | 76% | 1.63 | -0.47 | 0.12 |
| pi3_shuf/mono_depth_focal / 5 m/s and more | 4067 | 100% | 13% | 28% | 52% | 76% | 1.88 | -0.01 | 0.13 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / none | 717 | 100% | 8% | 21% | 48% | 74% | 2.05 | -0.53 | 0.33 |
| pi3_n1/mono_depth_focal / up to 2% | 2801 | 100% | 12% | 25% | 46% | 72% | 2.23 | -0.64 | 0.12 |
| pi3_n1/mono_depth_focal / over 2% | 3522 | 100% | 15% | 32% | 54% | 75% | 1.78 | -0.75 | 0.11 |
| pi3_n2/mono_depth_focal / none | 717 | 100% | 6% | 22% | 49% | 74% | 2.10 | -0.57 | 0.32 |
| pi3_n2/mono_depth_focal / up to 2% | 2801 | 100% | 11% | 27% | 48% | 75% | 2.08 | -0.46 | 0.11 |
| pi3_n2/mono_depth_focal / over 2% | 3522 | 100% | 15% | 32% | 55% | 75% | 1.70 | -0.70 | 0.12 |
| pi3_n4/mono_depth_focal / none | 717 | 100% | 7% | 24% | 52% | 76% | 1.91 | -0.53 | 0.32 |
| pi3_n4/mono_depth_focal / up to 2% | 2801 | 100% | 13% | 28% | 52% | 76% | 1.93 | -0.13 | 0.12 |
| pi3_n4/mono_depth_focal / over 2% | 3522 | 100% | 16% | 34% | 56% | 77% | 1.67 | -0.58 | 0.12 |
| pi3_n8/mono_depth_focal / none | 717 | 100% | 7% | 23% | 53% | 77% | 1.88 | -0.45 | 0.32 |
| pi3_n8/mono_depth_focal / up to 2% | 2801 | 100% | 12% | 27% | 51% | 76% | 1.90 | +0.03 | 0.12 |
| pi3_n8/mono_depth_focal / over 2% | 3522 | 100% | 16% | 34% | 56% | 77% | 1.61 | -0.45 | 0.12 |
| pi3_s2/mono_depth_focal / none | 717 | 100% | 7% | 23% | 53% | 77% | 1.87 | -0.28 | 0.32 |
| pi3_s2/mono_depth_focal / up to 2% | 2801 | 100% | 12% | 28% | 52% | 76% | 1.92 | +0.10 | 0.12 |
| pi3_s2/mono_depth_focal / over 2% | 3522 | 100% | 16% | 34% | 57% | 77% | 1.63 | -0.42 | 0.12 |
| pi3_s4/mono_depth_focal / none | 717 | 100% | 8% | 22% | 52% | 79% | 1.92 | -0.18 | 0.32 |
| pi3_s4/mono_depth_focal / up to 2% | 2801 | 100% | 12% | 28% | 52% | 76% | 1.92 | +0.10 | 0.12 |
| pi3_s4/mono_depth_focal / over 2% | 3522 | 100% | 16% | 34% | 57% | 77% | 1.61 | -0.37 | 0.12 |
| pi3_shuf/mono_depth_focal / none | 717 | 100% | 7% | 23% | 53% | 77% | 1.87 | -0.42 | 0.32 |
| pi3_shuf/mono_depth_focal / up to 2% | 2801 | 100% | 12% | 27% | 51% | 76% | 1.90 | +0.02 | 0.12 |
| pi3_shuf/mono_depth_focal / over 2% | 3522 | 100% | 16% | 34% | 56% | 77% | 1.60 | -0.46 | 0.12 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / day | 6589 | 100% | 13% | 28% | 51% | 75% | 1.97 | -0.66 | 0.13 |
| pi3_n1/mono_depth_focal / night | 451 | 100% | 15% | 26% | 41% | 62% | 2.63 | -1.12 | 0.13 |
| pi3_n2/mono_depth_focal / day | 6589 | 100% | 12% | 29% | 52% | 76% | 1.89 | -0.59 | 0.12 |
| pi3_n2/mono_depth_focal / night | 451 | 100% | 13% | 28% | 45% | 63% | 2.40 | -0.83 | 0.13 |
| pi3_n4/mono_depth_focal / day | 6589 | 100% | 14% | 31% | 54% | 77% | 1.78 | -0.40 | 0.13 |
| pi3_n4/mono_depth_focal / night | 451 | 100% | 16% | 29% | 48% | 64% | 2.18 | -0.58 | 0.14 |
| pi3_n8/mono_depth_focal / day | 6589 | 100% | 13% | 30% | 54% | 77% | 1.72 | -0.26 | 0.13 |
| pi3_n8/mono_depth_focal / night | 451 | 100% | 16% | 31% | 46% | 65% | 2.31 | -0.45 | 0.14 |
| pi3_s2/mono_depth_focal / day | 6589 | 100% | 13% | 30% | 55% | 77% | 1.76 | -0.19 | 0.13 |
| pi3_s2/mono_depth_focal / night | 451 | 100% | 15% | 32% | 48% | 66% | 2.10 | -0.50 | 0.14 |
| pi3_s4/mono_depth_focal / day | 6589 | 100% | 14% | 30% | 55% | 78% | 1.77 | -0.15 | 0.13 |
| pi3_s4/mono_depth_focal / night | 451 | 100% | 16% | 33% | 49% | 65% | 2.05 | -0.50 | 0.13 |
| pi3_shuf/mono_depth_focal / day | 6589 | 100% | 14% | 30% | 55% | 77% | 1.72 | -0.26 | 0.13 |
| pi3_shuf/mono_depth_focal / night | 451 | 100% | 16% | 31% | 46% | 65% | 2.32 | -0.46 | 0.14 |

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / day_clear | 5403 | 100% | 13% | 30% | 52% | 76% | 1.86 | -0.60 | 0.11 |
| pi3_n1/mono_depth_focal / night | 451 | 100% | 15% | 26% | 41% | 62% | 2.63 | -1.12 | 0.13 |
| pi3_n1/mono_depth_focal / rain | 1186 | 100% | 9% | 22% | 44% | 72% | 2.26 | -1.07 | 0.19 |
| pi3_n2/mono_depth_focal / day_clear | 5403 | 100% | 13% | 30% | 53% | 76% | 1.81 | -0.54 | 0.11 |
| pi3_n2/mono_depth_focal / night | 451 | 100% | 13% | 28% | 45% | 63% | 2.40 | -0.83 | 0.13 |
| pi3_n2/mono_depth_focal / rain | 1186 | 100% | 10% | 24% | 46% | 74% | 2.22 | -0.93 | 0.19 |
| pi3_n4/mono_depth_focal / day_clear | 5403 | 100% | 14% | 31% | 55% | 77% | 1.75 | -0.36 | 0.12 |
| pi3_n4/mono_depth_focal / night | 451 | 100% | 16% | 29% | 48% | 64% | 2.18 | -0.58 | 0.14 |
| pi3_n4/mono_depth_focal / rain | 1186 | 100% | 11% | 27% | 51% | 77% | 1.96 | -0.59 | 0.19 |
| pi3_n8/mono_depth_focal / day_clear | 5403 | 100% | 14% | 31% | 55% | 77% | 1.70 | -0.24 | 0.11 |
| pi3_n8/mono_depth_focal / night | 451 | 100% | 16% | 31% | 46% | 65% | 2.31 | -0.45 | 0.14 |
| pi3_n8/mono_depth_focal / rain | 1186 | 100% | 11% | 26% | 52% | 78% | 1.87 | -0.37 | 0.19 |
| pi3_s2/mono_depth_focal / day_clear | 5403 | 100% | 14% | 31% | 55% | 77% | 1.74 | -0.16 | 0.11 |
| pi3_s2/mono_depth_focal / night | 451 | 100% | 15% | 32% | 48% | 66% | 2.10 | -0.50 | 0.14 |
| pi3_s2/mono_depth_focal / rain | 1186 | 100% | 10% | 27% | 53% | 77% | 1.84 | -0.32 | 0.19 |
| pi3_s4/mono_depth_focal / day_clear | 5403 | 100% | 14% | 31% | 55% | 78% | 1.74 | -0.13 | 0.12 |
| pi3_s4/mono_depth_focal / night | 451 | 100% | 16% | 33% | 49% | 65% | 2.05 | -0.50 | 0.13 |
| pi3_s4/mono_depth_focal / rain | 1186 | 100% | 11% | 27% | 52% | 77% | 1.93 | -0.29 | 0.19 |
| pi3_shuf/mono_depth_focal / day_clear | 5403 | 100% | 14% | 31% | 55% | 77% | 1.70 | -0.24 | 0.11 |
| pi3_shuf/mono_depth_focal / night | 451 | 100% | 16% | 31% | 46% | 65% | 2.32 | -0.46 | 0.14 |
| pi3_shuf/mono_depth_focal / rain | 1186 | 100% | 11% | 26% | 52% | 78% | 1.87 | -0.37 | 0.19 |

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / boston-seaport | 4093 | 100% | 10% | 26% | 50% | 75% | 2.00 | -0.98 | 0.15 |
| pi3_n1/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 15% | 26% | 41% | 62% | 2.63 | -1.12 | 0.13 |
| pi3_n1/mono_depth_focal / singapore-onenorth | 1564 | 100% | 17% | 31% | 52% | 76% | 1.92 | -0.43 | 0.08 |
| pi3_n1/mono_depth_focal / singapore-queenstown | 932 | 100% | 15% | 33% | 52% | 73% | 1.89 | +0.04 | 0.13 |
| pi3_n2/mono_depth_focal / boston-seaport | 4093 | 100% | 11% | 27% | 51% | 75% | 1.95 | -0.86 | 0.15 |
| pi3_n2/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 13% | 28% | 45% | 63% | 2.40 | -0.83 | 0.13 |
| pi3_n2/mono_depth_focal / singapore-onenorth | 1564 | 100% | 15% | 32% | 54% | 78% | 1.81 | -0.44 | 0.08 |
| pi3_n2/mono_depth_focal / singapore-queenstown | 932 | 100% | 15% | 33% | 53% | 75% | 1.83 | +0.12 | 0.13 |
| pi3_n4/mono_depth_focal / boston-seaport | 4093 | 100% | 12% | 29% | 53% | 76% | 1.81 | -0.59 | 0.15 |
| pi3_n4/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 16% | 29% | 48% | 64% | 2.18 | -0.58 | 0.14 |
| pi3_n4/mono_depth_focal / singapore-onenorth | 1564 | 100% | 17% | 34% | 55% | 79% | 1.74 | -0.34 | 0.08 |
| pi3_n4/mono_depth_focal / singapore-queenstown | 932 | 100% | 15% | 34% | 55% | 75% | 1.71 | +0.21 | 0.13 |
| pi3_n8/mono_depth_focal / boston-seaport | 4093 | 100% | 12% | 28% | 54% | 77% | 1.76 | -0.44 | 0.15 |
| pi3_n8/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 16% | 31% | 46% | 65% | 2.31 | -0.45 | 0.14 |
| pi3_n8/mono_depth_focal / singapore-onenorth | 1564 | 100% | 17% | 34% | 56% | 79% | 1.67 | -0.23 | 0.08 |
| pi3_n8/mono_depth_focal / singapore-queenstown | 932 | 100% | 15% | 33% | 55% | 76% | 1.64 | +0.25 | 0.13 |
| pi3_s2/mono_depth_focal / boston-seaport | 4093 | 100% | 12% | 29% | 54% | 76% | 1.75 | -0.35 | 0.15 |
| pi3_s2/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 15% | 32% | 48% | 66% | 2.10 | -0.50 | 0.14 |
| pi3_s2/mono_depth_focal / singapore-onenorth | 1564 | 100% | 16% | 31% | 55% | 80% | 1.80 | -0.12 | 0.08 |
| pi3_s2/mono_depth_focal / singapore-queenstown | 932 | 100% | 16% | 33% | 56% | 77% | 1.71 | +0.26 | 0.13 |
| pi3_s4/mono_depth_focal / boston-seaport | 4093 | 100% | 12% | 29% | 54% | 77% | 1.81 | -0.32 | 0.15 |
| pi3_s4/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 16% | 33% | 49% | 65% | 2.05 | -0.50 | 0.13 |
| pi3_s4/mono_depth_focal / singapore-onenorth | 1564 | 100% | 17% | 32% | 57% | 81% | 1.76 | -0.03 | 0.08 |
| pi3_s4/mono_depth_focal / singapore-queenstown | 932 | 100% | 17% | 34% | 54% | 77% | 1.68 | +0.26 | 0.13 |
| pi3_shuf/mono_depth_focal / boston-seaport | 4093 | 100% | 12% | 28% | 54% | 76% | 1.75 | -0.43 | 0.15 |
| pi3_shuf/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 16% | 31% | 46% | 65% | 2.32 | -0.46 | 0.14 |
| pi3_shuf/mono_depth_focal / singapore-onenorth | 1564 | 100% | 17% | 34% | 56% | 79% | 1.68 | -0.23 | 0.08 |
| pi3_shuf/mono_depth_focal / singapore-queenstown | 932 | 100% | 15% | 34% | 55% | 76% | 1.65 | +0.25 | 0.13 |

## `center_q`

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / car | 5207 | 100% | 14% | 30% | 51% | 74% | 1.95 | -0.23 | 0.12 |
| pi3_n1/mono_depth_focal / pedestrian | 1833 | 100% | 18% | 32% | 50% | 72% | 2.01 | -0.83 | 0.05 |
| pi3_n2/mono_depth_focal / car | 5207 | 100% | 15% | 31% | 52% | 75% | 1.87 | -0.15 | 0.12 |
| pi3_n2/mono_depth_focal / pedestrian | 1833 | 100% | 18% | 33% | 52% | 75% | 1.90 | -0.75 | 0.05 |
| pi3_n4/mono_depth_focal / car | 5207 | 100% | 15% | 32% | 54% | 76% | 1.79 | +0.06 | 0.12 |
| pi3_n4/mono_depth_focal / pedestrian | 1833 | 100% | 18% | 33% | 54% | 77% | 1.81 | -0.61 | 0.05 |
| pi3_n8/mono_depth_focal / car | 5207 | 100% | 15% | 31% | 53% | 76% | 1.83 | +0.20 | 0.12 |
| pi3_n8/mono_depth_focal / pedestrian | 1833 | 100% | 19% | 34% | 54% | 77% | 1.80 | -0.51 | 0.05 |
| pi3_s2/mono_depth_focal / car | 5207 | 100% | 14% | 30% | 53% | 76% | 1.85 | +0.27 | 0.12 |
| pi3_s2/mono_depth_focal / pedestrian | 1833 | 100% | 18% | 33% | 53% | 77% | 1.84 | -0.44 | 0.05 |
| pi3_s4/mono_depth_focal / car | 5207 | 100% | 14% | 30% | 53% | 76% | 1.82 | +0.30 | 0.12 |
| pi3_s4/mono_depth_focal / pedestrian | 1833 | 100% | 18% | 33% | 53% | 76% | 1.83 | -0.44 | 0.05 |
| pi3_shuf/mono_depth_focal / car | 5207 | 100% | 14% | 31% | 53% | 76% | 1.84 | +0.20 | 0.12 |
| pi3_shuf/mono_depth_focal / pedestrian | 1833 | 100% | 18% | 34% | 54% | 76% | 1.78 | -0.52 | 0.05 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| pi3_n1/mono_depth_focal / car | 30% [27%, 33%] | 51% [48%, 54%] | 74% [71%, 76%] | 1.95 [1.77, 2.15] |
| pi3_n1/mono_depth_focal / pedestrian | 32% [26%, 38%] | 50% [44%, 56%] | 72% [67%, 77%] | 2.01 [1.64, 2.34] |
| pi3_n2/mono_depth_focal / car | 31% [28%, 34%] | 52% [49%, 55%] | 75% [72%, 78%] | 1.87 [1.69, 2.07] |
| pi3_n2/mono_depth_focal / pedestrian | 33% [27%, 40%] | 52% [46%, 58%] | 75% [70%, 79%] | 1.90 [1.52, 2.26] |
| pi3_n4/mono_depth_focal / car | 32% [29%, 35%] | 54% [50%, 57%] | 76% [72%, 78%] | 1.79 [1.63, 2.02] |
| pi3_n4/mono_depth_focal / pedestrian | 33% [27%, 40%] | 54% [48%, 60%] | 77% [72%, 81%] | 1.81 [1.44, 2.15] |
| pi3_n8/mono_depth_focal / car | 31% [27%, 34%] | 53% [49%, 56%] | 76% [73%, 79%] | 1.83 [1.67, 2.04] |
| pi3_n8/mono_depth_focal / pedestrian | 34% [28%, 40%] | 54% [47%, 60%] | 77% [72%, 81%] | 1.80 [1.46, 2.14] |
| pi3_s2/mono_depth_focal / car | 30% [27%, 33%] | 53% [49%, 57%] | 76% [73%, 79%] | 1.85 [1.69, 2.05] |
| pi3_s2/mono_depth_focal / pedestrian | 33% [28%, 39%] | 53% [47%, 58%] | 77% [72%, 81%] | 1.84 [1.52, 2.18] |
| pi3_s4/mono_depth_focal / car | 30% [27%, 34%] | 53% [49%, 57%] | 76% [73%, 79%] | 1.82 [1.65, 2.05] |
| pi3_s4/mono_depth_focal / pedestrian | 33% [27%, 39%] | 53% [47%, 59%] | 76% [72%, 80%] | 1.83 [1.49, 2.21] |
| pi3_shuf/mono_depth_focal / car | 31% [28%, 34%] | 53% [49%, 56%] | 76% [73%, 79%] | 1.84 [1.67, 2.06] |
| pi3_shuf/mono_depth_focal / pedestrian | 34% [28%, 40%] | 54% [47%, 60%] | 76% [72%, 81%] | 1.78 [1.47, 2.15] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / 0–10 | 242 | 100% | 35% | 89% | 100% | 100% | 0.60 | +0.19 | 0.10 |
| pi3_n1/mono_depth_focal / 10–20 | 1433 | 100% | 30% | 56% | 82% | 95% | 0.86 | -0.07 | 0.10 |
| pi3_n1/mono_depth_focal / 20–30 | 1964 | 100% | 15% | 30% | 53% | 79% | 1.87 | -0.36 | 0.09 |
| pi3_n1/mono_depth_focal / 30–50 | 3401 | 100% | 8% | 16% | 33% | 59% | 3.18 | -1.23 | 0.09 |
| pi3_n2/mono_depth_focal / 0–10 | 242 | 100% | 36% | 88% | 100% | 100% | 0.60 | +0.18 | 0.10 |
| pi3_n2/mono_depth_focal / 10–20 | 1433 | 100% | 31% | 56% | 83% | 95% | 0.86 | +0.03 | 0.10 |
| pi3_n2/mono_depth_focal / 20–30 | 1964 | 100% | 14% | 31% | 55% | 81% | 1.78 | -0.24 | 0.09 |
| pi3_n2/mono_depth_focal / 30–50 | 3401 | 100% | 9% | 18% | 34% | 61% | 3.04 | -1.01 | 0.09 |
| pi3_n4/mono_depth_focal / 0–10 | 242 | 100% | 36% | 88% | 100% | 100% | 0.60 | +0.16 | 0.10 |
| pi3_n4/mono_depth_focal / 10–20 | 1433 | 100% | 30% | 56% | 82% | 95% | 0.87 | +0.13 | 0.10 |
| pi3_n4/mono_depth_focal / 20–30 | 1964 | 100% | 14% | 30% | 57% | 83% | 1.70 | -0.05 | 0.09 |
| pi3_n4/mono_depth_focal / 30–50 | 3401 | 100% | 9% | 19% | 37% | 62% | 2.90 | -0.62 | 0.09 |
| pi3_n8/mono_depth_focal / 0–10 | 242 | 100% | 36% | 88% | 100% | 100% | 0.61 | +0.20 | 0.10 |
| pi3_n8/mono_depth_focal / 10–20 | 1433 | 100% | 30% | 55% | 83% | 95% | 0.88 | +0.15 | 0.10 |
| pi3_n8/mono_depth_focal / 20–30 | 1964 | 100% | 14% | 30% | 56% | 83% | 1.74 | +0.12 | 0.09 |
| pi3_n8/mono_depth_focal / 30–50 | 3401 | 100% | 9% | 19% | 36% | 63% | 2.85 | -0.35 | 0.09 |
| pi3_s2/mono_depth_focal / 0–10 | 242 | 100% | 34% | 88% | 100% | 100% | 0.61 | +0.19 | 0.10 |
| pi3_s2/mono_depth_focal / 10–20 | 1433 | 100% | 30% | 55% | 83% | 95% | 0.87 | +0.20 | 0.10 |
| pi3_s2/mono_depth_focal / 20–30 | 1964 | 100% | 14% | 29% | 55% | 83% | 1.77 | +0.23 | 0.09 |
| pi3_s2/mono_depth_focal / 30–50 | 3401 | 100% | 8% | 18% | 36% | 63% | 2.87 | -0.26 | 0.09 |
| pi3_s4/mono_depth_focal / 0–10 | 242 | 100% | 33% | 89% | 100% | 100% | 0.61 | +0.19 | 0.10 |
| pi3_s4/mono_depth_focal / 10–20 | 1433 | 100% | 29% | 55% | 82% | 95% | 0.88 | +0.18 | 0.10 |
| pi3_s4/mono_depth_focal / 20–30 | 1964 | 100% | 14% | 29% | 56% | 83% | 1.77 | +0.20 | 0.09 |
| pi3_s4/mono_depth_focal / 30–50 | 3401 | 100% | 9% | 18% | 36% | 63% | 2.91 | -0.19 | 0.09 |
| pi3_shuf/mono_depth_focal / 0–10 | 242 | 100% | 36% | 87% | 100% | 100% | 0.61 | +0.20 | 0.10 |
| pi3_shuf/mono_depth_focal / 10–20 | 1433 | 100% | 30% | 55% | 83% | 95% | 0.88 | +0.15 | 0.10 |
| pi3_shuf/mono_depth_focal / 20–30 | 1964 | 100% | 14% | 30% | 56% | 83% | 1.74 | +0.11 | 0.09 |
| pi3_shuf/mono_depth_focal / 30–50 | 3401 | 100% | 9% | 19% | 35% | 63% | 2.85 | -0.36 | 0.09 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 11% | 24% | 47% | 4.26 | -3.37 | 0.10 |
| pi3_n1/mono_depth_focal / 40–60% | 802 | 100% | 8% | 19% | 39% | 65% | 2.62 | -1.31 | 0.11 |
| pi3_n1/mono_depth_focal / 60–80% | 1039 | 100% | 11% | 25% | 47% | 73% | 2.15 | -0.60 | 0.10 |
| pi3_n1/mono_depth_focal / 80–100% | 4092 | 100% | 20% | 40% | 61% | 82% | 1.40 | +0.02 | 0.08 |
| pi3_n2/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 11% | 25% | 49% | 4.12 | -3.23 | 0.10 |
| pi3_n2/mono_depth_focal / 40–60% | 802 | 100% | 9% | 21% | 41% | 68% | 2.54 | -1.23 | 0.11 |
| pi3_n2/mono_depth_focal / 60–80% | 1039 | 100% | 13% | 27% | 50% | 75% | 2.01 | -0.43 | 0.10 |
| pi3_n2/mono_depth_focal / 80–100% | 4092 | 100% | 20% | 41% | 62% | 84% | 1.35 | +0.09 | 0.08 |
| pi3_n4/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 13% | 26% | 50% | 3.95 | -3.10 | 0.10 |
| pi3_n4/mono_depth_focal / 40–60% | 802 | 100% | 7% | 21% | 43% | 69% | 2.45 | -1.04 | 0.11 |
| pi3_n4/mono_depth_focal / 60–80% | 1039 | 100% | 15% | 29% | 52% | 78% | 1.88 | -0.12 | 0.10 |
| pi3_n4/mono_depth_focal / 80–100% | 4092 | 100% | 20% | 40% | 64% | 84% | 1.33 | +0.24 | 0.08 |
| pi3_n8/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 12% | 26% | 53% | 3.76 | -2.87 | 0.10 |
| pi3_n8/mono_depth_focal / 40–60% | 802 | 100% | 8% | 20% | 42% | 71% | 2.41 | -0.80 | 0.11 |
| pi3_n8/mono_depth_focal / 60–80% | 1039 | 100% | 15% | 30% | 55% | 78% | 1.76 | +0.03 | 0.10 |
| pi3_n8/mono_depth_focal / 80–100% | 4092 | 100% | 20% | 39% | 62% | 83% | 1.39 | +0.37 | 0.08 |
| pi3_s2/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 12% | 28% | 52% | 3.74 | -2.75 | 0.10 |
| pi3_s2/mono_depth_focal / 40–60% | 802 | 100% | 8% | 19% | 42% | 70% | 2.42 | -0.65 | 0.11 |
| pi3_s2/mono_depth_focal / 60–80% | 1039 | 100% | 14% | 29% | 53% | 79% | 1.84 | +0.09 | 0.10 |
| pi3_s2/mono_depth_focal / 80–100% | 4092 | 100% | 20% | 39% | 62% | 83% | 1.43 | +0.41 | 0.08 |
| pi3_s4/mono_depth_focal / 0–40% | 1107 | 100% | 6% | 12% | 27% | 52% | 3.84 | -2.93 | 0.10 |
| pi3_s4/mono_depth_focal / 40–60% | 802 | 100% | 10% | 20% | 43% | 71% | 2.34 | -0.55 | 0.12 |
| pi3_s4/mono_depth_focal / 60–80% | 1039 | 100% | 13% | 29% | 54% | 79% | 1.81 | +0.13 | 0.10 |
| pi3_s4/mono_depth_focal / 80–100% | 4092 | 100% | 19% | 39% | 62% | 83% | 1.41 | +0.45 | 0.08 |
| pi3_shuf/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 12% | 26% | 53% | 3.78 | -2.86 | 0.10 |
| pi3_shuf/mono_depth_focal / 40–60% | 802 | 100% | 8% | 21% | 42% | 71% | 2.39 | -0.78 | 0.11 |
| pi3_shuf/mono_depth_focal / 60–80% | 1039 | 100% | 14% | 30% | 55% | 78% | 1.77 | +0.02 | 0.10 |
| pi3_shuf/mono_depth_focal / 80–100% | 4092 | 100% | 20% | 39% | 62% | 84% | 1.39 | +0.37 | 0.08 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / car, static | 3162 | 100% | 14% | 29% | 50% | 73% | 2.02 | -0.53 | 0.14 |
| pi3_n1/mono_depth_focal / car, moving | 2032 | 100% | 15% | 32% | 53% | 75% | 1.83 | +0.21 | 0.10 |
| pi3_n1/mono_depth_focal / pedestrian, static | 679 | 100% | 21% | 35% | 53% | 78% | 1.88 | -0.58 | 0.04 |
| pi3_n1/mono_depth_focal / pedestrian, moving | 1153 | 100% | 16% | 30% | 48% | 69% | 2.12 | -0.98 | 0.05 |
| pi3_n2/mono_depth_focal / car, static | 3162 | 100% | 15% | 30% | 51% | 75% | 1.92 | -0.36 | 0.14 |
| pi3_n2/mono_depth_focal / car, moving | 2032 | 100% | 16% | 33% | 54% | 76% | 1.77 | +0.27 | 0.10 |
| pi3_n2/mono_depth_focal / pedestrian, static | 679 | 100% | 20% | 34% | 54% | 79% | 1.78 | -0.57 | 0.04 |
| pi3_n2/mono_depth_focal / pedestrian, moving | 1153 | 100% | 16% | 33% | 51% | 72% | 1.95 | -0.85 | 0.05 |
| pi3_n4/mono_depth_focal / car, static | 3162 | 100% | 15% | 32% | 54% | 76% | 1.80 | -0.18 | 0.14 |
| pi3_n4/mono_depth_focal / car, moving | 2032 | 100% | 15% | 32% | 54% | 76% | 1.76 | +0.43 | 0.10 |
| pi3_n4/mono_depth_focal / pedestrian, static | 679 | 100% | 20% | 33% | 55% | 80% | 1.81 | -0.61 | 0.04 |
| pi3_n4/mono_depth_focal / pedestrian, moving | 1153 | 100% | 17% | 33% | 54% | 75% | 1.81 | -0.60 | 0.05 |
| pi3_n8/mono_depth_focal / car, static | 3162 | 100% | 14% | 31% | 53% | 77% | 1.81 | -0.05 | 0.14 |
| pi3_n8/mono_depth_focal / car, moving | 2032 | 100% | 15% | 31% | 53% | 75% | 1.87 | +0.57 | 0.10 |
| pi3_n8/mono_depth_focal / pedestrian, static | 679 | 100% | 20% | 32% | 55% | 80% | 1.80 | -0.48 | 0.04 |
| pi3_n8/mono_depth_focal / pedestrian, moving | 1153 | 100% | 18% | 35% | 53% | 75% | 1.80 | -0.55 | 0.05 |
| pi3_s2/mono_depth_focal / car, static | 3162 | 100% | 14% | 30% | 54% | 77% | 1.81 | +0.04 | 0.14 |
| pi3_s2/mono_depth_focal / car, moving | 2032 | 100% | 14% | 30% | 53% | 75% | 1.90 | +0.63 | 0.10 |
| pi3_s2/mono_depth_focal / pedestrian, static | 679 | 100% | 19% | 32% | 53% | 79% | 1.87 | -0.41 | 0.04 |
| pi3_s2/mono_depth_focal / pedestrian, moving | 1153 | 100% | 18% | 34% | 53% | 75% | 1.77 | -0.47 | 0.05 |
| pi3_s4/mono_depth_focal / car, static | 3162 | 100% | 14% | 30% | 54% | 77% | 1.80 | +0.06 | 0.14 |
| pi3_s4/mono_depth_focal / car, moving | 2032 | 100% | 14% | 30% | 52% | 75% | 1.84 | +0.64 | 0.10 |
| pi3_s4/mono_depth_focal / pedestrian, static | 679 | 100% | 19% | 33% | 55% | 79% | 1.80 | -0.41 | 0.04 |
| pi3_s4/mono_depth_focal / pedestrian, moving | 1153 | 100% | 18% | 33% | 52% | 75% | 1.86 | -0.44 | 0.05 |
| pi3_shuf/mono_depth_focal / car, static | 3162 | 100% | 14% | 31% | 53% | 77% | 1.82 | -0.04 | 0.14 |
| pi3_shuf/mono_depth_focal / car, moving | 2032 | 100% | 15% | 31% | 53% | 75% | 1.86 | +0.55 | 0.10 |
| pi3_shuf/mono_depth_focal / pedestrian, static | 679 | 100% | 20% | 32% | 55% | 80% | 1.77 | -0.50 | 0.04 |
| pi3_shuf/mono_depth_focal / pedestrian, moving | 1153 | 100% | 17% | 34% | 53% | 75% | 1.79 | -0.55 | 0.05 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 22% | 40% | 59% | 77% | 1.47 | -0.20 | 0.10 |
| pi3_n1/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 17% | 35% | 54% | 76% | 1.72 | -0.41 | 0.09 |
| pi3_n1/mono_depth_focal / 5 m/s and more | 4067 | 100% | 13% | 26% | 47% | 71% | 2.18 | -0.48 | 0.09 |
| pi3_n2/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 22% | 41% | 60% | 77% | 1.45 | -0.20 | 0.10 |
| pi3_n2/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 19% | 36% | 55% | 77% | 1.68 | -0.36 | 0.09 |
| pi3_n2/mono_depth_focal / 5 m/s and more | 4067 | 100% | 13% | 27% | 49% | 74% | 2.07 | -0.30 | 0.09 |
| pi3_n4/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 22% | 40% | 60% | 78% | 1.42 | -0.20 | 0.09 |
| pi3_n4/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 18% | 36% | 57% | 77% | 1.60 | -0.30 | 0.09 |
| pi3_n4/mono_depth_focal / 5 m/s and more | 4067 | 100% | 13% | 28% | 50% | 75% | 1.97 | -0.02 | 0.09 |
| pi3_n8/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 23% | 42% | 59% | 78% | 1.45 | -0.20 | 0.09 |
| pi3_n8/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 18% | 35% | 57% | 78% | 1.59 | -0.24 | 0.09 |
| pi3_n8/mono_depth_focal / 5 m/s and more | 4067 | 100% | 13% | 27% | 50% | 75% | 1.99 | +0.24 | 0.09 |
| pi3_s2/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 23% | 41% | 60% | 78% | 1.42 | -0.23 | 0.09 |
| pi3_s2/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 17% | 34% | 56% | 78% | 1.66 | -0.07 | 0.09 |
| pi3_s2/mono_depth_focal / 5 m/s and more | 4067 | 100% | 12% | 27% | 50% | 75% | 2.02 | +0.34 | 0.09 |
| pi3_s4/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 22% | 41% | 60% | 77% | 1.37 | -0.23 | 0.10 |
| pi3_s4/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 17% | 35% | 56% | 78% | 1.63 | -0.04 | 0.09 |
| pi3_s4/mono_depth_focal / 5 m/s and more | 4067 | 100% | 12% | 27% | 50% | 75% | 2.00 | +0.33 | 0.09 |
| pi3_shuf/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 23% | 42% | 59% | 78% | 1.44 | -0.20 | 0.09 |
| pi3_shuf/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 18% | 35% | 56% | 78% | 1.62 | -0.24 | 0.09 |
| pi3_shuf/mono_depth_focal / 5 m/s and more | 4067 | 100% | 12% | 27% | 50% | 75% | 2.01 | +0.24 | 0.09 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / none | 717 | 100% | 9% | 24% | 48% | 73% | 2.13 | -0.32 | 0.17 |
| pi3_n1/mono_depth_focal / up to 2% | 2801 | 100% | 14% | 26% | 46% | 72% | 2.23 | -0.37 | 0.08 |
| pi3_n1/mono_depth_focal / over 2% | 3522 | 100% | 18% | 36% | 55% | 75% | 1.67 | -0.38 | 0.09 |
| pi3_n2/mono_depth_focal / none | 717 | 100% | 10% | 23% | 48% | 74% | 2.12 | -0.33 | 0.17 |
| pi3_n2/mono_depth_focal / up to 2% | 2801 | 100% | 14% | 27% | 48% | 74% | 2.10 | -0.24 | 0.08 |
| pi3_n2/mono_depth_focal / over 2% | 3522 | 100% | 18% | 37% | 56% | 76% | 1.60 | -0.33 | 0.09 |
| pi3_n4/mono_depth_focal / none | 717 | 100% | 10% | 25% | 50% | 76% | 2.03 | -0.33 | 0.17 |
| pi3_n4/mono_depth_focal / up to 2% | 2801 | 100% | 14% | 29% | 50% | 75% | 1.99 | +0.08 | 0.08 |
| pi3_n4/mono_depth_focal / over 2% | 3522 | 100% | 18% | 36% | 57% | 77% | 1.61 | -0.22 | 0.09 |
| pi3_n8/mono_depth_focal / none | 717 | 100% | 9% | 24% | 50% | 77% | 1.98 | -0.21 | 0.16 |
| pi3_n8/mono_depth_focal / up to 2% | 2801 | 100% | 14% | 27% | 50% | 76% | 2.02 | +0.27 | 0.08 |
| pi3_n8/mono_depth_focal / over 2% | 3522 | 100% | 18% | 36% | 57% | 77% | 1.63 | -0.14 | 0.09 |
| pi3_s2/mono_depth_focal / none | 717 | 100% | 8% | 23% | 49% | 77% | 2.03 | -0.02 | 0.17 |
| pi3_s2/mono_depth_focal / up to 2% | 2801 | 100% | 14% | 27% | 50% | 75% | 2.04 | +0.32 | 0.08 |
| pi3_s2/mono_depth_focal / over 2% | 3522 | 100% | 18% | 35% | 57% | 77% | 1.63 | -0.07 | 0.09 |
| pi3_s4/mono_depth_focal / none | 717 | 100% | 9% | 25% | 50% | 78% | 2.00 | -0.01 | 0.17 |
| pi3_s4/mono_depth_focal / up to 2% | 2801 | 100% | 13% | 27% | 49% | 75% | 2.08 | +0.34 | 0.08 |
| pi3_s4/mono_depth_focal / over 2% | 3522 | 100% | 18% | 36% | 57% | 77% | 1.58 | -0.04 | 0.09 |
| pi3_shuf/mono_depth_focal / none | 717 | 100% | 8% | 25% | 50% | 78% | 2.02 | -0.23 | 0.16 |
| pi3_shuf/mono_depth_focal / up to 2% | 2801 | 100% | 13% | 27% | 50% | 75% | 2.03 | +0.26 | 0.08 |
| pi3_shuf/mono_depth_focal / over 2% | 3522 | 100% | 18% | 36% | 57% | 77% | 1.64 | -0.14 | 0.09 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / day | 6589 | 100% | 15% | 31% | 51% | 74% | 1.95 | -0.37 | 0.09 |
| pi3_n1/mono_depth_focal / night | 451 | 100% | 14% | 28% | 47% | 65% | 2.27 | -0.39 | 0.10 |
| pi3_n2/mono_depth_focal / day | 6589 | 100% | 16% | 32% | 52% | 76% | 1.86 | -0.30 | 0.09 |
| pi3_n2/mono_depth_focal / night | 451 | 100% | 17% | 32% | 49% | 67% | 2.04 | +0.01 | 0.10 |
| pi3_n4/mono_depth_focal / day | 6589 | 100% | 16% | 32% | 54% | 77% | 1.79 | -0.15 | 0.09 |
| pi3_n4/mono_depth_focal / night | 451 | 100% | 16% | 33% | 49% | 67% | 2.09 | +0.14 | 0.10 |
| pi3_n8/mono_depth_focal / day | 6589 | 100% | 16% | 31% | 53% | 77% | 1.81 | -0.04 | 0.09 |
| pi3_n8/mono_depth_focal / night | 451 | 100% | 14% | 34% | 50% | 66% | 2.05 | +0.37 | 0.10 |
| pi3_s2/mono_depth_focal / day | 6589 | 100% | 15% | 31% | 53% | 77% | 1.84 | +0.07 | 0.09 |
| pi3_s2/mono_depth_focal / night | 451 | 100% | 16% | 35% | 50% | 67% | 2.06 | +0.32 | 0.11 |
| pi3_s4/mono_depth_focal / day | 6589 | 100% | 15% | 31% | 53% | 77% | 1.82 | +0.09 | 0.09 |
| pi3_s4/mono_depth_focal / night | 451 | 100% | 14% | 35% | 51% | 68% | 1.82 | +0.32 | 0.11 |
| pi3_shuf/mono_depth_focal / day | 6589 | 100% | 15% | 31% | 53% | 77% | 1.82 | -0.04 | 0.09 |
| pi3_shuf/mono_depth_focal / night | 451 | 100% | 14% | 33% | 49% | 65% | 2.03 | +0.37 | 0.10 |

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / day_clear | 5403 | 100% | 16% | 32% | 52% | 75% | 1.89 | -0.32 | 0.08 |
| pi3_n1/mono_depth_focal / night | 451 | 100% | 14% | 28% | 47% | 65% | 2.27 | -0.39 | 0.10 |
| pi3_n1/mono_depth_focal / rain | 1186 | 100% | 13% | 25% | 46% | 70% | 2.25 | -0.70 | 0.11 |
| pi3_n2/mono_depth_focal / day_clear | 5403 | 100% | 16% | 33% | 53% | 76% | 1.80 | -0.27 | 0.08 |
| pi3_n2/mono_depth_focal / night | 451 | 100% | 17% | 32% | 49% | 67% | 2.04 | +0.01 | 0.10 |
| pi3_n2/mono_depth_focal / rain | 1186 | 100% | 13% | 27% | 47% | 73% | 2.14 | -0.52 | 0.11 |
| pi3_n4/mono_depth_focal / day_clear | 5403 | 100% | 16% | 33% | 55% | 77% | 1.75 | -0.12 | 0.09 |
| pi3_n4/mono_depth_focal / night | 451 | 100% | 16% | 33% | 49% | 67% | 2.09 | +0.14 | 0.10 |
| pi3_n4/mono_depth_focal / rain | 1186 | 100% | 13% | 28% | 50% | 76% | 1.95 | -0.25 | 0.11 |
| pi3_n8/mono_depth_focal / day_clear | 5403 | 100% | 16% | 32% | 54% | 77% | 1.78 | -0.04 | 0.09 |
| pi3_n8/mono_depth_focal / night | 451 | 100% | 14% | 34% | 50% | 66% | 2.05 | +0.37 | 0.10 |
| pi3_n8/mono_depth_focal / rain | 1186 | 100% | 14% | 27% | 50% | 77% | 1.98 | -0.03 | 0.11 |
| pi3_s2/mono_depth_focal / day_clear | 5403 | 100% | 16% | 31% | 54% | 77% | 1.80 | +0.07 | 0.09 |
| pi3_s2/mono_depth_focal / night | 451 | 100% | 16% | 35% | 50% | 67% | 2.06 | +0.32 | 0.11 |
| pi3_s2/mono_depth_focal / rain | 1186 | 100% | 11% | 27% | 52% | 76% | 1.94 | +0.09 | 0.11 |
| pi3_s4/mono_depth_focal / day_clear | 5403 | 100% | 16% | 32% | 54% | 77% | 1.77 | +0.09 | 0.09 |
| pi3_s4/mono_depth_focal / night | 451 | 100% | 14% | 35% | 51% | 68% | 1.82 | +0.32 | 0.11 |
| pi3_s4/mono_depth_focal / rain | 1186 | 100% | 12% | 27% | 50% | 76% | 2.02 | +0.07 | 0.11 |
| pi3_shuf/mono_depth_focal / day_clear | 5403 | 100% | 16% | 32% | 54% | 77% | 1.77 | -0.04 | 0.09 |
| pi3_shuf/mono_depth_focal / night | 451 | 100% | 14% | 33% | 49% | 65% | 2.03 | +0.37 | 0.10 |
| pi3_shuf/mono_depth_focal / rain | 1186 | 100% | 13% | 27% | 50% | 77% | 2.00 | -0.03 | 0.11 |

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / boston-seaport | 4093 | 100% | 15% | 31% | 51% | 74% | 1.95 | -0.53 | 0.10 |
| pi3_n1/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 14% | 28% | 47% | 65% | 2.27 | -0.39 | 0.10 |
| pi3_n1/mono_depth_focal / singapore-onenorth | 1564 | 100% | 17% | 32% | 51% | 75% | 1.94 | -0.55 | 0.06 |
| pi3_n1/mono_depth_focal / singapore-queenstown | 932 | 100% | 13% | 30% | 50% | 71% | 2.02 | +0.55 | 0.09 |
| pi3_n2/mono_depth_focal / boston-seaport | 4093 | 100% | 16% | 32% | 52% | 76% | 1.87 | -0.45 | 0.10 |
| pi3_n2/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 17% | 32% | 49% | 67% | 2.04 | +0.01 | 0.10 |
| pi3_n2/mono_depth_focal / singapore-onenorth | 1564 | 100% | 17% | 32% | 53% | 78% | 1.82 | -0.47 | 0.06 |
| pi3_n2/mono_depth_focal / singapore-queenstown | 932 | 100% | 13% | 29% | 52% | 73% | 1.92 | +0.61 | 0.09 |
| pi3_n4/mono_depth_focal / boston-seaport | 4093 | 100% | 16% | 33% | 54% | 76% | 1.81 | -0.22 | 0.10 |
| pi3_n4/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 16% | 33% | 49% | 67% | 2.09 | +0.14 | 0.10 |
| pi3_n4/mono_depth_focal / singapore-onenorth | 1564 | 100% | 17% | 32% | 56% | 79% | 1.72 | -0.38 | 0.06 |
| pi3_n4/mono_depth_focal / singapore-queenstown | 932 | 100% | 12% | 30% | 53% | 74% | 1.80 | +0.68 | 0.09 |
| pi3_n8/mono_depth_focal / boston-seaport | 4093 | 100% | 16% | 31% | 53% | 77% | 1.82 | -0.10 | 0.10 |
| pi3_n8/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 14% | 34% | 50% | 66% | 2.05 | +0.37 | 0.10 |
| pi3_n8/mono_depth_focal / singapore-onenorth | 1564 | 100% | 17% | 32% | 54% | 80% | 1.72 | -0.26 | 0.06 |
| pi3_n8/mono_depth_focal / singapore-queenstown | 932 | 100% | 13% | 29% | 53% | 75% | 1.86 | +0.67 | 0.09 |
| pi3_s2/mono_depth_focal / boston-seaport | 4093 | 100% | 15% | 31% | 53% | 76% | 1.82 | -0.01 | 0.11 |
| pi3_s2/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 16% | 35% | 50% | 67% | 2.06 | +0.32 | 0.11 |
| pi3_s2/mono_depth_focal / singapore-onenorth | 1564 | 100% | 16% | 30% | 53% | 79% | 1.84 | -0.16 | 0.06 |
| pi3_s2/mono_depth_focal / singapore-queenstown | 932 | 100% | 13% | 28% | 53% | 76% | 1.90 | +0.69 | 0.09 |
| pi3_s4/mono_depth_focal / boston-seaport | 4093 | 100% | 15% | 31% | 53% | 76% | 1.82 | +0.00 | 0.11 |
| pi3_s4/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 14% | 35% | 51% | 68% | 1.82 | +0.32 | 0.11 |
| pi3_s4/mono_depth_focal / singapore-onenorth | 1564 | 100% | 17% | 31% | 54% | 81% | 1.77 | -0.15 | 0.06 |
| pi3_s4/mono_depth_focal / singapore-queenstown | 932 | 100% | 13% | 30% | 51% | 74% | 1.93 | +0.66 | 0.09 |
| pi3_shuf/mono_depth_focal / boston-seaport | 4093 | 100% | 16% | 31% | 53% | 77% | 1.83 | -0.10 | 0.10 |
| pi3_shuf/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 14% | 33% | 49% | 65% | 2.03 | +0.37 | 0.10 |
| pi3_shuf/mono_depth_focal / singapore-onenorth | 1564 | 100% | 17% | 33% | 54% | 80% | 1.74 | -0.26 | 0.06 |
| pi3_shuf/mono_depth_focal / singapore-queenstown | 932 | 100% | 12% | 29% | 52% | 75% | 1.87 | +0.68 | 0.09 |

## `surface_core`

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / car | 5207 | 100% | 7% | 16% | 37% | 68% | 2.68 | -2.10 | 0.11 |
| pi3_n1/mono_depth_focal / pedestrian | 1833 | 100% | 18% | 31% | 48% | 73% | 2.12 | -0.96 | 0.04 |
| pi3_n2/mono_depth_focal / car | 5207 | 100% | 7% | 17% | 39% | 69% | 2.56 | -2.02 | 0.11 |
| pi3_n2/mono_depth_focal / pedestrian | 1833 | 100% | 17% | 32% | 51% | 74% | 1.93 | -0.92 | 0.05 |
| pi3_n4/mono_depth_focal / car | 5207 | 100% | 8% | 19% | 42% | 72% | 2.40 | -1.81 | 0.11 |
| pi3_n4/mono_depth_focal / pedestrian | 1833 | 100% | 18% | 33% | 52% | 76% | 1.88 | -0.80 | 0.05 |
| pi3_n8/mono_depth_focal / car | 5207 | 100% | 9% | 20% | 44% | 73% | 2.27 | -1.65 | 0.11 |
| pi3_n8/mono_depth_focal / pedestrian | 1833 | 100% | 18% | 33% | 53% | 76% | 1.82 | -0.72 | 0.05 |
| pi3_s2/mono_depth_focal / car | 5207 | 100% | 9% | 21% | 46% | 74% | 2.20 | -1.61 | 0.11 |
| pi3_s2/mono_depth_focal / pedestrian | 1833 | 100% | 18% | 32% | 52% | 76% | 1.86 | -0.64 | 0.05 |
| pi3_s4/mono_depth_focal / car | 5207 | 100% | 9% | 21% | 46% | 74% | 2.17 | -1.60 | 0.11 |
| pi3_s4/mono_depth_focal / pedestrian | 1833 | 100% | 19% | 33% | 52% | 76% | 1.88 | -0.59 | 0.05 |
| pi3_shuf/mono_depth_focal / car | 5207 | 100% | 9% | 20% | 44% | 73% | 2.27 | -1.66 | 0.11 |
| pi3_shuf/mono_depth_focal / pedestrian | 1833 | 100% | 18% | 33% | 53% | 76% | 1.83 | -0.72 | 0.05 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| pi3_n1/mono_depth_focal / car | 16% [13%, 18%] | 37% [34%, 42%] | 68% [64%, 71%] | 2.68 [2.44, 2.90] |
| pi3_n1/mono_depth_focal / pedestrian | 31% [25%, 37%] | 48% [42%, 55%] | 73% [68%, 77%] | 2.12 [1.73, 2.52] |
| pi3_n2/mono_depth_focal / car | 17% [14%, 19%] | 39% [35%, 43%] | 69% [66%, 73%] | 2.56 [2.32, 2.78] |
| pi3_n2/mono_depth_focal / pedestrian | 32% [26%, 39%] | 51% [45%, 57%] | 74% [70%, 78%] | 1.93 [1.54, 2.40] |
| pi3_n4/mono_depth_focal / car | 19% [16%, 22%] | 42% [38%, 46%] | 72% [69%, 75%] | 2.40 [2.16, 2.59] |
| pi3_n4/mono_depth_focal / pedestrian | 33% [27%, 40%] | 52% [46%, 59%] | 76% [71%, 80%] | 1.88 [1.50, 2.22] |
| pi3_n8/mono_depth_focal / car | 20% [17%, 23%] | 44% [40%, 48%] | 73% [70%, 76%] | 2.27 [2.07, 2.51] |
| pi3_n8/mono_depth_focal / pedestrian | 33% [26%, 40%] | 53% [47%, 59%] | 76% [71%, 80%] | 1.82 [1.53, 2.24] |
| pi3_s2/mono_depth_focal / car | 21% [18%, 24%] | 46% [41%, 50%] | 74% [71%, 78%] | 2.20 [2.01, 2.45] |
| pi3_s2/mono_depth_focal / pedestrian | 32% [27%, 38%] | 52% [46%, 58%] | 76% [71%, 80%] | 1.86 [1.56, 2.26] |
| pi3_s4/mono_depth_focal / car | 21% [18%, 24%] | 46% [42%, 50%] | 74% [71%, 78%] | 2.17 [1.99, 2.44] |
| pi3_s4/mono_depth_focal / pedestrian | 33% [27%, 40%] | 52% [46%, 58%] | 76% [71%, 80%] | 1.88 [1.53, 2.28] |
| pi3_shuf/mono_depth_focal / car | 20% [17%, 23%] | 44% [40%, 48%] | 73% [70%, 76%] | 2.27 [2.06, 2.51] |
| pi3_shuf/mono_depth_focal / pedestrian | 33% [27%, 40%] | 53% [46%, 59%] | 76% [71%, 80%] | 1.83 [1.53, 2.24] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / 0–10 | 242 | 100% | 25% | 38% | 85% | 100% | 1.36 | -1.33 | 0.07 |
| pi3_n1/mono_depth_focal / 10–20 | 1433 | 100% | 13% | 26% | 57% | 90% | 1.80 | -1.67 | 0.09 |
| pi3_n1/mono_depth_focal / 20–30 | 1964 | 100% | 11% | 22% | 43% | 74% | 2.31 | -1.78 | 0.08 |
| pi3_n1/mono_depth_focal / 30–50 | 3401 | 100% | 6% | 14% | 28% | 54% | 3.63 | -2.62 | 0.08 |
| pi3_n2/mono_depth_focal / 0–10 | 242 | 100% | 24% | 39% | 85% | 100% | 1.34 | -1.27 | 0.07 |
| pi3_n2/mono_depth_focal / 10–20 | 1433 | 100% | 13% | 27% | 59% | 91% | 1.73 | -1.62 | 0.09 |
| pi3_n2/mono_depth_focal / 20–30 | 1964 | 100% | 11% | 24% | 47% | 77% | 2.17 | -1.68 | 0.08 |
| pi3_n2/mono_depth_focal / 30–50 | 3401 | 100% | 7% | 15% | 30% | 56% | 3.48 | -2.42 | 0.08 |
| pi3_n4/mono_depth_focal / 0–10 | 242 | 100% | 24% | 39% | 86% | 100% | 1.33 | -1.29 | 0.07 |
| pi3_n4/mono_depth_focal / 10–20 | 1433 | 100% | 14% | 30% | 61% | 91% | 1.67 | -1.51 | 0.09 |
| pi3_n4/mono_depth_focal / 20–30 | 1964 | 100% | 12% | 26% | 50% | 79% | 2.00 | -1.43 | 0.08 |
| pi3_n4/mono_depth_focal / 30–50 | 3401 | 100% | 8% | 17% | 32% | 60% | 3.12 | -2.02 | 0.09 |
| pi3_n8/mono_depth_focal / 0–10 | 242 | 100% | 26% | 38% | 87% | 100% | 1.31 | -1.24 | 0.07 |
| pi3_n8/mono_depth_focal / 10–20 | 1433 | 100% | 13% | 31% | 62% | 91% | 1.62 | -1.48 | 0.09 |
| pi3_n8/mono_depth_focal / 20–30 | 1964 | 100% | 13% | 27% | 52% | 80% | 1.92 | -1.31 | 0.08 |
| pi3_n8/mono_depth_focal / 30–50 | 3401 | 100% | 8% | 17% | 34% | 61% | 3.04 | -1.69 | 0.09 |
| pi3_s2/mono_depth_focal / 0–10 | 242 | 100% | 26% | 40% | 88% | 100% | 1.29 | -1.21 | 0.07 |
| pi3_s2/mono_depth_focal / 10–20 | 1433 | 100% | 14% | 30% | 63% | 91% | 1.61 | -1.46 | 0.09 |
| pi3_s2/mono_depth_focal / 20–30 | 1964 | 100% | 13% | 28% | 52% | 81% | 1.86 | -1.24 | 0.08 |
| pi3_s2/mono_depth_focal / 30–50 | 3401 | 100% | 8% | 18% | 35% | 62% | 3.03 | -1.64 | 0.09 |
| pi3_s4/mono_depth_focal / 0–10 | 242 | 100% | 24% | 40% | 89% | 100% | 1.25 | -1.17 | 0.08 |
| pi3_s4/mono_depth_focal / 10–20 | 1433 | 100% | 14% | 31% | 63% | 92% | 1.59 | -1.45 | 0.09 |
| pi3_s4/mono_depth_focal / 20–30 | 1964 | 100% | 14% | 29% | 53% | 81% | 1.88 | -1.24 | 0.08 |
| pi3_s4/mono_depth_focal / 30–50 | 3401 | 100% | 8% | 18% | 36% | 62% | 2.91 | -1.59 | 0.09 |
| pi3_shuf/mono_depth_focal / 0–10 | 242 | 100% | 26% | 38% | 86% | 100% | 1.31 | -1.24 | 0.07 |
| pi3_shuf/mono_depth_focal / 10–20 | 1433 | 100% | 14% | 31% | 62% | 91% | 1.62 | -1.48 | 0.09 |
| pi3_shuf/mono_depth_focal / 20–30 | 1964 | 100% | 13% | 27% | 52% | 80% | 1.91 | -1.33 | 0.08 |
| pi3_shuf/mono_depth_focal / 30–50 | 3401 | 100% | 8% | 17% | 34% | 61% | 3.03 | -1.68 | 0.09 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 9% | 19% | 42% | 4.93 | -4.20 | 0.09 |
| pi3_n1/mono_depth_focal / 40–60% | 802 | 100% | 9% | 18% | 34% | 60% | 3.24 | -2.31 | 0.11 |
| pi3_n1/mono_depth_focal / 60–80% | 1039 | 100% | 9% | 20% | 40% | 66% | 2.77 | -1.76 | 0.09 |
| pi3_n1/mono_depth_focal / 80–100% | 4092 | 100% | 12% | 23% | 47% | 79% | 2.10 | -1.65 | 0.08 |
| pi3_n2/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 10% | 21% | 42% | 4.91 | -4.27 | 0.09 |
| pi3_n2/mono_depth_focal / 40–60% | 802 | 100% | 8% | 18% | 36% | 61% | 3.10 | -2.21 | 0.11 |
| pi3_n2/mono_depth_focal / 60–80% | 1039 | 100% | 9% | 22% | 41% | 69% | 2.49 | -1.68 | 0.09 |
| pi3_n2/mono_depth_focal / 80–100% | 4092 | 100% | 12% | 24% | 50% | 81% | 2.02 | -1.58 | 0.08 |
| pi3_n4/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 12% | 23% | 45% | 4.56 | -3.97 | 0.09 |
| pi3_n4/mono_depth_focal / 40–60% | 802 | 100% | 10% | 20% | 36% | 64% | 2.82 | -2.10 | 0.11 |
| pi3_n4/mono_depth_focal / 60–80% | 1039 | 100% | 10% | 25% | 47% | 74% | 2.15 | -1.37 | 0.10 |
| pi3_n4/mono_depth_focal / 80–100% | 4092 | 100% | 13% | 26% | 52% | 83% | 1.90 | -1.40 | 0.08 |
| pi3_n8/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 11% | 23% | 47% | 4.43 | -3.81 | 0.09 |
| pi3_n8/mono_depth_focal / 40–60% | 802 | 100% | 8% | 21% | 38% | 67% | 2.66 | -1.81 | 0.11 |
| pi3_n8/mono_depth_focal / 60–80% | 1039 | 100% | 10% | 24% | 49% | 74% | 2.05 | -1.25 | 0.10 |
| pi3_n8/mono_depth_focal / 80–100% | 4092 | 100% | 14% | 27% | 54% | 83% | 1.84 | -1.22 | 0.08 |
| pi3_s2/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 11% | 25% | 47% | 4.29 | -3.63 | 0.09 |
| pi3_s2/mono_depth_focal / 40–60% | 802 | 100% | 9% | 20% | 40% | 67% | 2.81 | -1.61 | 0.11 |
| pi3_s2/mono_depth_focal / 60–80% | 1039 | 100% | 11% | 25% | 48% | 75% | 2.09 | -1.16 | 0.10 |
| pi3_s2/mono_depth_focal / 80–100% | 4092 | 100% | 14% | 28% | 55% | 84% | 1.82 | -1.15 | 0.08 |
| pi3_s4/mono_depth_focal / 0–40% | 1107 | 100% | 5% | 12% | 25% | 46% | 4.45 | -3.83 | 0.09 |
| pi3_s4/mono_depth_focal / 40–60% | 802 | 100% | 10% | 22% | 39% | 66% | 2.61 | -1.61 | 0.11 |
| pi3_s4/mono_depth_focal / 60–80% | 1039 | 100% | 11% | 25% | 48% | 75% | 2.12 | -1.13 | 0.10 |
| pi3_s4/mono_depth_focal / 80–100% | 4092 | 100% | 14% | 28% | 56% | 84% | 1.81 | -1.15 | 0.08 |
| pi3_shuf/mono_depth_focal / 0–40% | 1107 | 100% | 4% | 11% | 23% | 46% | 4.41 | -3.82 | 0.09 |
| pi3_shuf/mono_depth_focal / 40–60% | 802 | 100% | 8% | 21% | 38% | 67% | 2.68 | -1.82 | 0.11 |
| pi3_shuf/mono_depth_focal / 60–80% | 1039 | 100% | 11% | 24% | 49% | 74% | 2.06 | -1.29 | 0.10 |
| pi3_shuf/mono_depth_focal / 80–100% | 4092 | 100% | 14% | 27% | 54% | 83% | 1.84 | -1.23 | 0.08 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / car, static | 3162 | 100% | 6% | 15% | 36% | 65% | 2.81 | -2.37 | 0.13 |
| pi3_n1/mono_depth_focal / car, moving | 2032 | 100% | 8% | 16% | 40% | 71% | 2.48 | -1.83 | 0.09 |
| pi3_n1/mono_depth_focal / pedestrian, static | 679 | 100% | 21% | 33% | 51% | 77% | 1.94 | -0.74 | 0.04 |
| pi3_n1/mono_depth_focal / pedestrian, moving | 1153 | 100% | 16% | 30% | 47% | 70% | 2.19 | -1.13 | 0.05 |
| pi3_n2/mono_depth_focal / car, static | 3162 | 100% | 7% | 17% | 38% | 67% | 2.68 | -2.21 | 0.13 |
| pi3_n2/mono_depth_focal / car, moving | 2032 | 100% | 7% | 17% | 42% | 73% | 2.38 | -1.79 | 0.09 |
| pi3_n2/mono_depth_focal / pedestrian, static | 679 | 100% | 19% | 34% | 52% | 78% | 1.87 | -0.75 | 0.04 |
| pi3_n2/mono_depth_focal / pedestrian, moving | 1153 | 100% | 17% | 32% | 50% | 72% | 1.99 | -1.00 | 0.05 |
| pi3_n4/mono_depth_focal / car, static | 3162 | 100% | 8% | 19% | 42% | 72% | 2.45 | -1.92 | 0.13 |
| pi3_n4/mono_depth_focal / car, moving | 2032 | 100% | 8% | 19% | 43% | 73% | 2.37 | -1.61 | 0.09 |
| pi3_n4/mono_depth_focal / pedestrian, static | 679 | 100% | 19% | 34% | 53% | 80% | 1.86 | -0.74 | 0.04 |
| pi3_n4/mono_depth_focal / pedestrian, moving | 1153 | 100% | 18% | 33% | 51% | 74% | 1.92 | -0.81 | 0.05 |
| pi3_n8/mono_depth_focal / car, static | 3162 | 100% | 8% | 20% | 44% | 73% | 2.29 | -1.77 | 0.13 |
| pi3_n8/mono_depth_focal / car, moving | 2032 | 100% | 10% | 20% | 45% | 74% | 2.24 | -1.51 | 0.09 |
| pi3_n8/mono_depth_focal / pedestrian, static | 679 | 100% | 18% | 33% | 54% | 79% | 1.82 | -0.65 | 0.04 |
| pi3_n8/mono_depth_focal / pedestrian, moving | 1153 | 100% | 18% | 33% | 52% | 74% | 1.84 | -0.76 | 0.05 |
| pi3_s2/mono_depth_focal / car, static | 3162 | 100% | 8% | 21% | 45% | 74% | 2.21 | -1.72 | 0.13 |
| pi3_s2/mono_depth_focal / car, moving | 2032 | 100% | 10% | 21% | 46% | 75% | 2.17 | -1.44 | 0.09 |
| pi3_s2/mono_depth_focal / pedestrian, static | 679 | 100% | 19% | 32% | 53% | 80% | 1.86 | -0.57 | 0.04 |
| pi3_s2/mono_depth_focal / pedestrian, moving | 1153 | 100% | 18% | 33% | 52% | 74% | 1.85 | -0.69 | 0.05 |
| pi3_s4/mono_depth_focal / car, static | 3162 | 100% | 9% | 21% | 46% | 74% | 2.23 | -1.72 | 0.13 |
| pi3_s4/mono_depth_focal / car, moving | 2032 | 100% | 9% | 21% | 47% | 75% | 2.12 | -1.44 | 0.09 |
| pi3_s4/mono_depth_focal / pedestrian, static | 679 | 100% | 19% | 34% | 53% | 78% | 1.87 | -0.55 | 0.04 |
| pi3_s4/mono_depth_focal / pedestrian, moving | 1153 | 100% | 18% | 33% | 52% | 74% | 1.89 | -0.61 | 0.05 |
| pi3_shuf/mono_depth_focal / car, static | 3162 | 100% | 8% | 20% | 44% | 73% | 2.29 | -1.77 | 0.13 |
| pi3_shuf/mono_depth_focal / car, moving | 2032 | 100% | 10% | 20% | 45% | 74% | 2.25 | -1.50 | 0.09 |
| pi3_shuf/mono_depth_focal / pedestrian, static | 679 | 100% | 18% | 33% | 54% | 79% | 1.82 | -0.67 | 0.04 |
| pi3_shuf/mono_depth_focal / pedestrian, moving | 1153 | 100% | 18% | 33% | 52% | 74% | 1.84 | -0.77 | 0.05 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 11% | 20% | 44% | 74% | 2.25 | -1.84 | 0.08 |
| pi3_n1/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 10% | 22% | 44% | 72% | 2.30 | -1.76 | 0.08 |
| pi3_n1/mono_depth_focal / 5 m/s and more | 4067 | 100% | 9% | 18% | 38% | 66% | 2.78 | -1.99 | 0.09 |
| pi3_n2/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 11% | 21% | 44% | 75% | 2.24 | -1.87 | 0.08 |
| pi3_n2/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 10% | 23% | 46% | 72% | 2.22 | -1.73 | 0.08 |
| pi3_n2/mono_depth_focal / 5 m/s and more | 4067 | 100% | 9% | 20% | 40% | 69% | 2.58 | -1.82 | 0.09 |
| pi3_n4/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 11% | 20% | 44% | 75% | 2.19 | -1.85 | 0.08 |
| pi3_n4/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 11% | 24% | 46% | 73% | 2.17 | -1.64 | 0.08 |
| pi3_n4/mono_depth_focal / 5 m/s and more | 4067 | 100% | 11% | 23% | 44% | 73% | 2.34 | -1.48 | 0.09 |
| pi3_n8/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 10% | 20% | 44% | 75% | 2.21 | -1.90 | 0.08 |
| pi3_n8/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 12% | 24% | 49% | 74% | 2.07 | -1.54 | 0.09 |
| pi3_n8/mono_depth_focal / 5 m/s and more | 4067 | 100% | 11% | 24% | 46% | 74% | 2.21 | -1.29 | 0.09 |
| pi3_s2/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 11% | 20% | 44% | 75% | 2.20 | -1.90 | 0.08 |
| pi3_s2/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 13% | 25% | 50% | 75% | 2.00 | -1.45 | 0.09 |
| pi3_s2/mono_depth_focal / 5 m/s and more | 4067 | 100% | 11% | 24% | 47% | 74% | 2.17 | -1.21 | 0.09 |
| pi3_s4/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 11% | 20% | 44% | 75% | 2.19 | -1.93 | 0.08 |
| pi3_s4/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 14% | 26% | 51% | 75% | 1.98 | -1.38 | 0.09 |
| pi3_s4/mono_depth_focal / 5 m/s and more | 4067 | 100% | 11% | 25% | 48% | 74% | 2.14 | -1.22 | 0.09 |
| pi3_shuf/mono_depth_focal / under 0.5 m/s | 1151 | 100% | 11% | 21% | 44% | 75% | 2.21 | -1.89 | 0.08 |
| pi3_shuf/mono_depth_focal / 0.5–5 m/s | 1822 | 100% | 13% | 24% | 48% | 74% | 2.07 | -1.54 | 0.09 |
| pi3_shuf/mono_depth_focal / 5 m/s and more | 4067 | 100% | 11% | 24% | 46% | 74% | 2.21 | -1.28 | 0.09 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / none | 717 | 100% | 10% | 21% | 40% | 69% | 2.65 | -1.79 | 0.15 |
| pi3_n1/mono_depth_focal / up to 2% | 2801 | 100% | 10% | 19% | 38% | 67% | 2.66 | -1.91 | 0.08 |
| pi3_n1/mono_depth_focal / over 2% | 3522 | 100% | 10% | 20% | 42% | 70% | 2.45 | -1.91 | 0.08 |
| pi3_n2/mono_depth_focal / none | 717 | 100% | 10% | 20% | 42% | 67% | 2.63 | -1.82 | 0.16 |
| pi3_n2/mono_depth_focal / up to 2% | 2801 | 100% | 9% | 20% | 41% | 71% | 2.46 | -1.72 | 0.08 |
| pi3_n2/mono_depth_focal / over 2% | 3522 | 100% | 10% | 21% | 43% | 71% | 2.38 | -1.87 | 0.08 |
| pi3_n4/mono_depth_focal / none | 717 | 100% | 9% | 24% | 43% | 71% | 2.45 | -1.85 | 0.16 |
| pi3_n4/mono_depth_focal / up to 2% | 2801 | 100% | 11% | 23% | 45% | 74% | 2.22 | -1.38 | 0.08 |
| pi3_n4/mono_depth_focal / over 2% | 3522 | 100% | 11% | 22% | 45% | 73% | 2.26 | -1.75 | 0.08 |
| pi3_n8/mono_depth_focal / none | 717 | 100% | 9% | 24% | 44% | 73% | 2.31 | -1.63 | 0.15 |
| pi3_n8/mono_depth_focal / up to 2% | 2801 | 100% | 11% | 24% | 47% | 75% | 2.13 | -1.20 | 0.08 |
| pi3_n8/mono_depth_focal / over 2% | 3522 | 100% | 11% | 23% | 47% | 74% | 2.19 | -1.63 | 0.08 |
| pi3_s2/mono_depth_focal / none | 717 | 100% | 9% | 24% | 47% | 74% | 2.20 | -1.51 | 0.16 |
| pi3_s2/mono_depth_focal / up to 2% | 2801 | 100% | 11% | 25% | 47% | 75% | 2.13 | -1.13 | 0.08 |
| pi3_s2/mono_depth_focal / over 2% | 3522 | 100% | 11% | 23% | 48% | 74% | 2.11 | -1.60 | 0.08 |
| pi3_s4/mono_depth_focal / none | 717 | 100% | 10% | 24% | 47% | 75% | 2.14 | -1.46 | 0.16 |
| pi3_s4/mono_depth_focal / up to 2% | 2801 | 100% | 12% | 25% | 47% | 75% | 2.14 | -1.12 | 0.08 |
| pi3_s4/mono_depth_focal / over 2% | 3522 | 100% | 11% | 24% | 48% | 74% | 2.08 | -1.56 | 0.09 |
| pi3_shuf/mono_depth_focal / none | 717 | 100% | 9% | 23% | 44% | 74% | 2.33 | -1.60 | 0.15 |
| pi3_shuf/mono_depth_focal / up to 2% | 2801 | 100% | 11% | 24% | 47% | 75% | 2.12 | -1.21 | 0.08 |
| pi3_shuf/mono_depth_focal / over 2% | 3522 | 100% | 12% | 23% | 47% | 73% | 2.19 | -1.63 | 0.08 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / day | 6589 | 100% | 10% | 20% | 41% | 70% | 2.50 | -1.88 | 0.08 |
| pi3_n1/mono_depth_focal / night | 451 | 100% | 5% | 9% | 30% | 55% | 3.44 | -2.39 | 0.09 |
| pi3_n2/mono_depth_focal / day | 6589 | 100% | 10% | 21% | 43% | 71% | 2.39 | -1.79 | 0.08 |
| pi3_n2/mono_depth_focal / night | 451 | 100% | 6% | 12% | 34% | 61% | 3.02 | -2.02 | 0.09 |
| pi3_n4/mono_depth_focal / day | 6589 | 100% | 11% | 23% | 45% | 74% | 2.22 | -1.59 | 0.09 |
| pi3_n4/mono_depth_focal / night | 451 | 100% | 5% | 13% | 37% | 63% | 2.77 | -1.83 | 0.09 |
| pi3_n8/mono_depth_focal / day | 6589 | 100% | 11% | 24% | 47% | 75% | 2.15 | -1.46 | 0.09 |
| pi3_n8/mono_depth_focal / night | 451 | 100% | 5% | 15% | 39% | 64% | 2.65 | -1.66 | 0.09 |
| pi3_s2/mono_depth_focal / day | 6589 | 100% | 12% | 25% | 48% | 75% | 2.11 | -1.39 | 0.09 |
| pi3_s2/mono_depth_focal / night | 451 | 100% | 5% | 13% | 42% | 65% | 2.50 | -1.66 | 0.09 |
| pi3_s4/mono_depth_focal / day | 6589 | 100% | 12% | 25% | 48% | 75% | 2.09 | -1.36 | 0.09 |
| pi3_s4/mono_depth_focal / night | 451 | 100% | 5% | 12% | 41% | 66% | 2.64 | -1.72 | 0.09 |
| pi3_shuf/mono_depth_focal / day | 6589 | 100% | 12% | 24% | 47% | 75% | 2.14 | -1.47 | 0.09 |
| pi3_shuf/mono_depth_focal / night | 451 | 100% | 5% | 14% | 40% | 64% | 2.64 | -1.69 | 0.09 |

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / day_clear | 5403 | 100% | 11% | 22% | 43% | 71% | 2.40 | -1.75 | 0.08 |
| pi3_n1/mono_depth_focal / night | 451 | 100% | 5% | 9% | 30% | 55% | 3.44 | -2.39 | 0.09 |
| pi3_n1/mono_depth_focal / rain | 1186 | 100% | 7% | 15% | 33% | 63% | 3.08 | -2.48 | 0.10 |
| pi3_n2/mono_depth_focal / day_clear | 5403 | 100% | 10% | 22% | 44% | 73% | 2.30 | -1.70 | 0.08 |
| pi3_n2/mono_depth_focal / night | 451 | 100% | 6% | 12% | 34% | 61% | 3.02 | -2.02 | 0.09 |
| pi3_n2/mono_depth_focal / rain | 1186 | 100% | 7% | 17% | 37% | 65% | 2.89 | -2.26 | 0.10 |
| pi3_n4/mono_depth_focal / day_clear | 5403 | 100% | 12% | 24% | 46% | 75% | 2.17 | -1.51 | 0.08 |
| pi3_n4/mono_depth_focal / night | 451 | 100% | 5% | 13% | 37% | 63% | 2.77 | -1.83 | 0.09 |
| pi3_n4/mono_depth_focal / rain | 1186 | 100% | 8% | 20% | 41% | 70% | 2.56 | -1.98 | 0.10 |
| pi3_n8/mono_depth_focal / day_clear | 5403 | 100% | 12% | 25% | 48% | 75% | 2.11 | -1.39 | 0.08 |
| pi3_n8/mono_depth_focal / night | 451 | 100% | 5% | 15% | 39% | 64% | 2.65 | -1.66 | 0.09 |
| pi3_n8/mono_depth_focal / rain | 1186 | 100% | 9% | 21% | 43% | 73% | 2.37 | -1.75 | 0.10 |
| pi3_s2/mono_depth_focal / day_clear | 5403 | 100% | 12% | 25% | 49% | 76% | 2.08 | -1.32 | 0.08 |
| pi3_s2/mono_depth_focal / night | 451 | 100% | 5% | 13% | 42% | 65% | 2.50 | -1.66 | 0.09 |
| pi3_s2/mono_depth_focal / rain | 1186 | 100% | 10% | 22% | 44% | 74% | 2.30 | -1.69 | 0.11 |
| pi3_s4/mono_depth_focal / day_clear | 5403 | 100% | 13% | 26% | 49% | 76% | 2.07 | -1.28 | 0.08 |
| pi3_s4/mono_depth_focal / night | 451 | 100% | 5% | 12% | 41% | 66% | 2.64 | -1.72 | 0.09 |
| pi3_s4/mono_depth_focal / rain | 1186 | 100% | 10% | 22% | 46% | 73% | 2.32 | -1.66 | 0.11 |
| pi3_shuf/mono_depth_focal / day_clear | 5403 | 100% | 12% | 25% | 48% | 75% | 2.10 | -1.40 | 0.08 |
| pi3_shuf/mono_depth_focal / night | 451 | 100% | 5% | 14% | 40% | 64% | 2.64 | -1.69 | 0.09 |
| pi3_shuf/mono_depth_focal / rain | 1186 | 100% | 10% | 21% | 43% | 73% | 2.38 | -1.75 | 0.10 |

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth_focal / boston-seaport | 4093 | 100% | 8% | 17% | 37% | 68% | 2.72 | -2.22 | 0.10 |
| pi3_n1/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 5% | 9% | 30% | 55% | 3.44 | -2.39 | 0.09 |
| pi3_n1/mono_depth_focal / singapore-onenorth | 1564 | 100% | 13% | 27% | 46% | 72% | 2.21 | -1.48 | 0.06 |
| pi3_n1/mono_depth_focal / singapore-queenstown | 932 | 100% | 12% | 24% | 51% | 74% | 1.97 | -1.00 | 0.08 |
| pi3_n2/mono_depth_focal / boston-seaport | 4093 | 100% | 8% | 18% | 38% | 69% | 2.61 | -2.13 | 0.10 |
| pi3_n2/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 6% | 12% | 34% | 61% | 3.02 | -2.02 | 0.09 |
| pi3_n2/mono_depth_focal / singapore-onenorth | 1564 | 100% | 13% | 27% | 48% | 74% | 2.13 | -1.45 | 0.06 |
| pi3_n2/mono_depth_focal / singapore-queenstown | 932 | 100% | 12% | 26% | 55% | 75% | 1.80 | -0.97 | 0.08 |
| pi3_n4/mono_depth_focal / boston-seaport | 4093 | 100% | 9% | 20% | 42% | 72% | 2.44 | -1.86 | 0.10 |
| pi3_n4/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 5% | 13% | 37% | 63% | 2.77 | -1.83 | 0.09 |
| pi3_n4/mono_depth_focal / singapore-onenorth | 1564 | 100% | 14% | 28% | 49% | 77% | 2.03 | -1.33 | 0.06 |
| pi3_n4/mono_depth_focal / singapore-queenstown | 932 | 100% | 14% | 29% | 55% | 77% | 1.78 | -0.82 | 0.08 |
| pi3_n8/mono_depth_focal / boston-seaport | 4093 | 100% | 10% | 21% | 43% | 73% | 2.32 | -1.69 | 0.10 |
| pi3_n8/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 5% | 15% | 39% | 64% | 2.65 | -1.66 | 0.09 |
| pi3_n8/mono_depth_focal / singapore-onenorth | 1564 | 100% | 14% | 29% | 51% | 77% | 1.96 | -1.20 | 0.06 |
| pi3_n8/mono_depth_focal / singapore-queenstown | 932 | 100% | 15% | 29% | 56% | 77% | 1.71 | -0.77 | 0.08 |
| pi3_s2/mono_depth_focal / boston-seaport | 4093 | 100% | 10% | 22% | 44% | 74% | 2.29 | -1.64 | 0.10 |
| pi3_s2/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 5% | 13% | 42% | 65% | 2.50 | -1.66 | 0.09 |
| pi3_s2/mono_depth_focal / singapore-onenorth | 1564 | 100% | 15% | 29% | 52% | 77% | 1.91 | -1.07 | 0.06 |
| pi3_s2/mono_depth_focal / singapore-queenstown | 932 | 100% | 14% | 29% | 56% | 79% | 1.71 | -0.76 | 0.08 |
| pi3_s4/mono_depth_focal / boston-seaport | 4093 | 100% | 10% | 22% | 45% | 74% | 2.27 | -1.65 | 0.10 |
| pi3_s4/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 5% | 12% | 41% | 66% | 2.64 | -1.72 | 0.09 |
| pi3_s4/mono_depth_focal / singapore-onenorth | 1564 | 100% | 16% | 31% | 53% | 78% | 1.86 | -0.97 | 0.06 |
| pi3_s4/mono_depth_focal / singapore-queenstown | 932 | 100% | 15% | 30% | 55% | 78% | 1.73 | -0.77 | 0.08 |
| pi3_shuf/mono_depth_focal / boston-seaport | 4093 | 100% | 10% | 21% | 43% | 73% | 2.33 | -1.68 | 0.10 |
| pi3_shuf/mono_depth_focal / singapore-hollandvillage | 451 | 100% | 5% | 14% | 40% | 64% | 2.64 | -1.69 | 0.09 |
| pi3_shuf/mono_depth_focal / singapore-onenorth | 1564 | 100% | 14% | 29% | 50% | 77% | 1.95 | -1.21 | 0.06 |
| pi3_shuf/mono_depth_focal / singapore-queenstown | 932 | 100% | 15% | 29% | 56% | 77% | 1.71 | -0.79 | 0.08 |

