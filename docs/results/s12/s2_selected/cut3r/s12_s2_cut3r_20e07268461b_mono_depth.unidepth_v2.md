Scale tier: **LiDAR-free**. Ego-pose-derived metadata: **odometry upper bound**.

Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; other class/key combinations in these scorer tables are supplemental.

# Localization, masks = oracle_gt, 2587 clips from 150 scenes

`lifted`: share of scored ground-truth objects with a matched 3D centre (within 4 m when masks come from the detector). R@t: share within t metres in the ground plane. Error statistics are over those objects only. Radial < 0 means nearer to the camera than the box centre.

## Surface median pushed along the ray by the class prior (`center_prior`)

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / car | 5207 | 100% | 9% | 23% | 40% | 60% | 2.88 | -1.93 | 0.18 |
| cut3r_n1/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 14% | 26% | 46% | 67% | 2.24 | +0.21 | 0.06 |
| cut3r_n2/mono_depth.unidepth_v2 / car | 5207 | 100% | 9% | 22% | 37% | 56% | 3.18 | -2.49 | 0.17 |
| cut3r_n2/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 14% | 26% | 46% | 67% | 2.28 | -0.08 | 0.05 |
| cut3r_n4/mono_depth.unidepth_v2 / car | 5207 | 100% | 8% | 21% | 36% | 54% | 3.40 | -2.75 | 0.17 |
| cut3r_n4/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 13% | 27% | 47% | 69% | 2.24 | -0.23 | 0.05 |
| cut3r_n8/mono_depth.unidepth_v2 / car | 5207 | 100% | 8% | 20% | 36% | 54% | 3.40 | -2.90 | 0.17 |
| cut3r_n8/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 13% | 28% | 47% | 69% | 2.21 | -0.34 | 0.05 |
| cut3r_s2/mono_depth.unidepth_v2 / car | 5207 | 100% | 8% | 21% | 36% | 55% | 3.49 | -2.95 | 0.17 |
| cut3r_s2/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 15% | 28% | 48% | 69% | 2.11 | -0.27 | 0.05 |
| cut3r_s4/mono_depth.unidepth_v2 / car | 5207 | 100% | 8% | 21% | 36% | 54% | 3.41 | -2.85 | 0.17 |
| cut3r_s4/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 14% | 28% | 48% | 69% | 2.09 | -0.31 | 0.05 |
| cut3r_shuf/mono_depth.unidepth_v2 / car | 5207 | 100% | 8% | 21% | 37% | 55% | 3.31 | -2.71 | 0.17 |
| cut3r_shuf/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 14% | 28% | 47% | 68% | 2.24 | -0.18 | 0.05 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / car | 23% [20%, 26%] | 40% [37%, 43%] | 60% [57%, 63%] | 2.88 [2.56, 3.25] |
| cut3r_n1/mono_depth.unidepth_v2 / pedestrian | 26% [22%, 32%] | 46% [40%, 53%] | 67% [60%, 74%] | 2.24 [1.82, 2.81] |
| cut3r_n2/mono_depth.unidepth_v2 / car | 22% [19%, 24%] | 37% [34%, 40%] | 56% [53%, 59%] | 3.18 [2.86, 3.58] |
| cut3r_n2/mono_depth.unidepth_v2 / pedestrian | 26% [22%, 32%] | 46% [39%, 53%] | 67% [61%, 73%] | 2.28 [1.80, 2.81] |
| cut3r_n4/mono_depth.unidepth_v2 / car | 21% [18%, 23%] | 36% [33%, 39%] | 54% [51%, 58%] | 3.40 [3.01, 3.80] |
| cut3r_n4/mono_depth.unidepth_v2 / pedestrian | 27% [22%, 32%] | 47% [40%, 54%] | 69% [63%, 74%] | 2.24 [1.84, 2.65] |
| cut3r_n8/mono_depth.unidepth_v2 / car | 20% [18%, 23%] | 36% [32%, 39%] | 54% [50%, 57%] | 3.40 [3.05, 3.95] |
| cut3r_n8/mono_depth.unidepth_v2 / pedestrian | 28% [23%, 33%] | 47% [41%, 53%] | 69% [64%, 74%] | 2.21 [1.77, 2.58] |
| cut3r_s2/mono_depth.unidepth_v2 / car | 21% [18%, 23%] | 36% [33%, 39%] | 55% [51%, 58%] | 3.49 [3.07, 3.85] |
| cut3r_s2/mono_depth.unidepth_v2 / pedestrian | 28% [23%, 34%] | 48% [42%, 55%] | 69% [64%, 75%] | 2.11 [1.67, 2.61] |
| cut3r_s4/mono_depth.unidepth_v2 / car | 21% [18%, 23%] | 36% [33%, 40%] | 54% [51%, 58%] | 3.41 [2.98, 3.86] |
| cut3r_s4/mono_depth.unidepth_v2 / pedestrian | 28% [23%, 33%] | 48% [42%, 54%] | 69% [64%, 74%] | 2.09 [1.75, 2.56] |
| cut3r_shuf/mono_depth.unidepth_v2 / car | 21% [18%, 24%] | 37% [33%, 40%] | 55% [52%, 59%] | 3.31 [2.93, 3.77] |
| cut3r_shuf/mono_depth.unidepth_v2 / pedestrian | 28% [23%, 33%] | 47% [41%, 53%] | 68% [64%, 73%] | 2.24 [1.78, 2.58] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 34% | 76% | 95% | 99% | 0.61 | +0.41 | 0.09 |
| cut3r_n1/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 23% | 52% | 77% | 91% | 0.97 | +0.02 | 0.12 |
| cut3r_n1/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 10% | 25% | 51% | 78% | 1.98 | -1.01 | 0.12 |
| cut3r_n1/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 4% | 8% | 18% | 38% | 5.39 | -4.48 | 0.12 |
| cut3r_n2/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 33% | 73% | 97% | 100% | 0.64 | +0.39 | 0.10 |
| cut3r_n2/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 24% | 52% | 77% | 91% | 0.94 | -0.01 | 0.12 |
| cut3r_n2/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 11% | 24% | 49% | 78% | 2.08 | -1.22 | 0.11 |
| cut3r_n2/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 3% | 7% | 14% | 31% | 6.12 | -5.53 | 0.12 |
| cut3r_n4/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 37% | 77% | 97% | 100% | 0.61 | +0.39 | 0.10 |
| cut3r_n4/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 22% | 52% | 79% | 92% | 0.97 | -0.07 | 0.12 |
| cut3r_n4/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 10% | 23% | 48% | 79% | 2.08 | -1.38 | 0.11 |
| cut3r_n4/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 2% | 5% | 13% | 29% | 6.47 | -5.95 | 0.12 |
| cut3r_n8/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 36% | 76% | 98% | 100% | 0.62 | +0.39 | 0.10 |
| cut3r_n8/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 22% | 52% | 79% | 92% | 0.95 | -0.08 | 0.12 |
| cut3r_n8/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 9% | 23% | 48% | 79% | 2.10 | -1.44 | 0.11 |
| cut3r_n8/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 2% | 5% | 12% | 28% | 6.55 | -6.15 | 0.11 |
| cut3r_s2/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 36% | 76% | 98% | 100% | 0.61 | +0.38 | 0.10 |
| cut3r_s2/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 23% | 53% | 80% | 93% | 0.93 | -0.09 | 0.12 |
| cut3r_s2/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 10% | 24% | 48% | 80% | 2.08 | -1.47 | 0.11 |
| cut3r_s2/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 2% | 5% | 13% | 29% | 6.45 | -6.13 | 0.12 |
| cut3r_s4/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 34% | 76% | 98% | 100% | 0.62 | +0.41 | 0.10 |
| cut3r_s4/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 23% | 52% | 79% | 92% | 0.97 | -0.05 | 0.12 |
| cut3r_s4/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 10% | 24% | 49% | 79% | 2.05 | -1.42 | 0.12 |
| cut3r_s4/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 2% | 5% | 13% | 29% | 6.30 | -5.95 | 0.12 |
| cut3r_shuf/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 37% | 77% | 99% | 100% | 0.62 | +0.31 | 0.10 |
| cut3r_shuf/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 22% | 53% | 79% | 93% | 0.92 | -0.16 | 0.12 |
| cut3r_shuf/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 10% | 24% | 48% | 79% | 2.09 | -1.43 | 0.11 |
| cut3r_shuf/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 2% | 5% | 14% | 30% | 6.28 | -5.78 | 0.12 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 4% | 9% | 18% | 34% | 6.12 | -4.75 | 0.15 |
| cut3r_n1/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 6% | 14% | 27% | 47% | 4.55 | -2.99 | 0.21 |
| cut3r_n1/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 10% | 22% | 41% | 62% | 2.80 | -1.28 | 0.18 |
| cut3r_n1/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 13% | 30% | 51% | 72% | 1.93 | -0.93 | 0.10 |
| cut3r_n2/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 4% | 8% | 17% | 33% | 6.74 | -5.41 | 0.16 |
| cut3r_n2/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 6% | 12% | 25% | 43% | 4.99 | -3.54 | 0.19 |
| cut3r_n2/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 10% | 21% | 38% | 59% | 2.95 | -1.84 | 0.18 |
| cut3r_n2/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 13% | 29% | 48% | 69% | 2.13 | -1.15 | 0.09 |
| cut3r_n4/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 3% | 7% | 17% | 33% | 6.81 | -5.63 | 0.15 |
| cut3r_n4/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 5% | 12% | 24% | 44% | 4.95 | -3.71 | 0.19 |
| cut3r_n4/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 9% | 20% | 37% | 57% | 3.09 | -1.99 | 0.18 |
| cut3r_n4/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 12% | 29% | 48% | 68% | 2.15 | -1.33 | 0.09 |
| cut3r_n8/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 3% | 8% | 16% | 31% | 6.96 | -6.02 | 0.16 |
| cut3r_n8/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 4% | 12% | 24% | 44% | 4.96 | -3.90 | 0.20 |
| cut3r_n8/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 9% | 22% | 38% | 58% | 3.03 | -2.08 | 0.18 |
| cut3r_n8/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 12% | 28% | 48% | 67% | 2.19 | -1.45 | 0.09 |
| cut3r_s2/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 3% | 7% | 16% | 33% | 6.76 | -5.80 | 0.15 |
| cut3r_s2/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 5% | 13% | 24% | 42% | 5.01 | -4.06 | 0.19 |
| cut3r_s2/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 10% | 23% | 38% | 58% | 3.03 | -2.08 | 0.17 |
| cut3r_s2/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 13% | 28% | 49% | 69% | 2.09 | -1.47 | 0.09 |
| cut3r_s4/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 3% | 8% | 16% | 33% | 6.65 | -5.84 | 0.16 |
| cut3r_s4/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 5% | 11% | 25% | 42% | 4.99 | -4.00 | 0.18 |
| cut3r_s4/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 10% | 23% | 38% | 58% | 2.95 | -2.07 | 0.17 |
| cut3r_s4/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 12% | 28% | 49% | 69% | 2.08 | -1.43 | 0.09 |
| cut3r_shuf/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 3% | 7% | 17% | 31% | 6.70 | -5.70 | 0.15 |
| cut3r_shuf/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 4% | 13% | 26% | 46% | 4.68 | -3.72 | 0.19 |
| cut3r_shuf/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 9% | 21% | 38% | 59% | 3.04 | -1.94 | 0.18 |
| cut3r_shuf/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 13% | 29% | 48% | 69% | 2.11 | -1.33 | 0.09 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 9% | 22% | 38% | 58% | 3.06 | -2.18 | 0.24 |
| cut3r_n1/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 10% | 25% | 43% | 63% | 2.57 | -1.65 | 0.11 |
| cut3r_n1/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 15% | 27% | 51% | 72% | 1.93 | +0.19 | 0.06 |
| cut3r_n1/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 14% | 26% | 44% | 65% | 2.48 | +0.24 | 0.06 |
| cut3r_n2/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 9% | 21% | 36% | 55% | 3.32 | -2.59 | 0.24 |
| cut3r_n2/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 10% | 23% | 38% | 58% | 2.94 | -2.29 | 0.10 |
| cut3r_n2/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 16% | 27% | 49% | 71% | 2.07 | -0.05 | 0.05 |
| cut3r_n2/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 12% | 26% | 44% | 65% | 2.48 | -0.12 | 0.06 |
| cut3r_n4/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 8% | 20% | 35% | 53% | 3.54 | -2.86 | 0.24 |
| cut3r_n4/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 9% | 21% | 38% | 56% | 3.13 | -2.46 | 0.10 |
| cut3r_n4/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 14% | 27% | 49% | 72% | 2.02 | -0.22 | 0.05 |
| cut3r_n4/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 13% | 27% | 45% | 67% | 2.37 | -0.24 | 0.05 |
| cut3r_n8/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 8% | 20% | 35% | 53% | 3.56 | -2.99 | 0.23 |
| cut3r_n8/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 8% | 21% | 37% | 55% | 3.19 | -2.72 | 0.10 |
| cut3r_n8/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 13% | 27% | 50% | 73% | 2.02 | -0.30 | 0.05 |
| cut3r_n8/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 14% | 28% | 45% | 67% | 2.34 | -0.36 | 0.05 |
| cut3r_s2/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 8% | 20% | 36% | 54% | 3.55 | -3.03 | 0.23 |
| cut3r_s2/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 7% | 21% | 37% | 56% | 3.29 | -2.82 | 0.10 |
| cut3r_s2/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 14% | 28% | 51% | 73% | 1.93 | -0.33 | 0.05 |
| cut3r_s2/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 15% | 28% | 47% | 67% | 2.22 | -0.24 | 0.05 |
| cut3r_s4/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 8% | 21% | 36% | 54% | 3.51 | -2.92 | 0.24 |
| cut3r_s4/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 8% | 21% | 37% | 56% | 3.23 | -2.74 | 0.11 |
| cut3r_s4/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 14% | 28% | 51% | 72% | 1.98 | -0.34 | 0.05 |
| cut3r_s4/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 14% | 27% | 47% | 68% | 2.15 | -0.29 | 0.05 |
| cut3r_shuf/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 8% | 21% | 37% | 55% | 3.43 | -2.78 | 0.24 |
| cut3r_shuf/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 9% | 21% | 38% | 57% | 3.15 | -2.54 | 0.10 |
| cut3r_shuf/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 15% | 28% | 50% | 72% | 2.02 | -0.22 | 0.05 |
| cut3r_shuf/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 14% | 27% | 45% | 66% | 2.34 | -0.15 | 0.05 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 15% | 32% | 49% | 62% | 2.08 | -0.99 | 0.11 |
| cut3r_n1/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 11% | 25% | 44% | 64% | 2.45 | -1.04 | 0.12 |
| cut3r_n1/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 9% | 21% | 39% | 61% | 2.90 | -1.77 | 0.12 |
| cut3r_n2/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 13% | 30% | 47% | 60% | 2.31 | -1.15 | 0.12 |
| cut3r_n2/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 11% | 24% | 42% | 61% | 2.64 | -1.34 | 0.11 |
| cut3r_n2/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 9% | 20% | 36% | 57% | 3.16 | -2.32 | 0.12 |
| cut3r_n4/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 12% | 29% | 47% | 60% | 2.29 | -1.31 | 0.12 |
| cut3r_n4/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 11% | 25% | 42% | 61% | 2.67 | -1.45 | 0.12 |
| cut3r_n4/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 8% | 19% | 35% | 56% | 3.28 | -2.54 | 0.12 |
| cut3r_n8/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 11% | 28% | 46% | 60% | 2.46 | -1.43 | 0.12 |
| cut3r_n8/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 10% | 25% | 43% | 61% | 2.57 | -1.42 | 0.12 |
| cut3r_n8/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 8% | 19% | 34% | 55% | 3.31 | -2.72 | 0.11 |
| cut3r_s2/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 11% | 28% | 47% | 61% | 2.33 | -1.40 | 0.12 |
| cut3r_s2/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 11% | 26% | 43% | 62% | 2.54 | -1.48 | 0.12 |
| cut3r_s2/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 8% | 19% | 35% | 56% | 3.35 | -2.76 | 0.12 |
| cut3r_s4/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 11% | 28% | 46% | 60% | 2.42 | -1.40 | 0.12 |
| cut3r_s4/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 12% | 26% | 43% | 63% | 2.52 | -1.49 | 0.12 |
| cut3r_s4/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 9% | 19% | 36% | 56% | 3.31 | -2.65 | 0.12 |
| cut3r_shuf/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 12% | 28% | 47% | 60% | 2.33 | -1.38 | 0.12 |
| cut3r_shuf/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 11% | 26% | 43% | 62% | 2.53 | -1.35 | 0.12 |
| cut3r_shuf/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 9% | 20% | 36% | 57% | 3.20 | -2.51 | 0.11 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / none | 717 | 100% | 8% | 15% | 32% | 51% | 3.81 | -2.98 | 0.30 |
| cut3r_n1/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 9% | 20% | 38% | 59% | 3.00 | -1.90 | 0.10 |
| cut3r_n1/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 12% | 28% | 47% | 66% | 2.28 | -0.87 | 0.11 |
| cut3r_n2/mono_depth.unidepth_v2 / none | 717 | 100% | 7% | 16% | 30% | 48% | 4.18 | -3.36 | 0.29 |
| cut3r_n2/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 9% | 19% | 34% | 55% | 3.35 | -2.47 | 0.10 |
| cut3r_n2/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 12% | 27% | 45% | 64% | 2.43 | -1.11 | 0.11 |
| cut3r_n4/mono_depth.unidepth_v2 / none | 717 | 100% | 6% | 14% | 29% | 47% | 4.22 | -3.80 | 0.29 |
| cut3r_n4/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 8% | 19% | 34% | 54% | 3.49 | -2.70 | 0.10 |
| cut3r_n4/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 11% | 27% | 45% | 63% | 2.42 | -1.32 | 0.11 |
| cut3r_n8/mono_depth.unidepth_v2 / none | 717 | 100% | 6% | 15% | 29% | 46% | 4.51 | -4.04 | 0.29 |
| cut3r_n8/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 8% | 18% | 34% | 54% | 3.49 | -2.78 | 0.10 |
| cut3r_n8/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 11% | 27% | 44% | 63% | 2.46 | -1.41 | 0.11 |
| cut3r_s2/mono_depth.unidepth_v2 / none | 717 | 100% | 7% | 16% | 30% | 49% | 4.19 | -3.83 | 0.29 |
| cut3r_s2/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 9% | 19% | 34% | 54% | 3.50 | -2.84 | 0.10 |
| cut3r_s2/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 11% | 27% | 45% | 64% | 2.43 | -1.42 | 0.11 |
| cut3r_s4/mono_depth.unidepth_v2 / none | 717 | 100% | 7% | 16% | 29% | 50% | 4.08 | -3.72 | 0.28 |
| cut3r_s4/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 9% | 19% | 34% | 54% | 3.48 | -2.77 | 0.10 |
| cut3r_s4/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 11% | 27% | 45% | 63% | 2.39 | -1.39 | 0.11 |
| cut3r_shuf/mono_depth.unidepth_v2 / none | 717 | 100% | 6% | 15% | 30% | 49% | 4.16 | -3.78 | 0.29 |
| cut3r_shuf/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 9% | 19% | 35% | 55% | 3.39 | -2.67 | 0.10 |
| cut3r_shuf/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 11% | 27% | 45% | 64% | 2.36 | -1.33 | 0.11 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / day | 6589 | 100% | 10% | 24% | 42% | 62% | 2.68 | -1.55 | 0.12 |
| cut3r_n1/mono_depth.unidepth_v2 / night | 451 | 100% | 14% | 25% | 38% | 57% | 3.18 | +0.32 | 0.15 |
| cut3r_n2/mono_depth.unidepth_v2 / day | 6589 | 100% | 10% | 23% | 39% | 59% | 2.88 | -2.03 | 0.11 |
| cut3r_n2/mono_depth.unidepth_v2 / night | 451 | 100% | 14% | 25% | 40% | 58% | 3.01 | +0.09 | 0.14 |
| cut3r_n4/mono_depth.unidepth_v2 / day | 6589 | 100% | 9% | 22% | 39% | 58% | 3.00 | -2.18 | 0.11 |
| cut3r_n4/mono_depth.unidepth_v2 / night | 451 | 100% | 13% | 26% | 39% | 61% | 2.90 | +0.11 | 0.14 |
| cut3r_n8/mono_depth.unidepth_v2 / day | 6589 | 100% | 9% | 22% | 38% | 57% | 3.04 | -2.32 | 0.11 |
| cut3r_n8/mono_depth.unidepth_v2 / night | 451 | 100% | 15% | 29% | 43% | 61% | 2.66 | +0.00 | 0.14 |
| cut3r_s2/mono_depth.unidepth_v2 / day | 6589 | 100% | 9% | 22% | 39% | 58% | 3.00 | -2.32 | 0.11 |
| cut3r_s2/mono_depth.unidepth_v2 / night | 451 | 100% | 15% | 29% | 44% | 62% | 2.52 | -0.17 | 0.13 |
| cut3r_s4/mono_depth.unidepth_v2 / day | 6589 | 100% | 9% | 22% | 39% | 58% | 2.95 | -2.29 | 0.12 |
| cut3r_s4/mono_depth.unidepth_v2 / night | 451 | 100% | 15% | 29% | 41% | 60% | 2.75 | -0.09 | 0.13 |
| cut3r_shuf/mono_depth.unidepth_v2 / day | 6589 | 100% | 9% | 22% | 39% | 58% | 2.94 | -2.12 | 0.11 |
| cut3r_shuf/mono_depth.unidepth_v2 / night | 451 | 100% | 15% | 29% | 43% | 63% | 2.67 | -0.22 | 0.14 |

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 11% | 25% | 44% | 64% | 2.51 | -1.34 | 0.11 |
| cut3r_n1/mono_depth.unidepth_v2 / night | 451 | 100% | 14% | 25% | 38% | 57% | 3.18 | +0.32 | 0.15 |
| cut3r_n1/mono_depth.unidepth_v2 / rain | 1186 | 100% | 8% | 19% | 35% | 55% | 3.42 | -2.68 | 0.17 |
| cut3r_n2/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 10% | 23% | 40% | 60% | 2.76 | -1.78 | 0.10 |
| cut3r_n2/mono_depth.unidepth_v2 / night | 451 | 100% | 14% | 25% | 40% | 58% | 3.01 | +0.09 | 0.14 |
| cut3r_n2/mono_depth.unidepth_v2 / rain | 1186 | 100% | 9% | 19% | 34% | 52% | 3.73 | -3.21 | 0.17 |
| cut3r_n4/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 10% | 23% | 40% | 60% | 2.81 | -1.91 | 0.11 |
| cut3r_n4/mono_depth.unidepth_v2 / night | 451 | 100% | 13% | 26% | 39% | 61% | 2.90 | +0.11 | 0.14 |
| cut3r_n4/mono_depth.unidepth_v2 / rain | 1186 | 100% | 7% | 18% | 33% | 49% | 4.05 | -3.74 | 0.17 |
| cut3r_n8/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 9% | 23% | 40% | 59% | 2.86 | -2.01 | 0.10 |
| cut3r_n8/mono_depth.unidepth_v2 / night | 451 | 100% | 15% | 29% | 43% | 61% | 2.66 | +0.00 | 0.14 |
| cut3r_n8/mono_depth.unidepth_v2 / rain | 1186 | 100% | 7% | 18% | 32% | 49% | 4.12 | -3.92 | 0.16 |
| cut3r_s2/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 10% | 23% | 40% | 60% | 2.86 | -2.02 | 0.11 |
| cut3r_s2/mono_depth.unidepth_v2 / night | 451 | 100% | 15% | 29% | 44% | 62% | 2.52 | -0.17 | 0.13 |
| cut3r_s2/mono_depth.unidepth_v2 / rain | 1186 | 100% | 8% | 19% | 33% | 51% | 3.96 | -3.83 | 0.16 |
| cut3r_s4/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 10% | 23% | 41% | 60% | 2.82 | -2.00 | 0.11 |
| cut3r_s4/mono_depth.unidepth_v2 / night | 451 | 100% | 15% | 29% | 41% | 60% | 2.75 | -0.09 | 0.13 |
| cut3r_s4/mono_depth.unidepth_v2 / rain | 1186 | 100% | 8% | 19% | 32% | 50% | 4.03 | -3.77 | 0.16 |
| cut3r_shuf/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 10% | 23% | 40% | 60% | 2.80 | -1.89 | 0.10 |
| cut3r_shuf/mono_depth.unidepth_v2 / night | 451 | 100% | 15% | 29% | 43% | 63% | 2.67 | -0.22 | 0.14 |
| cut3r_shuf/mono_depth.unidepth_v2 / rain | 1186 | 100% | 8% | 19% | 34% | 51% | 3.94 | -3.62 | 0.17 |

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 9% | 23% | 40% | 60% | 2.83 | -1.83 | 0.14 |
| cut3r_n1/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 14% | 25% | 38% | 57% | 3.18 | +0.32 | 0.15 |
| cut3r_n1/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 12% | 23% | 45% | 66% | 2.36 | -1.02 | 0.08 |
| cut3r_n1/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 14% | 28% | 44% | 64% | 2.46 | -0.94 | 0.11 |
| cut3r_n2/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 9% | 22% | 38% | 57% | 3.10 | -2.30 | 0.14 |
| cut3r_n2/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 14% | 25% | 40% | 58% | 3.01 | +0.09 | 0.14 |
| cut3r_n2/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 11% | 23% | 42% | 64% | 2.58 | -1.40 | 0.08 |
| cut3r_n2/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 13% | 26% | 41% | 59% | 2.65 | -1.31 | 0.11 |
| cut3r_n4/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 8% | 21% | 37% | 56% | 3.29 | -2.50 | 0.14 |
| cut3r_n4/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 13% | 26% | 39% | 61% | 2.90 | +0.11 | 0.14 |
| cut3r_n4/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 11% | 23% | 43% | 63% | 2.52 | -1.59 | 0.08 |
| cut3r_n4/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 13% | 26% | 41% | 59% | 2.77 | -1.39 | 0.11 |
| cut3r_n8/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 7% | 20% | 36% | 55% | 3.35 | -2.69 | 0.14 |
| cut3r_n8/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 15% | 29% | 43% | 61% | 2.66 | +0.00 | 0.14 |
| cut3r_n8/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 11% | 23% | 42% | 64% | 2.53 | -1.59 | 0.07 |
| cut3r_n8/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 11% | 25% | 42% | 59% | 2.78 | -1.48 | 0.12 |
| cut3r_s2/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 8% | 20% | 36% | 56% | 3.35 | -2.72 | 0.14 |
| cut3r_s2/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 15% | 29% | 44% | 62% | 2.52 | -0.17 | 0.13 |
| cut3r_s2/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 11% | 24% | 43% | 64% | 2.41 | -1.71 | 0.08 |
| cut3r_s2/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 13% | 26% | 42% | 59% | 2.78 | -1.57 | 0.12 |
| cut3r_s4/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 8% | 20% | 36% | 56% | 3.28 | -2.61 | 0.14 |
| cut3r_s4/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 15% | 29% | 41% | 60% | 2.75 | -0.09 | 0.13 |
| cut3r_s4/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 12% | 25% | 44% | 64% | 2.47 | -1.65 | 0.08 |
| cut3r_s4/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 13% | 26% | 43% | 60% | 2.66 | -1.48 | 0.12 |
| cut3r_shuf/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 8% | 21% | 37% | 56% | 3.22 | -2.42 | 0.14 |
| cut3r_shuf/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 15% | 29% | 43% | 63% | 2.67 | -0.22 | 0.14 |
| cut3r_shuf/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 11% | 24% | 43% | 63% | 2.52 | -1.56 | 0.08 |
| cut3r_shuf/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 13% | 26% | 42% | 60% | 2.71 | -1.50 | 0.11 |

## `center_extent`

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / car | 5207 | 100% | 12% | 25% | 44% | 64% | 2.44 | -1.01 | 0.12 |
| cut3r_n1/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 15% | 27% | 46% | 67% | 2.25 | +0.13 | 0.05 |
| cut3r_n2/mono_depth.unidepth_v2 / car | 5207 | 100% | 11% | 23% | 42% | 61% | 2.73 | -1.55 | 0.11 |
| cut3r_n2/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 14% | 27% | 46% | 68% | 2.27 | -0.15 | 0.05 |
| cut3r_n4/mono_depth.unidepth_v2 / car | 5207 | 100% | 11% | 23% | 41% | 59% | 2.87 | -1.79 | 0.11 |
| cut3r_n4/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 14% | 27% | 47% | 68% | 2.23 | -0.31 | 0.05 |
| cut3r_n8/mono_depth.unidepth_v2 / car | 5207 | 100% | 11% | 23% | 41% | 59% | 2.93 | -1.91 | 0.11 |
| cut3r_n8/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 14% | 28% | 47% | 69% | 2.21 | -0.39 | 0.05 |
| cut3r_s2/mono_depth.unidepth_v2 / car | 5207 | 100% | 11% | 23% | 41% | 60% | 2.86 | -2.02 | 0.11 |
| cut3r_s2/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 16% | 29% | 48% | 69% | 2.14 | -0.32 | 0.05 |
| cut3r_s4/mono_depth.unidepth_v2 / car | 5207 | 100% | 11% | 23% | 41% | 60% | 2.82 | -1.96 | 0.11 |
| cut3r_s4/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 14% | 28% | 48% | 69% | 2.07 | -0.33 | 0.05 |
| cut3r_shuf/mono_depth.unidepth_v2 / car | 5207 | 100% | 12% | 24% | 42% | 61% | 2.76 | -1.77 | 0.11 |
| cut3r_shuf/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 15% | 28% | 47% | 68% | 2.22 | -0.25 | 0.05 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / car | 25% [22%, 28%] | 44% [41%, 48%] | 64% [61%, 68%] | 2.44 [2.15, 2.76] |
| cut3r_n1/mono_depth.unidepth_v2 / pedestrian | 27% [22%, 32%] | 46% [40%, 53%] | 67% [60%, 73%] | 2.25 [1.80, 2.80] |
| cut3r_n2/mono_depth.unidepth_v2 / car | 23% [20%, 27%] | 42% [39%, 45%] | 61% [58%, 64%] | 2.73 [2.39, 3.06] |
| cut3r_n2/mono_depth.unidepth_v2 / pedestrian | 27% [22%, 33%] | 46% [39%, 53%] | 68% [61%, 74%] | 2.27 [1.80, 2.82] |
| cut3r_n4/mono_depth.unidepth_v2 / car | 23% [20%, 26%] | 41% [38%, 44%] | 59% [56%, 62%] | 2.87 [2.49, 3.22] |
| cut3r_n4/mono_depth.unidepth_v2 / pedestrian | 27% [23%, 33%] | 47% [41%, 54%] | 68% [63%, 73%] | 2.23 [1.83, 2.68] |
| cut3r_n8/mono_depth.unidepth_v2 / car | 23% [20%, 26%] | 41% [38%, 44%] | 59% [56%, 62%] | 2.93 [2.54, 3.31] |
| cut3r_n8/mono_depth.unidepth_v2 / pedestrian | 28% [24%, 34%] | 47% [41%, 53%] | 69% [64%, 74%] | 2.21 [1.77, 2.59] |
| cut3r_s2/mono_depth.unidepth_v2 / car | 23% [20%, 26%] | 41% [38%, 44%] | 60% [57%, 63%] | 2.86 [2.54, 3.17] |
| cut3r_s2/mono_depth.unidepth_v2 / pedestrian | 29% [24%, 35%] | 48% [42%, 55%] | 69% [64%, 74%] | 2.14 [1.65, 2.58] |
| cut3r_s4/mono_depth.unidepth_v2 / car | 23% [20%, 26%] | 41% [38%, 44%] | 60% [57%, 64%] | 2.82 [2.47, 3.18] |
| cut3r_s4/mono_depth.unidepth_v2 / pedestrian | 28% [23%, 34%] | 48% [42%, 55%] | 69% [64%, 74%] | 2.07 [1.70, 2.56] |
| cut3r_shuf/mono_depth.unidepth_v2 / car | 24% [21%, 27%] | 42% [39%, 45%] | 61% [58%, 64%] | 2.76 [2.45, 3.12] |
| cut3r_shuf/mono_depth.unidepth_v2 / pedestrian | 28% [24%, 34%] | 47% [41%, 53%] | 68% [64%, 73%] | 2.22 [1.77, 2.62] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 23% | 58% | 95% | 99% | 0.88 | +0.76 | 0.11 |
| cut3r_n1/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 24% | 45% | 74% | 90% | 1.09 | +0.81 | 0.11 |
| cut3r_n1/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 17% | 33% | 57% | 79% | 1.66 | -0.26 | 0.09 |
| cut3r_n1/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 5% | 11% | 22% | 44% | 4.69 | -3.64 | 0.08 |
| cut3r_n2/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 21% | 53% | 94% | 100% | 0.96 | +0.84 | 0.11 |
| cut3r_n2/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 23% | 46% | 74% | 90% | 1.09 | +0.78 | 0.11 |
| cut3r_n2/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 16% | 33% | 57% | 81% | 1.63 | -0.50 | 0.09 |
| cut3r_n2/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 4% | 8% | 18% | 38% | 5.41 | -4.69 | 0.08 |
| cut3r_n4/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 21% | 56% | 95% | 100% | 0.91 | +0.81 | 0.11 |
| cut3r_n4/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 24% | 47% | 75% | 91% | 1.06 | +0.72 | 0.11 |
| cut3r_n4/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 16% | 32% | 57% | 81% | 1.69 | -0.62 | 0.09 |
| cut3r_n4/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 4% | 8% | 17% | 35% | 5.69 | -5.17 | 0.08 |
| cut3r_n8/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 20% | 53% | 95% | 100% | 0.94 | +0.84 | 0.11 |
| cut3r_n8/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 25% | 48% | 76% | 92% | 1.04 | +0.70 | 0.11 |
| cut3r_n8/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 16% | 33% | 58% | 82% | 1.64 | -0.69 | 0.09 |
| cut3r_n8/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 3% | 7% | 16% | 35% | 5.82 | -5.35 | 0.08 |
| cut3r_s2/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 22% | 55% | 95% | 100% | 0.90 | +0.80 | 0.11 |
| cut3r_s2/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 26% | 49% | 77% | 92% | 1.03 | +0.68 | 0.11 |
| cut3r_s2/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 17% | 33% | 58% | 82% | 1.60 | -0.70 | 0.09 |
| cut3r_s2/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 4% | 8% | 15% | 35% | 5.71 | -5.27 | 0.08 |
| cut3r_s4/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 19% | 56% | 94% | 99% | 0.89 | +0.82 | 0.11 |
| cut3r_s4/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 24% | 49% | 77% | 91% | 1.03 | +0.71 | 0.11 |
| cut3r_s4/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 17% | 33% | 58% | 82% | 1.60 | -0.69 | 0.09 |
| cut3r_s4/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 3% | 7% | 16% | 37% | 5.56 | -5.14 | 0.08 |
| cut3r_shuf/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 23% | 58% | 95% | 100% | 0.89 | +0.81 | 0.11 |
| cut3r_shuf/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 26% | 49% | 77% | 92% | 1.02 | +0.64 | 0.11 |
| cut3r_shuf/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 16% | 33% | 57% | 82% | 1.65 | -0.61 | 0.09 |
| cut3r_shuf/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 4% | 8% | 17% | 36% | 5.56 | -4.96 | 0.08 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 5% | 11% | 20% | 37% | 5.70 | -4.12 | 0.10 |
| cut3r_n1/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 7% | 15% | 30% | 50% | 4.11 | -2.38 | 0.12 |
| cut3r_n1/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 13% | 24% | 43% | 65% | 2.50 | -0.57 | 0.10 |
| cut3r_n1/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 16% | 32% | 55% | 76% | 1.72 | -0.03 | 0.08 |
| cut3r_n2/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 6% | 9% | 20% | 36% | 6.24 | -4.80 | 0.10 |
| cut3r_n2/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 7% | 15% | 29% | 47% | 4.44 | -3.10 | 0.11 |
| cut3r_n2/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 11% | 22% | 41% | 60% | 2.72 | -1.12 | 0.10 |
| cut3r_n2/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 15% | 31% | 52% | 73% | 1.85 | -0.35 | 0.08 |
| cut3r_n4/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 5% | 9% | 19% | 36% | 6.19 | -5.14 | 0.10 |
| cut3r_n4/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 6% | 15% | 29% | 46% | 4.53 | -3.17 | 0.11 |
| cut3r_n4/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 11% | 22% | 40% | 60% | 2.90 | -1.30 | 0.10 |
| cut3r_n4/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 15% | 31% | 52% | 72% | 1.90 | -0.50 | 0.08 |
| cut3r_n8/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 5% | 10% | 18% | 35% | 6.45 | -5.40 | 0.10 |
| cut3r_n8/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 7% | 15% | 29% | 47% | 4.51 | -3.39 | 0.11 |
| cut3r_n8/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 10% | 22% | 41% | 61% | 2.74 | -1.42 | 0.10 |
| cut3r_n8/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 15% | 31% | 52% | 72% | 1.86 | -0.61 | 0.08 |
| cut3r_s2/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 4% | 9% | 19% | 35% | 6.26 | -5.25 | 0.09 |
| cut3r_s2/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 6% | 13% | 29% | 46% | 4.57 | -3.47 | 0.11 |
| cut3r_s2/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 11% | 22% | 41% | 60% | 2.71 | -1.42 | 0.10 |
| cut3r_s2/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 16% | 32% | 52% | 73% | 1.85 | -0.62 | 0.08 |
| cut3r_s4/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 4% | 9% | 19% | 36% | 6.15 | -5.20 | 0.09 |
| cut3r_s4/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 6% | 14% | 28% | 46% | 4.41 | -3.46 | 0.11 |
| cut3r_s4/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 10% | 23% | 40% | 62% | 2.65 | -1.31 | 0.10 |
| cut3r_s4/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 16% | 31% | 53% | 73% | 1.82 | -0.61 | 0.08 |
| cut3r_shuf/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 5% | 10% | 19% | 35% | 6.23 | -5.13 | 0.09 |
| cut3r_shuf/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 8% | 16% | 30% | 49% | 4.11 | -3.16 | 0.11 |
| cut3r_shuf/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 10% | 23% | 41% | 62% | 2.69 | -1.28 | 0.10 |
| cut3r_shuf/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 16% | 32% | 53% | 73% | 1.82 | -0.52 | 0.08 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 12% | 25% | 42% | 62% | 2.60 | -1.36 | 0.13 |
| cut3r_n1/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 13% | 26% | 48% | 68% | 2.17 | -0.48 | 0.10 |
| cut3r_n1/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 16% | 28% | 51% | 72% | 1.89 | +0.10 | 0.04 |
| cut3r_n1/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 14% | 26% | 44% | 65% | 2.48 | +0.15 | 0.05 |
| cut3r_n2/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 11% | 23% | 41% | 59% | 2.87 | -1.79 | 0.13 |
| cut3r_n2/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 11% | 24% | 44% | 64% | 2.54 | -1.19 | 0.10 |
| cut3r_n2/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 16% | 28% | 49% | 72% | 2.03 | -0.16 | 0.04 |
| cut3r_n2/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 13% | 27% | 44% | 65% | 2.49 | -0.15 | 0.05 |
| cut3r_n4/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 11% | 23% | 40% | 58% | 3.01 | -2.02 | 0.13 |
| cut3r_n4/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 12% | 24% | 42% | 61% | 2.62 | -1.41 | 0.09 |
| cut3r_n4/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 15% | 28% | 49% | 72% | 2.05 | -0.32 | 0.04 |
| cut3r_n4/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 13% | 27% | 46% | 66% | 2.35 | -0.28 | 0.05 |
| cut3r_n8/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 11% | 22% | 40% | 57% | 3.06 | -2.14 | 0.13 |
| cut3r_n8/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 12% | 24% | 42% | 62% | 2.74 | -1.61 | 0.09 |
| cut3r_n8/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 14% | 29% | 49% | 73% | 2.02 | -0.39 | 0.04 |
| cut3r_n8/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 15% | 28% | 45% | 67% | 2.33 | -0.38 | 0.05 |
| cut3r_s2/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 11% | 22% | 40% | 58% | 2.99 | -2.20 | 0.13 |
| cut3r_s2/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 12% | 25% | 42% | 62% | 2.68 | -1.74 | 0.09 |
| cut3r_s2/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 15% | 30% | 50% | 72% | 1.98 | -0.39 | 0.04 |
| cut3r_s2/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 16% | 28% | 47% | 67% | 2.23 | -0.27 | 0.05 |
| cut3r_s4/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 11% | 23% | 40% | 59% | 2.92 | -2.13 | 0.13 |
| cut3r_s4/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 12% | 24% | 42% | 62% | 2.68 | -1.67 | 0.09 |
| cut3r_s4/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 14% | 30% | 51% | 72% | 1.95 | -0.35 | 0.04 |
| cut3r_s4/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 14% | 27% | 47% | 67% | 2.13 | -0.32 | 0.05 |
| cut3r_shuf/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 11% | 24% | 41% | 59% | 2.91 | -1.92 | 0.13 |
| cut3r_shuf/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 12% | 25% | 43% | 63% | 2.59 | -1.48 | 0.10 |
| cut3r_shuf/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 16% | 30% | 50% | 72% | 2.01 | -0.30 | 0.04 |
| cut3r_shuf/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 14% | 27% | 45% | 66% | 2.30 | -0.19 | 0.05 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 19% | 35% | 52% | 64% | 1.83 | -0.14 | 0.10 |
| cut3r_n1/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 12% | 25% | 47% | 66% | 2.21 | -0.32 | 0.09 |
| cut3r_n1/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 12% | 23% | 42% | 65% | 2.52 | -0.97 | 0.09 |
| cut3r_n2/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 16% | 32% | 49% | 64% | 2.12 | -0.48 | 0.09 |
| cut3r_n2/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 12% | 24% | 44% | 64% | 2.43 | -0.72 | 0.09 |
| cut3r_n2/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 11% | 22% | 41% | 62% | 2.78 | -1.53 | 0.09 |
| cut3r_n4/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 16% | 31% | 49% | 62% | 2.08 | -0.62 | 0.09 |
| cut3r_n4/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 12% | 25% | 44% | 64% | 2.42 | -0.79 | 0.09 |
| cut3r_n4/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 11% | 22% | 40% | 60% | 2.85 | -1.81 | 0.09 |
| cut3r_n8/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 15% | 30% | 48% | 62% | 2.16 | -0.71 | 0.09 |
| cut3r_n8/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 12% | 25% | 45% | 64% | 2.34 | -0.87 | 0.09 |
| cut3r_n8/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 11% | 22% | 39% | 60% | 2.90 | -1.94 | 0.09 |
| cut3r_s2/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 16% | 31% | 49% | 63% | 2.10 | -0.65 | 0.09 |
| cut3r_s2/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 14% | 26% | 45% | 64% | 2.42 | -0.89 | 0.09 |
| cut3r_s2/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 11% | 22% | 40% | 61% | 2.86 | -2.01 | 0.09 |
| cut3r_s4/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 15% | 30% | 48% | 63% | 2.15 | -0.73 | 0.09 |
| cut3r_s4/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 12% | 25% | 45% | 66% | 2.35 | -0.96 | 0.09 |
| cut3r_s4/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 11% | 22% | 40% | 61% | 2.83 | -1.89 | 0.09 |
| cut3r_shuf/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 17% | 31% | 49% | 63% | 2.10 | -0.60 | 0.09 |
| cut3r_shuf/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 12% | 26% | 45% | 64% | 2.35 | -0.76 | 0.09 |
| cut3r_shuf/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 11% | 23% | 41% | 62% | 2.78 | -1.77 | 0.09 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / none | 717 | 100% | 7% | 16% | 33% | 58% | 3.35 | -2.34 | 0.16 |
| cut3r_n1/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 12% | 23% | 42% | 63% | 2.55 | -1.24 | 0.08 |
| cut3r_n1/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 15% | 29% | 49% | 68% | 2.05 | -0.07 | 0.09 |
| cut3r_n2/mono_depth.unidepth_v2 / none | 717 | 100% | 7% | 16% | 33% | 53% | 3.60 | -2.76 | 0.16 |
| cut3r_n2/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 11% | 22% | 39% | 60% | 2.93 | -1.81 | 0.08 |
| cut3r_n2/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 14% | 28% | 48% | 67% | 2.18 | -0.36 | 0.09 |
| cut3r_n4/mono_depth.unidepth_v2 / none | 717 | 100% | 7% | 15% | 33% | 52% | 3.76 | -3.11 | 0.16 |
| cut3r_n4/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 11% | 22% | 39% | 59% | 3.02 | -2.00 | 0.08 |
| cut3r_n4/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 14% | 28% | 47% | 66% | 2.22 | -0.54 | 0.09 |
| cut3r_n8/mono_depth.unidepth_v2 / none | 717 | 100% | 6% | 15% | 31% | 52% | 3.80 | -3.33 | 0.16 |
| cut3r_n8/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 11% | 22% | 39% | 58% | 3.08 | -2.11 | 0.08 |
| cut3r_n8/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 14% | 28% | 47% | 66% | 2.17 | -0.62 | 0.09 |
| cut3r_s2/mono_depth.unidepth_v2 / none | 717 | 100% | 6% | 15% | 32% | 54% | 3.53 | -3.04 | 0.16 |
| cut3r_s2/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 11% | 22% | 39% | 59% | 2.98 | -2.15 | 0.08 |
| cut3r_s2/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 15% | 29% | 48% | 66% | 2.19 | -0.61 | 0.09 |
| cut3r_s4/mono_depth.unidepth_v2 / none | 717 | 100% | 6% | 15% | 33% | 55% | 3.57 | -2.99 | 0.16 |
| cut3r_s4/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 11% | 21% | 39% | 59% | 3.02 | -2.07 | 0.08 |
| cut3r_s4/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 14% | 29% | 48% | 67% | 2.13 | -0.64 | 0.09 |
| cut3r_shuf/mono_depth.unidepth_v2 / none | 717 | 100% | 6% | 16% | 34% | 54% | 3.57 | -3.02 | 0.16 |
| cut3r_shuf/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 11% | 23% | 40% | 59% | 2.96 | -1.92 | 0.08 |
| cut3r_shuf/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 15% | 29% | 48% | 67% | 2.16 | -0.53 | 0.09 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / day | 6589 | 100% | 13% | 26% | 46% | 66% | 2.31 | -0.84 | 0.09 |
| cut3r_n1/mono_depth.unidepth_v2 / night | 451 | 100% | 6% | 14% | 33% | 53% | 3.75 | +1.42 | 0.12 |
| cut3r_n2/mono_depth.unidepth_v2 / day | 6589 | 100% | 12% | 25% | 44% | 63% | 2.52 | -1.27 | 0.09 |
| cut3r_n2/mono_depth.unidepth_v2 / night | 451 | 100% | 6% | 14% | 31% | 55% | 3.62 | +1.21 | 0.11 |
| cut3r_n4/mono_depth.unidepth_v2 / day | 6589 | 100% | 12% | 25% | 43% | 62% | 2.59 | -1.49 | 0.08 |
| cut3r_n4/mono_depth.unidepth_v2 / night | 451 | 100% | 4% | 13% | 30% | 57% | 3.22 | +1.14 | 0.11 |
| cut3r_n8/mono_depth.unidepth_v2 / day | 6589 | 100% | 12% | 25% | 43% | 62% | 2.62 | -1.58 | 0.08 |
| cut3r_n8/mono_depth.unidepth_v2 / night | 451 | 100% | 4% | 15% | 35% | 59% | 3.01 | +0.99 | 0.11 |
| cut3r_s2/mono_depth.unidepth_v2 / day | 6589 | 100% | 13% | 25% | 43% | 62% | 2.59 | -1.64 | 0.08 |
| cut3r_s2/mono_depth.unidepth_v2 / night | 451 | 100% | 6% | 16% | 37% | 59% | 3.10 | +0.88 | 0.11 |
| cut3r_s4/mono_depth.unidepth_v2 / day | 6589 | 100% | 12% | 25% | 43% | 63% | 2.56 | -1.56 | 0.09 |
| cut3r_s4/mono_depth.unidepth_v2 / night | 451 | 100% | 6% | 15% | 35% | 58% | 3.16 | +0.95 | 0.11 |
| cut3r_shuf/mono_depth.unidepth_v2 / day | 6589 | 100% | 13% | 26% | 44% | 63% | 2.54 | -1.42 | 0.09 |
| cut3r_shuf/mono_depth.unidepth_v2 / night | 451 | 100% | 5% | 16% | 35% | 60% | 3.02 | +0.91 | 0.11 |

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 14% | 28% | 47% | 67% | 2.17 | -0.63 | 0.08 |
| cut3r_n1/mono_depth.unidepth_v2 / night | 451 | 100% | 6% | 14% | 33% | 53% | 3.75 | +1.42 | 0.12 |
| cut3r_n1/mono_depth.unidepth_v2 / rain | 1186 | 100% | 9% | 20% | 38% | 60% | 2.98 | -1.87 | 0.11 |
| cut3r_n2/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 13% | 26% | 45% | 65% | 2.39 | -1.06 | 0.08 |
| cut3r_n2/mono_depth.unidepth_v2 / night | 451 | 100% | 6% | 14% | 31% | 55% | 3.62 | +1.21 | 0.11 |
| cut3r_n2/mono_depth.unidepth_v2 / rain | 1186 | 100% | 9% | 19% | 37% | 57% | 3.18 | -2.44 | 0.10 |
| cut3r_n4/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 13% | 26% | 44% | 63% | 2.44 | -1.28 | 0.08 |
| cut3r_n4/mono_depth.unidepth_v2 / night | 451 | 100% | 4% | 13% | 30% | 57% | 3.22 | +1.14 | 0.11 |
| cut3r_n4/mono_depth.unidepth_v2 / rain | 1186 | 100% | 10% | 21% | 38% | 55% | 3.38 | -2.91 | 0.10 |
| cut3r_n8/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 13% | 26% | 44% | 64% | 2.50 | -1.35 | 0.08 |
| cut3r_n8/mono_depth.unidepth_v2 / night | 451 | 100% | 4% | 15% | 35% | 59% | 3.01 | +0.99 | 0.11 |
| cut3r_n8/mono_depth.unidepth_v2 / rain | 1186 | 100% | 10% | 20% | 38% | 54% | 3.45 | -3.13 | 0.10 |
| cut3r_s2/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 14% | 26% | 44% | 64% | 2.49 | -1.40 | 0.08 |
| cut3r_s2/mono_depth.unidepth_v2 / night | 451 | 100% | 6% | 16% | 37% | 59% | 3.10 | +0.88 | 0.11 |
| cut3r_s2/mono_depth.unidepth_v2 / rain | 1186 | 100% | 10% | 22% | 38% | 56% | 3.23 | -2.92 | 0.10 |
| cut3r_s4/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 13% | 26% | 45% | 65% | 2.42 | -1.32 | 0.08 |
| cut3r_s4/mono_depth.unidepth_v2 / night | 451 | 100% | 6% | 15% | 35% | 58% | 3.16 | +0.95 | 0.11 |
| cut3r_s4/mono_depth.unidepth_v2 / rain | 1186 | 100% | 9% | 21% | 37% | 56% | 3.35 | -2.93 | 0.10 |
| cut3r_shuf/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 13% | 27% | 45% | 64% | 2.43 | -1.21 | 0.08 |
| cut3r_shuf/mono_depth.unidepth_v2 / night | 451 | 100% | 5% | 16% | 35% | 60% | 3.02 | +0.91 | 0.11 |
| cut3r_shuf/mono_depth.unidepth_v2 / rain | 1186 | 100% | 11% | 23% | 39% | 57% | 3.29 | -2.71 | 0.10 |

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 14% | 27% | 46% | 65% | 2.33 | -1.01 | 0.10 |
| cut3r_n1/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 6% | 14% | 33% | 53% | 3.75 | +1.42 | 0.12 |
| cut3r_n1/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 13% | 23% | 45% | 68% | 2.25 | -0.54 | 0.06 |
| cut3r_n1/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 12% | 28% | 45% | 65% | 2.32 | -0.15 | 0.08 |
| cut3r_n2/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 13% | 26% | 44% | 62% | 2.55 | -1.49 | 0.10 |
| cut3r_n2/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 6% | 14% | 31% | 55% | 3.62 | +1.21 | 0.11 |
| cut3r_n2/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 11% | 23% | 43% | 66% | 2.47 | -1.02 | 0.06 |
| cut3r_n2/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 12% | 27% | 42% | 63% | 2.55 | -0.51 | 0.08 |
| cut3r_n4/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 13% | 26% | 43% | 61% | 2.66 | -1.72 | 0.10 |
| cut3r_n4/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 4% | 13% | 30% | 57% | 3.22 | +1.14 | 0.11 |
| cut3r_n4/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 11% | 22% | 43% | 65% | 2.42 | -1.30 | 0.06 |
| cut3r_n4/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 12% | 28% | 43% | 61% | 2.74 | -0.59 | 0.08 |
| cut3r_n8/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 13% | 25% | 43% | 60% | 2.76 | -1.85 | 0.10 |
| cut3r_n8/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 4% | 15% | 35% | 59% | 3.01 | +0.99 | 0.11 |
| cut3r_n8/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 11% | 23% | 43% | 66% | 2.44 | -1.33 | 0.06 |
| cut3r_n8/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 12% | 27% | 43% | 61% | 2.59 | -0.64 | 0.08 |
| cut3r_s2/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 13% | 26% | 42% | 61% | 2.70 | -1.90 | 0.10 |
| cut3r_s2/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 6% | 16% | 37% | 59% | 3.10 | +0.88 | 0.11 |
| cut3r_s2/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 11% | 23% | 44% | 66% | 2.35 | -1.38 | 0.06 |
| cut3r_s2/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 14% | 29% | 44% | 61% | 2.63 | -0.70 | 0.08 |
| cut3r_s4/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 13% | 25% | 43% | 62% | 2.68 | -1.85 | 0.10 |
| cut3r_s4/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 6% | 15% | 35% | 58% | 3.16 | +0.95 | 0.11 |
| cut3r_s4/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 11% | 24% | 44% | 66% | 2.35 | -1.24 | 0.06 |
| cut3r_s4/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 13% | 28% | 45% | 62% | 2.49 | -0.67 | 0.08 |
| cut3r_shuf/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 14% | 27% | 44% | 62% | 2.62 | -1.64 | 0.10 |
| cut3r_shuf/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 5% | 16% | 35% | 60% | 3.02 | +0.91 | 0.11 |
| cut3r_shuf/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 11% | 23% | 43% | 65% | 2.42 | -1.25 | 0.06 |
| cut3r_shuf/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 13% | 28% | 44% | 62% | 2.57 | -0.60 | 0.08 |

## `center_core`

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / car | 5207 | 100% | 10% | 22% | 44% | 65% | 2.41 | -0.07 | 0.12 |
| cut3r_n1/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 13% | 24% | 44% | 64% | 2.43 | +0.72 | 0.05 |
| cut3r_n2/mono_depth.unidepth_v2 / car | 5207 | 100% | 9% | 21% | 41% | 63% | 2.62 | -0.63 | 0.12 |
| cut3r_n2/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 13% | 24% | 44% | 64% | 2.31 | +0.48 | 0.05 |
| cut3r_n4/mono_depth.unidepth_v2 / car | 5207 | 100% | 9% | 21% | 41% | 62% | 2.70 | -0.89 | 0.12 |
| cut3r_n4/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 13% | 25% | 45% | 65% | 2.28 | +0.29 | 0.05 |
| cut3r_n8/mono_depth.unidepth_v2 / car | 5207 | 100% | 9% | 21% | 41% | 62% | 2.74 | -1.08 | 0.12 |
| cut3r_n8/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 14% | 26% | 47% | 67% | 2.24 | +0.25 | 0.05 |
| cut3r_s2/mono_depth.unidepth_v2 / car | 5207 | 100% | 10% | 21% | 41% | 63% | 2.63 | -1.13 | 0.12 |
| cut3r_s2/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 13% | 26% | 47% | 67% | 2.19 | +0.23 | 0.05 |
| cut3r_s4/mono_depth.unidepth_v2 / car | 5207 | 100% | 10% | 21% | 42% | 63% | 2.58 | -1.01 | 0.12 |
| cut3r_s4/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 13% | 25% | 46% | 67% | 2.25 | +0.29 | 0.05 |
| cut3r_shuf/mono_depth.unidepth_v2 / car | 5207 | 100% | 10% | 22% | 42% | 63% | 2.58 | -0.89 | 0.12 |
| cut3r_shuf/mono_depth.unidepth_v2 / pedestrian | 1833 | 100% | 13% | 26% | 45% | 65% | 2.30 | +0.36 | 0.05 |

95% intervals from 1000 bootstrap resamples of the 150 scenes. Objects in one scene are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / car | 22% [20%, 26%] | 44% [40%, 48%] | 65% [62%, 69%] | 2.41 [2.12, 2.64] |
| cut3r_n1/mono_depth.unidepth_v2 / pedestrian | 24% [19%, 29%] | 44% [37%, 50%] | 64% [57%, 71%] | 2.43 [1.97, 3.13] |
| cut3r_n2/mono_depth.unidepth_v2 / car | 21% [19%, 24%] | 41% [38%, 45%] | 63% [60%, 67%] | 2.62 [2.33, 2.88] |
| cut3r_n2/mono_depth.unidepth_v2 / pedestrian | 24% [20%, 30%] | 44% [38%, 51%] | 64% [57%, 71%] | 2.31 [1.89, 2.96] |
| cut3r_n4/mono_depth.unidepth_v2 / car | 21% [18%, 24%] | 41% [38%, 45%] | 62% [59%, 65%] | 2.70 [2.40, 3.03] |
| cut3r_n4/mono_depth.unidepth_v2 / pedestrian | 25% [21%, 31%] | 45% [39%, 52%] | 65% [59%, 71%] | 2.28 [1.86, 2.93] |
| cut3r_n8/mono_depth.unidepth_v2 / car | 21% [18%, 24%] | 41% [37%, 44%] | 62% [58%, 65%] | 2.74 [2.45, 3.07] |
| cut3r_n8/mono_depth.unidepth_v2 / pedestrian | 26% [21%, 31%] | 47% [41%, 54%] | 67% [61%, 72%] | 2.24 [1.81, 2.75] |
| cut3r_s2/mono_depth.unidepth_v2 / car | 21% [18%, 24%] | 41% [38%, 45%] | 63% [59%, 66%] | 2.63 [2.36, 2.91] |
| cut3r_s2/mono_depth.unidepth_v2 / pedestrian | 26% [21%, 31%] | 47% [41%, 54%] | 67% [60%, 73%] | 2.19 [1.77, 2.67] |
| cut3r_s4/mono_depth.unidepth_v2 / car | 21% [19%, 25%] | 42% [39%, 46%] | 63% [59%, 66%] | 2.58 [2.31, 2.88] |
| cut3r_s4/mono_depth.unidepth_v2 / pedestrian | 25% [21%, 31%] | 46% [40%, 52%] | 67% [61%, 73%] | 2.25 [1.89, 2.74] |
| cut3r_shuf/mono_depth.unidepth_v2 / car | 22% [19%, 25%] | 42% [39%, 46%] | 63% [60%, 66%] | 2.58 [2.31, 2.87] |
| cut3r_shuf/mono_depth.unidepth_v2 / pedestrian | 26% [21%, 31%] | 45% [39%, 52%] | 65% [59%, 71%] | 2.30 [1.87, 2.90] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 13% | 39% | 81% | 98% | 1.26 | +1.25 | 0.11 |
| cut3r_n1/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 16% | 33% | 64% | 85% | 1.49 | +1.32 | 0.12 |
| cut3r_n1/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 16% | 31% | 54% | 76% | 1.81 | +0.48 | 0.09 |
| cut3r_n1/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 6% | 13% | 27% | 48% | 4.28 | -2.26 | 0.09 |
| cut3r_n2/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 12% | 35% | 81% | 98% | 1.37 | +1.31 | 0.11 |
| cut3r_n2/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 14% | 32% | 65% | 86% | 1.44 | +1.31 | 0.11 |
| cut3r_n2/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 16% | 32% | 56% | 79% | 1.68 | +0.22 | 0.09 |
| cut3r_n2/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 4% | 11% | 22% | 43% | 4.78 | -3.49 | 0.08 |
| cut3r_n4/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 14% | 38% | 80% | 98% | 1.34 | +1.32 | 0.11 |
| cut3r_n4/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 16% | 33% | 66% | 87% | 1.42 | +1.25 | 0.11 |
| cut3r_n4/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 16% | 32% | 57% | 79% | 1.63 | +0.07 | 0.09 |
| cut3r_n4/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 4% | 10% | 21% | 41% | 5.05 | -3.99 | 0.08 |
| cut3r_n8/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 14% | 36% | 80% | 100% | 1.36 | +1.36 | 0.11 |
| cut3r_n8/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 16% | 34% | 66% | 88% | 1.40 | +1.22 | 0.11 |
| cut3r_n8/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 16% | 33% | 58% | 80% | 1.58 | -0.02 | 0.09 |
| cut3r_n8/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 4% | 9% | 20% | 40% | 5.19 | -4.23 | 0.08 |
| cut3r_s2/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 14% | 39% | 79% | 99% | 1.34 | +1.33 | 0.11 |
| cut3r_s2/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 17% | 34% | 67% | 88% | 1.38 | +1.18 | 0.11 |
| cut3r_s2/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 17% | 34% | 59% | 80% | 1.56 | -0.05 | 0.09 |
| cut3r_s2/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 4% | 10% | 20% | 41% | 5.00 | -4.10 | 0.08 |
| cut3r_s4/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 14% | 37% | 80% | 98% | 1.31 | +1.29 | 0.11 |
| cut3r_s4/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 17% | 35% | 68% | 88% | 1.42 | +1.22 | 0.11 |
| cut3r_s4/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 17% | 34% | 58% | 80% | 1.62 | +0.00 | 0.09 |
| cut3r_s4/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 4% | 10% | 21% | 42% | 4.91 | -4.00 | 0.08 |
| cut3r_shuf/mono_depth.unidepth_v2 / 0–10 | 242 | 100% | 14% | 40% | 83% | 100% | 1.26 | +1.23 | 0.11 |
| cut3r_shuf/mono_depth.unidepth_v2 / 10–20 | 1433 | 100% | 16% | 35% | 67% | 89% | 1.37 | +1.14 | 0.11 |
| cut3r_shuf/mono_depth.unidepth_v2 / 20–30 | 1964 | 100% | 16% | 33% | 58% | 80% | 1.60 | +0.02 | 0.09 |
| cut3r_shuf/mono_depth.unidepth_v2 / 30–50 | 3401 | 100% | 5% | 10% | 21% | 41% | 4.99 | -3.83 | 0.08 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 6% | 12% | 24% | 42% | 5.15 | -2.44 | 0.11 |
| cut3r_n1/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 6% | 16% | 31% | 52% | 3.71 | -0.99 | 0.12 |
| cut3r_n1/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 12% | 23% | 41% | 63% | 2.59 | +0.25 | 0.11 |
| cut3r_n1/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 13% | 27% | 53% | 74% | 1.88 | +0.54 | 0.08 |
| cut3r_n2/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 4% | 11% | 22% | 41% | 5.50 | -3.25 | 0.10 |
| cut3r_n2/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 6% | 15% | 28% | 49% | 4.04 | -1.64 | 0.12 |
| cut3r_n2/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 10% | 22% | 39% | 62% | 2.79 | -0.25 | 0.10 |
| cut3r_n2/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 12% | 27% | 51% | 73% | 1.93 | +0.27 | 0.08 |
| cut3r_n4/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 4% | 11% | 22% | 40% | 5.51 | -3.48 | 0.10 |
| cut3r_n4/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 6% | 15% | 29% | 48% | 4.21 | -1.80 | 0.11 |
| cut3r_n4/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 10% | 21% | 39% | 61% | 2.88 | -0.50 | 0.10 |
| cut3r_n4/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 13% | 26% | 51% | 72% | 1.93 | +0.08 | 0.08 |
| cut3r_n8/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 5% | 10% | 21% | 40% | 5.63 | -3.76 | 0.10 |
| cut3r_n8/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 6% | 14% | 28% | 48% | 4.23 | -2.11 | 0.11 |
| cut3r_n8/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 10% | 20% | 39% | 62% | 2.80 | -0.57 | 0.10 |
| cut3r_n8/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 13% | 27% | 52% | 72% | 1.90 | -0.02 | 0.08 |
| cut3r_s2/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 6% | 10% | 23% | 39% | 5.42 | -3.68 | 0.10 |
| cut3r_s2/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 5% | 14% | 30% | 49% | 4.14 | -2.16 | 0.11 |
| cut3r_s2/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 11% | 20% | 39% | 62% | 2.69 | -0.57 | 0.10 |
| cut3r_s2/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 13% | 28% | 51% | 74% | 1.93 | -0.04 | 0.08 |
| cut3r_s4/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 6% | 11% | 23% | 40% | 5.51 | -3.65 | 0.10 |
| cut3r_s4/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 6% | 14% | 29% | 49% | 4.09 | -2.12 | 0.12 |
| cut3r_s4/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 10% | 20% | 40% | 63% | 2.59 | -0.52 | 0.10 |
| cut3r_s4/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 13% | 28% | 52% | 74% | 1.89 | -0.01 | 0.08 |
| cut3r_shuf/mono_depth.unidepth_v2 / 0–40% | 1107 | 100% | 6% | 10% | 22% | 39% | 5.43 | -3.49 | 0.10 |
| cut3r_shuf/mono_depth.unidepth_v2 / 40–60% | 802 | 100% | 6% | 15% | 30% | 49% | 4.07 | -1.80 | 0.12 |
| cut3r_shuf/mono_depth.unidepth_v2 / 60–80% | 1039 | 100% | 11% | 22% | 39% | 62% | 2.67 | -0.39 | 0.10 |
| cut3r_shuf/mono_depth.unidepth_v2 / 80–100% | 4092 | 100% | 13% | 28% | 52% | 73% | 1.89 | +0.07 | 0.08 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 10% | 22% | 44% | 65% | 2.45 | -0.28 | 0.14 |
| cut3r_n1/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 10% | 23% | 45% | 67% | 2.33 | +0.24 | 0.10 |
| cut3r_n1/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 14% | 25% | 46% | 66% | 2.22 | +0.80 | 0.05 |
| cut3r_n1/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 13% | 24% | 43% | 63% | 2.58 | +0.69 | 0.05 |
| cut3r_n2/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 9% | 21% | 41% | 62% | 2.69 | -0.75 | 0.14 |
| cut3r_n2/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 9% | 22% | 42% | 65% | 2.54 | -0.45 | 0.10 |
| cut3r_n2/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 14% | 26% | 47% | 67% | 2.10 | +0.47 | 0.04 |
| cut3r_n2/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 12% | 24% | 42% | 63% | 2.54 | +0.48 | 0.05 |
| cut3r_n4/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 9% | 20% | 41% | 61% | 2.71 | -1.03 | 0.14 |
| cut3r_n4/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 10% | 21% | 41% | 63% | 2.65 | -0.71 | 0.10 |
| cut3r_n4/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 12% | 27% | 49% | 68% | 2.08 | +0.34 | 0.04 |
| cut3r_n4/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 13% | 25% | 44% | 64% | 2.49 | +0.24 | 0.05 |
| cut3r_n8/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 9% | 20% | 40% | 61% | 2.79 | -1.18 | 0.14 |
| cut3r_n8/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 9% | 22% | 41% | 63% | 2.63 | -0.93 | 0.10 |
| cut3r_n8/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 13% | 27% | 51% | 70% | 1.90 | +0.31 | 0.04 |
| cut3r_n8/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 14% | 25% | 44% | 65% | 2.49 | +0.20 | 0.05 |
| cut3r_s2/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 10% | 21% | 41% | 62% | 2.63 | -1.19 | 0.14 |
| cut3r_s2/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 9% | 22% | 41% | 64% | 2.62 | -0.98 | 0.10 |
| cut3r_s2/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 14% | 28% | 51% | 70% | 1.93 | +0.21 | 0.04 |
| cut3r_s2/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 13% | 25% | 45% | 65% | 2.34 | +0.24 | 0.05 |
| cut3r_s4/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 10% | 21% | 42% | 62% | 2.60 | -1.08 | 0.14 |
| cut3r_s4/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 10% | 22% | 42% | 64% | 2.54 | -0.92 | 0.10 |
| cut3r_s4/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 13% | 28% | 49% | 70% | 2.05 | +0.32 | 0.04 |
| cut3r_s4/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 13% | 24% | 44% | 66% | 2.38 | +0.27 | 0.05 |
| cut3r_shuf/mono_depth.unidepth_v2 / car, static | 3162 | 100% | 10% | 21% | 42% | 62% | 2.60 | -0.93 | 0.14 |
| cut3r_shuf/mono_depth.unidepth_v2 / car, moving | 2032 | 100% | 10% | 23% | 42% | 65% | 2.51 | -0.77 | 0.10 |
| cut3r_shuf/mono_depth.unidepth_v2 / pedestrian, static | 679 | 100% | 12% | 27% | 49% | 69% | 2.05 | +0.46 | 0.04 |
| cut3r_shuf/mono_depth.unidepth_v2 / pedestrian, moving | 1153 | 100% | 13% | 25% | 43% | 63% | 2.50 | +0.32 | 0.05 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 15% | 29% | 51% | 64% | 1.89 | +0.36 | 0.10 |
| cut3r_n1/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 11% | 22% | 44% | 65% | 2.43 | +0.36 | 0.09 |
| cut3r_n1/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 10% | 21% | 42% | 66% | 2.49 | -0.02 | 0.09 |
| cut3r_n2/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 12% | 28% | 50% | 64% | 2.03 | +0.12 | 0.10 |
| cut3r_n2/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 9% | 22% | 42% | 63% | 2.59 | +0.10 | 0.09 |
| cut3r_n2/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 9% | 21% | 40% | 63% | 2.67 | -0.56 | 0.09 |
| cut3r_n4/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 14% | 29% | 50% | 64% | 2.00 | +0.02 | 0.10 |
| cut3r_n4/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 10% | 20% | 43% | 63% | 2.65 | -0.04 | 0.09 |
| cut3r_n4/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 9% | 21% | 40% | 62% | 2.70 | -0.88 | 0.09 |
| cut3r_n8/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 14% | 29% | 50% | 63% | 1.99 | -0.10 | 0.10 |
| cut3r_n8/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 11% | 22% | 42% | 64% | 2.59 | -0.17 | 0.09 |
| cut3r_n8/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 9% | 20% | 40% | 63% | 2.73 | -1.06 | 0.09 |
| cut3r_s2/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 14% | 29% | 50% | 62% | 1.95 | -0.01 | 0.10 |
| cut3r_s2/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 11% | 23% | 43% | 64% | 2.44 | -0.16 | 0.09 |
| cut3r_s2/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 9% | 20% | 40% | 64% | 2.65 | -1.10 | 0.09 |
| cut3r_s4/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 14% | 29% | 50% | 62% | 1.95 | -0.06 | 0.10 |
| cut3r_s4/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 10% | 22% | 44% | 65% | 2.40 | -0.21 | 0.09 |
| cut3r_s4/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 10% | 21% | 41% | 64% | 2.61 | -0.95 | 0.09 |
| cut3r_shuf/mono_depth.unidepth_v2 / under 0.5 m/s | 1151 | 100% | 13% | 29% | 50% | 63% | 2.04 | -0.08 | 0.10 |
| cut3r_shuf/mono_depth.unidepth_v2 / 0.5–5 m/s | 1822 | 100% | 11% | 23% | 43% | 63% | 2.50 | -0.07 | 0.09 |
| cut3r_shuf/mono_depth.unidepth_v2 / 5 m/s and more | 4067 | 100% | 10% | 21% | 41% | 64% | 2.63 | -0.85 | 0.09 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / none | 717 | 100% | 5% | 15% | 34% | 60% | 3.12 | -1.26 | 0.17 |
| cut3r_n1/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 11% | 22% | 43% | 64% | 2.50 | -0.24 | 0.08 |
| cut3r_n1/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 12% | 25% | 47% | 67% | 2.17 | +0.58 | 0.10 |
| cut3r_n2/mono_depth.unidepth_v2 / none | 717 | 100% | 4% | 14% | 34% | 57% | 3.28 | -1.70 | 0.16 |
| cut3r_n2/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 10% | 22% | 40% | 62% | 2.71 | -0.80 | 0.08 |
| cut3r_n2/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 11% | 24% | 45% | 66% | 2.32 | +0.30 | 0.10 |
| cut3r_n4/mono_depth.unidepth_v2 / none | 717 | 100% | 5% | 15% | 33% | 56% | 3.43 | -1.95 | 0.16 |
| cut3r_n4/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 10% | 21% | 40% | 61% | 2.82 | -1.11 | 0.08 |
| cut3r_n4/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 12% | 24% | 46% | 66% | 2.28 | +0.14 | 0.09 |
| cut3r_n8/mono_depth.unidepth_v2 / none | 717 | 100% | 5% | 14% | 32% | 56% | 3.45 | -2.18 | 0.16 |
| cut3r_n8/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 10% | 21% | 40% | 60% | 2.87 | -1.23 | 0.08 |
| cut3r_n8/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 12% | 24% | 46% | 66% | 2.24 | +0.05 | 0.09 |
| cut3r_s2/mono_depth.unidepth_v2 / none | 717 | 100% | 6% | 15% | 34% | 58% | 3.23 | -2.04 | 0.16 |
| cut3r_s2/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 10% | 22% | 40% | 61% | 2.77 | -1.23 | 0.08 |
| cut3r_s2/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 12% | 25% | 46% | 67% | 2.21 | +0.02 | 0.09 |
| cut3r_s4/mono_depth.unidepth_v2 / none | 717 | 100% | 6% | 15% | 35% | 58% | 3.15 | -2.03 | 0.16 |
| cut3r_s4/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 10% | 21% | 40% | 61% | 2.72 | -1.18 | 0.08 |
| cut3r_s4/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 12% | 25% | 47% | 67% | 2.21 | +0.03 | 0.09 |
| cut3r_shuf/mono_depth.unidepth_v2 / none | 717 | 100% | 6% | 15% | 34% | 57% | 3.24 | -1.93 | 0.16 |
| cut3r_shuf/mono_depth.unidepth_v2 / up to 2% | 2801 | 100% | 11% | 22% | 41% | 62% | 2.73 | -1.03 | 0.08 |
| cut3r_shuf/mono_depth.unidepth_v2 / over 2% | 3522 | 100% | 11% | 25% | 46% | 67% | 2.23 | +0.13 | 0.09 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / day | 6589 | 100% | 12% | 24% | 45% | 66% | 2.30 | +0.08 | 0.09 |
| cut3r_n1/mono_depth.unidepth_v2 / night | 451 | 100% | 4% | 8% | 24% | 44% | 5.02 | +2.44 | 0.13 |
| cut3r_n2/mono_depth.unidepth_v2 / day | 6589 | 100% | 10% | 23% | 44% | 65% | 2.44 | -0.42 | 0.09 |
| cut3r_n2/mono_depth.unidepth_v2 / night | 451 | 100% | 3% | 7% | 22% | 47% | 4.41 | +2.08 | 0.12 |
| cut3r_n4/mono_depth.unidepth_v2 / day | 6589 | 100% | 11% | 23% | 44% | 64% | 2.49 | -0.63 | 0.09 |
| cut3r_n4/mono_depth.unidepth_v2 / night | 451 | 100% | 2% | 7% | 22% | 48% | 4.23 | +1.90 | 0.12 |
| cut3r_n8/mono_depth.unidepth_v2 / day | 6589 | 100% | 11% | 23% | 44% | 64% | 2.52 | -0.77 | 0.09 |
| cut3r_n8/mono_depth.unidepth_v2 / night | 451 | 100% | 4% | 7% | 23% | 50% | 4.00 | +1.87 | 0.12 |
| cut3r_s2/mono_depth.unidepth_v2 / day | 6589 | 100% | 11% | 23% | 44% | 64% | 2.44 | -0.78 | 0.09 |
| cut3r_s2/mono_depth.unidepth_v2 / night | 451 | 100% | 4% | 10% | 27% | 53% | 3.63 | +1.70 | 0.12 |
| cut3r_s4/mono_depth.unidepth_v2 / day | 6589 | 100% | 11% | 23% | 44% | 65% | 2.43 | -0.71 | 0.09 |
| cut3r_s4/mono_depth.unidepth_v2 / night | 451 | 100% | 3% | 9% | 26% | 51% | 3.85 | +1.69 | 0.12 |
| cut3r_shuf/mono_depth.unidepth_v2 / day | 6589 | 100% | 11% | 24% | 44% | 64% | 2.42 | -0.60 | 0.09 |
| cut3r_shuf/mono_depth.unidepth_v2 / night | 451 | 100% | 3% | 10% | 24% | 50% | 3.97 | +1.67 | 0.12 |

| run / condition (night takes precedence over rain) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 12% | 25% | 47% | 67% | 2.18 | +0.16 | 0.09 |
| cut3r_n1/mono_depth.unidepth_v2 / night | 451 | 100% | 4% | 8% | 24% | 44% | 5.02 | +2.44 | 0.13 |
| cut3r_n1/mono_depth.unidepth_v2 / rain | 1186 | 100% | 8% | 18% | 38% | 62% | 2.76 | -0.48 | 0.11 |
| cut3r_n2/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 11% | 24% | 45% | 66% | 2.33 | -0.28 | 0.09 |
| cut3r_n2/mono_depth.unidepth_v2 / night | 451 | 100% | 3% | 7% | 22% | 47% | 4.41 | +2.08 | 0.12 |
| cut3r_n2/mono_depth.unidepth_v2 / rain | 1186 | 100% | 8% | 18% | 36% | 60% | 2.85 | -1.24 | 0.11 |
| cut3r_n4/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 11% | 24% | 45% | 65% | 2.38 | -0.46 | 0.09 |
| cut3r_n4/mono_depth.unidepth_v2 / night | 451 | 100% | 2% | 7% | 22% | 48% | 4.23 | +1.90 | 0.12 |
| cut3r_n4/mono_depth.unidepth_v2 / rain | 1186 | 100% | 8% | 19% | 37% | 59% | 2.93 | -1.79 | 0.11 |
| cut3r_n8/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 11% | 24% | 45% | 65% | 2.42 | -0.59 | 0.08 |
| cut3r_n8/mono_depth.unidepth_v2 / night | 451 | 100% | 4% | 7% | 23% | 50% | 4.00 | +1.87 | 0.12 |
| cut3r_n8/mono_depth.unidepth_v2 / rain | 1186 | 100% | 8% | 18% | 37% | 60% | 3.01 | -1.90 | 0.10 |
| cut3r_s2/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 12% | 24% | 45% | 65% | 2.35 | -0.60 | 0.08 |
| cut3r_s2/mono_depth.unidepth_v2 / night | 451 | 100% | 4% | 10% | 27% | 53% | 3.63 | +1.70 | 0.12 |
| cut3r_s2/mono_depth.unidepth_v2 / rain | 1186 | 100% | 9% | 19% | 38% | 62% | 2.77 | -1.87 | 0.10 |
| cut3r_s4/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 12% | 24% | 45% | 66% | 2.32 | -0.53 | 0.08 |
| cut3r_s4/mono_depth.unidepth_v2 / night | 451 | 100% | 3% | 9% | 26% | 51% | 3.85 | +1.69 | 0.12 |
| cut3r_s4/mono_depth.unidepth_v2 / rain | 1186 | 100% | 9% | 19% | 39% | 60% | 2.82 | -1.81 | 0.11 |
| cut3r_shuf/mono_depth.unidepth_v2 / day_clear | 5403 | 100% | 12% | 25% | 46% | 65% | 2.32 | -0.42 | 0.08 |
| cut3r_shuf/mono_depth.unidepth_v2 / night | 451 | 100% | 3% | 10% | 24% | 50% | 3.97 | +1.67 | 0.12 |
| cut3r_shuf/mono_depth.unidepth_v2 / rain | 1186 | 100% | 9% | 19% | 38% | 62% | 2.74 | -1.48 | 0.11 |

| run / location | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| cut3r_n1/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 12% | 25% | 47% | 67% | 2.21 | -0.01 | 0.11 |
| cut3r_n1/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 4% | 8% | 24% | 44% | 5.02 | +2.44 | 0.13 |
| cut3r_n1/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 11% | 22% | 43% | 68% | 2.40 | +0.16 | 0.07 |
| cut3r_n1/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 12% | 24% | 44% | 64% | 2.48 | +0.34 | 0.08 |
| cut3r_n2/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 11% | 24% | 45% | 64% | 2.36 | -0.53 | 0.10 |
| cut3r_n2/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 3% | 7% | 22% | 47% | 4.41 | +2.08 | 0.12 |
| cut3r_n2/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 10% | 20% | 42% | 66% | 2.55 | -0.33 | 0.06 |
| cut3r_n2/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 10% | 23% | 41% | 63% | 2.68 | -0.11 | 0.08 |
| cut3r_n4/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 11% | 24% | 45% | 64% | 2.41 | -0.77 | 0.10 |
| cut3r_n4/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 2% | 7% | 22% | 48% | 4.23 | +1.90 | 0.12 |
| cut3r_n4/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 9% | 21% | 43% | 65% | 2.48 | -0.61 | 0.06 |
| cut3r_n4/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 11% | 22% | 40% | 61% | 2.81 | -0.12 | 0.08 |
| cut3r_n8/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 11% | 24% | 44% | 64% | 2.48 | -0.95 | 0.10 |
| cut3r_n8/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 4% | 7% | 23% | 50% | 4.00 | +1.87 | 0.12 |
| cut3r_n8/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 10% | 21% | 44% | 66% | 2.45 | -0.63 | 0.06 |
| cut3r_n8/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 11% | 24% | 40% | 61% | 2.77 | -0.18 | 0.08 |
| cut3r_s2/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 11% | 24% | 44% | 64% | 2.43 | -0.98 | 0.10 |
| cut3r_s2/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 4% | 10% | 27% | 53% | 3.63 | +1.70 | 0.12 |
| cut3r_s2/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 10% | 22% | 44% | 67% | 2.35 | -0.63 | 0.06 |
| cut3r_s2/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 12% | 24% | 41% | 61% | 2.63 | -0.17 | 0.08 |
| cut3r_s4/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 11% | 24% | 45% | 64% | 2.41 | -0.91 | 0.10 |
| cut3r_s4/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 3% | 9% | 26% | 51% | 3.85 | +1.69 | 0.12 |
| cut3r_s4/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 11% | 22% | 44% | 67% | 2.38 | -0.51 | 0.06 |
| cut3r_s4/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 11% | 24% | 42% | 62% | 2.59 | -0.14 | 0.08 |
| cut3r_shuf/mono_depth.unidepth_v2 / boston-seaport | 4093 | 100% | 11% | 24% | 45% | 65% | 2.38 | -0.73 | 0.10 |
| cut3r_shuf/mono_depth.unidepth_v2 / singapore-hollandvillage | 451 | 100% | 3% | 10% | 24% | 50% | 3.97 | +1.67 | 0.12 |
| cut3r_shuf/mono_depth.unidepth_v2 / singapore-onenorth | 1564 | 100% | 10% | 21% | 43% | 66% | 2.39 | -0.47 | 0.06 |
| cut3r_shuf/mono_depth.unidepth_v2 / singapore-queenstown | 932 | 100% | 12% | 24% | 42% | 61% | 2.66 | -0.17 | 0.08 |

