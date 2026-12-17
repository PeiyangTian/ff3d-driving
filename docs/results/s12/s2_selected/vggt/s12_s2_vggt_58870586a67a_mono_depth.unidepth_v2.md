Scale tier: **LiDAR-free**. Ego-pose-derived metadata: **odometry upper bound**.

Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; other class/key combinations in these scorer tables are supplemental.

# Localization, masks = oracle_gt, 2587 clips from 150 scenes

`lifted`: share of scored ground-truth objects with a matched 3D centre (within 4 m when masks come from the detector). R@t: share within t metres in the ground plane. Error statistics are over those objects only. Radial < 0 means nearer to the camera than the box centre.

## Surface median pushed along the ray by the class prior (`center_prior`)

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / car | 5207 | 100% | 9% | 22% | 39% | 59% | 3.02 | -1.58 | 0.19 |
| vggt_n1/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 11% | 23% | 41% | 64% | 2.65 | +0.54 | 0.06 |
| vggt_n2/mono_depth.unidepth_v2 / car | 5207 | 100% | 9% | 22% | 39% | 59% | 3.00 | -1.60 | 0.19 |
| vggt_n2/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 11% | 22% | 43% | 65% | 2.50 | +0.46 | 0.06 |
| vggt_n4/mono_depth.unidepth_v2 / car | 5207 | 100% | 10% | 23% | 40% | 61% | 2.85 | -1.47 | 0.19 |
| vggt_n4/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 12% | 24% | 46% | 66% | 2.29 | +0.47 | 0.06 |
| vggt_n8/mono_depth.unidepth_v2 / car | 5207 | 100% | 11% | 25% | 42% | 62% | 2.64 | -1.24 | 0.19 |
| vggt_n8/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 11% | 25% | 47% | 67% | 2.23 | +0.52 | 0.06 |
| vggt_s2/mono_depth.unidepth_v2 / car | 5207 | 100% | 12% | 27% | 45% | 64% | 2.41 | -1.02 | 0.20 |
| vggt_s2/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 12% | 25% | 47% | 67% | 2.20 | +0.60 | 0.06 |
| vggt_s4/mono_depth.unidepth_v2 / car | 5207 | 100% | 13% | 29% | 47% | 65% | 2.23 | -0.80 | 0.20 |
| vggt_s4/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 13% | 26% | 47% | 67% | 2.21 | +0.70 | 0.06 |
| vggt_shuf/mono_depth.unidepth_v2 / car | 5207 | 100% | 10% | 25% | 43% | 62% | 2.63 | -1.23 | 0.19 |
| vggt_shuf/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 11% | 25% | 47% | 67% | 2.23 | +0.52 | 0.06 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / car | 22% [19%, 25%] | 39% [35%, 42%] | 59% [55%, 62%] | 3.02 [2.70, 3.42] |
| vggt_n1/mono_depth.unidepth_v2 / pedestrian | 23% [19%, 27%] | 41% [36%, 46%] | 64% [59%, 68%] | 2.65 [2.31, 2.99] |
| vggt_n2/mono_depth.unidepth_v2 / car | 22% [19%, 25%] | 39% [35%, 43%] | 59% [55%, 62%] | 3.00 [2.69, 3.41] |
| vggt_n2/mono_depth.unidepth_v2 / pedestrian | 22% [19%, 25%] | 43% [38%, 47%] | 65% [60%, 69%] | 2.50 [2.24, 2.83] |
| vggt_n4/mono_depth.unidepth_v2 / car | 23% [20%, 27%] | 40% [37%, 44%] | 61% [57%, 64%] | 2.85 [2.53, 3.20] |
| vggt_n4/mono_depth.unidepth_v2 / pedestrian | 24% [21%, 27%] | 46% [41%, 50%] | 66% [62%, 71%] | 2.29 [2.02, 2.75] |
| vggt_n8/mono_depth.unidepth_v2 / car | 25% [22%, 28%] | 42% [39%, 46%] | 62% [59%, 66%] | 2.64 [2.34, 2.95] |
| vggt_n8/mono_depth.unidepth_v2 / pedestrian | 25% [21%, 29%] | 47% [42%, 52%] | 67% [62%, 71%] | 2.23 [1.91, 2.63] |
| vggt_s2/mono_depth.unidepth_v2 / car | 27% [24%, 30%] | 45% [42%, 49%] | 64% [61%, 68%] | 2.41 [2.12, 2.77] |
| vggt_s2/mono_depth.unidepth_v2 / pedestrian | 25% [21%, 29%] | 47% [41%, 52%] | 67% [61%, 71%] | 2.20 [1.92, 2.66] |
| vggt_s4/mono_depth.unidepth_v2 / car | 29% [26%, 32%] | 47% [43%, 50%] | 65% [62%, 69%] | 2.23 [1.98, 2.57] |
| vggt_s4/mono_depth.unidepth_v2 / pedestrian | 26% [21%, 30%] | 47% [41%, 52%] | 67% [62%, 72%] | 2.21 [1.91, 2.72] |
| vggt_shuf/mono_depth.unidepth_v2 / car | 25% [22%, 28%] | 43% [39%, 46%] | 62% [59%, 66%] | 2.63 [2.34, 2.93] |
| vggt_shuf/mono_depth.unidepth_v2 / pedestrian | 25% [22%, 29%] | 47% [42%, 52%] | 67% [62%, 71%] | 2.23 [1.93, 2.63] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 29% | 51% | 70% | 81% | 0.97 | +0.89 | 0.11 |
| vggt_n1/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 22% | 48% | 72% | 84% | 1.05 | +0.29 | 0.12 |
| vggt_n1/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 9% | 21% | 44% | 70% | 2.31 | -0.59 | 0.13 |
| vggt_n1/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 4% | 9% | 21% | 43% | 4.71 | -3.66 | 0.13 |
| vggt_n2/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 28% | 52% | 74% | 82% | 0.95 | +0.84 | 0.11 |
| vggt_n2/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 21% | 49% | 74% | 85% | 1.01 | +0.15 | 0.12 |
| vggt_n2/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 8% | 20% | 45% | 70% | 2.29 | -0.70 | 0.13 |
| vggt_n2/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 4% | 9% | 20% | 43% | 4.73 | -3.62 | 0.13 |
| vggt_n4/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 31% | 53% | 74% | 82% | 0.91 | +0.80 | 0.12 |
| vggt_n4/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 24% | 52% | 77% | 86% | 0.95 | +0.07 | 0.12 |
| vggt_n4/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 9% | 24% | 47% | 72% | 2.16 | -0.66 | 0.13 |
| vggt_n4/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 4% | 10% | 22% | 45% | 4.44 | -3.32 | 0.14 |
| vggt_n8/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 29% | 58% | 77% | 82% | 0.85 | +0.72 | 0.12 |
| vggt_n8/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 23% | 54% | 77% | 86% | 0.93 | +0.03 | 0.12 |
| vggt_n8/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 11% | 26% | 49% | 72% | 2.07 | -0.52 | 0.13 |
| vggt_n8/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 5% | 11% | 24% | 48% | 4.19 | -2.82 | 0.14 |
| vggt_s2/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 31% | 58% | 74% | 81% | 0.80 | +0.70 | 0.12 |
| vggt_s2/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 24% | 55% | 76% | 86% | 0.92 | +0.02 | 0.12 |
| vggt_s2/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 12% | 27% | 50% | 71% | 1.98 | -0.36 | 0.13 |
| vggt_s2/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 6% | 12% | 28% | 51% | 3.93 | -2.36 | 0.14 |
| vggt_s4/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 30% | 59% | 72% | 81% | 0.82 | +0.71 | 0.12 |
| vggt_s4/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 25% | 54% | 76% | 86% | 0.91 | +0.06 | 0.12 |
| vggt_s4/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 13% | 28% | 51% | 71% | 1.95 | -0.17 | 0.14 |
| vggt_s4/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 7% | 15% | 31% | 53% | 3.64 | -1.87 | 0.14 |
| vggt_shuf/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 29% | 59% | 76% | 82% | 0.85 | +0.71 | 0.12 |
| vggt_shuf/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 22% | 54% | 77% | 86% | 0.94 | +0.02 | 0.12 |
| vggt_shuf/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 11% | 25% | 49% | 72% | 2.06 | -0.53 | 0.13 |
| vggt_shuf/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 4% | 11% | 25% | 48% | 4.18 | -2.82 | 0.14 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 4% | 9% | 19% | 39% | 5.37 | -4.20 | 0.17 |
| vggt_n1/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 6% | 14% | 30% | 51% | 3.91 | -2.69 | 0.21 |
| vggt_n1/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 10% | 23% | 44% | 67% | 2.42 | -1.34 | 0.20 |
| vggt_n1/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 12% | 27% | 45% | 66% | 2.37 | -0.41 | 0.10 |
| vggt_n2/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 4% | 9% | 19% | 39% | 5.24 | -4.22 | 0.17 |
| vggt_n2/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 5% | 14% | 30% | 52% | 3.77 | -2.77 | 0.21 |
| vggt_n2/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 9% | 22% | 44% | 67% | 2.46 | -1.40 | 0.19 |
| vggt_n2/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 12% | 26% | 46% | 66% | 2.30 | -0.47 | 0.10 |
| vggt_n4/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 4% | 9% | 21% | 41% | 5.24 | -3.99 | 0.16 |
| vggt_n4/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 6% | 17% | 32% | 54% | 3.65 | -2.66 | 0.21 |
| vggt_n4/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 12% | 27% | 46% | 68% | 2.24 | -1.23 | 0.19 |
| vggt_n4/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 13% | 28% | 48% | 68% | 2.14 | -0.40 | 0.10 |
| vggt_n8/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 5% | 11% | 22% | 42% | 4.96 | -3.87 | 0.16 |
| vggt_n8/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 7% | 16% | 34% | 56% | 3.45 | -2.40 | 0.21 |
| vggt_n8/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 13% | 27% | 48% | 70% | 2.07 | -1.04 | 0.19 |
| vggt_n8/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 13% | 31% | 50% | 69% | 1.97 | -0.32 | 0.10 |
| vggt_s2/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 5% | 11% | 24% | 45% | 4.86 | -3.62 | 0.17 |
| vggt_s2/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 7% | 16% | 34% | 58% | 3.26 | -2.20 | 0.22 |
| vggt_s2/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 14% | 29% | 53% | 72% | 1.89 | -0.85 | 0.19 |
| vggt_s2/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 14% | 32% | 52% | 70% | 1.84 | -0.16 | 0.11 |
| vggt_s4/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 5% | 12% | 24% | 45% | 4.77 | -3.47 | 0.18 |
| vggt_s4/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 8% | 18% | 36% | 57% | 3.01 | -1.67 | 0.22 |
| vggt_s4/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 15% | 30% | 52% | 73% | 1.81 | -0.68 | 0.19 |
| vggt_s4/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 16% | 34% | 54% | 71% | 1.74 | +0.00 | 0.11 |
| vggt_shuf/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 5% | 11% | 22% | 42% | 4.95 | -3.90 | 0.16 |
| vggt_shuf/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 7% | 16% | 34% | 57% | 3.48 | -2.40 | 0.21 |
| vggt_shuf/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 12% | 28% | 49% | 70% | 2.07 | -1.03 | 0.19 |
| vggt_shuf/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 13% | 31% | 50% | 69% | 1.97 | -0.32 | 0.11 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 8% | 21% | 39% | 60% | 2.94 | -2.36 | 0.24 |
| vggt_n1/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 10% | 22% | 38% | 57% | 3.11 | -0.40 | 0.13 |
| vggt_n1/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 16% | 31% | 51% | 73% | 1.93 | +0.36 | 0.06 |
| vggt_n1/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 9% | 19% | 36% | 58% | 3.13 | +0.79 | 0.06 |
| vggt_n2/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 8% | 21% | 40% | 61% | 2.89 | -2.37 | 0.24 |
| vggt_n2/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 11% | 22% | 38% | 56% | 3.24 | -0.48 | 0.13 |
| vggt_n2/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 14% | 29% | 52% | 74% | 1.92 | +0.13 | 0.06 |
| vggt_n2/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 9% | 18% | 38% | 59% | 2.99 | +0.77 | 0.06 |
| vggt_n4/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 10% | 25% | 42% | 63% | 2.65 | -2.13 | 0.24 |
| vggt_n4/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 11% | 22% | 38% | 57% | 3.21 | -0.41 | 0.13 |
| vggt_n4/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 15% | 31% | 55% | 76% | 1.75 | +0.06 | 0.06 |
| vggt_n4/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 10% | 21% | 40% | 61% | 2.87 | +0.72 | 0.07 |
| vggt_n8/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 11% | 27% | 45% | 67% | 2.34 | -1.84 | 0.24 |
| vggt_n8/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 10% | 23% | 38% | 56% | 3.13 | -0.31 | 0.13 |
| vggt_n8/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 15% | 34% | 58% | 78% | 1.62 | +0.07 | 0.06 |
| vggt_n8/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 9% | 20% | 41% | 60% | 2.79 | +0.89 | 0.07 |
| vggt_s2/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 12% | 29% | 49% | 69% | 2.06 | -1.46 | 0.25 |
| vggt_s2/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 12% | 24% | 39% | 56% | 3.15 | -0.12 | 0.14 |
| vggt_s2/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 16% | 33% | 58% | 79% | 1.63 | +0.19 | 0.06 |
| vggt_s2/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 10% | 21% | 40% | 59% | 2.82 | +0.94 | 0.07 |
| vggt_s4/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 13% | 32% | 52% | 71% | 1.86 | -1.29 | 0.24 |
| vggt_s4/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 13% | 24% | 39% | 57% | 2.97 | +0.21 | 0.14 |
| vggt_s4/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 17% | 33% | 58% | 79% | 1.61 | +0.26 | 0.06 |
| vggt_s4/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 11% | 21% | 41% | 60% | 2.85 | +1.07 | 0.07 |
| vggt_shuf/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 11% | 27% | 46% | 67% | 2.33 | -1.85 | 0.24 |
| vggt_shuf/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 10% | 23% | 38% | 56% | 3.11 | -0.32 | 0.13 |
| vggt_shuf/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 15% | 34% | 59% | 79% | 1.64 | +0.07 | 0.06 |
| vggt_shuf/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 9% | 20% | 40% | 60% | 2.85 | +0.90 | 0.07 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 13% | 29% | 43% | 60% | 2.74 | -1.02 | 0.13 |
| vggt_n1/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 9% | 23% | 43% | 62% | 2.57 | -0.66 | 0.12 |
| vggt_n1/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 9% | 20% | 37% | 59% | 3.11 | -1.20 | 0.13 |
| vggt_n2/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 12% | 28% | 44% | 60% | 2.77 | -1.08 | 0.13 |
| vggt_n2/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 10% | 23% | 43% | 64% | 2.55 | -0.69 | 0.13 |
| vggt_n2/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 9% | 19% | 37% | 59% | 3.04 | -1.30 | 0.13 |
| vggt_n4/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 12% | 29% | 45% | 60% | 2.67 | -1.08 | 0.13 |
| vggt_n4/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 11% | 25% | 45% | 66% | 2.41 | -0.61 | 0.13 |
| vggt_n4/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 10% | 22% | 39% | 61% | 2.84 | -1.18 | 0.13 |
| vggt_n8/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 12% | 29% | 46% | 61% | 2.56 | -1.09 | 0.13 |
| vggt_n8/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 11% | 25% | 45% | 65% | 2.34 | -0.53 | 0.13 |
| vggt_n8/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 10% | 24% | 43% | 64% | 2.60 | -0.89 | 0.13 |
| vggt_s2/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 12% | 28% | 45% | 61% | 2.63 | -1.09 | 0.13 |
| vggt_s2/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 12% | 27% | 48% | 67% | 2.16 | -0.42 | 0.13 |
| vggt_s2/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 12% | 26% | 45% | 65% | 2.38 | -0.67 | 0.14 |
| vggt_s4/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 12% | 28% | 44% | 60% | 2.69 | -1.06 | 0.13 |
| vggt_s4/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 12% | 28% | 49% | 67% | 2.08 | -0.29 | 0.13 |
| vggt_s4/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 14% | 28% | 47% | 66% | 2.20 | -0.35 | 0.14 |
| vggt_shuf/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 12% | 29% | 45% | 61% | 2.58 | -1.09 | 0.13 |
| vggt_shuf/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 11% | 26% | 45% | 65% | 2.33 | -0.53 | 0.13 |
| vggt_shuf/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 10% | 24% | 43% | 64% | 2.62 | -0.90 | 0.13 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / none | 717 | 100% | 6% | 16% | 34% | 54% | 3.42 | -2.61 | 0.29 |
| vggt_n1/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 9% | 20% | 38% | 61% | 2.93 | -1.22 | 0.12 |
| vggt_n1/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 11% | 25% | 41% | 61% | 2.76 | -0.65 | 0.12 |
| vggt_n2/mono_depth.unidepth_v2 / none | 717 | 100% | 7% | 15% | 35% | 56% | 3.21 | -2.66 | 0.30 |
| vggt_n2/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 9% | 19% | 39% | 61% | 2.90 | -1.33 | 0.11 |
| vggt_n2/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 11% | 25% | 42% | 61% | 2.74 | -0.71 | 0.12 |
| vggt_n4/mono_depth.unidepth_v2 / none | 717 | 100% | 7% | 19% | 35% | 57% | 3.17 | -2.69 | 0.29 |
| vggt_n4/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 10% | 22% | 41% | 63% | 2.71 | -1.14 | 0.12 |
| vggt_n4/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 11% | 26% | 44% | 62% | 2.56 | -0.68 | 0.12 |
| vggt_n8/mono_depth.unidepth_v2 / none | 717 | 100% | 8% | 21% | 38% | 60% | 3.03 | -2.57 | 0.29 |
| vggt_n8/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 11% | 24% | 44% | 65% | 2.48 | -0.92 | 0.12 |
| vggt_n8/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 11% | 27% | 45% | 63% | 2.46 | -0.61 | 0.12 |
| vggt_s2/mono_depth.unidepth_v2 / none | 717 | 100% | 8% | 23% | 40% | 62% | 2.83 | -2.27 | 0.29 |
| vggt_s2/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 12% | 26% | 47% | 66% | 2.23 | -0.70 | 0.12 |
| vggt_s2/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 12% | 28% | 46% | 64% | 2.37 | -0.48 | 0.13 |
| vggt_s4/mono_depth.unidepth_v2 / none | 717 | 100% | 9% | 24% | 43% | 64% | 2.57 | -2.06 | 0.30 |
| vggt_s4/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 14% | 28% | 49% | 67% | 2.09 | -0.44 | 0.12 |
| vggt_s4/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 13% | 29% | 46% | 65% | 2.29 | -0.29 | 0.13 |
| vggt_shuf/mono_depth.unidepth_v2 / none | 717 | 100% | 8% | 21% | 38% | 60% | 3.01 | -2.55 | 0.29 |
| vggt_shuf/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 11% | 24% | 44% | 65% | 2.48 | -0.91 | 0.12 |
| vggt_shuf/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 11% | 27% | 45% | 63% | 2.45 | -0.61 | 0.12 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / day | 6589 | 100% | 9% | 21% | 38% | 60% | 2.96 | -1.14 | 0.13 |
| vggt_n1/mono_depth.unidepth_v2 / night | 451 | 100% | 21% | 35% | 53% | 66% | 1.73 | +0.01 | 0.14 |
| vggt_n2/mono_depth.unidepth_v2 / day | 6589 | 100% | 9% | 21% | 39% | 60% | 2.92 | -1.21 | 0.13 |
| vggt_n2/mono_depth.unidepth_v2 / night | 451 | 100% | 24% | 38% | 55% | 68% | 1.60 | -0.08 | 0.14 |
| vggt_n4/mono_depth.unidepth_v2 / day | 6589 | 100% | 9% | 22% | 41% | 62% | 2.77 | -1.10 | 0.13 |
| vggt_n4/mono_depth.unidepth_v2 / night | 451 | 100% | 26% | 44% | 57% | 69% | 1.35 | -0.24 | 0.14 |
| vggt_n8/mono_depth.unidepth_v2 / day | 6589 | 100% | 10% | 24% | 43% | 63% | 2.59 | -0.95 | 0.13 |
| vggt_n8/mono_depth.unidepth_v2 / night | 451 | 100% | 26% | 44% | 58% | 71% | 1.30 | -0.21 | 0.13 |
| vggt_s2/mono_depth.unidepth_v2 / day | 6589 | 100% | 11% | 25% | 45% | 64% | 2.41 | -0.78 | 0.13 |
| vggt_s2/mono_depth.unidepth_v2 / night | 451 | 100% | 27% | 46% | 59% | 70% | 1.18 | -0.19 | 0.13 |
| vggt_s4/mono_depth.unidepth_v2 / day | 6589 | 100% | 12% | 27% | 46% | 65% | 2.28 | -0.54 | 0.13 |
| vggt_s4/mono_depth.unidepth_v2 / night | 451 | 100% | 27% | 44% | 58% | 69% | 1.38 | -0.17 | 0.13 |
| vggt_shuf/mono_depth.unidepth_v2 / day | 6589 | 100% | 10% | 24% | 43% | 63% | 2.59 | -0.95 | 0.13 |
| vggt_shuf/mono_depth.unidepth_v2 / night | 451 | 100% | 25% | 44% | 59% | 71% | 1.31 | -0.21 | 0.13 |

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 10% | 22% | 40% | 61% | 2.81 | -0.85 | 0.12 |
| vggt_n1/mono_depth.unidepth_v2 / night | 451 | 100% | 21% | 35% | 53% | 66% | 1.73 | +0.01 | 0.14 |
| vggt_n1/mono_depth.unidepth_v2 / rain | 1186 | 100% | 6% | 16% | 33% | 53% | 3.71 | -2.86 | 0.17 |
| vggt_n2/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 9% | 21% | 40% | 61% | 2.78 | -0.93 | 0.12 |
| vggt_n2/mono_depth.unidepth_v2 / night | 451 | 100% | 24% | 38% | 55% | 68% | 1.60 | -0.08 | 0.14 |
| vggt_n2/mono_depth.unidepth_v2 / rain | 1186 | 100% | 6% | 17% | 33% | 54% | 3.58 | -2.80 | 0.18 |
| vggt_n4/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 10% | 23% | 42% | 63% | 2.61 | -0.86 | 0.12 |
| vggt_n4/mono_depth.unidepth_v2 / night | 451 | 100% | 26% | 44% | 57% | 69% | 1.35 | -0.24 | 0.14 |
| vggt_n4/mono_depth.unidepth_v2 / rain | 1186 | 100% | 7% | 19% | 34% | 56% | 3.33 | -2.55 | 0.18 |
| vggt_n8/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 10% | 25% | 44% | 64% | 2.50 | -0.76 | 0.12 |
| vggt_n8/mono_depth.unidepth_v2 / night | 451 | 100% | 26% | 44% | 58% | 71% | 1.30 | -0.21 | 0.13 |
| vggt_n8/mono_depth.unidepth_v2 / rain | 1186 | 100% | 9% | 21% | 38% | 59% | 3.06 | -2.07 | 0.18 |
| vggt_s2/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 11% | 26% | 46% | 65% | 2.34 | -0.57 | 0.12 |
| vggt_s2/mono_depth.unidepth_v2 / night | 451 | 100% | 27% | 46% | 59% | 70% | 1.18 | -0.19 | 0.13 |
| vggt_s2/mono_depth.unidepth_v2 / rain | 1186 | 100% | 9% | 22% | 41% | 62% | 2.72 | -1.75 | 0.18 |
| vggt_s4/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 12% | 27% | 46% | 65% | 2.27 | -0.31 | 0.12 |
| vggt_s4/mono_depth.unidepth_v2 / night | 451 | 100% | 27% | 44% | 58% | 69% | 1.38 | -0.17 | 0.13 |
| vggt_s4/mono_depth.unidepth_v2 / rain | 1186 | 100% | 10% | 26% | 46% | 66% | 2.37 | -1.40 | 0.19 |
| vggt_shuf/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 10% | 25% | 44% | 64% | 2.50 | -0.76 | 0.12 |
| vggt_shuf/mono_depth.unidepth_v2 / night | 451 | 100% | 25% | 44% | 59% | 71% | 1.31 | -0.21 | 0.13 |
| vggt_shuf/mono_depth.unidepth_v2 / rain | 1186 | 100% | 9% | 22% | 38% | 59% | 3.06 | -2.06 | 0.18 |

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 8% | 20% | 37% | 59% | 3.08 | -1.81 | 0.15 |
| vggt_n1/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 21% | 35% | 53% | 66% | 1.73 | +0.01 | 0.14 |
| vggt_n1/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 11% | 24% | 44% | 66% | 2.49 | +0.01 | 0.09 |
| vggt_n1/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 9% | 21% | 37% | 53% | 3.45 | +0.04 | 0.15 |
| vggt_n2/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 8% | 20% | 37% | 59% | 3.12 | -1.83 | 0.15 |
| vggt_n2/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 24% | 38% | 55% | 68% | 1.60 | -0.08 | 0.14 |
| vggt_n2/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 10% | 22% | 45% | 66% | 2.37 | -0.05 | 0.09 |
| vggt_n2/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 10% | 21% | 38% | 54% | 3.52 | -0.11 | 0.14 |
| vggt_n4/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 8% | 21% | 38% | 61% | 2.92 | -1.62 | 0.15 |
| vggt_n4/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 26% | 44% | 57% | 69% | 1.35 | -0.24 | 0.14 |
| vggt_n4/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 12% | 25% | 48% | 68% | 2.15 | -0.06 | 0.09 |
| vggt_n4/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 10% | 24% | 38% | 55% | 3.38 | -0.36 | 0.15 |
| vggt_n8/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 9% | 23% | 41% | 64% | 2.69 | -1.33 | 0.15 |
| vggt_n8/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 26% | 44% | 58% | 71% | 1.30 | -0.21 | 0.13 |
| vggt_n8/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 12% | 26% | 49% | 67% | 2.07 | +0.01 | 0.09 |
| vggt_n8/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 10% | 24% | 39% | 54% | 3.34 | -0.33 | 0.15 |
| vggt_s2/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 10% | 25% | 44% | 65% | 2.42 | -1.08 | 0.15 |
| vggt_s2/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 27% | 46% | 59% | 70% | 1.18 | -0.19 | 0.13 |
| vggt_s2/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 13% | 28% | 50% | 68% | 2.02 | +0.07 | 0.09 |
| vggt_s2/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 10% | 25% | 39% | 55% | 3.40 | -0.06 | 0.15 |
| vggt_s4/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 11% | 27% | 47% | 67% | 2.21 | -0.85 | 0.16 |
| vggt_s4/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 27% | 44% | 58% | 69% | 1.38 | -0.17 | 0.13 |
| vggt_s4/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 15% | 29% | 50% | 67% | 2.04 | +0.21 | 0.09 |
| vggt_s4/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 10% | 22% | 37% | 54% | 3.27 | +0.10 | 0.15 |
| vggt_shuf/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 9% | 23% | 42% | 64% | 2.69 | -1.32 | 0.15 |
| vggt_shuf/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 25% | 44% | 59% | 71% | 1.31 | -0.21 | 0.13 |
| vggt_shuf/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 12% | 26% | 49% | 67% | 2.07 | +0.01 | 0.09 |
| vggt_shuf/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 10% | 24% | 39% | 54% | 3.34 | -0.33 | 0.15 |

## `center_core`

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / car | 5207 | 100% | 11% | 23% | 42% | 62% | 2.67 | -0.59 | 0.13 |
| vggt_n1/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 12% | 24% | 43% | 67% | 2.37 | -0.42 | 0.05 |
| vggt_n2/mono_depth.unidepth_v2 / car | 5207 | 100% | 12% | 23% | 42% | 62% | 2.65 | -0.63 | 0.12 |
| vggt_n2/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 12% | 24% | 45% | 67% | 2.30 | -0.50 | 0.05 |
| vggt_n4/mono_depth.unidepth_v2 / car | 5207 | 100% | 12% | 25% | 45% | 64% | 2.42 | -0.48 | 0.13 |
| vggt_n4/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 13% | 27% | 47% | 69% | 2.19 | -0.46 | 0.05 |
| vggt_n8/mono_depth.unidepth_v2 / car | 5207 | 100% | 13% | 27% | 48% | 66% | 2.18 | -0.28 | 0.13 |
| vggt_n8/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 13% | 27% | 49% | 69% | 2.10 | -0.36 | 0.05 |
| vggt_s2/mono_depth.unidepth_v2 / car | 5207 | 100% | 14% | 28% | 50% | 67% | 2.03 | -0.03 | 0.13 |
| vggt_s2/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 14% | 29% | 48% | 70% | 2.10 | -0.22 | 0.05 |
| vggt_s4/mono_depth.unidepth_v2 / car | 5207 | 100% | 14% | 29% | 49% | 67% | 2.04 | +0.13 | 0.13 |
| vggt_s4/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 15% | 29% | 48% | 70% | 2.08 | -0.12 | 0.05 |
| vggt_shuf/mono_depth.unidepth_v2 / car | 5207 | 100% | 13% | 27% | 48% | 66% | 2.19 | -0.28 | 0.13 |
| vggt_shuf/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 13% | 27% | 48% | 69% | 2.10 | -0.36 | 0.05 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / car | 23% [21%, 26%] | 42% [39%, 45%] | 62% [59%, 65%] | 2.67 [2.36, 2.98] |
| vggt_n1/mono_depth.unidepth_v2 / pedestrian | 24% [20%, 26%] | 43% [39%, 47%] | 67% [62%, 71%] | 2.37 [2.15, 2.69] |
| vggt_n2/mono_depth.unidepth_v2 / car | 23% [20%, 26%] | 42% [39%, 45%] | 62% [59%, 66%] | 2.65 [2.36, 2.96] |
| vggt_n2/mono_depth.unidepth_v2 / pedestrian | 24% [21%, 27%] | 45% [41%, 49%] | 67% [62%, 71%] | 2.30 [2.06, 2.62] |
| vggt_n4/mono_depth.unidepth_v2 / car | 25% [23%, 28%] | 45% [42%, 48%] | 64% [61%, 67%] | 2.42 [2.16, 2.71] |
| vggt_n4/mono_depth.unidepth_v2 / pedestrian | 27% [23%, 30%] | 47% [42%, 51%] | 69% [65%, 73%] | 2.19 [1.93, 2.55] |
| vggt_n8/mono_depth.unidepth_v2 / car | 27% [24%, 30%] | 48% [45%, 51%] | 66% [63%, 69%] | 2.18 [1.93, 2.47] |
| vggt_n8/mono_depth.unidepth_v2 / pedestrian | 27% [23%, 31%] | 49% [43%, 53%] | 69% [65%, 73%] | 2.10 [1.82, 2.48] |
| vggt_s2/mono_depth.unidepth_v2 / car | 28% [25%, 31%] | 50% [46%, 53%] | 67% [63%, 70%] | 2.03 [1.83, 2.35] |
| vggt_s2/mono_depth.unidepth_v2 / pedestrian | 29% [25%, 33%] | 48% [43%, 53%] | 70% [66%, 74%] | 2.10 [1.84, 2.56] |
| vggt_s4/mono_depth.unidepth_v2 / car | 29% [26%, 32%] | 49% [46%, 53%] | 67% [64%, 71%] | 2.04 [1.77, 2.30] |
| vggt_s4/mono_depth.unidepth_v2 / pedestrian | 29% [25%, 33%] | 48% [43%, 53%] | 70% [66%, 74%] | 2.08 [1.83, 2.46] |
| vggt_shuf/mono_depth.unidepth_v2 / car | 27% [24%, 30%] | 48% [45%, 51%] | 66% [63%, 69%] | 2.19 [1.93, 2.47] |
| vggt_shuf/mono_depth.unidepth_v2 / pedestrian | 27% [23%, 31%] | 48% [43%, 53%] | 69% [65%, 73%] | 2.10 [1.83, 2.50] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 12% | 31% | 71% | 82% | 1.31 | +1.26 | 0.12 |
| vggt_n1/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 20% | 42% | 69% | 86% | 1.23 | +0.90 | 0.11 |
| vggt_n1/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 14% | 28% | 50% | 72% | 2.00 | -0.16 | 0.09 |
| vggt_n1/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 6% | 12% | 25% | 47% | 4.27 | -3.07 | 0.09 |
| vggt_n2/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 13% | 31% | 72% | 82% | 1.26 | +1.20 | 0.12 |
| vggt_n2/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 22% | 44% | 71% | 87% | 1.14 | +0.79 | 0.11 |
| vggt_n2/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 14% | 28% | 51% | 73% | 1.91 | -0.23 | 0.09 |
| vggt_n2/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 6% | 11% | 24% | 47% | 4.30 | -3.10 | 0.09 |
| vggt_n4/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 14% | 33% | 72% | 83% | 1.26 | +1.18 | 0.13 |
| vggt_n4/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 24% | 47% | 74% | 87% | 1.07 | +0.71 | 0.11 |
| vggt_n4/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 14% | 31% | 54% | 74% | 1.74 | -0.17 | 0.09 |
| vggt_n4/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 6% | 13% | 26% | 50% | 4.03 | -2.72 | 0.09 |
| vggt_n8/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 14% | 39% | 73% | 85% | 1.21 | +1.10 | 0.12 |
| vggt_n8/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 25% | 49% | 75% | 87% | 1.03 | +0.68 | 0.11 |
| vggt_n8/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 15% | 31% | 55% | 74% | 1.67 | -0.06 | 0.09 |
| vggt_n8/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 7% | 15% | 30% | 53% | 3.70 | -2.31 | 0.09 |
| vggt_s2/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 14% | 37% | 72% | 83% | 1.24 | +1.17 | 0.12 |
| vggt_s2/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 25% | 49% | 75% | 87% | 1.02 | +0.67 | 0.11 |
| vggt_s2/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 15% | 33% | 56% | 74% | 1.66 | +0.13 | 0.10 |
| vggt_s2/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 9% | 17% | 33% | 55% | 3.49 | -1.91 | 0.09 |
| vggt_s4/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 17% | 37% | 73% | 81% | 1.22 | +1.15 | 0.12 |
| vggt_s4/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 25% | 49% | 74% | 87% | 1.03 | +0.71 | 0.11 |
| vggt_s4/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 16% | 34% | 55% | 73% | 1.71 | +0.28 | 0.10 |
| vggt_s4/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 9% | 18% | 34% | 57% | 3.33 | -1.40 | 0.09 |
| vggt_shuf/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 14% | 39% | 74% | 85% | 1.21 | +1.12 | 0.12 |
| vggt_shuf/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 25% | 49% | 75% | 87% | 1.02 | +0.68 | 0.11 |
| vggt_shuf/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 15% | 31% | 55% | 74% | 1.68 | -0.05 | 0.09 |
| vggt_shuf/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 7% | 15% | 30% | 53% | 3.70 | -2.29 | 0.09 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 4% | 11% | 22% | 42% | 4.87 | -3.93 | 0.10 |
| vggt_n1/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 8% | 16% | 34% | 56% | 3.42 | -2.46 | 0.11 |
| vggt_n1/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 13% | 26% | 46% | 68% | 2.28 | -0.88 | 0.10 |
| vggt_n1/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 13% | 27% | 48% | 69% | 2.10 | +0.31 | 0.09 |
| vggt_n2/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 6% | 11% | 22% | 42% | 4.83 | -4.12 | 0.10 |
| vggt_n2/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 8% | 17% | 35% | 57% | 3.21 | -2.44 | 0.11 |
| vggt_n2/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 12% | 25% | 46% | 68% | 2.16 | -0.96 | 0.10 |
| vggt_n2/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 14% | 28% | 49% | 69% | 2.07 | +0.25 | 0.09 |
| vggt_n4/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 5% | 11% | 24% | 44% | 4.72 | -3.93 | 0.10 |
| vggt_n4/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 9% | 20% | 35% | 58% | 3.22 | -2.50 | 0.11 |
| vggt_n4/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 13% | 27% | 50% | 71% | 1.99 | -0.86 | 0.10 |
| vggt_n4/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 15% | 30% | 52% | 71% | 1.90 | +0.31 | 0.09 |
| vggt_n8/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 5% | 13% | 26% | 46% | 4.47 | -3.78 | 0.10 |
| vggt_n8/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 8% | 20% | 39% | 61% | 2.97 | -2.13 | 0.11 |
| vggt_n8/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 13% | 30% | 53% | 73% | 1.80 | -0.61 | 0.10 |
| vggt_n8/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 15% | 31% | 54% | 72% | 1.74 | +0.40 | 0.09 |
| vggt_s2/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 7% | 14% | 29% | 47% | 4.33 | -3.57 | 0.10 |
| vggt_s2/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 10% | 21% | 39% | 62% | 2.76 | -1.92 | 0.11 |
| vggt_s2/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 15% | 32% | 56% | 74% | 1.65 | -0.41 | 0.10 |
| vggt_s2/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 16% | 33% | 55% | 73% | 1.71 | +0.51 | 0.09 |
| vggt_s4/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 7% | 14% | 28% | 48% | 4.24 | -3.37 | 0.10 |
| vggt_s4/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 11% | 22% | 40% | 64% | 2.67 | -1.67 | 0.12 |
| vggt_s4/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 16% | 34% | 56% | 76% | 1.67 | -0.19 | 0.10 |
| vggt_s4/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 17% | 34% | 55% | 73% | 1.66 | +0.65 | 0.09 |
| vggt_shuf/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 6% | 13% | 26% | 46% | 4.44 | -3.73 | 0.10 |
| vggt_shuf/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 8% | 20% | 38% | 61% | 3.02 | -2.13 | 0.11 |
| vggt_shuf/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 14% | 30% | 53% | 73% | 1.80 | -0.61 | 0.10 |
| vggt_shuf/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 15% | 31% | 54% | 72% | 1.75 | +0.40 | 0.09 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 12% | 25% | 45% | 65% | 2.39 | -1.48 | 0.14 |
| vggt_n1/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 9% | 20% | 38% | 58% | 3.06 | +0.73 | 0.11 |
| vggt_n1/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 16% | 31% | 54% | 75% | 1.86 | -0.42 | 0.04 |
| vggt_n1/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 10% | 19% | 37% | 62% | 2.81 | -0.42 | 0.05 |
| vggt_n2/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 13% | 25% | 45% | 66% | 2.35 | -1.42 | 0.13 |
| vggt_n2/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 9% | 20% | 37% | 57% | 3.05 | +0.66 | 0.11 |
| vggt_n2/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 16% | 31% | 53% | 75% | 1.86 | -0.50 | 0.04 |
| vggt_n2/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 10% | 20% | 40% | 62% | 2.68 | -0.48 | 0.05 |
| vggt_n4/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 13% | 28% | 49% | 68% | 2.09 | -1.30 | 0.14 |
| vggt_n4/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 10% | 22% | 39% | 58% | 2.98 | +0.67 | 0.11 |
| vggt_n4/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 16% | 33% | 55% | 78% | 1.78 | -0.59 | 0.04 |
| vggt_n4/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 11% | 23% | 42% | 64% | 2.61 | -0.35 | 0.05 |
| vggt_n8/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 15% | 31% | 53% | 72% | 1.76 | -0.97 | 0.14 |
| vggt_n8/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 10% | 22% | 39% | 57% | 3.08 | +0.82 | 0.11 |
| vggt_n8/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 16% | 34% | 59% | 78% | 1.59 | -0.53 | 0.04 |
| vggt_n8/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 11% | 23% | 42% | 64% | 2.67 | -0.19 | 0.05 |
| vggt_s2/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 16% | 33% | 56% | 73% | 1.64 | -0.63 | 0.14 |
| vggt_s2/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 11% | 21% | 40% | 57% | 3.01 | +1.04 | 0.12 |
| vggt_s2/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 18% | 36% | 59% | 79% | 1.62 | -0.42 | 0.04 |
| vggt_s2/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 12% | 25% | 42% | 65% | 2.65 | -0.05 | 0.05 |
| vggt_s4/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 18% | 35% | 56% | 75% | 1.58 | -0.39 | 0.14 |
| vggt_s4/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 9% | 21% | 39% | 56% | 3.22 | +1.29 | 0.12 |
| vggt_s4/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 20% | 36% | 58% | 80% | 1.63 | -0.31 | 0.04 |
| vggt_s4/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 12% | 25% | 43% | 65% | 2.56 | +0.02 | 0.05 |
| vggt_shuf/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 15% | 31% | 53% | 72% | 1.77 | -0.97 | 0.14 |
| vggt_shuf/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 10% | 22% | 39% | 57% | 3.09 | +0.83 | 0.11 |
| vggt_shuf/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 17% | 34% | 59% | 78% | 1.62 | -0.53 | 0.04 |
| vggt_shuf/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 11% | 23% | 42% | 64% | 2.69 | -0.21 | 0.05 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 15% | 28% | 48% | 63% | 2.18 | -0.42 | 0.10 |
| vggt_n1/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 11% | 24% | 44% | 66% | 2.40 | -0.22 | 0.09 |
| vggt_n1/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 10% | 21% | 40% | 62% | 2.73 | -0.74 | 0.09 |
| vggt_n2/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 16% | 29% | 48% | 63% | 2.22 | -0.50 | 0.10 |
| vggt_n2/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 11% | 24% | 45% | 66% | 2.36 | -0.21 | 0.09 |
| vggt_n2/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 11% | 22% | 41% | 63% | 2.66 | -0.84 | 0.09 |
| vggt_n4/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 17% | 30% | 47% | 63% | 2.19 | -0.48 | 0.10 |
| vggt_n4/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 12% | 26% | 46% | 67% | 2.27 | -0.06 | 0.09 |
| vggt_n4/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 11% | 24% | 44% | 65% | 2.43 | -0.66 | 0.09 |
| vggt_n8/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 17% | 30% | 49% | 65% | 2.06 | -0.49 | 0.10 |
| vggt_n8/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 11% | 27% | 48% | 67% | 2.15 | -0.10 | 0.09 |
| vggt_n8/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 12% | 26% | 47% | 67% | 2.19 | -0.34 | 0.10 |
| vggt_s2/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 17% | 29% | 48% | 64% | 2.17 | -0.46 | 0.10 |
| vggt_s2/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 13% | 29% | 49% | 69% | 2.08 | +0.08 | 0.09 |
| vggt_s2/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 13% | 28% | 50% | 68% | 2.02 | -0.04 | 0.10 |
| vggt_s4/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 17% | 30% | 48% | 63% | 2.23 | -0.46 | 0.10 |
| vggt_s4/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 14% | 30% | 50% | 70% | 2.01 | +0.14 | 0.09 |
| vggt_s4/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 14% | 29% | 49% | 69% | 2.06 | +0.19 | 0.10 |
| vggt_shuf/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 17% | 30% | 49% | 65% | 2.06 | -0.49 | 0.10 |
| vggt_shuf/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 12% | 27% | 48% | 68% | 2.17 | -0.10 | 0.09 |
| vggt_shuf/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 12% | 26% | 47% | 67% | 2.19 | -0.34 | 0.10 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / none | 717 | 100% | 8% | 18% | 38% | 60% | 2.93 | -1.86 | 0.16 |
| vggt_n1/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 11% | 22% | 42% | 64% | 2.64 | -0.79 | 0.08 |
| vggt_n1/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 12% | 25% | 44% | 64% | 2.46 | -0.08 | 0.09 |
| vggt_n2/mono_depth.unidepth_v2 / none | 717 | 100% | 8% | 19% | 40% | 61% | 2.88 | -1.75 | 0.16 |
| vggt_n2/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 12% | 22% | 42% | 63% | 2.62 | -0.88 | 0.08 |
| vggt_n2/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 13% | 25% | 44% | 64% | 2.43 | -0.15 | 0.09 |
| vggt_n4/mono_depth.unidepth_v2 / none | 717 | 100% | 8% | 20% | 42% | 63% | 2.69 | -1.96 | 0.16 |
| vggt_n4/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 13% | 26% | 45% | 66% | 2.38 | -0.60 | 0.08 |
| vggt_n4/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 13% | 27% | 46% | 66% | 2.25 | -0.11 | 0.10 |
| vggt_n8/mono_depth.unidepth_v2 / none | 717 | 100% | 10% | 23% | 44% | 65% | 2.49 | -1.73 | 0.16 |
| vggt_n8/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 13% | 27% | 48% | 68% | 2.13 | -0.37 | 0.08 |
| vggt_n8/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 13% | 28% | 48% | 66% | 2.13 | -0.01 | 0.10 |
| vggt_s2/mono_depth.unidepth_v2 / none | 717 | 100% | 11% | 23% | 47% | 67% | 2.30 | -1.57 | 0.16 |
| vggt_s2/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 15% | 30% | 50% | 69% | 1.97 | -0.11 | 0.09 |
| vggt_s2/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 14% | 28% | 49% | 67% | 2.09 | +0.13 | 0.10 |
| vggt_s4/mono_depth.unidepth_v2 / none | 717 | 100% | 10% | 23% | 48% | 70% | 2.10 | -1.27 | 0.16 |
| vggt_s4/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 16% | 32% | 51% | 69% | 1.95 | +0.02 | 0.09 |
| vggt_s4/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 14% | 29% | 49% | 67% | 2.11 | +0.29 | 0.10 |
| vggt_shuf/mono_depth.unidepth_v2 / none | 717 | 100% | 10% | 23% | 44% | 66% | 2.49 | -1.73 | 0.16 |
| vggt_shuf/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 13% | 27% | 48% | 68% | 2.14 | -0.37 | 0.08 |
| vggt_shuf/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 14% | 28% | 48% | 66% | 2.14 | -0.01 | 0.10 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / day | 6589 | 100% | 11% | 23% | 42% | 63% | 2.59 | -0.69 | 0.09 |
| vggt_n1/mono_depth.unidepth_v2 / night | 451 | 100% | 9% | 21% | 46% | 63% | 2.32 | +1.11 | 0.12 |
| vggt_n2/mono_depth.unidepth_v2 / day | 6589 | 100% | 12% | 23% | 42% | 63% | 2.54 | -0.72 | 0.09 |
| vggt_n2/mono_depth.unidepth_v2 / night | 451 | 100% | 8% | 22% | 46% | 66% | 2.17 | +1.03 | 0.11 |
| vggt_n4/mono_depth.unidepth_v2 / day | 6589 | 100% | 12% | 25% | 45% | 65% | 2.40 | -0.59 | 0.09 |
| vggt_n4/mono_depth.unidepth_v2 / night | 451 | 100% | 11% | 27% | 53% | 69% | 1.80 | +0.85 | 0.11 |
| vggt_n8/mono_depth.unidepth_v2 / day | 6589 | 100% | 13% | 27% | 47% | 67% | 2.19 | -0.41 | 0.09 |
| vggt_n8/mono_depth.unidepth_v2 / night | 451 | 100% | 11% | 28% | 53% | 70% | 1.76 | +0.83 | 0.11 |
| vggt_s2/mono_depth.unidepth_v2 / day | 6589 | 100% | 14% | 28% | 49% | 67% | 2.11 | -0.18 | 0.10 |
| vggt_s2/mono_depth.unidepth_v2 / night | 451 | 100% | 10% | 28% | 56% | 70% | 1.70 | +0.89 | 0.12 |
| vggt_s4/mono_depth.unidepth_v2 / day | 6589 | 100% | 15% | 29% | 49% | 68% | 2.07 | -0.01 | 0.10 |
| vggt_s4/mono_depth.unidepth_v2 / night | 451 | 100% | 12% | 29% | 54% | 68% | 1.74 | +0.90 | 0.11 |
| vggt_shuf/mono_depth.unidepth_v2 / day | 6589 | 100% | 13% | 27% | 47% | 67% | 2.20 | -0.41 | 0.09 |
| vggt_shuf/mono_depth.unidepth_v2 / night | 451 | 100% | 11% | 28% | 53% | 70% | 1.75 | +0.84 | 0.11 |

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 11% | 24% | 43% | 64% | 2.50 | -0.46 | 0.09 |
| vggt_n1/mono_depth.unidepth_v2 / night | 451 | 100% | 9% | 21% | 46% | 63% | 2.32 | +1.11 | 0.12 |
| vggt_n1/mono_depth.unidepth_v2 / rain | 1186 | 100% | 12% | 22% | 38% | 58% | 3.06 | -1.91 | 0.11 |
| vggt_n2/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 12% | 24% | 43% | 64% | 2.47 | -0.51 | 0.09 |
| vggt_n2/mono_depth.unidepth_v2 / night | 451 | 100% | 8% | 22% | 46% | 66% | 2.17 | +1.03 | 0.11 |
| vggt_n2/mono_depth.unidepth_v2 / rain | 1186 | 100% | 13% | 22% | 39% | 59% | 2.95 | -1.93 | 0.11 |
| vggt_n4/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 12% | 26% | 45% | 66% | 2.33 | -0.41 | 0.09 |
| vggt_n4/mono_depth.unidepth_v2 / night | 451 | 100% | 11% | 27% | 53% | 69% | 1.80 | +0.85 | 0.11 |
| vggt_n4/mono_depth.unidepth_v2 / rain | 1186 | 100% | 12% | 24% | 42% | 61% | 2.71 | -1.69 | 0.11 |
| vggt_n8/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 13% | 27% | 48% | 67% | 2.15 | -0.25 | 0.09 |
| vggt_n8/mono_depth.unidepth_v2 / night | 451 | 100% | 11% | 28% | 53% | 70% | 1.76 | +0.83 | 0.11 |
| vggt_n8/mono_depth.unidepth_v2 / rain | 1186 | 100% | 13% | 26% | 46% | 65% | 2.33 | -1.16 | 0.11 |
| vggt_s2/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 15% | 29% | 49% | 68% | 2.10 | -0.04 | 0.09 |
| vggt_s2/mono_depth.unidepth_v2 / night | 451 | 100% | 10% | 28% | 56% | 70% | 1.70 | +0.89 | 0.12 |
| vggt_s2/mono_depth.unidepth_v2 / rain | 1186 | 100% | 13% | 27% | 48% | 67% | 2.16 | -0.88 | 0.11 |
| vggt_s4/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 15% | 29% | 48% | 68% | 2.10 | +0.11 | 0.09 |
| vggt_s4/mono_depth.unidepth_v2 / night | 451 | 100% | 12% | 29% | 54% | 68% | 1.74 | +0.90 | 0.11 |
| vggt_s4/mono_depth.unidepth_v2 / rain | 1186 | 100% | 16% | 32% | 51% | 69% | 1.89 | -0.57 | 0.11 |
| vggt_shuf/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 13% | 27% | 48% | 67% | 2.17 | -0.26 | 0.09 |
| vggt_shuf/mono_depth.unidepth_v2 / night | 451 | 100% | 11% | 28% | 53% | 70% | 1.75 | +0.84 | 0.11 |
| vggt_shuf/mono_depth.unidepth_v2 / rain | 1186 | 100% | 14% | 26% | 46% | 65% | 2.34 | -1.16 | 0.11 |

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 13% | 25% | 42% | 64% | 2.57 | -1.14 | 0.10 |
| vggt_n1/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 9% | 21% | 46% | 63% | 2.32 | +1.11 | 0.12 |
| vggt_n1/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 11% | 22% | 44% | 67% | 2.31 | -0.05 | 0.06 |
| vggt_n1/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 7% | 18% | 36% | 56% | 3.24 | +0.43 | 0.10 |
| vggt_n2/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 13% | 25% | 42% | 63% | 2.61 | -1.21 | 0.10 |
| vggt_n2/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 8% | 22% | 46% | 66% | 2.17 | +1.03 | 0.11 |
| vggt_n2/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 11% | 22% | 47% | 68% | 2.21 | -0.12 | 0.06 |
| vggt_n2/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 8% | 20% | 38% | 56% | 3.17 | +0.29 | 0.10 |
| vggt_n4/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 13% | 26% | 45% | 66% | 2.40 | -1.01 | 0.10 |
| vggt_n4/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 11% | 27% | 53% | 69% | 1.80 | +0.85 | 0.11 |
| vggt_n4/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 13% | 27% | 48% | 69% | 2.08 | -0.10 | 0.07 |
| vggt_n4/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 9% | 21% | 40% | 57% | 2.98 | +0.23 | 0.10 |
| vggt_n8/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 15% | 29% | 48% | 68% | 2.16 | -0.64 | 0.11 |
| vggt_n8/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 11% | 28% | 53% | 70% | 1.76 | +0.83 | 0.11 |
| vggt_n8/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 11% | 26% | 50% | 68% | 2.01 | -0.08 | 0.07 |
| vggt_n8/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 8% | 21% | 42% | 58% | 2.87 | +0.23 | 0.10 |
| vggt_s2/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 16% | 30% | 50% | 69% | 1.99 | -0.33 | 0.11 |
| vggt_s2/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 10% | 28% | 56% | 70% | 1.70 | +0.89 | 0.12 |
| vggt_s2/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 13% | 29% | 50% | 68% | 2.00 | -0.02 | 0.07 |
| vggt_s2/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 9% | 20% | 41% | 58% | 2.91 | +0.45 | 0.10 |
| vggt_s4/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 16% | 32% | 51% | 70% | 1.92 | -0.10 | 0.11 |
| vggt_s4/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 12% | 29% | 54% | 68% | 1.74 | +0.90 | 0.11 |
| vggt_s4/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 15% | 30% | 50% | 69% | 2.03 | +0.01 | 0.07 |
| vggt_s4/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 7% | 17% | 38% | 57% | 3.15 | +0.71 | 0.10 |
| vggt_shuf/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 15% | 28% | 48% | 68% | 2.17 | -0.64 | 0.11 |
| vggt_shuf/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 11% | 28% | 53% | 70% | 1.75 | +0.84 | 0.11 |
| vggt_shuf/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 11% | 27% | 50% | 68% | 2.01 | -0.06 | 0.07 |
| vggt_shuf/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 8% | 21% | 42% | 58% | 2.88 | +0.23 | 0.10 |

## `surface_q`

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / car | 5207 | 100% | 6% | 16% | 33% | 54% | 3.54 | -2.29 | 0.12 |
| vggt_n1/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 13% | 24% | 46% | 69% | 2.21 | -0.89 | 0.04 |
| vggt_n2/mono_depth.unidepth_v2 / car | 5207 | 100% | 6% | 15% | 32% | 54% | 3.55 | -2.36 | 0.12 |
| vggt_n2/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 13% | 26% | 46% | 68% | 2.19 | -0.97 | 0.04 |
| vggt_n4/mono_depth.unidepth_v2 / car | 5207 | 100% | 6% | 15% | 33% | 55% | 3.40 | -2.23 | 0.12 |
| vggt_n4/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 15% | 28% | 49% | 70% | 2.06 | -0.90 | 0.04 |
| vggt_n8/mono_depth.unidepth_v2 / car | 5207 | 100% | 6% | 17% | 36% | 58% | 3.21 | -1.98 | 0.12 |
| vggt_n8/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 15% | 29% | 50% | 71% | 2.01 | -0.75 | 0.04 |
| vggt_s2/mono_depth.unidepth_v2 / car | 5207 | 100% | 7% | 18% | 38% | 60% | 2.96 | -1.78 | 0.12 |
| vggt_s2/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 16% | 30% | 50% | 71% | 1.98 | -0.67 | 0.05 |
| vggt_s4/mono_depth.unidepth_v2 / car | 5207 | 100% | 7% | 19% | 41% | 62% | 2.71 | -1.56 | 0.12 |
| vggt_s4/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 17% | 30% | 52% | 73% | 1.89 | -0.53 | 0.05 |
| vggt_shuf/mono_depth.unidepth_v2 / car | 5207 | 100% | 6% | 17% | 36% | 58% | 3.21 | -1.98 | 0.12 |
| vggt_shuf/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 15% | 29% | 50% | 71% | 2.01 | -0.76 | 0.04 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / car | 16% [14%, 19%] | 33% [29%, 36%] | 54% [50%, 57%] | 3.54 [3.17, 4.00] |
| vggt_n1/mono_depth.unidepth_v2 / pedestrian | 24% [20%, 28%] | 46% [41%, 52%] | 69% [63%, 73%] | 2.21 [1.90, 2.58] |
| vggt_n2/mono_depth.unidepth_v2 / car | 15% [13%, 18%] | 32% [29%, 36%] | 54% [51%, 58%] | 3.55 [3.24, 3.94] |
| vggt_n2/mono_depth.unidepth_v2 / pedestrian | 26% [22%, 29%] | 46% [41%, 52%] | 68% [64%, 73%] | 2.19 [1.92, 2.53] |
| vggt_n4/mono_depth.unidepth_v2 / car | 15% [13%, 18%] | 33% [30%, 37%] | 55% [52%, 59%] | 3.40 [3.04, 3.78] |
| vggt_n4/mono_depth.unidepth_v2 / pedestrian | 28% [24%, 32%] | 49% [44%, 55%] | 70% [65%, 75%] | 2.06 [1.76, 2.39] |
| vggt_n8/mono_depth.unidepth_v2 / car | 17% [14%, 19%] | 36% [32%, 39%] | 58% [55%, 61%] | 3.21 [2.90, 3.53] |
| vggt_n8/mono_depth.unidepth_v2 / pedestrian | 29% [25%, 34%] | 50% [44%, 55%] | 71% [66%, 75%] | 2.01 [1.71, 2.38] |
| vggt_s2/mono_depth.unidepth_v2 / car | 18% [15%, 21%] | 38% [35%, 42%] | 60% [56%, 64%] | 2.96 [2.64, 3.31] |
| vggt_s2/mono_depth.unidepth_v2 / pedestrian | 30% [26%, 34%] | 50% [45%, 56%] | 71% [67%, 75%] | 1.98 [1.68, 2.33] |
| vggt_s4/mono_depth.unidepth_v2 / car | 19% [16%, 21%] | 41% [37%, 44%] | 62% [58%, 65%] | 2.71 [2.40, 3.10] |
| vggt_s4/mono_depth.unidepth_v2 / pedestrian | 30% [26%, 34%] | 52% [46%, 57%] | 73% [68%, 77%] | 1.89 [1.65, 2.25] |
| vggt_shuf/mono_depth.unidepth_v2 / car | 17% [14%, 19%] | 36% [32%, 39%] | 58% [54%, 61%] | 3.21 [2.89, 3.52] |
| vggt_shuf/mono_depth.unidepth_v2 / pedestrian | 29% [25%, 33%] | 50% [44%, 55%] | 71% [66%, 75%] | 2.01 [1.71, 2.37] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 13% | 58% | 88% | 95% | 0.89 | +0.13 | 0.11 |
| vggt_n1/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 15% | 36% | 73% | 88% | 1.35 | -0.52 | 0.10 |
| vggt_n1/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 8% | 18% | 38% | 68% | 2.64 | -1.54 | 0.09 |
| vggt_n1/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 4% | 8% | 16% | 36% | 5.40 | -4.53 | 0.08 |
| vggt_n2/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 14% | 62% | 88% | 95% | 0.86 | +0.08 | 0.10 |
| vggt_n2/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 16% | 36% | 73% | 88% | 1.31 | -0.64 | 0.10 |
| vggt_n2/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 8% | 18% | 37% | 68% | 2.64 | -1.63 | 0.09 |
| vggt_n2/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 3% | 7% | 16% | 37% | 5.43 | -4.57 | 0.08 |
| vggt_n4/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 19% | 64% | 88% | 95% | 0.85 | +0.02 | 0.10 |
| vggt_n4/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 17% | 37% | 74% | 89% | 1.32 | -0.71 | 0.10 |
| vggt_n4/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 9% | 20% | 40% | 70% | 2.50 | -1.54 | 0.09 |
| vggt_n4/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 3% | 7% | 17% | 38% | 5.14 | -4.24 | 0.08 |
| vggt_n8/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 21% | 65% | 88% | 95% | 0.86 | -0.05 | 0.10 |
| vggt_n8/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 17% | 38% | 75% | 89% | 1.30 | -0.73 | 0.10 |
| vggt_n8/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 10% | 20% | 42% | 71% | 2.41 | -1.46 | 0.09 |
| vggt_n8/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 4% | 9% | 19% | 42% | 4.77 | -3.75 | 0.08 |
| vggt_s2/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 21% | 63% | 88% | 95% | 0.86 | -0.06 | 0.10 |
| vggt_s2/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 17% | 38% | 75% | 89% | 1.30 | -0.74 | 0.10 |
| vggt_s2/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 10% | 22% | 44% | 70% | 2.29 | -1.25 | 0.09 |
| vggt_s2/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 5% | 11% | 22% | 45% | 4.51 | -3.30 | 0.09 |
| vggt_s4/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 22% | 62% | 89% | 95% | 0.87 | -0.08 | 0.10 |
| vggt_s4/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 17% | 37% | 75% | 88% | 1.30 | -0.71 | 0.10 |
| vggt_s4/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 10% | 23% | 46% | 71% | 2.21 | -1.06 | 0.09 |
| vggt_s4/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 6% | 12% | 25% | 49% | 4.10 | -2.79 | 0.09 |
| vggt_shuf/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 21% | 65% | 88% | 95% | 0.86 | -0.05 | 0.10 |
| vggt_shuf/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 16% | 38% | 75% | 89% | 1.31 | -0.74 | 0.10 |
| vggt_shuf/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 9% | 20% | 42% | 70% | 2.40 | -1.46 | 0.09 |
| vggt_shuf/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 4% | 9% | 19% | 42% | 4.76 | -3.76 | 0.08 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 3% | 8% | 17% | 34% | 5.93 | -5.27 | 0.09 |
| vggt_n1/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 7% | 14% | 25% | 46% | 4.32 | -3.82 | 0.11 |
| vggt_n1/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 10% | 20% | 38% | 63% | 2.85 | -2.24 | 0.09 |
| vggt_n1/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 9% | 21% | 43% | 65% | 2.44 | -1.23 | 0.08 |
| vggt_n2/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 3% | 8% | 18% | 35% | 5.91 | -5.41 | 0.09 |
| vggt_n2/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 6% | 13% | 25% | 47% | 4.33 | -3.83 | 0.11 |
| vggt_n2/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 10% | 21% | 37% | 62% | 2.89 | -2.31 | 0.09 |
| vggt_n2/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 8% | 21% | 43% | 65% | 2.47 | -1.28 | 0.08 |
| vggt_n4/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 4% | 8% | 19% | 36% | 5.82 | -5.26 | 0.09 |
| vggt_n4/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 5% | 13% | 25% | 47% | 4.32 | -3.91 | 0.11 |
| vggt_n4/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 9% | 19% | 39% | 65% | 2.74 | -2.22 | 0.09 |
| vggt_n4/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 10% | 22% | 45% | 67% | 2.37 | -1.24 | 0.08 |
| vggt_n8/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 4% | 9% | 19% | 37% | 5.53 | -5.01 | 0.09 |
| vggt_n8/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 5% | 15% | 28% | 50% | 3.99 | -3.52 | 0.11 |
| vggt_n8/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 10% | 22% | 42% | 66% | 2.53 | -1.91 | 0.09 |
| vggt_n8/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 10% | 23% | 46% | 69% | 2.22 | -1.14 | 0.08 |
| vggt_s2/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 5% | 10% | 21% | 39% | 5.37 | -4.73 | 0.09 |
| vggt_s2/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 7% | 16% | 28% | 52% | 3.77 | -3.24 | 0.11 |
| vggt_s2/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 11% | 25% | 46% | 68% | 2.29 | -1.72 | 0.10 |
| vggt_s2/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 11% | 24% | 48% | 70% | 2.10 | -0.98 | 0.08 |
| vggt_s4/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 5% | 10% | 20% | 40% | 5.34 | -4.47 | 0.10 |
| vggt_s4/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 8% | 17% | 32% | 55% | 3.56 | -2.88 | 0.11 |
| vggt_s4/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 10% | 24% | 49% | 70% | 2.12 | -1.48 | 0.10 |
| vggt_s4/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 11% | 25% | 51% | 72% | 1.96 | -0.81 | 0.08 |
| vggt_shuf/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 4% | 9% | 19% | 37% | 5.52 | -4.99 | 0.09 |
| vggt_shuf/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 5% | 14% | 27% | 50% | 3.97 | -3.49 | 0.11 |
| vggt_shuf/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 10% | 22% | 43% | 66% | 2.51 | -1.90 | 0.10 |
| vggt_shuf/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 10% | 23% | 46% | 69% | 2.22 | -1.13 | 0.08 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 5% | 15% | 32% | 54% | 3.50 | -3.12 | 0.13 |
| vggt_n1/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 8% | 18% | 34% | 53% | 3.57 | -1.10 | 0.10 |
| vggt_n1/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 17% | 29% | 52% | 75% | 1.85 | -0.81 | 0.04 |
| vggt_n1/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 10% | 21% | 43% | 65% | 2.50 | -0.98 | 0.05 |
| vggt_n2/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 5% | 15% | 32% | 56% | 3.46 | -3.11 | 0.13 |
| vggt_n2/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 7% | 16% | 33% | 52% | 3.69 | -1.19 | 0.10 |
| vggt_n2/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 15% | 30% | 52% | 74% | 1.92 | -0.89 | 0.04 |
| vggt_n2/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 11% | 23% | 43% | 65% | 2.37 | -1.02 | 0.05 |
| vggt_n4/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 5% | 15% | 34% | 58% | 3.22 | -2.90 | 0.13 |
| vggt_n4/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 6% | 15% | 32% | 52% | 3.68 | -1.16 | 0.10 |
| vggt_n4/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 18% | 32% | 54% | 78% | 1.80 | -0.99 | 0.04 |
| vggt_n4/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 14% | 26% | 46% | 66% | 2.24 | -0.83 | 0.05 |
| vggt_n8/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 6% | 17% | 37% | 62% | 2.95 | -2.61 | 0.13 |
| vggt_n8/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 7% | 16% | 33% | 53% | 3.69 | -1.01 | 0.10 |
| vggt_n8/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 18% | 34% | 57% | 78% | 1.65 | -0.95 | 0.04 |
| vggt_n8/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 14% | 27% | 46% | 66% | 2.28 | -0.66 | 0.05 |
| vggt_s2/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 7% | 19% | 41% | 64% | 2.64 | -2.25 | 0.13 |
| vggt_s2/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 8% | 17% | 34% | 53% | 3.64 | -0.80 | 0.11 |
| vggt_s2/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 20% | 36% | 57% | 78% | 1.64 | -0.76 | 0.04 |
| vggt_s2/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 14% | 27% | 46% | 68% | 2.26 | -0.55 | 0.05 |
| vggt_s4/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 7% | 20% | 44% | 67% | 2.37 | -2.06 | 0.13 |
| vggt_s4/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 7% | 17% | 36% | 54% | 3.47 | -0.48 | 0.11 |
| vggt_s4/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 20% | 35% | 57% | 80% | 1.69 | -0.66 | 0.04 |
| vggt_s4/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 15% | 27% | 49% | 68% | 2.10 | -0.37 | 0.05 |
| vggt_shuf/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 6% | 17% | 37% | 61% | 2.95 | -2.62 | 0.13 |
| vggt_shuf/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 7% | 16% | 33% | 53% | 3.70 | -1.01 | 0.10 |
| vggt_shuf/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 18% | 33% | 57% | 78% | 1.66 | -0.95 | 0.04 |
| vggt_shuf/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 14% | 27% | 46% | 66% | 2.29 | -0.66 | 0.05 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 6% | 18% | 41% | 61% | 2.75 | -1.89 | 0.09 |
| vggt_n1/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 11% | 22% | 41% | 61% | 2.72 | -1.53 | 0.09 |
| vggt_n1/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 7% | 17% | 33% | 55% | 3.43 | -2.17 | 0.09 |
| vggt_n2/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 6% | 17% | 41% | 60% | 2.84 | -1.92 | 0.09 |
| vggt_n2/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 10% | 21% | 41% | 62% | 2.70 | -1.55 | 0.09 |
| vggt_n2/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 7% | 17% | 33% | 56% | 3.44 | -2.24 | 0.09 |
| vggt_n4/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 6% | 19% | 41% | 59% | 2.59 | -1.92 | 0.09 |
| vggt_n4/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 11% | 22% | 42% | 63% | 2.55 | -1.53 | 0.09 |
| vggt_n4/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 8% | 17% | 35% | 58% | 3.20 | -2.08 | 0.09 |
| vggt_n8/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 7% | 19% | 41% | 61% | 2.66 | -1.94 | 0.09 |
| vggt_n8/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 11% | 24% | 43% | 64% | 2.56 | -1.49 | 0.09 |
| vggt_n8/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 8% | 19% | 37% | 60% | 3.01 | -1.78 | 0.09 |
| vggt_s2/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 6% | 19% | 42% | 61% | 2.62 | -1.92 | 0.09 |
| vggt_s2/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 13% | 25% | 44% | 65% | 2.39 | -1.30 | 0.09 |
| vggt_s2/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 9% | 20% | 40% | 63% | 2.81 | -1.51 | 0.09 |
| vggt_s4/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 6% | 18% | 42% | 60% | 2.57 | -1.93 | 0.09 |
| vggt_s4/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 13% | 25% | 46% | 67% | 2.28 | -1.20 | 0.09 |
| vggt_s4/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 9% | 22% | 43% | 65% | 2.48 | -1.21 | 0.09 |
| vggt_shuf/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 7% | 19% | 41% | 61% | 2.66 | -1.94 | 0.09 |
| vggt_shuf/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 11% | 24% | 43% | 64% | 2.56 | -1.48 | 0.09 |
| vggt_shuf/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 8% | 18% | 37% | 60% | 3.01 | -1.78 | 0.09 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / none | 717 | 100% | 5% | 15% | 27% | 51% | 3.81 | -3.29 | 0.15 |
| vggt_n1/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 7% | 17% | 34% | 57% | 3.28 | -2.14 | 0.08 |
| vggt_n1/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 9% | 20% | 40% | 59% | 2.81 | -1.55 | 0.09 |
| vggt_n2/mono_depth.unidepth_v2 / none | 717 | 100% | 6% | 15% | 29% | 54% | 3.73 | -3.38 | 0.15 |
| vggt_n2/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 7% | 16% | 33% | 57% | 3.27 | -2.20 | 0.08 |
| vggt_n2/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 8% | 20% | 40% | 60% | 2.85 | -1.64 | 0.09 |
| vggt_n4/mono_depth.unidepth_v2 / none | 717 | 100% | 6% | 15% | 30% | 52% | 3.76 | -3.51 | 0.15 |
| vggt_n4/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 8% | 18% | 35% | 59% | 3.07 | -1.98 | 0.08 |
| vggt_n4/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 9% | 20% | 41% | 61% | 2.73 | -1.62 | 0.09 |
| vggt_n8/mono_depth.unidepth_v2 / none | 717 | 100% | 5% | 17% | 32% | 53% | 3.54 | -3.30 | 0.15 |
| vggt_n8/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 9% | 19% | 38% | 62% | 2.87 | -1.78 | 0.08 |
| vggt_n8/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 9% | 21% | 42% | 62% | 2.67 | -1.52 | 0.09 |
| vggt_s2/mono_depth.unidepth_v2 / none | 717 | 100% | 8% | 19% | 35% | 56% | 3.25 | -3.09 | 0.15 |
| vggt_s2/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 10% | 22% | 41% | 64% | 2.64 | -1.54 | 0.08 |
| vggt_s2/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 10% | 21% | 43% | 64% | 2.51 | -1.38 | 0.09 |
| vggt_s4/mono_depth.unidepth_v2 / none | 717 | 100% | 9% | 21% | 38% | 60% | 3.05 | -2.78 | 0.15 |
| vggt_s4/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 10% | 22% | 43% | 65% | 2.37 | -1.33 | 0.08 |
| vggt_s4/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 10% | 22% | 45% | 65% | 2.39 | -1.18 | 0.09 |
| vggt_shuf/mono_depth.unidepth_v2 / none | 717 | 100% | 6% | 16% | 32% | 53% | 3.49 | -3.31 | 0.15 |
| vggt_shuf/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 8% | 19% | 38% | 62% | 2.86 | -1.79 | 0.08 |
| vggt_shuf/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 9% | 21% | 42% | 62% | 2.67 | -1.52 | 0.09 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / day | 6589 | 100% | 7% | 17% | 35% | 57% | 3.20 | -2.08 | 0.09 |
| vggt_n1/mono_depth.unidepth_v2 / night | 451 | 100% | 13% | 32% | 52% | 67% | 1.81 | -0.79 | 0.10 |
| vggt_n2/mono_depth.unidepth_v2 / day | 6589 | 100% | 7% | 17% | 35% | 57% | 3.24 | -2.12 | 0.09 |
| vggt_n2/mono_depth.unidepth_v2 / night | 451 | 100% | 12% | 33% | 54% | 67% | 1.62 | -0.86 | 0.10 |
| vggt_n4/mono_depth.unidepth_v2 / day | 6589 | 100% | 8% | 18% | 36% | 59% | 3.07 | -1.98 | 0.09 |
| vggt_n4/mono_depth.unidepth_v2 / night | 451 | 100% | 13% | 31% | 55% | 69% | 1.65 | -1.07 | 0.10 |
| vggt_n8/mono_depth.unidepth_v2 / day | 6589 | 100% | 8% | 19% | 38% | 61% | 2.94 | -1.83 | 0.09 |
| vggt_n8/mono_depth.unidepth_v2 / night | 451 | 100% | 12% | 30% | 57% | 69% | 1.61 | -1.08 | 0.10 |
| vggt_s2/mono_depth.unidepth_v2 / day | 6589 | 100% | 9% | 20% | 40% | 62% | 2.75 | -1.66 | 0.09 |
| vggt_s2/mono_depth.unidepth_v2 / night | 451 | 100% | 12% | 31% | 58% | 71% | 1.54 | -0.99 | 0.10 |
| vggt_s4/mono_depth.unidepth_v2 / day | 6589 | 100% | 10% | 21% | 43% | 64% | 2.49 | -1.40 | 0.09 |
| vggt_s4/mono_depth.unidepth_v2 / night | 451 | 100% | 10% | 30% | 58% | 70% | 1.63 | -0.97 | 0.10 |
| vggt_shuf/mono_depth.unidepth_v2 / day | 6589 | 100% | 8% | 19% | 38% | 61% | 2.93 | -1.84 | 0.09 |
| vggt_shuf/mono_depth.unidepth_v2 / night | 451 | 100% | 12% | 30% | 57% | 69% | 1.61 | -1.07 | 0.10 |

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 8% | 18% | 37% | 59% | 3.01 | -1.80 | 0.08 |
| vggt_n1/mono_depth.unidepth_v2 / night | 451 | 100% | 13% | 32% | 52% | 67% | 1.81 | -0.79 | 0.10 |
| vggt_n1/mono_depth.unidepth_v2 / rain | 1186 | 100% | 5% | 13% | 27% | 47% | 4.29 | -3.64 | 0.10 |
| vggt_n2/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 8% | 18% | 37% | 59% | 3.03 | -1.88 | 0.08 |
| vggt_n2/mono_depth.unidepth_v2 / night | 451 | 100% | 12% | 33% | 54% | 67% | 1.62 | -0.86 | 0.10 |
| vggt_n2/mono_depth.unidepth_v2 / rain | 1186 | 100% | 5% | 13% | 26% | 48% | 4.18 | -3.63 | 0.10 |
| vggt_n4/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 8% | 18% | 38% | 61% | 2.87 | -1.78 | 0.08 |
| vggt_n4/mono_depth.unidepth_v2 / night | 451 | 100% | 13% | 31% | 55% | 69% | 1.65 | -1.07 | 0.10 |
| vggt_n4/mono_depth.unidepth_v2 / rain | 1186 | 100% | 6% | 13% | 27% | 50% | 4.01 | -3.33 | 0.11 |
| vggt_n8/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 9% | 20% | 40% | 62% | 2.80 | -1.68 | 0.08 |
| vggt_n8/mono_depth.unidepth_v2 / night | 451 | 100% | 12% | 30% | 57% | 69% | 1.61 | -1.08 | 0.10 |
| vggt_n8/mono_depth.unidepth_v2 / rain | 1186 | 100% | 6% | 16% | 31% | 54% | 3.62 | -2.82 | 0.11 |
| vggt_s2/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 10% | 21% | 42% | 64% | 2.63 | -1.47 | 0.09 |
| vggt_s2/mono_depth.unidepth_v2 / night | 451 | 100% | 12% | 31% | 58% | 71% | 1.54 | -0.99 | 0.10 |
| vggt_s2/mono_depth.unidepth_v2 / rain | 1186 | 100% | 7% | 17% | 34% | 57% | 3.28 | -2.49 | 0.11 |
| vggt_s4/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 10% | 22% | 44% | 65% | 2.43 | -1.25 | 0.09 |
| vggt_s4/mono_depth.unidepth_v2 / night | 451 | 100% | 10% | 30% | 58% | 70% | 1.63 | -0.97 | 0.10 |
| vggt_s4/mono_depth.unidepth_v2 / rain | 1186 | 100% | 7% | 17% | 37% | 62% | 2.84 | -2.20 | 0.11 |
| vggt_shuf/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 9% | 20% | 40% | 62% | 2.80 | -1.69 | 0.08 |
| vggt_shuf/mono_depth.unidepth_v2 / night | 451 | 100% | 12% | 30% | 57% | 69% | 1.61 | -1.07 | 0.10 |
| vggt_shuf/mono_depth.unidepth_v2 / rain | 1186 | 100% | 6% | 15% | 31% | 54% | 3.62 | -2.82 | 0.11 |

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| vggt_n1/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 6% | 15% | 32% | 55% | 3.52 | -2.67 | 0.10 |
| vggt_n1/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 13% | 32% | 52% | 67% | 1.81 | -0.79 | 0.10 |
| vggt_n1/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 11% | 22% | 43% | 66% | 2.37 | -1.05 | 0.06 |
| vggt_n1/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 9% | 22% | 36% | 53% | 3.45 | -1.04 | 0.09 |
| vggt_n2/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 6% | 14% | 31% | 55% | 3.59 | -2.75 | 0.10 |
| vggt_n2/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 12% | 33% | 54% | 67% | 1.62 | -0.86 | 0.10 |
| vggt_n2/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 10% | 23% | 43% | 66% | 2.33 | -1.08 | 0.06 |
| vggt_n2/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 9% | 21% | 39% | 55% | 3.32 | -1.14 | 0.09 |
| vggt_n4/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 6% | 14% | 32% | 57% | 3.35 | -2.50 | 0.10 |
| vggt_n4/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 13% | 31% | 55% | 69% | 1.65 | -1.07 | 0.10 |
| vggt_n4/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 13% | 26% | 46% | 66% | 2.30 | -1.03 | 0.06 |
| vggt_n4/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 9% | 20% | 38% | 55% | 3.12 | -1.39 | 0.09 |
| vggt_n8/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 7% | 16% | 35% | 60% | 3.15 | -2.18 | 0.10 |
| vggt_n8/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 12% | 30% | 57% | 69% | 1.61 | -1.08 | 0.10 |
| vggt_n8/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 13% | 27% | 46% | 66% | 2.24 | -0.93 | 0.06 |
| vggt_n8/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 9% | 21% | 38% | 56% | 3.33 | -1.31 | 0.08 |
| vggt_s2/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 7% | 17% | 38% | 63% | 2.85 | -1.92 | 0.10 |
| vggt_s2/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 12% | 31% | 58% | 71% | 1.54 | -0.99 | 0.10 |
| vggt_s2/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 14% | 29% | 47% | 66% | 2.23 | -0.86 | 0.06 |
| vggt_s2/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 11% | 23% | 39% | 55% | 3.23 | -1.07 | 0.09 |
| vggt_s4/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 8% | 18% | 41% | 65% | 2.54 | -1.71 | 0.10 |
| vggt_s4/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 10% | 30% | 58% | 70% | 1.63 | -0.97 | 0.10 |
| vggt_s4/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 15% | 29% | 48% | 67% | 2.15 | -0.77 | 0.06 |
| vggt_s4/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 11% | 22% | 40% | 56% | 3.15 | -0.86 | 0.09 |
| vggt_shuf/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 7% | 16% | 35% | 60% | 3.15 | -2.19 | 0.10 |
| vggt_shuf/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 12% | 30% | 57% | 69% | 1.61 | -1.07 | 0.10 |
| vggt_shuf/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 13% | 27% | 46% | 66% | 2.25 | -0.93 | 0.06 |
| vggt_shuf/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 9% | 21% | 38% | 55% | 3.27 | -1.31 | 0.08 |

