Scale tier: **LiDAR-free**. Ego-pose-derived metadata: **odometry upper bound**.

Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; other class/key combinations in these scorer tables are supplemental.

# Localization, masks = oracle_gt, 2587 clips from 150 scenes

`lifted`: share of scored ground-truth objects with a matched 3D centre (within 4 m when masks come from the detector). R@t: share within t metres in the ground plane. Error statistics are over those objects only. Radial < 0 means nearer to the camera than the box centre.

## Surface median pushed along the ray by the class prior (`center_prior`)

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / car | 5207 | 100% | 13% | 33% | 59% | 80% | 1.55 | -0.68 | 0.19 |
| pi3_n1/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 21% | 38% | 58% | 77% | 1.54 | -0.00 | 0.06 |
| pi3_n2/mono_depth.unidepth_v2 / car | 5207 | 100% | 14% | 36% | 61% | 81% | 1.46 | -0.60 | 0.19 |
| pi3_n2/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 22% | 39% | 61% | 79% | 1.44 | +0.06 | 0.06 |
| pi3_n4/mono_depth.unidepth_v2 / car | 5207 | 100% | 17% | 39% | 64% | 83% | 1.34 | -0.33 | 0.20 |
| pi3_n4/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 22% | 41% | 62% | 81% | 1.30 | +0.26 | 0.06 |
| pi3_n8/mono_depth.unidepth_v2 / car | 5207 | 100% | 17% | 39% | 65% | 83% | 1.31 | -0.14 | 0.19 |
| pi3_n8/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 21% | 41% | 63% | 81% | 1.35 | +0.34 | 0.06 |
| pi3_s2/mono_depth.unidepth_v2 / car | 5207 | 100% | 17% | 39% | 66% | 84% | 1.32 | -0.02 | 0.20 |
| pi3_s2/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 19% | 38% | 61% | 80% | 1.44 | +0.43 | 0.06 |
| pi3_s4/mono_depth.unidepth_v2 / car | 5207 | 100% | 17% | 40% | 66% | 84% | 1.32 | +0.03 | 0.20 |
| pi3_s4/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 20% | 38% | 61% | 80% | 1.38 | +0.46 | 0.06 |
| pi3_shuf/mono_depth.unidepth_v2 / car | 5207 | 100% | 17% | 39% | 65% | 83% | 1.32 | -0.13 | 0.20 |
| pi3_shuf/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 21% | 41% | 63% | 80% | 1.35 | +0.36 | 0.06 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / car | 33% [31%, 36%] | 59% [56%, 61%] | 80% [78%, 82%] | 1.55 [1.44, 1.68] |
| pi3_n1/mono_depth.unidepth_v2 / pedestrian | 38% [32%, 44%] | 58% [53%, 64%] | 77% [73%, 81%] | 1.54 [1.28, 1.89] |
| pi3_n2/mono_depth.unidepth_v2 / car | 36% [33%, 39%] | 61% [58%, 64%] | 81% [79%, 83%] | 1.46 [1.36, 1.58] |
| pi3_n2/mono_depth.unidepth_v2 / pedestrian | 39% [33%, 45%] | 61% [55%, 66%] | 79% [75%, 83%] | 1.44 [1.19, 1.73] |
| pi3_n4/mono_depth.unidepth_v2 / car | 39% [36%, 42%] | 64% [61%, 67%] | 83% [80%, 85%] | 1.34 [1.24, 1.45] |
| pi3_n4/mono_depth.unidepth_v2 / pedestrian | 41% [35%, 47%] | 62% [57%, 68%] | 81% [77%, 84%] | 1.30 [1.08, 1.58] |
| pi3_n8/mono_depth.unidepth_v2 / car | 39% [36%, 43%] | 65% [62%, 68%] | 83% [81%, 86%] | 1.31 [1.22, 1.42] |
| pi3_n8/mono_depth.unidepth_v2 / pedestrian | 41% [35%, 47%] | 63% [58%, 68%] | 81% [77%, 84%] | 1.35 [1.13, 1.59] |
| pi3_s2/mono_depth.unidepth_v2 / car | 39% [36%, 42%] | 66% [62%, 68%] | 84% [81%, 86%] | 1.32 [1.22, 1.42] |
| pi3_s2/mono_depth.unidepth_v2 / pedestrian | 38% [33%, 44%] | 61% [55%, 65%] | 80% [76%, 83%] | 1.44 [1.22, 1.66] |
| pi3_s4/mono_depth.unidepth_v2 / car | 40% [36%, 43%] | 66% [63%, 69%] | 84% [82%, 86%] | 1.32 [1.21, 1.42] |
| pi3_s4/mono_depth.unidepth_v2 / pedestrian | 38% [33%, 44%] | 61% [56%, 66%] | 80% [76%, 83%] | 1.38 [1.19, 1.63] |
| pi3_shuf/mono_depth.unidepth_v2 / car | 39% [36%, 43%] | 65% [62%, 68%] | 83% [81%, 86%] | 1.32 [1.22, 1.42] |
| pi3_shuf/mono_depth.unidepth_v2 / pedestrian | 41% [35%, 47%] | 63% [58%, 68%] | 80% [77%, 84%] | 1.35 [1.11, 1.60] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 45% | 91% | 100% | 100% | 0.54 | -0.15 | 0.09 |
| pi3_n1/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 26% | 60% | 88% | 94% | 0.83 | -0.49 | 0.11 |
| pi3_n1/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 16% | 37% | 66% | 86% | 1.39 | -0.49 | 0.12 |
| pi3_n1/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 8% | 19% | 39% | 67% | 2.60 | -0.89 | 0.14 |
| pi3_n2/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 45% | 91% | 100% | 100% | 0.53 | -0.14 | 0.08 |
| pi3_n2/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 27% | 62% | 89% | 95% | 0.79 | -0.44 | 0.12 |
| pi3_n2/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 18% | 39% | 69% | 87% | 1.31 | -0.35 | 0.12 |
| pi3_n2/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 9% | 21% | 42% | 69% | 2.43 | -0.66 | 0.14 |
| pi3_n4/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 45% | 92% | 100% | 100% | 0.54 | -0.13 | 0.08 |
| pi3_n4/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 30% | 64% | 89% | 94% | 0.76 | -0.33 | 0.11 |
| pi3_n4/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 19% | 44% | 73% | 89% | 1.13 | -0.05 | 0.13 |
| pi3_n4/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 11% | 23% | 45% | 72% | 2.23 | -0.13 | 0.14 |
| pi3_n8/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 43% | 92% | 100% | 100% | 0.57 | -0.12 | 0.08 |
| pi3_n8/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 30% | 65% | 90% | 95% | 0.76 | -0.28 | 0.12 |
| pi3_n8/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 20% | 44% | 74% | 89% | 1.13 | +0.14 | 0.13 |
| pi3_n8/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 10% | 23% | 46% | 72% | 2.20 | +0.15 | 0.14 |
| pi3_s2/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 43% | 93% | 100% | 100% | 0.56 | -0.11 | 0.09 |
| pi3_s2/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 29% | 65% | 90% | 95% | 0.77 | -0.24 | 0.11 |
| pi3_s2/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 20% | 42% | 73% | 90% | 1.18 | +0.19 | 0.12 |
| pi3_s2/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 9% | 22% | 46% | 72% | 2.19 | +0.38 | 0.14 |
| pi3_s4/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 43% | 94% | 100% | 100% | 0.55 | -0.12 | 0.09 |
| pi3_s4/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 29% | 64% | 90% | 95% | 0.77 | -0.24 | 0.12 |
| pi3_s4/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 21% | 43% | 74% | 89% | 1.16 | +0.23 | 0.13 |
| pi3_s4/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 9% | 22% | 46% | 73% | 2.18 | +0.52 | 0.14 |
| pi3_shuf/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 43% | 92% | 100% | 100% | 0.57 | -0.12 | 0.08 |
| pi3_shuf/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 29% | 65% | 90% | 95% | 0.75 | -0.28 | 0.12 |
| pi3_shuf/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 20% | 44% | 74% | 90% | 1.14 | +0.14 | 0.13 |
| pi3_shuf/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 10% | 23% | 46% | 72% | 2.19 | +0.14 | 0.14 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 4% | 10% | 27% | 52% | 3.85 | -2.63 | 0.17 |
| pi3_n1/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 9% | 23% | 45% | 71% | 2.25 | -0.93 | 0.22 |
| pi3_n1/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 14% | 33% | 57% | 80% | 1.63 | -0.45 | 0.19 |
| pi3_n1/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 20% | 44% | 70% | 88% | 1.18 | -0.34 | 0.10 |
| pi3_n2/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 4% | 12% | 26% | 52% | 3.73 | -2.52 | 0.16 |
| pi3_n2/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 9% | 25% | 49% | 73% | 2.03 | -0.75 | 0.22 |
| pi3_n2/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 16% | 36% | 59% | 82% | 1.51 | -0.29 | 0.19 |
| pi3_n2/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 21% | 46% | 73% | 90% | 1.09 | -0.26 | 0.10 |
| pi3_n4/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 6% | 14% | 29% | 55% | 3.44 | -2.21 | 0.16 |
| pi3_n4/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 10% | 29% | 52% | 75% | 1.95 | -0.44 | 0.22 |
| pi3_n4/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 18% | 40% | 64% | 84% | 1.32 | +0.06 | 0.19 |
| pi3_n4/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 23% | 49% | 75% | 90% | 1.04 | -0.02 | 0.10 |
| pi3_n8/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 7% | 14% | 33% | 57% | 3.24 | -1.95 | 0.16 |
| pi3_n8/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 11% | 27% | 55% | 78% | 1.74 | -0.24 | 0.23 |
| pi3_n8/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 17% | 41% | 64% | 84% | 1.30 | +0.25 | 0.19 |
| pi3_n8/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 23% | 49% | 75% | 90% | 1.04 | +0.15 | 0.10 |
| pi3_s2/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 6% | 16% | 33% | 58% | 3.20 | -1.82 | 0.16 |
| pi3_s2/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 9% | 26% | 54% | 78% | 1.82 | -0.06 | 0.23 |
| pi3_s2/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 18% | 40% | 64% | 83% | 1.34 | +0.34 | 0.19 |
| pi3_s2/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 22% | 47% | 75% | 90% | 1.06 | +0.24 | 0.10 |
| pi3_s4/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 6% | 15% | 34% | 58% | 3.23 | -1.75 | 0.16 |
| pi3_s4/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 11% | 28% | 55% | 78% | 1.75 | +0.04 | 0.23 |
| pi3_s4/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 16% | 38% | 63% | 83% | 1.37 | +0.38 | 0.19 |
| pi3_s4/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 22% | 48% | 75% | 91% | 1.04 | +0.29 | 0.10 |
| pi3_shuf/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 7% | 14% | 33% | 57% | 3.23 | -1.95 | 0.16 |
| pi3_shuf/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 11% | 28% | 55% | 77% | 1.73 | -0.21 | 0.22 |
| pi3_shuf/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 17% | 41% | 64% | 84% | 1.31 | +0.25 | 0.19 |
| pi3_shuf/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 23% | 49% | 75% | 90% | 1.03 | +0.14 | 0.10 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 11% | 30% | 55% | 78% | 1.74 | -0.90 | 0.25 |
| pi3_n1/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 16% | 40% | 64% | 83% | 1.33 | -0.44 | 0.12 |
| pi3_n1/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 24% | 41% | 63% | 81% | 1.32 | +0.26 | 0.05 |
| pi3_n1/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 19% | 36% | 56% | 75% | 1.68 | -0.21 | 0.06 |
| pi3_n2/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 12% | 33% | 58% | 79% | 1.57 | -0.75 | 0.25 |
| pi3_n2/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 18% | 41% | 66% | 84% | 1.26 | -0.40 | 0.12 |
| pi3_n2/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 24% | 41% | 64% | 83% | 1.32 | +0.25 | 0.05 |
| pi3_n2/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 21% | 38% | 59% | 77% | 1.49 | -0.09 | 0.06 |
| pi3_n4/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 15% | 36% | 63% | 82% | 1.40 | -0.40 | 0.26 |
| pi3_n4/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 19% | 43% | 66% | 83% | 1.24 | -0.20 | 0.12 |
| pi3_n4/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 23% | 47% | 67% | 85% | 1.09 | +0.41 | 0.05 |
| pi3_n4/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 21% | 38% | 60% | 78% | 1.45 | +0.11 | 0.06 |
| pi3_n8/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 16% | 38% | 65% | 84% | 1.36 | -0.17 | 0.26 |
| pi3_n8/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 19% | 42% | 65% | 83% | 1.24 | -0.04 | 0.12 |
| pi3_n8/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 23% | 46% | 69% | 85% | 1.13 | +0.48 | 0.05 |
| pi3_n8/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 20% | 38% | 60% | 78% | 1.49 | +0.20 | 0.06 |
| pi3_s2/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 16% | 37% | 66% | 84% | 1.36 | -0.05 | 0.26 |
| pi3_s2/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 18% | 42% | 66% | 84% | 1.24 | +0.07 | 0.12 |
| pi3_s2/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 21% | 41% | 66% | 84% | 1.32 | +0.56 | 0.05 |
| pi3_s2/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 18% | 36% | 57% | 78% | 1.55 | +0.29 | 0.06 |
| pi3_s4/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 16% | 38% | 66% | 84% | 1.35 | -0.05 | 0.26 |
| pi3_s4/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 19% | 41% | 66% | 84% | 1.24 | +0.17 | 0.12 |
| pi3_s4/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 20% | 40% | 66% | 85% | 1.24 | +0.55 | 0.05 |
| pi3_s4/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 20% | 37% | 58% | 77% | 1.52 | +0.33 | 0.06 |
| pi3_shuf/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 16% | 38% | 65% | 84% | 1.36 | -0.17 | 0.26 |
| pi3_shuf/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 19% | 43% | 65% | 83% | 1.24 | -0.06 | 0.12 |
| pi3_shuf/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 23% | 46% | 69% | 85% | 1.12 | +0.49 | 0.05 |
| pi3_shuf/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 20% | 38% | 59% | 78% | 1.49 | +0.18 | 0.06 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 15% | 34% | 60% | 80% | 1.46 | -0.77 | 0.12 |
| pi3_n1/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 18% | 39% | 62% | 81% | 1.36 | -0.44 | 0.12 |
| pi3_n1/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 14% | 33% | 57% | 78% | 1.65 | -0.54 | 0.13 |
| pi3_n2/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 15% | 35% | 61% | 80% | 1.44 | -0.77 | 0.12 |
| pi3_n2/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 18% | 41% | 64% | 81% | 1.33 | -0.42 | 0.12 |
| pi3_n2/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 16% | 35% | 60% | 81% | 1.54 | -0.36 | 0.13 |
| pi3_n4/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 15% | 35% | 61% | 79% | 1.45 | -0.75 | 0.12 |
| pi3_n4/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 19% | 42% | 66% | 82% | 1.24 | -0.27 | 0.12 |
| pi3_n4/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 18% | 40% | 63% | 83% | 1.32 | +0.02 | 0.13 |
| pi3_n8/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 14% | 35% | 61% | 80% | 1.46 | -0.75 | 0.12 |
| pi3_n8/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 20% | 44% | 68% | 83% | 1.23 | -0.14 | 0.12 |
| pi3_n8/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 18% | 40% | 64% | 83% | 1.31 | +0.25 | 0.13 |
| pi3_s2/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 14% | 35% | 62% | 80% | 1.44 | -0.77 | 0.12 |
| pi3_s2/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 18% | 42% | 66% | 84% | 1.22 | +0.04 | 0.12 |
| pi3_s2/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 18% | 39% | 64% | 83% | 1.36 | +0.33 | 0.13 |
| pi3_s4/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 14% | 34% | 62% | 81% | 1.46 | -0.77 | 0.12 |
| pi3_s4/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 20% | 42% | 66% | 84% | 1.22 | +0.13 | 0.13 |
| pi3_s4/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 18% | 39% | 65% | 83% | 1.33 | +0.38 | 0.13 |
| pi3_shuf/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 14% | 35% | 61% | 80% | 1.45 | -0.75 | 0.12 |
| pi3_shuf/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 20% | 43% | 67% | 83% | 1.24 | -0.13 | 0.12 |
| pi3_shuf/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 18% | 40% | 64% | 83% | 1.31 | +0.25 | 0.13 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / none | 717 | 100% | 9% | 23% | 50% | 77% | 2.03 | -0.59 | 0.32 |
| pi3_n1/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 14% | 32% | 55% | 78% | 1.71 | -0.50 | 0.12 |
| pi3_n1/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 17% | 39% | 63% | 81% | 1.37 | -0.59 | 0.11 |
| pi3_n2/mono_depth.unidepth_v2 / none | 717 | 100% | 8% | 24% | 52% | 77% | 1.92 | -0.62 | 0.32 |
| pi3_n2/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 16% | 35% | 59% | 81% | 1.58 | -0.34 | 0.12 |
| pi3_n2/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 18% | 41% | 65% | 81% | 1.30 | -0.51 | 0.12 |
| pi3_n4/mono_depth.unidepth_v2 / none | 717 | 100% | 10% | 29% | 58% | 80% | 1.63 | -0.51 | 0.31 |
| pi3_n4/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 17% | 38% | 62% | 83% | 1.41 | +0.08 | 0.12 |
| pi3_n4/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 20% | 43% | 66% | 82% | 1.23 | -0.31 | 0.12 |
| pi3_n8/mono_depth.unidepth_v2 / none | 717 | 100% | 11% | 30% | 62% | 83% | 1.54 | -0.32 | 0.31 |
| pi3_n8/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 18% | 38% | 63% | 83% | 1.38 | +0.27 | 0.12 |
| pi3_n8/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 20% | 43% | 66% | 83% | 1.22 | -0.16 | 0.12 |
| pi3_s2/mono_depth.unidepth_v2 / none | 717 | 100% | 11% | 30% | 62% | 83% | 1.53 | -0.07 | 0.32 |
| pi3_s2/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 17% | 38% | 63% | 83% | 1.42 | +0.33 | 0.12 |
| pi3_s2/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 19% | 42% | 66% | 83% | 1.26 | -0.06 | 0.12 |
| pi3_s4/mono_depth.unidepth_v2 / none | 717 | 100% | 12% | 32% | 62% | 83% | 1.51 | -0.12 | 0.31 |
| pi3_s4/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 17% | 38% | 63% | 84% | 1.38 | +0.38 | 0.12 |
| pi3_s4/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 19% | 41% | 66% | 83% | 1.25 | -0.02 | 0.12 |
| pi3_shuf/mono_depth.unidepth_v2 / none | 717 | 100% | 11% | 30% | 62% | 82% | 1.55 | -0.32 | 0.31 |
| pi3_shuf/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 18% | 38% | 63% | 83% | 1.40 | +0.27 | 0.12 |
| pi3_shuf/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 20% | 43% | 66% | 83% | 1.23 | -0.16 | 0.12 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / day | 6589 | 100% | 15% | 34% | 59% | 80% | 1.55 | -0.54 | 0.13 |
| pi3_n1/mono_depth.unidepth_v2 / night | 451 | 100% | 12% | 37% | 55% | 67% | 1.58 | -0.65 | 0.13 |
| pi3_n2/mono_depth.unidepth_v2 / day | 6589 | 100% | 17% | 37% | 62% | 81% | 1.46 | -0.44 | 0.13 |
| pi3_n2/mono_depth.unidepth_v2 / night | 451 | 100% | 13% | 41% | 56% | 69% | 1.42 | -0.66 | 0.13 |
| pi3_n4/mono_depth.unidepth_v2 / day | 6589 | 100% | 18% | 39% | 64% | 83% | 1.34 | -0.15 | 0.13 |
| pi3_n4/mono_depth.unidepth_v2 / night | 451 | 100% | 16% | 42% | 59% | 69% | 1.25 | -0.50 | 0.14 |
| pi3_n8/mono_depth.unidepth_v2 / day | 6589 | 100% | 18% | 40% | 65% | 84% | 1.32 | +0.02 | 0.13 |
| pi3_n8/mono_depth.unidepth_v2 / night | 451 | 100% | 16% | 42% | 59% | 69% | 1.30 | -0.45 | 0.14 |
| pi3_s2/mono_depth.unidepth_v2 / day | 6589 | 100% | 17% | 38% | 65% | 84% | 1.35 | +0.12 | 0.13 |
| pi3_s2/mono_depth.unidepth_v2 / night | 451 | 100% | 17% | 43% | 58% | 70% | 1.20 | -0.44 | 0.14 |
| pi3_s4/mono_depth.unidepth_v2 / day | 6589 | 100% | 18% | 39% | 65% | 84% | 1.34 | +0.17 | 0.13 |
| pi3_s4/mono_depth.unidepth_v2 / night | 451 | 100% | 16% | 42% | 57% | 70% | 1.42 | -0.43 | 0.14 |
| pi3_shuf/mono_depth.unidepth_v2 / day | 6589 | 100% | 18% | 40% | 65% | 84% | 1.33 | +0.02 | 0.13 |
| pi3_shuf/mono_depth.unidepth_v2 / night | 451 | 100% | 16% | 42% | 59% | 69% | 1.31 | -0.44 | 0.14 |

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 16% | 35% | 60% | 81% | 1.49 | -0.50 | 0.11 |
| pi3_n1/mono_depth.unidepth_v2 / night | 451 | 100% | 12% | 37% | 55% | 67% | 1.58 | -0.65 | 0.13 |
| pi3_n1/mono_depth.unidepth_v2 / rain | 1186 | 100% | 11% | 30% | 53% | 78% | 1.83 | -0.79 | 0.19 |
| pi3_n2/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 17% | 37% | 62% | 82% | 1.43 | -0.39 | 0.12 |
| pi3_n2/mono_depth.unidepth_v2 / night | 451 | 100% | 13% | 41% | 56% | 69% | 1.42 | -0.66 | 0.13 |
| pi3_n2/mono_depth.unidepth_v2 / rain | 1186 | 100% | 13% | 34% | 58% | 79% | 1.60 | -0.63 | 0.19 |
| pi3_n4/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 18% | 39% | 64% | 83% | 1.34 | -0.14 | 0.12 |
| pi3_n4/mono_depth.unidepth_v2 / night | 451 | 100% | 16% | 42% | 59% | 69% | 1.25 | -0.50 | 0.14 |
| pi3_n4/mono_depth.unidepth_v2 / rain | 1186 | 100% | 20% | 40% | 63% | 83% | 1.35 | -0.18 | 0.19 |
| pi3_n8/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 19% | 39% | 65% | 83% | 1.33 | +0.01 | 0.12 |
| pi3_n8/mono_depth.unidepth_v2 / night | 451 | 100% | 16% | 42% | 59% | 69% | 1.30 | -0.45 | 0.14 |
| pi3_n8/mono_depth.unidepth_v2 / rain | 1186 | 100% | 17% | 40% | 66% | 85% | 1.27 | +0.06 | 0.19 |
| pi3_s2/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 17% | 38% | 64% | 83% | 1.35 | +0.11 | 0.12 |
| pi3_s2/mono_depth.unidepth_v2 / night | 451 | 100% | 17% | 43% | 58% | 70% | 1.20 | -0.44 | 0.14 |
| pi3_s2/mono_depth.unidepth_v2 / rain | 1186 | 100% | 17% | 40% | 66% | 85% | 1.33 | +0.17 | 0.19 |
| pi3_s4/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 18% | 39% | 65% | 84% | 1.34 | +0.17 | 0.12 |
| pi3_s4/mono_depth.unidepth_v2 / night | 451 | 100% | 16% | 42% | 57% | 70% | 1.42 | -0.43 | 0.14 |
| pi3_s4/mono_depth.unidepth_v2 / rain | 1186 | 100% | 18% | 41% | 67% | 85% | 1.27 | +0.16 | 0.19 |
| pi3_shuf/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 18% | 40% | 65% | 83% | 1.33 | +0.01 | 0.12 |
| pi3_shuf/mono_depth.unidepth_v2 / night | 451 | 100% | 16% | 42% | 59% | 69% | 1.31 | -0.44 | 0.14 |
| pi3_shuf/mono_depth.unidepth_v2 / rain | 1186 | 100% | 17% | 40% | 66% | 84% | 1.28 | +0.06 | 0.19 |

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 14% | 33% | 58% | 81% | 1.57 | -0.73 | 0.15 |
| pi3_n1/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 12% | 37% | 55% | 67% | 1.58 | -0.65 | 0.13 |
| pi3_n1/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 20% | 39% | 60% | 80% | 1.43 | -0.08 | 0.08 |
| pi3_n1/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 15% | 34% | 60% | 77% | 1.57 | -0.52 | 0.12 |
| pi3_n2/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 15% | 36% | 62% | 82% | 1.47 | -0.58 | 0.15 |
| pi3_n2/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 13% | 41% | 56% | 69% | 1.42 | -0.66 | 0.13 |
| pi3_n2/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 20% | 40% | 62% | 82% | 1.41 | +0.01 | 0.08 |
| pi3_n2/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 17% | 35% | 60% | 78% | 1.47 | -0.51 | 0.12 |
| pi3_n4/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 18% | 39% | 64% | 84% | 1.35 | -0.22 | 0.15 |
| pi3_n4/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 16% | 42% | 59% | 69% | 1.25 | -0.50 | 0.14 |
| pi3_n4/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 20% | 42% | 63% | 83% | 1.27 | +0.19 | 0.08 |
| pi3_n4/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 16% | 36% | 63% | 80% | 1.40 | -0.39 | 0.12 |
| pi3_n8/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 17% | 39% | 65% | 84% | 1.32 | -0.00 | 0.16 |
| pi3_n8/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 16% | 42% | 59% | 69% | 1.30 | -0.45 | 0.14 |
| pi3_n8/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 21% | 42% | 64% | 83% | 1.31 | +0.31 | 0.08 |
| pi3_n8/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 19% | 38% | 65% | 82% | 1.35 | -0.33 | 0.12 |
| pi3_s2/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 17% | 38% | 66% | 85% | 1.33 | +0.11 | 0.16 |
| pi3_s2/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 17% | 43% | 58% | 70% | 1.20 | -0.44 | 0.14 |
| pi3_s2/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 18% | 39% | 62% | 83% | 1.41 | +0.38 | 0.08 |
| pi3_s2/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 17% | 38% | 66% | 81% | 1.32 | -0.21 | 0.12 |
| pi3_s4/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 17% | 39% | 66% | 85% | 1.34 | +0.15 | 0.16 |
| pi3_s4/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 16% | 42% | 57% | 70% | 1.42 | -0.43 | 0.14 |
| pi3_s4/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 19% | 39% | 64% | 84% | 1.35 | +0.43 | 0.08 |
| pi3_s4/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 19% | 39% | 66% | 81% | 1.33 | -0.20 | 0.12 |
| pi3_shuf/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 17% | 39% | 65% | 84% | 1.33 | -0.01 | 0.16 |
| pi3_shuf/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 16% | 42% | 59% | 69% | 1.31 | -0.44 | 0.14 |
| pi3_shuf/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 20% | 42% | 64% | 83% | 1.31 | +0.30 | 0.08 |
| pi3_shuf/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 18% | 37% | 65% | 81% | 1.34 | -0.33 | 0.12 |

## `center_q`

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / car | 5207 | 100% | 19% | 39% | 59% | 79% | 1.45 | -0.08 | 0.12 |
| pi3_n1/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 23% | 38% | 57% | 77% | 1.59 | -0.47 | 0.05 |
| pi3_n2/mono_depth.unidepth_v2 / car | 5207 | 100% | 20% | 41% | 61% | 80% | 1.36 | +0.01 | 0.12 |
| pi3_n2/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 23% | 40% | 60% | 79% | 1.47 | -0.37 | 0.05 |
| pi3_n4/mono_depth.unidepth_v2 / car | 5207 | 100% | 20% | 41% | 62% | 82% | 1.32 | +0.27 | 0.12 |
| pi3_n4/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 24% | 41% | 64% | 81% | 1.30 | -0.19 | 0.05 |
| pi3_n8/mono_depth.unidepth_v2 / car | 5207 | 100% | 20% | 40% | 62% | 82% | 1.34 | +0.43 | 0.12 |
| pi3_n8/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 23% | 42% | 63% | 81% | 1.35 | -0.11 | 0.05 |
| pi3_s2/mono_depth.unidepth_v2 / car | 5207 | 100% | 19% | 39% | 62% | 82% | 1.37 | +0.51 | 0.12 |
| pi3_s2/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 21% | 39% | 62% | 81% | 1.42 | -0.04 | 0.05 |
| pi3_s4/mono_depth.unidepth_v2 / car | 5207 | 100% | 19% | 39% | 62% | 82% | 1.37 | +0.55 | 0.13 |
| pi3_s4/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 22% | 40% | 62% | 80% | 1.38 | -0.00 | 0.05 |
| pi3_shuf/mono_depth.unidepth_v2 / car | 5207 | 100% | 20% | 40% | 62% | 82% | 1.33 | +0.43 | 0.12 |
| pi3_shuf/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 24% | 42% | 63% | 81% | 1.33 | -0.10 | 0.05 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / car | 39% [36%, 41%] | 59% [56%, 62%] | 79% [77%, 81%] | 1.45 [1.30, 1.60] |
| pi3_n1/mono_depth.unidepth_v2 / pedestrian | 38% [32%, 44%] | 57% [50%, 62%] | 77% [73%, 81%] | 1.59 [1.28, 1.95] |
| pi3_n2/mono_depth.unidepth_v2 / car | 41% [38%, 43%] | 61% [58%, 63%] | 80% [78%, 82%] | 1.36 [1.23, 1.50] |
| pi3_n2/mono_depth.unidepth_v2 / pedestrian | 40% [34%, 45%] | 60% [55%, 65%] | 79% [75%, 83%] | 1.47 [1.19, 1.73] |
| pi3_n4/mono_depth.unidepth_v2 / car | 41% [38%, 44%] | 62% [59%, 65%] | 82% [79%, 84%] | 1.32 [1.20, 1.45] |
| pi3_n4/mono_depth.unidepth_v2 / pedestrian | 41% [36%, 47%] | 64% [58%, 68%] | 81% [77%, 84%] | 1.30 [1.12, 1.59] |
| pi3_n8/mono_depth.unidepth_v2 / car | 40% [37%, 43%] | 62% [59%, 65%] | 82% [80%, 84%] | 1.34 [1.22, 1.47] |
| pi3_n8/mono_depth.unidepth_v2 / pedestrian | 42% [36%, 47%] | 63% [57%, 68%] | 81% [77%, 84%] | 1.35 [1.11, 1.55] |
| pi3_s2/mono_depth.unidepth_v2 / car | 39% [36%, 43%] | 62% [60%, 65%] | 82% [80%, 84%] | 1.37 [1.26, 1.51] |
| pi3_s2/mono_depth.unidepth_v2 / pedestrian | 39% [34%, 45%] | 62% [57%, 67%] | 81% [77%, 84%] | 1.42 [1.18, 1.60] |
| pi3_s4/mono_depth.unidepth_v2 / car | 39% [36%, 42%] | 62% [59%, 65%] | 82% [80%, 84%] | 1.37 [1.25, 1.50] |
| pi3_s4/mono_depth.unidepth_v2 / pedestrian | 40% [35%, 46%] | 62% [57%, 66%] | 80% [77%, 84%] | 1.38 [1.14, 1.58] |
| pi3_shuf/mono_depth.unidepth_v2 / car | 40% [37%, 43%] | 62% [59%, 65%] | 82% [80%, 84%] | 1.33 [1.22, 1.48] |
| pi3_shuf/mono_depth.unidepth_v2 / pedestrian | 42% [36%, 48%] | 63% [58%, 68%] | 81% [77%, 84%] | 1.33 [1.10, 1.55] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 55% | 97% | 100% | 100% | 0.48 | +0.06 | 0.10 |
| pi3_n1/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 39% | 70% | 88% | 95% | 0.65 | +0.09 | 0.10 |
| pi3_n1/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 20% | 40% | 65% | 85% | 1.30 | -0.15 | 0.09 |
| pi3_n1/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 9% | 20% | 40% | 66% | 2.66 | -0.75 | 0.09 |
| pi3_n2/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 54% | 97% | 100% | 100% | 0.46 | +0.06 | 0.10 |
| pi3_n2/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 40% | 72% | 88% | 95% | 0.63 | +0.12 | 0.10 |
| pi3_n2/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 21% | 42% | 67% | 86% | 1.24 | -0.03 | 0.09 |
| pi3_n2/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 11% | 22% | 42% | 68% | 2.52 | -0.56 | 0.09 |
| pi3_n4/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 55% | 97% | 100% | 100% | 0.48 | +0.06 | 0.10 |
| pi3_n4/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 39% | 72% | 90% | 95% | 0.64 | +0.21 | 0.10 |
| pi3_n4/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 21% | 43% | 71% | 88% | 1.18 | +0.27 | 0.09 |
| pi3_n4/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 11% | 23% | 43% | 70% | 2.36 | -0.07 | 0.09 |
| pi3_n8/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 51% | 97% | 100% | 100% | 0.50 | +0.08 | 0.10 |
| pi3_n8/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 39% | 72% | 90% | 95% | 0.65 | +0.30 | 0.10 |
| pi3_n8/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 20% | 42% | 70% | 88% | 1.22 | +0.44 | 0.09 |
| pi3_n8/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 11% | 22% | 44% | 71% | 2.34 | +0.23 | 0.09 |
| pi3_s2/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 52% | 98% | 100% | 100% | 0.50 | +0.09 | 0.10 |
| pi3_s2/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 38% | 71% | 90% | 95% | 0.65 | +0.32 | 0.10 |
| pi3_s2/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 19% | 40% | 70% | 89% | 1.27 | +0.56 | 0.09 |
| pi3_s2/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 10% | 21% | 44% | 71% | 2.36 | +0.47 | 0.09 |
| pi3_s4/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 52% | 98% | 100% | 100% | 0.49 | +0.11 | 0.10 |
| pi3_s4/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 39% | 72% | 90% | 95% | 0.66 | +0.34 | 0.10 |
| pi3_s4/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 20% | 40% | 69% | 89% | 1.23 | +0.55 | 0.09 |
| pi3_s4/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 9% | 21% | 43% | 71% | 2.38 | +0.65 | 0.09 |
| pi3_shuf/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 50% | 97% | 100% | 100% | 0.50 | +0.08 | 0.10 |
| pi3_shuf/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 39% | 72% | 90% | 95% | 0.66 | +0.31 | 0.10 |
| pi3_shuf/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 20% | 42% | 70% | 89% | 1.21 | +0.43 | 0.09 |
| pi3_shuf/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 11% | 23% | 44% | 71% | 2.34 | +0.24 | 0.09 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 5% | 12% | 26% | 50% | 3.95 | -3.04 | 0.10 |
| pi3_n1/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 11% | 24% | 46% | 70% | 2.34 | -1.05 | 0.11 |
| pi3_n1/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 19% | 37% | 57% | 79% | 1.56 | -0.21 | 0.10 |
| pi3_n1/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 26% | 49% | 70% | 88% | 1.02 | +0.14 | 0.08 |
| pi3_n2/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 4% | 12% | 27% | 51% | 3.94 | -2.98 | 0.10 |
| pi3_n2/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 12% | 26% | 48% | 72% | 2.09 | -0.99 | 0.11 |
| pi3_n2/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 20% | 40% | 59% | 81% | 1.42 | -0.11 | 0.10 |
| pi3_n2/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 27% | 51% | 72% | 89% | 0.96 | +0.19 | 0.08 |
| pi3_n4/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 7% | 15% | 30% | 53% | 3.64 | -2.75 | 0.10 |
| pi3_n4/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 13% | 28% | 50% | 75% | 1.97 | -0.61 | 0.11 |
| pi3_n4/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 19% | 40% | 62% | 84% | 1.28 | +0.25 | 0.10 |
| pi3_n4/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 27% | 51% | 74% | 90% | 0.97 | +0.40 | 0.09 |
| pi3_n8/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 8% | 16% | 32% | 56% | 3.46 | -2.41 | 0.10 |
| pi3_n8/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 12% | 29% | 51% | 77% | 1.90 | -0.34 | 0.11 |
| pi3_n8/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 20% | 39% | 65% | 83% | 1.32 | +0.45 | 0.10 |
| pi3_n8/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 26% | 50% | 72% | 89% | 1.01 | +0.53 | 0.09 |
| pi3_s2/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 8% | 16% | 34% | 57% | 3.43 | -2.25 | 0.10 |
| pi3_s2/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 13% | 28% | 51% | 78% | 1.96 | -0.17 | 0.12 |
| pi3_s2/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 18% | 37% | 63% | 83% | 1.42 | +0.57 | 0.10 |
| pi3_s2/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 24% | 48% | 72% | 89% | 1.05 | +0.61 | 0.09 |
| pi3_s4/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 8% | 17% | 33% | 55% | 3.46 | -2.23 | 0.10 |
| pi3_s4/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 14% | 29% | 52% | 77% | 1.80 | -0.07 | 0.11 |
| pi3_s4/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 18% | 38% | 62% | 83% | 1.40 | +0.58 | 0.10 |
| pi3_s4/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 25% | 48% | 72% | 89% | 1.04 | +0.64 | 0.09 |
| pi3_shuf/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 7% | 17% | 32% | 56% | 3.47 | -2.37 | 0.10 |
| pi3_shuf/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 12% | 29% | 52% | 77% | 1.92 | -0.34 | 0.11 |
| pi3_shuf/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 20% | 39% | 64% | 83% | 1.31 | +0.46 | 0.10 |
| pi3_shuf/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 26% | 50% | 72% | 89% | 1.00 | +0.52 | 0.09 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 17% | 37% | 56% | 78% | 1.59 | -0.43 | 0.14 |
| pi3_n1/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 22% | 42% | 64% | 82% | 1.27 | +0.41 | 0.11 |
| pi3_n1/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 27% | 43% | 63% | 83% | 1.31 | -0.20 | 0.04 |
| pi3_n1/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 21% | 36% | 53% | 74% | 1.80 | -0.69 | 0.05 |
| pi3_n2/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 19% | 39% | 59% | 78% | 1.45 | -0.27 | 0.14 |
| pi3_n2/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 22% | 44% | 64% | 83% | 1.22 | +0.46 | 0.11 |
| pi3_n2/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 28% | 44% | 66% | 85% | 1.26 | -0.15 | 0.04 |
| pi3_n2/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 21% | 37% | 57% | 75% | 1.58 | -0.59 | 0.05 |
| pi3_n4/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 19% | 41% | 62% | 82% | 1.32 | +0.00 | 0.14 |
| pi3_n4/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 21% | 42% | 63% | 81% | 1.29 | +0.61 | 0.11 |
| pi3_n4/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 27% | 45% | 70% | 86% | 1.15 | -0.05 | 0.04 |
| pi3_n4/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 23% | 39% | 60% | 77% | 1.46 | -0.30 | 0.05 |
| pi3_n8/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 19% | 41% | 63% | 83% | 1.30 | +0.22 | 0.14 |
| pi3_n8/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 20% | 40% | 62% | 81% | 1.37 | +0.73 | 0.11 |
| pi3_n8/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 28% | 48% | 70% | 86% | 1.10 | +0.03 | 0.04 |
| pi3_n8/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 20% | 38% | 59% | 78% | 1.51 | -0.25 | 0.05 |
| pi3_s2/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 19% | 40% | 63% | 83% | 1.33 | +0.33 | 0.14 |
| pi3_s2/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 20% | 39% | 61% | 81% | 1.41 | +0.78 | 0.11 |
| pi3_s2/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 24% | 43% | 68% | 87% | 1.24 | +0.14 | 0.04 |
| pi3_s2/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 19% | 37% | 59% | 77% | 1.54 | -0.20 | 0.05 |
| pi3_s4/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 19% | 40% | 63% | 83% | 1.32 | +0.36 | 0.14 |
| pi3_s4/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 19% | 38% | 61% | 81% | 1.41 | +0.88 | 0.11 |
| pi3_s4/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 25% | 45% | 68% | 86% | 1.19 | +0.14 | 0.04 |
| pi3_s4/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 21% | 38% | 58% | 77% | 1.51 | -0.10 | 0.05 |
| pi3_shuf/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 19% | 41% | 63% | 83% | 1.29 | +0.22 | 0.14 |
| pi3_shuf/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 20% | 40% | 61% | 81% | 1.37 | +0.72 | 0.11 |
| pi3_shuf/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 28% | 48% | 70% | 86% | 1.09 | +0.04 | 0.04 |
| pi3_shuf/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 21% | 38% | 59% | 78% | 1.50 | -0.25 | 0.05 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 24% | 46% | 62% | 80% | 1.14 | -0.18 | 0.10 |
| pi3_n1/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 22% | 42% | 62% | 81% | 1.29 | -0.09 | 0.09 |
| pi3_n1/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 18% | 35% | 56% | 77% | 1.65 | -0.19 | 0.09 |
| pi3_n2/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 24% | 47% | 61% | 80% | 1.11 | -0.18 | 0.10 |
| pi3_n2/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 23% | 44% | 64% | 81% | 1.22 | -0.06 | 0.09 |
| pi3_n2/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 19% | 37% | 59% | 79% | 1.51 | -0.04 | 0.09 |
| pi3_n4/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 25% | 47% | 62% | 80% | 1.11 | -0.18 | 0.10 |
| pi3_n4/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 23% | 45% | 65% | 82% | 1.19 | +0.03 | 0.09 |
| pi3_n4/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 19% | 38% | 61% | 81% | 1.40 | +0.35 | 0.09 |
| pi3_n8/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 25% | 47% | 63% | 81% | 1.11 | -0.18 | 0.10 |
| pi3_n8/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 23% | 44% | 65% | 83% | 1.18 | +0.19 | 0.09 |
| pi3_n8/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 19% | 37% | 61% | 82% | 1.44 | +0.54 | 0.09 |
| pi3_s2/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 25% | 47% | 63% | 80% | 1.11 | -0.18 | 0.10 |
| pi3_s2/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 21% | 42% | 66% | 84% | 1.29 | +0.32 | 0.09 |
| pi3_s2/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 17% | 36% | 61% | 81% | 1.47 | +0.63 | 0.09 |
| pi3_s4/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 25% | 47% | 63% | 81% | 1.09 | -0.17 | 0.10 |
| pi3_s4/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 21% | 43% | 65% | 83% | 1.25 | +0.39 | 0.09 |
| pi3_s4/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 18% | 36% | 61% | 81% | 1.47 | +0.66 | 0.09 |
| pi3_shuf/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 25% | 47% | 63% | 81% | 1.11 | -0.19 | 0.10 |
| pi3_shuf/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 23% | 44% | 65% | 83% | 1.17 | +0.21 | 0.09 |
| pi3_shuf/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 19% | 37% | 61% | 82% | 1.44 | +0.55 | 0.09 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / none | 717 | 100% | 12% | 28% | 52% | 77% | 1.89 | -0.32 | 0.17 |
| pi3_n1/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 17% | 34% | 55% | 78% | 1.74 | -0.21 | 0.08 |
| pi3_n1/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 24% | 44% | 63% | 80% | 1.22 | -0.12 | 0.09 |
| pi3_n2/mono_depth.unidepth_v2 / none | 717 | 100% | 12% | 30% | 53% | 76% | 1.85 | -0.33 | 0.17 |
| pi3_n2/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 19% | 37% | 58% | 80% | 1.57 | -0.05 | 0.08 |
| pi3_n2/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 24% | 46% | 64% | 81% | 1.14 | -0.07 | 0.09 |
| pi3_n4/mono_depth.unidepth_v2 / none | 717 | 100% | 15% | 34% | 57% | 79% | 1.57 | -0.20 | 0.17 |
| pi3_n4/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 19% | 37% | 59% | 81% | 1.49 | +0.28 | 0.08 |
| pi3_n4/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 24% | 46% | 66% | 81% | 1.14 | +0.10 | 0.09 |
| pi3_n8/mono_depth.unidepth_v2 / none | 717 | 100% | 15% | 35% | 59% | 82% | 1.51 | -0.04 | 0.17 |
| pi3_n8/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 19% | 37% | 60% | 82% | 1.50 | +0.46 | 0.08 |
| pi3_n8/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 23% | 45% | 65% | 82% | 1.17 | +0.25 | 0.09 |
| pi3_s2/mono_depth.unidepth_v2 / none | 717 | 100% | 15% | 35% | 60% | 83% | 1.51 | +0.22 | 0.17 |
| pi3_s2/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 17% | 35% | 61% | 82% | 1.50 | +0.57 | 0.08 |
| pi3_s2/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 23% | 44% | 64% | 81% | 1.25 | +0.31 | 0.09 |
| pi3_s4/mono_depth.unidepth_v2 / none | 717 | 100% | 16% | 35% | 59% | 82% | 1.54 | +0.23 | 0.16 |
| pi3_s4/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 17% | 36% | 60% | 82% | 1.51 | +0.58 | 0.08 |
| pi3_s4/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 22% | 43% | 64% | 81% | 1.24 | +0.38 | 0.09 |
| pi3_shuf/mono_depth.unidepth_v2 / none | 717 | 100% | 15% | 35% | 59% | 82% | 1.49 | -0.01 | 0.17 |
| pi3_shuf/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 19% | 37% | 60% | 82% | 1.50 | +0.46 | 0.08 |
| pi3_shuf/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 23% | 45% | 65% | 82% | 1.17 | +0.25 | 0.09 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / day | 6589 | 100% | 20% | 38% | 59% | 79% | 1.48 | -0.18 | 0.09 |
| pi3_n1/mono_depth.unidepth_v2 / night | 451 | 100% | 20% | 42% | 56% | 68% | 1.56 | +0.18 | 0.11 |
| pi3_n2/mono_depth.unidepth_v2 / day | 6589 | 100% | 21% | 40% | 61% | 81% | 1.39 | -0.10 | 0.09 |
| pi3_n2/mono_depth.unidepth_v2 / night | 451 | 100% | 19% | 43% | 55% | 68% | 1.42 | +0.32 | 0.11 |
| pi3_n4/mono_depth.unidepth_v2 / day | 6589 | 100% | 21% | 41% | 63% | 82% | 1.31 | +0.13 | 0.09 |
| pi3_n4/mono_depth.unidepth_v2 / night | 451 | 100% | 20% | 43% | 58% | 69% | 1.32 | +0.43 | 0.11 |
| pi3_n8/mono_depth.unidepth_v2 / day | 6589 | 100% | 21% | 40% | 63% | 83% | 1.34 | +0.30 | 0.09 |
| pi3_n8/mono_depth.unidepth_v2 / night | 451 | 100% | 19% | 42% | 57% | 69% | 1.31 | +0.47 | 0.11 |
| pi3_s2/mono_depth.unidepth_v2 / day | 6589 | 100% | 20% | 39% | 63% | 83% | 1.38 | +0.39 | 0.09 |
| pi3_s2/mono_depth.unidepth_v2 / night | 451 | 100% | 21% | 42% | 57% | 70% | 1.35 | +0.44 | 0.11 |
| pi3_s4/mono_depth.unidepth_v2 / day | 6589 | 100% | 20% | 39% | 62% | 83% | 1.37 | +0.43 | 0.09 |
| pi3_s4/mono_depth.unidepth_v2 / night | 451 | 100% | 20% | 43% | 57% | 68% | 1.36 | +0.48 | 0.11 |
| pi3_shuf/mono_depth.unidepth_v2 / day | 6589 | 100% | 21% | 41% | 63% | 83% | 1.33 | +0.30 | 0.09 |
| pi3_shuf/mono_depth.unidepth_v2 / night | 451 | 100% | 19% | 42% | 58% | 69% | 1.31 | +0.48 | 0.11 |

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 21% | 40% | 60% | 80% | 1.41 | -0.14 | 0.08 |
| pi3_n1/mono_depth.unidepth_v2 / night | 451 | 100% | 20% | 42% | 56% | 68% | 1.56 | +0.18 | 0.11 |
| pi3_n1/mono_depth.unidepth_v2 / rain | 1186 | 100% | 16% | 32% | 54% | 77% | 1.76 | -0.40 | 0.11 |
| pi3_n2/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 22% | 41% | 62% | 81% | 1.34 | -0.08 | 0.09 |
| pi3_n2/mono_depth.unidepth_v2 / night | 451 | 100% | 19% | 43% | 55% | 68% | 1.42 | +0.32 | 0.11 |
| pi3_n2/mono_depth.unidepth_v2 / rain | 1186 | 100% | 18% | 36% | 58% | 78% | 1.59 | -0.23 | 0.11 |
| pi3_n4/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 22% | 42% | 63% | 82% | 1.30 | +0.12 | 0.09 |
| pi3_n4/mono_depth.unidepth_v2 / night | 451 | 100% | 20% | 43% | 58% | 69% | 1.32 | +0.43 | 0.11 |
| pi3_n4/mono_depth.unidepth_v2 / rain | 1186 | 100% | 19% | 39% | 61% | 82% | 1.37 | +0.16 | 0.11 |
| pi3_n8/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 21% | 41% | 63% | 83% | 1.34 | +0.28 | 0.09 |
| pi3_n8/mono_depth.unidepth_v2 / night | 451 | 100% | 19% | 42% | 57% | 69% | 1.31 | +0.47 | 0.11 |
| pi3_n8/mono_depth.unidepth_v2 / rain | 1186 | 100% | 20% | 39% | 62% | 83% | 1.34 | +0.38 | 0.11 |
| pi3_s2/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 20% | 39% | 63% | 82% | 1.38 | +0.37 | 0.09 |
| pi3_s2/mono_depth.unidepth_v2 / night | 451 | 100% | 21% | 42% | 57% | 70% | 1.35 | +0.44 | 0.11 |
| pi3_s2/mono_depth.unidepth_v2 / rain | 1186 | 100% | 18% | 38% | 64% | 83% | 1.39 | +0.46 | 0.11 |
| pi3_s4/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 20% | 39% | 62% | 83% | 1.37 | +0.41 | 0.09 |
| pi3_s4/mono_depth.unidepth_v2 / night | 451 | 100% | 20% | 43% | 57% | 68% | 1.36 | +0.48 | 0.11 |
| pi3_s4/mono_depth.unidepth_v2 / rain | 1186 | 100% | 18% | 39% | 63% | 83% | 1.36 | +0.52 | 0.11 |
| pi3_shuf/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 21% | 41% | 63% | 83% | 1.33 | +0.28 | 0.09 |
| pi3_shuf/mono_depth.unidepth_v2 / night | 451 | 100% | 19% | 42% | 58% | 69% | 1.31 | +0.48 | 0.11 |
| pi3_shuf/mono_depth.unidepth_v2 / rain | 1186 | 100% | 20% | 39% | 62% | 83% | 1.34 | +0.38 | 0.11 |

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 20% | 38% | 58% | 80% | 1.49 | -0.26 | 0.10 |
| pi3_n1/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 20% | 42% | 56% | 68% | 1.56 | +0.18 | 0.11 |
| pi3_n1/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 21% | 39% | 59% | 79% | 1.48 | -0.08 | 0.06 |
| pi3_n1/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 18% | 40% | 59% | 77% | 1.41 | +0.04 | 0.08 |
| pi3_n2/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 20% | 40% | 61% | 81% | 1.40 | -0.15 | 0.10 |
| pi3_n2/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 19% | 43% | 55% | 68% | 1.42 | +0.32 | 0.11 |
| pi3_n2/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 22% | 39% | 61% | 81% | 1.43 | -0.03 | 0.06 |
| pi3_n2/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 21% | 43% | 60% | 79% | 1.26 | -0.01 | 0.08 |
| pi3_n4/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 21% | 41% | 63% | 83% | 1.30 | +0.13 | 0.11 |
| pi3_n4/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 20% | 43% | 58% | 69% | 1.32 | +0.43 | 0.11 |
| pi3_n4/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 23% | 40% | 62% | 82% | 1.36 | +0.13 | 0.06 |
| pi3_n4/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 21% | 42% | 63% | 81% | 1.26 | +0.08 | 0.09 |
| pi3_n8/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 20% | 40% | 63% | 83% | 1.34 | +0.33 | 0.11 |
| pi3_n8/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 19% | 42% | 57% | 69% | 1.31 | +0.47 | 0.11 |
| pi3_n8/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 21% | 40% | 62% | 83% | 1.43 | +0.29 | 0.06 |
| pi3_n8/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 22% | 43% | 64% | 81% | 1.22 | +0.18 | 0.09 |
| pi3_s2/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 19% | 39% | 63% | 83% | 1.37 | +0.44 | 0.11 |
| pi3_s2/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 21% | 42% | 57% | 70% | 1.35 | +0.44 | 0.11 |
| pi3_s2/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 19% | 37% | 62% | 82% | 1.47 | +0.40 | 0.07 |
| pi3_s2/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 23% | 43% | 64% | 81% | 1.27 | +0.22 | 0.09 |
| pi3_s4/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 19% | 39% | 62% | 83% | 1.37 | +0.47 | 0.11 |
| pi3_s4/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 20% | 43% | 57% | 68% | 1.36 | +0.48 | 0.11 |
| pi3_s4/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 19% | 38% | 62% | 83% | 1.42 | +0.46 | 0.07 |
| pi3_s4/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 23% | 42% | 62% | 80% | 1.30 | +0.23 | 0.09 |
| pi3_shuf/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 20% | 40% | 63% | 83% | 1.33 | +0.33 | 0.11 |
| pi3_shuf/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 19% | 42% | 58% | 69% | 1.31 | +0.48 | 0.11 |
| pi3_shuf/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 22% | 40% | 62% | 83% | 1.42 | +0.29 | 0.07 |
| pi3_shuf/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 22% | 43% | 64% | 81% | 1.21 | +0.17 | 0.09 |

## `surface_core`

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / car | 5207 | 100% | 7% | 16% | 42% | 74% | 2.32 | -2.00 | 0.11 |
| pi3_n1/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 21% | 37% | 56% | 76% | 1.65 | -0.65 | 0.04 |
| pi3_n2/mono_depth.unidepth_v2 / car | 5207 | 100% | 7% | 17% | 45% | 75% | 2.20 | -1.88 | 0.11 |
| pi3_n2/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 22% | 38% | 59% | 78% | 1.49 | -0.60 | 0.04 |
| pi3_n4/mono_depth.unidepth_v2 / car | 5207 | 100% | 9% | 21% | 52% | 79% | 1.95 | -1.66 | 0.11 |
| pi3_n4/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 25% | 41% | 63% | 81% | 1.38 | -0.40 | 0.05 |
| pi3_n8/mono_depth.unidepth_v2 / car | 5207 | 100% | 10% | 24% | 56% | 81% | 1.83 | -1.48 | 0.11 |
| pi3_n8/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 25% | 41% | 62% | 81% | 1.32 | -0.31 | 0.05 |
| pi3_s2/mono_depth.unidepth_v2 / car | 5207 | 100% | 11% | 25% | 58% | 83% | 1.74 | -1.37 | 0.12 |
| pi3_s2/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 23% | 40% | 63% | 81% | 1.39 | -0.24 | 0.05 |
| pi3_s4/mono_depth.unidepth_v2 / car | 5207 | 100% | 12% | 27% | 59% | 83% | 1.70 | -1.32 | 0.11 |
| pi3_s4/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 25% | 41% | 61% | 80% | 1.38 | -0.18 | 0.05 |
| pi3_shuf/mono_depth.unidepth_v2 / car | 5207 | 100% | 10% | 24% | 56% | 81% | 1.82 | -1.49 | 0.11 |
| pi3_shuf/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 25% | 42% | 62% | 81% | 1.32 | -0.30 | 0.05 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / car | 16% [14%, 18%] | 42% [39%, 44%] | 74% [71%, 77%] | 2.32 [2.20, 2.43] |
| pi3_n1/mono_depth.unidepth_v2 / pedestrian | 37% [31%, 43%] | 56% [50%, 61%] | 76% [72%, 80%] | 1.65 [1.34, 1.99] |
| pi3_n2/mono_depth.unidepth_v2 / car | 17% [15%, 19%] | 45% [42%, 48%] | 75% [73%, 78%] | 2.20 [2.08, 2.31] |
| pi3_n2/mono_depth.unidepth_v2 / pedestrian | 38% [32%, 44%] | 59% [54%, 64%] | 78% [74%, 82%] | 1.49 [1.26, 1.73] |
| pi3_n4/mono_depth.unidepth_v2 / car | 21% [18%, 24%] | 52% [48%, 55%] | 79% [77%, 82%] | 1.95 [1.84, 2.07] |
| pi3_n4/mono_depth.unidepth_v2 / pedestrian | 41% [36%, 47%] | 63% [58%, 67%] | 81% [77%, 84%] | 1.38 [1.13, 1.57] |
| pi3_n8/mono_depth.unidepth_v2 / car | 24% [21%, 26%] | 56% [53%, 59%] | 81% [79%, 84%] | 1.83 [1.71, 1.92] |
| pi3_n8/mono_depth.unidepth_v2 / pedestrian | 41% [36%, 47%] | 62% [57%, 67%] | 81% [77%, 84%] | 1.32 [1.10, 1.56] |
| pi3_s2/mono_depth.unidepth_v2 / car | 25% [23%, 28%] | 58% [55%, 61%] | 83% [80%, 85%] | 1.74 [1.63, 1.84] |
| pi3_s2/mono_depth.unidepth_v2 / pedestrian | 40% [34%, 45%] | 63% [57%, 67%] | 81% [77%, 84%] | 1.39 [1.16, 1.62] |
| pi3_s4/mono_depth.unidepth_v2 / car | 27% [24%, 30%] | 59% [56%, 63%] | 83% [80%, 86%] | 1.70 [1.58, 1.82] |
| pi3_s4/mono_depth.unidepth_v2 / pedestrian | 41% [36%, 47%] | 61% [56%, 66%] | 80% [76%, 83%] | 1.38 [1.15, 1.63] |
| pi3_shuf/mono_depth.unidepth_v2 / car | 24% [21%, 27%] | 56% [53%, 59%] | 81% [79%, 84%] | 1.82 [1.71, 1.91] |
| pi3_shuf/mono_depth.unidepth_v2 / pedestrian | 42% [36%, 47%] | 62% [58%, 67%] | 81% [77%, 84%] | 1.32 [1.10, 1.57] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 29% | 41% | 83% | 100% | 1.29 | -1.23 | 0.08 |
| pi3_n1/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 13% | 25% | 61% | 94% | 1.73 | -1.63 | 0.09 |
| pi3_n1/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 11% | 24% | 49% | 82% | 2.06 | -1.67 | 0.08 |
| pi3_n1/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 8% | 17% | 34% | 60% | 3.15 | -2.22 | 0.09 |
| pi3_n2/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 30% | 41% | 85% | 100% | 1.30 | -1.22 | 0.08 |
| pi3_n2/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 13% | 26% | 65% | 94% | 1.69 | -1.61 | 0.09 |
| pi3_n2/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 12% | 25% | 53% | 84% | 1.91 | -1.57 | 0.08 |
| pi3_n2/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 8% | 18% | 37% | 62% | 2.88 | -2.00 | 0.09 |
| pi3_n4/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 30% | 41% | 85% | 100% | 1.29 | -1.23 | 0.08 |
| pi3_n4/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 14% | 29% | 68% | 94% | 1.61 | -1.53 | 0.09 |
| pi3_n4/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 14% | 30% | 61% | 87% | 1.61 | -1.26 | 0.08 |
| pi3_n4/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 11% | 22% | 43% | 68% | 2.50 | -1.50 | 0.09 |
| pi3_n8/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 30% | 41% | 85% | 100% | 1.30 | -1.23 | 0.08 |
| pi3_n8/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 16% | 30% | 71% | 94% | 1.54 | -1.47 | 0.09 |
| pi3_n8/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 15% | 34% | 65% | 88% | 1.45 | -1.07 | 0.09 |
| pi3_n8/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 11% | 24% | 45% | 71% | 2.23 | -1.20 | 0.09 |
| pi3_s2/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 30% | 42% | 84% | 100% | 1.27 | -1.21 | 0.08 |
| pi3_s2/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 16% | 30% | 72% | 94% | 1.54 | -1.46 | 0.09 |
| pi3_s2/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 16% | 35% | 68% | 88% | 1.38 | -1.02 | 0.09 |
| pi3_s2/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 12% | 24% | 47% | 72% | 2.16 | -1.05 | 0.09 |
| pi3_s4/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 31% | 43% | 86% | 100% | 1.26 | -1.19 | 0.08 |
| pi3_s4/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 16% | 30% | 72% | 94% | 1.53 | -1.46 | 0.09 |
| pi3_s4/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 17% | 36% | 68% | 88% | 1.37 | -0.98 | 0.09 |
| pi3_s4/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 13% | 26% | 48% | 72% | 2.11 | -0.89 | 0.09 |
| pi3_shuf/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 30% | 41% | 85% | 100% | 1.30 | -1.24 | 0.08 |
| pi3_shuf/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 16% | 30% | 72% | 94% | 1.55 | -1.48 | 0.09 |
| pi3_shuf/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 14% | 34% | 65% | 88% | 1.46 | -1.06 | 0.09 |
| pi3_shuf/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 11% | 24% | 46% | 71% | 2.23 | -1.19 | 0.09 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 4% | 10% | 20% | 41% | 4.70 | -4.16 | 0.10 |
| pi3_n1/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 8% | 18% | 36% | 65% | 2.74 | -2.22 | 0.11 |
| pi3_n1/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 11% | 21% | 46% | 75% | 2.15 | -1.67 | 0.10 |
| pi3_n1/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 13% | 25% | 54% | 85% | 1.87 | -1.52 | 0.08 |
| pi3_n2/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 3% | 9% | 22% | 44% | 4.59 | -3.94 | 0.10 |
| pi3_n2/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 9% | 19% | 40% | 67% | 2.56 | -1.98 | 0.11 |
| pi3_n2/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 11% | 23% | 51% | 77% | 1.97 | -1.57 | 0.10 |
| pi3_n2/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 14% | 27% | 57% | 87% | 1.79 | -1.46 | 0.08 |
| pi3_n4/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 5% | 10% | 26% | 48% | 4.27 | -3.60 | 0.10 |
| pi3_n4/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 11% | 24% | 45% | 71% | 2.35 | -1.71 | 0.11 |
| pi3_n4/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 12% | 28% | 58% | 82% | 1.69 | -1.15 | 0.10 |
| pi3_n4/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 16% | 30% | 63% | 89% | 1.63 | -1.22 | 0.08 |
| pi3_n8/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 5% | 13% | 27% | 50% | 4.02 | -3.36 | 0.10 |
| pi3_n8/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 10% | 25% | 49% | 74% | 2.07 | -1.53 | 0.11 |
| pi3_n8/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 14% | 30% | 62% | 84% | 1.56 | -0.98 | 0.10 |
| pi3_n8/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 17% | 33% | 66% | 91% | 1.51 | -1.03 | 0.08 |
| pi3_s2/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 5% | 13% | 29% | 52% | 3.83 | -3.24 | 0.10 |
| pi3_s2/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 10% | 25% | 50% | 75% | 2.01 | -1.32 | 0.11 |
| pi3_s2/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 15% | 33% | 63% | 84% | 1.50 | -0.90 | 0.10 |
| pi3_s2/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 18% | 33% | 68% | 91% | 1.48 | -0.96 | 0.08 |
| pi3_s4/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 6% | 13% | 28% | 51% | 3.81 | -3.12 | 0.10 |
| pi3_s4/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 11% | 28% | 53% | 75% | 1.88 | -1.26 | 0.11 |
| pi3_s4/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 16% | 35% | 64% | 84% | 1.45 | -0.81 | 0.10 |
| pi3_s4/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 18% | 35% | 69% | 92% | 1.44 | -0.91 | 0.08 |
| pi3_shuf/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 5% | 13% | 27% | 50% | 4.02 | -3.33 | 0.10 |
| pi3_shuf/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 10% | 25% | 49% | 74% | 2.05 | -1.54 | 0.11 |
| pi3_shuf/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 14% | 30% | 63% | 84% | 1.56 | -0.98 | 0.10 |
| pi3_shuf/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 17% | 33% | 67% | 91% | 1.51 | -1.03 | 0.08 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 6% | 14% | 37% | 70% | 2.49 | -2.24 | 0.13 |
| pi3_n1/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 9% | 20% | 49% | 81% | 2.06 | -1.68 | 0.10 |
| pi3_n1/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 26% | 43% | 62% | 82% | 1.40 | -0.39 | 0.04 |
| pi3_n1/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 19% | 34% | 52% | 73% | 1.85 | -0.90 | 0.05 |
| pi3_n2/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 6% | 15% | 40% | 72% | 2.38 | -2.12 | 0.13 |
| pi3_n2/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 9% | 20% | 52% | 81% | 1.94 | -1.67 | 0.10 |
| pi3_n2/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 27% | 44% | 64% | 84% | 1.30 | -0.34 | 0.04 |
| pi3_n2/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 20% | 35% | 56% | 75% | 1.62 | -0.80 | 0.05 |
| pi3_n4/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 8% | 20% | 49% | 77% | 2.04 | -1.76 | 0.13 |
| pi3_n4/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 10% | 23% | 56% | 83% | 1.86 | -1.50 | 0.10 |
| pi3_n4/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 30% | 46% | 68% | 86% | 1.13 | -0.20 | 0.04 |
| pi3_n4/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 21% | 38% | 60% | 78% | 1.49 | -0.53 | 0.05 |
| pi3_n8/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 10% | 24% | 55% | 80% | 1.84 | -1.54 | 0.13 |
| pi3_n8/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 10% | 24% | 58% | 84% | 1.80 | -1.34 | 0.10 |
| pi3_n8/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 31% | 49% | 69% | 87% | 1.04 | -0.14 | 0.04 |
| pi3_n8/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 21% | 37% | 58% | 77% | 1.53 | -0.46 | 0.05 |
| pi3_s2/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 12% | 26% | 58% | 81% | 1.72 | -1.43 | 0.13 |
| pi3_s2/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 11% | 25% | 59% | 85% | 1.76 | -1.25 | 0.10 |
| pi3_s2/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 29% | 46% | 68% | 86% | 1.14 | -0.01 | 0.04 |
| pi3_s2/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 20% | 36% | 59% | 78% | 1.55 | -0.41 | 0.05 |
| pi3_s4/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 12% | 27% | 59% | 81% | 1.69 | -1.42 | 0.13 |
| pi3_s4/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 12% | 27% | 61% | 86% | 1.71 | -1.16 | 0.10 |
| pi3_s4/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 29% | 48% | 66% | 85% | 1.06 | -0.03 | 0.04 |
| pi3_s4/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 22% | 37% | 58% | 77% | 1.54 | -0.32 | 0.05 |
| pi3_shuf/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 10% | 24% | 55% | 80% | 1.83 | -1.54 | 0.13 |
| pi3_shuf/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 10% | 24% | 58% | 84% | 1.80 | -1.35 | 0.10 |
| pi3_shuf/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 32% | 49% | 69% | 87% | 1.03 | -0.15 | 0.04 |
| pi3_shuf/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 21% | 37% | 58% | 78% | 1.51 | -0.46 | 0.05 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 12% | 21% | 45% | 76% | 2.23 | -1.90 | 0.09 |
| pi3_n1/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 13% | 24% | 51% | 78% | 1.95 | -1.53 | 0.08 |
| pi3_n1/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 9% | 21% | 43% | 73% | 2.32 | -1.84 | 0.09 |
| pi3_n2/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 12% | 21% | 45% | 76% | 2.21 | -1.89 | 0.09 |
| pi3_n2/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 13% | 25% | 53% | 78% | 1.89 | -1.53 | 0.08 |
| pi3_n2/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 10% | 22% | 48% | 75% | 2.10 | -1.69 | 0.09 |
| pi3_n4/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 12% | 21% | 46% | 77% | 2.18 | -1.88 | 0.09 |
| pi3_n4/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 15% | 29% | 57% | 80% | 1.77 | -1.41 | 0.08 |
| pi3_n4/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 12% | 27% | 56% | 80% | 1.79 | -1.30 | 0.09 |
| pi3_n8/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 13% | 21% | 46% | 76% | 2.19 | -1.87 | 0.08 |
| pi3_n8/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 16% | 31% | 59% | 82% | 1.68 | -1.23 | 0.09 |
| pi3_n8/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 13% | 29% | 60% | 82% | 1.66 | -1.05 | 0.09 |
| pi3_s2/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 12% | 22% | 46% | 77% | 2.18 | -1.88 | 0.08 |
| pi3_s2/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 17% | 31% | 63% | 84% | 1.58 | -1.10 | 0.09 |
| pi3_s2/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 14% | 30% | 61% | 83% | 1.61 | -0.98 | 0.09 |
| pi3_s4/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 12% | 22% | 47% | 77% | 2.17 | -1.88 | 0.08 |
| pi3_s4/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 17% | 33% | 64% | 84% | 1.54 | -0.98 | 0.09 |
| pi3_s4/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 15% | 32% | 62% | 83% | 1.57 | -0.95 | 0.09 |
| pi3_shuf/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 13% | 21% | 46% | 76% | 2.19 | -1.86 | 0.08 |
| pi3_shuf/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 16% | 31% | 59% | 82% | 1.67 | -1.24 | 0.09 |
| pi3_shuf/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 13% | 29% | 60% | 82% | 1.66 | -1.05 | 0.09 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / none | 717 | 100% | 9% | 18% | 41% | 69% | 2.49 | -1.89 | 0.16 |
| pi3_n1/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 10% | 21% | 44% | 73% | 2.28 | -1.73 | 0.08 |
| pi3_n1/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 12% | 23% | 48% | 77% | 2.10 | -1.76 | 0.08 |
| pi3_n2/mono_depth.unidepth_v2 / none | 717 | 100% | 9% | 19% | 41% | 70% | 2.51 | -1.88 | 0.15 |
| pi3_n2/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 11% | 23% | 48% | 76% | 2.08 | -1.61 | 0.08 |
| pi3_n2/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 12% | 23% | 51% | 78% | 1.98 | -1.70 | 0.09 |
| pi3_n4/mono_depth.unidepth_v2 / none | 717 | 100% | 11% | 22% | 47% | 73% | 2.13 | -1.77 | 0.15 |
| pi3_n4/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 14% | 29% | 55% | 80% | 1.76 | -1.18 | 0.08 |
| pi3_n4/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 12% | 25% | 55% | 81% | 1.84 | -1.50 | 0.09 |
| pi3_n8/mono_depth.unidepth_v2 / none | 717 | 100% | 12% | 26% | 53% | 77% | 1.94 | -1.57 | 0.15 |
| pi3_n8/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 15% | 30% | 59% | 82% | 1.62 | -0.99 | 0.08 |
| pi3_n8/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 14% | 27% | 57% | 81% | 1.78 | -1.37 | 0.09 |
| pi3_s2/mono_depth.unidepth_v2 / none | 717 | 100% | 14% | 28% | 57% | 79% | 1.78 | -1.37 | 0.15 |
| pi3_s2/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 15% | 31% | 61% | 83% | 1.56 | -0.97 | 0.08 |
| pi3_s2/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 14% | 28% | 58% | 82% | 1.75 | -1.28 | 0.09 |
| pi3_s4/mono_depth.unidepth_v2 / none | 717 | 100% | 14% | 29% | 57% | 78% | 1.71 | -1.40 | 0.15 |
| pi3_s4/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 16% | 33% | 62% | 84% | 1.55 | -0.91 | 0.08 |
| pi3_s4/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 15% | 29% | 59% | 82% | 1.70 | -1.22 | 0.09 |
| pi3_shuf/mono_depth.unidepth_v2 / none | 717 | 100% | 12% | 26% | 53% | 78% | 1.89 | -1.55 | 0.15 |
| pi3_shuf/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 15% | 31% | 59% | 82% | 1.61 | -1.00 | 0.08 |
| pi3_shuf/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 13% | 27% | 57% | 82% | 1.78 | -1.38 | 0.09 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / day | 6589 | 100% | 11% | 22% | 46% | 75% | 2.18 | -1.74 | 0.09 |
| pi3_n1/mono_depth.unidepth_v2 / night | 451 | 100% | 5% | 12% | 39% | 66% | 2.35 | -1.89 | 0.09 |
| pi3_n2/mono_depth.unidepth_v2 / day | 6589 | 100% | 12% | 23% | 49% | 77% | 2.04 | -1.66 | 0.09 |
| pi3_n2/mono_depth.unidepth_v2 / night | 451 | 100% | 4% | 11% | 43% | 67% | 2.22 | -1.78 | 0.09 |
| pi3_n4/mono_depth.unidepth_v2 / day | 6589 | 100% | 14% | 27% | 55% | 80% | 1.81 | -1.39 | 0.09 |
| pi3_n4/mono_depth.unidepth_v2 / night | 451 | 100% | 6% | 14% | 46% | 68% | 2.10 | -1.70 | 0.09 |
| pi3_n8/mono_depth.unidepth_v2 / day | 6589 | 100% | 14% | 29% | 58% | 82% | 1.70 | -1.21 | 0.09 |
| pi3_n8/mono_depth.unidepth_v2 / night | 451 | 100% | 7% | 15% | 50% | 70% | 1.99 | -1.69 | 0.09 |
| pi3_s2/mono_depth.unidepth_v2 / day | 6589 | 100% | 15% | 30% | 60% | 83% | 1.64 | -1.11 | 0.09 |
| pi3_s2/mono_depth.unidepth_v2 / night | 451 | 100% | 6% | 14% | 50% | 70% | 1.99 | -1.71 | 0.09 |
| pi3_s4/mono_depth.unidepth_v2 / day | 6589 | 100% | 16% | 32% | 61% | 83% | 1.60 | -1.06 | 0.09 |
| pi3_s4/mono_depth.unidepth_v2 / night | 451 | 100% | 6% | 15% | 49% | 71% | 2.03 | -1.67 | 0.09 |
| pi3_shuf/mono_depth.unidepth_v2 / day | 6589 | 100% | 14% | 29% | 58% | 82% | 1.70 | -1.21 | 0.09 |
| pi3_shuf/mono_depth.unidepth_v2 / night | 451 | 100% | 7% | 15% | 50% | 70% | 1.99 | -1.69 | 0.09 |

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 12% | 23% | 48% | 76% | 2.10 | -1.64 | 0.08 |
| pi3_n1/mono_depth.unidepth_v2 / night | 451 | 100% | 5% | 12% | 39% | 66% | 2.35 | -1.89 | 0.09 |
| pi3_n1/mono_depth.unidepth_v2 / rain | 1186 | 100% | 7% | 16% | 37% | 70% | 2.56 | -2.21 | 0.10 |
| pi3_n2/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 12% | 25% | 51% | 78% | 1.97 | -1.58 | 0.08 |
| pi3_n2/mono_depth.unidepth_v2 / night | 451 | 100% | 4% | 11% | 43% | 67% | 2.22 | -1.78 | 0.09 |
| pi3_n2/mono_depth.unidepth_v2 / rain | 1186 | 100% | 9% | 17% | 41% | 72% | 2.36 | -2.04 | 0.10 |
| pi3_n4/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 15% | 28% | 56% | 81% | 1.78 | -1.32 | 0.08 |
| pi3_n4/mono_depth.unidepth_v2 / night | 451 | 100% | 6% | 14% | 46% | 68% | 2.10 | -1.70 | 0.09 |
| pi3_n4/mono_depth.unidepth_v2 / rain | 1186 | 100% | 8% | 21% | 51% | 78% | 1.95 | -1.68 | 0.10 |
| pi3_n8/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 15% | 30% | 58% | 82% | 1.69 | -1.15 | 0.08 |
| pi3_n8/mono_depth.unidepth_v2 / night | 451 | 100% | 7% | 15% | 50% | 70% | 1.99 | -1.69 | 0.09 |
| pi3_n8/mono_depth.unidepth_v2 / rain | 1186 | 100% | 10% | 27% | 57% | 81% | 1.78 | -1.41 | 0.11 |
| pi3_s2/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 16% | 31% | 60% | 83% | 1.63 | -1.06 | 0.08 |
| pi3_s2/mono_depth.unidepth_v2 / night | 451 | 100% | 6% | 14% | 50% | 70% | 1.99 | -1.71 | 0.09 |
| pi3_s2/mono_depth.unidepth_v2 / rain | 1186 | 100% | 13% | 28% | 59% | 82% | 1.68 | -1.30 | 0.11 |
| pi3_s4/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 17% | 32% | 61% | 84% | 1.59 | -0.99 | 0.08 |
| pi3_s4/mono_depth.unidepth_v2 / night | 451 | 100% | 6% | 15% | 49% | 71% | 2.03 | -1.67 | 0.09 |
| pi3_s4/mono_depth.unidepth_v2 / rain | 1186 | 100% | 12% | 29% | 61% | 81% | 1.65 | -1.26 | 0.11 |
| pi3_shuf/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 15% | 30% | 59% | 82% | 1.68 | -1.14 | 0.08 |
| pi3_shuf/mono_depth.unidepth_v2 / night | 451 | 100% | 7% | 15% | 50% | 70% | 1.99 | -1.69 | 0.09 |
| pi3_shuf/mono_depth.unidepth_v2 / rain | 1186 | 100% | 11% | 27% | 57% | 81% | 1.78 | -1.43 | 0.11 |

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| pi3_n1/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 9% | 18% | 42% | 74% | 2.34 | -2.01 | 0.10 |
| pi3_n1/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 5% | 12% | 39% | 66% | 2.35 | -1.89 | 0.09 |
| pi3_n1/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 17% | 32% | 55% | 78% | 1.78 | -0.97 | 0.06 |
| pi3_n1/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 10% | 21% | 46% | 75% | 2.15 | -1.58 | 0.07 |
| pi3_n2/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 9% | 20% | 46% | 76% | 2.19 | -1.87 | 0.10 |
| pi3_n2/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 4% | 11% | 43% | 67% | 2.22 | -1.78 | 0.09 |
| pi3_n2/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 19% | 34% | 58% | 80% | 1.69 | -0.90 | 0.06 |
| pi3_n2/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 10% | 21% | 48% | 75% | 2.05 | -1.60 | 0.08 |
| pi3_n4/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 11% | 23% | 53% | 81% | 1.89 | -1.57 | 0.10 |
| pi3_n4/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 6% | 14% | 46% | 68% | 2.10 | -1.70 | 0.09 |
| pi3_n4/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 21% | 37% | 61% | 81% | 1.53 | -0.70 | 0.06 |
| pi3_n4/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 13% | 28% | 54% | 78% | 1.87 | -1.42 | 0.08 |
| pi3_n8/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 12% | 26% | 57% | 82% | 1.75 | -1.36 | 0.10 |
| pi3_n8/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 7% | 15% | 50% | 70% | 1.99 | -1.69 | 0.09 |
| pi3_n8/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 22% | 38% | 62% | 83% | 1.42 | -0.61 | 0.06 |
| pi3_n8/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 13% | 27% | 55% | 80% | 1.84 | -1.41 | 0.08 |
| pi3_s2/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 13% | 28% | 59% | 83% | 1.68 | -1.25 | 0.10 |
| pi3_s2/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 6% | 14% | 50% | 70% | 1.99 | -1.71 | 0.09 |
| pi3_s2/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 21% | 37% | 64% | 83% | 1.42 | -0.49 | 0.06 |
| pi3_s2/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 14% | 29% | 57% | 81% | 1.79 | -1.29 | 0.08 |
| pi3_s4/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 14% | 29% | 60% | 83% | 1.64 | -1.20 | 0.10 |
| pi3_s4/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 6% | 15% | 49% | 71% | 2.03 | -1.67 | 0.09 |
| pi3_s4/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 21% | 39% | 64% | 84% | 1.39 | -0.45 | 0.06 |
| pi3_s4/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 14% | 30% | 57% | 81% | 1.79 | -1.31 | 0.08 |
| pi3_shuf/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 12% | 27% | 57% | 82% | 1.75 | -1.36 | 0.10 |
| pi3_shuf/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 7% | 15% | 50% | 70% | 1.99 | -1.69 | 0.09 |
| pi3_shuf/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 22% | 38% | 63% | 83% | 1.44 | -0.60 | 0.06 |
| pi3_shuf/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 13% | 28% | 55% | 80% | 1.84 | -1.40 | 0.08 |

