Scale tier: **LiDAR-free**; ego-pose metadata: **odometry upper bound**. Baseline is chronological n8.

# Localization per frame variant (`center_prior`, rows `s12_val_a034d83617a3_cut3r_mono_depth_focal`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus cut3r_n8/mono_depth_focal on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | cut3r_n8/mono_depth_focal | 5207 | 33 [29, 36] | 3.89 [3.44, 4.32] |  |  |
| car / all | cut3r_n1/mono_depth_focal | 5207 | 36 [33, 39] | 3.31 [2.93, 3.65] | +3 [+2, +4] | -0.58 [-0.77, -0.40] |
| car / all | cut3r_n2/mono_depth_focal | 5207 | 34 [31, 37] | 3.60 [3.20, 4.01] | +1 [+0, +2] | -0.29 [-0.42, -0.14] |
| car / all | cut3r_n4/mono_depth_focal | 5207 | 33 [30, 37] | 3.77 [3.34, 4.24] | +1 [+0, +1] | -0.12 [-0.20, -0.03] |
| car / all | cut3r_s2/mono_depth_focal | 5207 | 33 [29, 36] | 3.89 [3.41, 4.38] | +0 [-0, +1] | +0.01 [-0.10, +0.09] |
| car / all | cut3r_s4/mono_depth_focal | 5207 | 33 [30, 37] | 3.83 [3.41, 4.27] | +0 [-0, +1] | -0.06 [-0.14, +0.05] |
| car / all | cut3r_shuf/mono_depth_focal | 5207 | 33 [30, 37] | 3.68 [3.32, 4.11] | +1 [+0, +1] | -0.21 [-0.30, -0.09] |
| car / moving | cut3r_n8/mono_depth_focal | 2032 | 34 [30, 39] | 3.54 [3.04, 4.11] |  |  |
| car / moving | cut3r_n1/mono_depth_focal | 2032 | 38 [34, 43] | 2.98 [2.52, 3.48] | +4 [+2, +7] | -0.56 [-0.83, -0.28] |
| car / moving | cut3r_n2/mono_depth_focal | 2032 | 36 [32, 41] | 3.27 [2.81, 3.86] | +2 [+1, +4] | -0.27 [-0.51, -0.04] |
| car / moving | cut3r_n4/mono_depth_focal | 2032 | 36 [31, 40] | 3.43 [3.01, 4.00] | +1 [+1, +2] | -0.11 [-0.23, +0.04] |
| car / moving | cut3r_s2/mono_depth_focal | 2032 | 34 [30, 39] | 3.68 [3.11, 4.32] | +0 [-1, +1] | +0.14 [+0.00, +0.29] |
| car / moving | cut3r_s4/mono_depth_focal | 2032 | 34 [30, 39] | 3.66 [3.16, 4.16] | +0 [-1, +1] | +0.12 [-0.02, +0.25] |
| car / moving | cut3r_shuf/mono_depth_focal | 2032 | 35 [30, 40] | 3.51 [3.04, 4.02] | +1 [-0, +2] | -0.04 [-0.22, +0.10] |
| car / static | cut3r_n8/mono_depth_focal | 3162 | 32 [27, 36] | 4.07 [3.44, 4.64] |  |  |
| car / static | cut3r_n1/mono_depth_focal | 3162 | 34 [29, 39] | 3.48 [3.00, 3.98] | +2 [+1, +4] | -0.59 [-0.80, -0.40] |
| car / static | cut3r_n2/mono_depth_focal | 3162 | 33 [28, 37] | 3.80 [3.26, 4.33] | +1 [-1, +2] | -0.26 [-0.44, -0.13] |
| car / static | cut3r_n4/mono_depth_focal | 3162 | 32 [28, 36] | 3.93 [3.39, 4.61] | +0 [-1, +1] | -0.13 [-0.22, +0.03] |
| car / static | cut3r_s2/mono_depth_focal | 3162 | 32 [27, 37] | 3.97 [3.36, 4.61] | +0 [-0, +1] | -0.10 [-0.23, +0.04] |
| car / static | cut3r_s4/mono_depth_focal | 3162 | 32 [28, 37] | 3.92 [3.30, 4.54] | +1 [-1, +2] | -0.15 [-0.28, +0.01] |
| car / static | cut3r_shuf/mono_depth_focal | 3162 | 32 [28, 37] | 3.81 [3.28, 4.35] | +1 [-0, +2] | -0.26 [-0.37, -0.15] |
| car / range 0–20 m | cut3r_n8/mono_depth_focal | 1133 | 81 [75, 87] | 1.03 [0.92, 1.13] |  |  |
| car / range 0–20 m | cut3r_n1/mono_depth_focal | 1133 | 80 [74, 86] | 1.06 [0.96, 1.16] | -1 [-4, +0] | +0.04 [-0.04, +0.08] |
| car / range 0–20 m | cut3r_n2/mono_depth_focal | 1133 | 79 [73, 86] | 1.02 [0.93, 1.15] | -2 [-4, -0] | -0.01 [-0.06, +0.05] |
| car / range 0–20 m | cut3r_n4/mono_depth_focal | 1133 | 81 [74, 87] | 1.04 [0.96, 1.14] | -1 [-2, +0] | +0.01 [-0.02, +0.06] |
| car / range 0–20 m | cut3r_s2/mono_depth_focal | 1133 | 83 [77, 88] | 1.03 [0.92, 1.12] | +1 [+0, +2] | +0.00 [-0.03, +0.02] |
| car / range 0–20 m | cut3r_s4/mono_depth_focal | 1133 | 82 [76, 88] | 1.02 [0.91, 1.11] | +1 [-0, +3] | -0.00 [-0.05, +0.02] |
| car / range 0–20 m | cut3r_shuf/mono_depth_focal | 1133 | 81 [74, 87] | 1.05 [0.95, 1.15] | -1 [-2, +1] | +0.02 [-0.00, +0.06] |
| car / range 20–50 m | cut3r_n8/mono_depth_focal | 4074 | 19 [16, 22] | 5.28 [4.92, 5.71] |  |  |
| car / range 20–50 m | cut3r_n1/mono_depth_focal | 4074 | 23 [21, 26] | 4.39 [4.00, 4.77] | +4 [+3, +6] | -0.89 [-1.09, -0.69] |
| car / range 20–50 m | cut3r_n2/mono_depth_focal | 4074 | 21 [19, 24] | 4.84 [4.45, 5.24] | +2 [+1, +4] | -0.43 [-0.62, -0.29] |
| car / range 20–50 m | cut3r_n4/mono_depth_focal | 4074 | 20 [17, 23] | 5.13 [4.74, 5.55] | +1 [+0, +2] | -0.15 [-0.27, -0.06] |
| car / range 20–50 m | cut3r_s2/mono_depth_focal | 4074 | 19 [16, 22] | 5.30 [4.89, 5.77] | -0 [-1, +1] | +0.03 [-0.06, +0.15] |
| car / range 20–50 m | cut3r_s4/mono_depth_focal | 4074 | 19 [16, 22] | 5.24 [4.80, 5.68] | +0 [-1, +1] | -0.04 [-0.19, +0.07] |
| car / range 20–50 m | cut3r_shuf/mono_depth_focal | 4074 | 20 [17, 23] | 5.09 [4.68, 5.41] | +1 [+0, +2] | -0.19 [-0.35, -0.10] |
| car / ego under 0.5 m/s | cut3r_n8/mono_depth_focal | 894 | 39 [30, 48] | 3.31 [2.15, 4.52] |  |  |
| car / ego under 0.5 m/s | cut3r_n1/mono_depth_focal | 894 | 39 [30, 49] | 3.22 [2.05, 4.38] | +0 [-1, +2] | -0.09 [-0.56, +0.35] |
| car / ego under 0.5 m/s | cut3r_n2/mono_depth_focal | 894 | 39 [29, 48] | 3.24 [2.23, 4.47] | -0 [-2, +1] | -0.06 [-0.31, +0.34] |
| car / ego under 0.5 m/s | cut3r_n4/mono_depth_focal | 894 | 39 [30, 49] | 3.33 [2.15, 4.67] | +1 [-1, +2] | +0.02 [-0.25, +0.19] |
| car / ego under 0.5 m/s | cut3r_s2/mono_depth_focal | 894 | 40 [30, 50] | 3.26 [1.99, 4.47] | +1 [-0, +3] | -0.05 [-0.25, +0.09] |
| car / ego under 0.5 m/s | cut3r_s4/mono_depth_focal | 894 | 39 [29, 49] | 3.30 [2.06, 4.53] | +0 [-2, +2] | -0.00 [-0.25, +0.15] |
| car / ego under 0.5 m/s | cut3r_shuf/mono_depth_focal | 894 | 40 [30, 49] | 3.25 [2.12, 4.56] | +1 [-0, +2] | -0.06 [-0.27, +0.11] |
| car / ego 0.5–5 m/s | cut3r_n8/mono_depth_focal | 1209 | 34 [28, 40] | 3.56 [2.72, 4.36] |  |  |
| car / ego 0.5–5 m/s | cut3r_n1/mono_depth_focal | 1209 | 37 [30, 43] | 3.23 [2.47, 3.98] | +3 [+1, +5] | -0.33 [-0.59, -0.08] |
| car / ego 0.5–5 m/s | cut3r_n2/mono_depth_focal | 1209 | 35 [29, 42] | 3.47 [2.60, 4.34] | +1 [-1, +3] | -0.09 [-0.26, +0.12] |
| car / ego 0.5–5 m/s | cut3r_n4/mono_depth_focal | 1209 | 34 [28, 40] | 3.57 [2.74, 4.33] | +0 [-1, +1] | +0.01 [-0.18, +0.15] |
| car / ego 0.5–5 m/s | cut3r_s2/mono_depth_focal | 1209 | 34 [28, 40] | 3.55 [2.79, 4.39] | +0 [-1, +1] | -0.01 [-0.15, +0.18] |
| car / ego 0.5–5 m/s | cut3r_s4/mono_depth_focal | 1209 | 35 [29, 41] | 3.57 [2.83, 4.32] | +1 [-1, +2] | +0.01 [-0.24, +0.24] |
| car / ego 0.5–5 m/s | cut3r_shuf/mono_depth_focal | 1209 | 35 [29, 41] | 3.52 [2.69, 4.20] | +1 [-0, +2] | -0.04 [-0.25, +0.11] |
| car / ego 5 m/s and more | cut3r_n8/mono_depth_focal | 3104 | 30 [27, 34] | 4.15 [3.67, 4.76] |  |  |
| car / ego 5 m/s and more | cut3r_n1/mono_depth_focal | 3104 | 34 [31, 38] | 3.36 [2.93, 3.79] | +4 [+2, +6] | -0.80 [-1.08, -0.59] |
| car / ego 5 m/s and more | cut3r_n2/mono_depth_focal | 3104 | 32 [29, 36] | 3.73 [3.28, 4.16] | +2 [+0, +4] | -0.42 [-0.65, -0.25] |
| car / ego 5 m/s and more | cut3r_n4/mono_depth_focal | 3104 | 31 [27, 35] | 3.98 [3.47, 4.59] | +1 [+0, +2] | -0.17 [-0.30, -0.04] |
| car / ego 5 m/s and more | cut3r_s2/mono_depth_focal | 3104 | 30 [27, 34] | 4.22 [3.63, 4.79] | +0 [-1, +1] | +0.07 [-0.10, +0.18] |
| car / ego 5 m/s and more | cut3r_s4/mono_depth_focal | 3104 | 31 [27, 34] | 4.07 [3.58, 4.67] | +0 [-1, +1] | -0.08 [-0.24, +0.04] |
| car / ego 5 m/s and more | cut3r_shuf/mono_depth_focal | 3104 | 31 [27, 34] | 3.90 [3.46, 4.39] | +1 [-0, +2] | -0.26 [-0.41, -0.14] |
| pedestrian / all | cut3r_n8/mono_depth_focal | 1833 | 43 [37, 50] | 2.55 [1.99, 3.24] |  |  |
| pedestrian / all | cut3r_n1/mono_depth_focal | 1833 | 43 [36, 49] | 2.63 [2.07, 3.41] | -1 [-3, +2] | +0.09 [-0.13, +0.33] |
| pedestrian / all | cut3r_n2/mono_depth_focal | 1833 | 43 [36, 50] | 2.62 [1.99, 3.38] | -1 [-3, +1] | +0.07 [-0.13, +0.28] |
| pedestrian / all | cut3r_n4/mono_depth_focal | 1833 | 43 [37, 50] | 2.54 [2.00, 3.16] | -0 [-2, +1] | -0.01 [-0.14, +0.10] |
| pedestrian / all | cut3r_s2/mono_depth_focal | 1833 | 44 [37, 51] | 2.47 [1.94, 3.18] | +0 [-1, +2] | -0.08 [-0.22, +0.10] |
| pedestrian / all | cut3r_s4/mono_depth_focal | 1833 | 42 [35, 49] | 2.61 [2.05, 3.27] | -1 [-3, +1] | +0.06 [-0.12, +0.22] |
| pedestrian / all | cut3r_shuf/mono_depth_focal | 1833 | 44 [38, 50] | 2.52 [1.98, 3.14] | +0 [-1, +1] | -0.03 [-0.16, +0.08] |
| pedestrian / moving | cut3r_n8/mono_depth_focal | 1153 | 43 [36, 51] | 2.54 [1.92, 3.40] |  |  |
| pedestrian / moving | cut3r_n1/mono_depth_focal | 1153 | 42 [34, 50] | 2.81 [2.06, 3.80] | -1 [-4, +2] | +0.27 [-0.08, +0.66] |
| pedestrian / moving | cut3r_n2/mono_depth_focal | 1153 | 41 [34, 49] | 2.72 [2.03, 3.65] | -2 [-4, +1] | +0.18 [-0.06, +0.48] |
| pedestrian / moving | cut3r_n4/mono_depth_focal | 1153 | 42 [36, 50] | 2.54 [1.99, 3.33] | -1 [-3, +1] | +0.01 [-0.16, +0.16] |
| pedestrian / moving | cut3r_s2/mono_depth_focal | 1153 | 43 [36, 52] | 2.46 [1.92, 3.27] | +0 [-2, +2] | -0.08 [-0.23, +0.13] |
| pedestrian / moving | cut3r_s4/mono_depth_focal | 1153 | 42 [35, 50] | 2.59 [2.00, 3.35] | -1 [-3, +1] | +0.06 [-0.14, +0.28] |
| pedestrian / moving | cut3r_shuf/mono_depth_focal | 1153 | 43 [37, 51] | 2.48 [1.90, 3.31] | +1 [-1, +2] | -0.06 [-0.20, +0.12] |
| pedestrian / static | cut3r_n8/mono_depth_focal | 679 | 44 [36, 53] | 2.59 [1.76, 3.34] |  |  |
| pedestrian / static | cut3r_n1/mono_depth_focal | 679 | 44 [35, 53] | 2.43 [1.74, 3.25] | -0 [-3, +2] | -0.15 [-0.42, +0.22] |
| pedestrian / static | cut3r_n2/mono_depth_focal | 679 | 46 [36, 56] | 2.43 [1.68, 3.40] | +1 [-2, +4] | -0.16 [-0.42, +0.20] |
| pedestrian / static | cut3r_n4/mono_depth_focal | 679 | 45 [35, 54] | 2.54 [1.66, 3.35] | +0 [-2, +2] | -0.05 [-0.25, +0.11] |
| pedestrian / static | cut3r_s2/mono_depth_focal | 679 | 45 [35, 55] | 2.48 [1.68, 3.35] | +0 [-2, +3] | -0.10 [-0.28, +0.17] |
| pedestrian / static | cut3r_s4/mono_depth_focal | 679 | 43 [33, 53] | 2.61 [1.77, 3.37] | -2 [-5, +1] | +0.02 [-0.18, +0.31] |
| pedestrian / static | cut3r_shuf/mono_depth_focal | 679 | 44 [35, 52] | 2.56 [1.81, 3.32] | -0 [-2, +1] | -0.03 [-0.21, +0.16] |
| pedestrian / range 0–20 m | cut3r_n8/mono_depth_focal | 542 | 81 [73, 87] | 1.06 [0.93, 1.30] |  |  |
| pedestrian / range 0–20 m | cut3r_n1/mono_depth_focal | 542 | 76 [66, 83] | 1.12 [0.96, 1.36] | -6 [-9, -2] | +0.05 [-0.02, +0.16] |
| pedestrian / range 0–20 m | cut3r_n2/mono_depth_focal | 542 | 76 [67, 83] | 1.14 [1.01, 1.38] | -5 [-8, -2] | +0.08 [+0.01, +0.18] |
| pedestrian / range 0–20 m | cut3r_n4/mono_depth_focal | 542 | 77 [69, 83] | 1.09 [0.96, 1.28] | -4 [-6, -2] | +0.03 [-0.02, +0.09] |
| pedestrian / range 0–20 m | cut3r_s2/mono_depth_focal | 542 | 80 [71, 86] | 1.07 [0.94, 1.30] | -1 [-4, +1] | +0.01 [-0.04, +0.09] |
| pedestrian / range 0–20 m | cut3r_s4/mono_depth_focal | 542 | 78 [69, 84] | 1.06 [0.93, 1.29] | -3 [-6, -0] | -0.00 [-0.09, +0.10] |
| pedestrian / range 0–20 m | cut3r_shuf/mono_depth_focal | 542 | 79 [71, 85] | 1.06 [0.91, 1.24] | -2 [-4, -0] | -0.01 [-0.08, +0.05] |
| pedestrian / range 20–50 m | cut3r_n8/mono_depth_focal | 1291 | 28 [24, 32] | 3.91 [3.46, 4.43] |  |  |
| pedestrian / range 20–50 m | cut3r_n1/mono_depth_focal | 1291 | 29 [24, 33] | 3.89 [3.36, 4.87] | +1 [-2, +4] | -0.02 [-0.32, +0.55] |
| pedestrian / range 20–50 m | cut3r_n2/mono_depth_focal | 1291 | 29 [24, 33] | 3.92 [3.37, 4.73] | +1 [-1, +4] | +0.01 [-0.22, +0.44] |
| pedestrian / range 20–50 m | cut3r_n4/mono_depth_focal | 1291 | 29 [25, 33] | 3.91 [3.43, 4.56] | +1 [-1, +3] | -0.00 [-0.15, +0.22] |
| pedestrian / range 20–50 m | cut3r_s2/mono_depth_focal | 1291 | 29 [25, 34] | 3.90 [3.44, 4.32] | +1 [-1, +4] | -0.01 [-0.21, +0.14] |
| pedestrian / range 20–50 m | cut3r_s4/mono_depth_focal | 1291 | 27 [23, 31] | 3.82 [3.36, 4.39] | -1 [-3, +2] | -0.09 [-0.29, +0.13] |
| pedestrian / range 20–50 m | cut3r_shuf/mono_depth_focal | 1291 | 29 [25, 33] | 3.86 [3.43, 4.32] | +1 [-0, +3] | -0.05 [-0.22, +0.09] |
| pedestrian / ego under 0.5 m/s | cut3r_n8/mono_depth_focal | 257 | 49 [23, 74] | 2.18 [1.09, 5.33] |  |  |
| pedestrian / ego under 0.5 m/s | cut3r_n1/mono_depth_focal | 257 | 49 [26, 72] | 2.12 [1.08, 5.76] | +0 [-4, +5] | -0.06 [-0.68, +0.61] |
| pedestrian / ego under 0.5 m/s | cut3r_n2/mono_depth_focal | 257 | 47 [23, 70] | 2.19 [1.16, 5.58] | -2 [-5, +1] | +0.02 [-0.42, +0.59] |
| pedestrian / ego under 0.5 m/s | cut3r_n4/mono_depth_focal | 257 | 48 [24, 71] | 2.10 [1.12, 5.31] | -1 [-4, +2] | -0.07 [-0.41, +0.29] |
| pedestrian / ego under 0.5 m/s | cut3r_s2/mono_depth_focal | 257 | 51 [26, 75] | 1.97 [1.08, 5.59] | +2 [-1, +5] | -0.21 [-0.87, +0.26] |
| pedestrian / ego under 0.5 m/s | cut3r_s4/mono_depth_focal | 257 | 49 [23, 72] | 2.07 [1.12, 5.55] | -1 [-3, +1] | -0.11 [-1.00, +0.37] |
| pedestrian / ego under 0.5 m/s | cut3r_shuf/mono_depth_focal | 257 | 50 [24, 74] | 2.03 [1.07, 5.58] | +0 [-2, +4] | -0.15 [-0.54, +0.15] |
| pedestrian / ego 0.5–5 m/s | cut3r_n8/mono_depth_focal | 613 | 49 [38, 60] | 2.11 [1.54, 2.99] |  |  |
| pedestrian / ego 0.5–5 m/s | cut3r_n1/mono_depth_focal | 613 | 50 [40, 60] | 2.06 [1.52, 2.99] | +1 [-3, +5] | -0.05 [-0.31, +0.27] |
| pedestrian / ego 0.5–5 m/s | cut3r_n2/mono_depth_focal | 613 | 50 [38, 60] | 2.01 [1.58, 2.98] | +1 [-2, +4] | -0.10 [-0.27, +0.24] |
| pedestrian / ego 0.5–5 m/s | cut3r_n4/mono_depth_focal | 613 | 49 [37, 59] | 2.09 [1.55, 3.26] | -0 [-3, +2] | -0.02 [-0.15, +0.25] |
| pedestrian / ego 0.5–5 m/s | cut3r_s2/mono_depth_focal | 613 | 50 [40, 61] | 2.00 [1.48, 3.11] | +1 [-1, +3] | -0.12 [-0.29, +0.16] |
| pedestrian / ego 0.5–5 m/s | cut3r_s4/mono_depth_focal | 613 | 49 [38, 61] | 2.08 [1.46, 3.20] | -0 [-3, +3] | -0.03 [-0.20, +0.39] |
| pedestrian / ego 0.5–5 m/s | cut3r_shuf/mono_depth_focal | 613 | 49 [38, 60] | 2.08 [1.53, 3.03] | +0 [-2, +2] | -0.03 [-0.18, +0.18] |
| pedestrian / ego 5 m/s and more | cut3r_n8/mono_depth_focal | 963 | 38 [33, 43] | 3.00 [2.49, 3.57] |  |  |
| pedestrian / ego 5 m/s and more | cut3r_n1/mono_depth_focal | 963 | 36 [30, 41] | 3.15 [2.64, 4.05] | -2 [-5, +2] | +0.15 [-0.15, +0.63] |
| pedestrian / ego 5 m/s and more | cut3r_n2/mono_depth_focal | 963 | 37 [31, 43] | 3.17 [2.55, 3.90] | -1 [-5, +3] | +0.17 [-0.10, +0.41] |
| pedestrian / ego 5 m/s and more | cut3r_n4/mono_depth_focal | 963 | 38 [33, 43] | 2.95 [2.43, 3.54] | -0 [-3, +2] | -0.05 [-0.23, +0.12] |
| pedestrian / ego 5 m/s and more | cut3r_s2/mono_depth_focal | 963 | 38 [32, 44] | 3.00 [2.39, 3.55] | -0 [-3, +2] | +0.00 [-0.27, +0.20] |
| pedestrian / ego 5 m/s and more | cut3r_s4/mono_depth_focal | 963 | 36 [31, 41] | 2.99 [2.50, 3.52] | -2 [-6, +1] | -0.01 [-0.24, +0.26] |
| pedestrian / ego 5 m/s and more | cut3r_shuf/mono_depth_focal | 963 | 39 [33, 44] | 3.00 [2.43, 3.55] | +0 [-2, +2] | +0.00 [-0.23, +0.19] |
