Scale tier: **LiDAR-free**; ego-pose metadata: **odometry upper bound**. Baseline is chronological n8.

# Localization per frame variant (`center_prior`, rows `s12_val_a034d83617a3_cut3r_mono_depth.unidepth_v2`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus cut3r_n8/mono_depth.unidepth_v2 on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | cut3r_n8/mono_depth.unidepth_v2 | 5207 | 36 [32, 39] | 3.40 [3.05, 3.95] |  |  |
| car / all | cut3r_n1/mono_depth.unidepth_v2 | 5207 | 40 [37, 43] | 2.88 [2.56, 3.25] | +4 [+3, +6] | -0.51 [-0.81, -0.36] |
| car / all | cut3r_n2/mono_depth.unidepth_v2 | 5207 | 37 [34, 40] | 3.18 [2.86, 3.58] | +1 [+0, +2] | -0.22 [-0.44, -0.10] |
| car / all | cut3r_n4/mono_depth.unidepth_v2 | 5207 | 36 [33, 39] | 3.40 [3.01, 3.80] | +0 [-0, +1] | +0.01 [-0.19, +0.07] |
| car / all | cut3r_s2/mono_depth.unidepth_v2 | 5207 | 36 [33, 39] | 3.49 [3.07, 3.85] | +0 [-0, +1] | +0.09 [-0.11, +0.14] |
| car / all | cut3r_s4/mono_depth.unidepth_v2 | 5207 | 36 [33, 40] | 3.41 [2.98, 3.86] | +0 [-0, +1] | +0.01 [-0.14, +0.09] |
| car / all | cut3r_shuf/mono_depth.unidepth_v2 | 5207 | 37 [33, 40] | 3.31 [2.93, 3.77] | +1 [+1, +2] | -0.09 [-0.24, -0.02] |
| car / moving | cut3r_n8/mono_depth.unidepth_v2 | 2032 | 37 [32, 41] | 3.19 [2.79, 3.79] |  |  |
| car / moving | cut3r_n1/mono_depth.unidepth_v2 | 2032 | 43 [38, 47] | 2.57 [2.26, 3.03] | +6 [+4, +9] | -0.62 [-0.93, -0.37] |
| car / moving | cut3r_n2/mono_depth.unidepth_v2 | 2032 | 38 [34, 42] | 2.94 [2.55, 3.45] | +2 [+0, +3] | -0.26 [-0.47, -0.09] |
| car / moving | cut3r_n4/mono_depth.unidepth_v2 | 2032 | 38 [33, 42] | 3.13 [2.67, 3.63] | +1 [-0, +2] | -0.06 [-0.20, +0.06] |
| car / moving | cut3r_s2/mono_depth.unidepth_v2 | 2032 | 37 [33, 41] | 3.29 [2.85, 3.78] | +0 [-1, +1] | +0.10 [-0.06, +0.22] |
| car / moving | cut3r_s4/mono_depth.unidepth_v2 | 2032 | 37 [32, 41] | 3.23 [2.79, 3.80] | +0 [-1, +1] | +0.04 [-0.13, +0.21] |
| car / moving | cut3r_shuf/mono_depth.unidepth_v2 | 2032 | 38 [33, 42] | 3.15 [2.62, 3.64] | +1 [-0, +2] | -0.04 [-0.25, +0.05] |
| car / static | cut3r_n8/mono_depth.unidepth_v2 | 3162 | 35 [31, 39] | 3.56 [3.03, 4.24] |  |  |
| car / static | cut3r_n1/mono_depth.unidepth_v2 | 3162 | 38 [34, 43] | 3.06 [2.60, 3.57] | +3 [+2, +5] | -0.50 [-0.79, -0.28] |
| car / static | cut3r_n2/mono_depth.unidepth_v2 | 3162 | 36 [32, 40] | 3.32 [2.84, 3.95] | +1 [-0, +2] | -0.24 [-0.49, -0.01] |
| car / static | cut3r_n4/mono_depth.unidepth_v2 | 3162 | 35 [31, 40] | 3.54 [2.98, 4.16] | +0 [-1, +1] | -0.02 [-0.19, +0.11] |
| car / static | cut3r_s2/mono_depth.unidepth_v2 | 3162 | 36 [31, 40] | 3.55 [3.02, 4.11] | +0 [-1, +1] | -0.01 [-0.20, +0.13] |
| car / static | cut3r_s4/mono_depth.unidepth_v2 | 3162 | 36 [31, 40] | 3.51 [2.91, 4.09] | +1 [-0, +1] | -0.05 [-0.25, +0.07] |
| car / static | cut3r_shuf/mono_depth.unidepth_v2 | 3162 | 37 [32, 41] | 3.43 [2.86, 4.00] | +1 [+1, +2] | -0.13 [-0.32, -0.01] |
| car / range 0–20 m | cut3r_n8/mono_depth.unidepth_v2 | 1133 | 84 [79, 88] | 0.85 [0.75, 0.92] |  |  |
| car / range 0–20 m | cut3r_n1/mono_depth.unidepth_v2 | 1133 | 82 [77, 87] | 0.85 [0.73, 0.92] | -2 [-4, +1] | +0.00 [-0.05, +0.05] |
| car / range 0–20 m | cut3r_n2/mono_depth.unidepth_v2 | 1133 | 82 [77, 86] | 0.83 [0.75, 0.91] | -2 [-4, -1] | -0.01 [-0.05, +0.04] |
| car / range 0–20 m | cut3r_n4/mono_depth.unidepth_v2 | 1133 | 83 [78, 87] | 0.84 [0.74, 0.94] | -1 [-2, -0] | -0.00 [-0.03, +0.04] |
| car / range 0–20 m | cut3r_s2/mono_depth.unidepth_v2 | 1133 | 85 [80, 89] | 0.84 [0.75, 0.91] | +1 [+0, +2] | -0.00 [-0.04, +0.03] |
| car / range 0–20 m | cut3r_s4/mono_depth.unidepth_v2 | 1133 | 84 [79, 88] | 0.83 [0.74, 0.93] | +0 [-1, +1] | -0.01 [-0.05, +0.03] |
| car / range 0–20 m | cut3r_shuf/mono_depth.unidepth_v2 | 1133 | 84 [79, 88] | 0.83 [0.74, 0.90] | +0 [-1, +1] | -0.02 [-0.04, +0.01] |
| car / range 20–50 m | cut3r_n8/mono_depth.unidepth_v2 | 4074 | 22 [19, 25] | 4.87 [4.43, 5.31] |  |  |
| car / range 20–50 m | cut3r_n1/mono_depth.unidepth_v2 | 4074 | 28 [25, 31] | 3.90 [3.55, 4.32] | +6 [+4, +8] | -0.97 [-1.18, -0.74] |
| car / range 20–50 m | cut3r_n2/mono_depth.unidepth_v2 | 4074 | 24 [22, 27] | 4.53 [4.12, 4.97] | +2 [+1, +3] | -0.34 [-0.54, -0.15] |
| car / range 20–50 m | cut3r_n4/mono_depth.unidepth_v2 | 4074 | 23 [20, 26] | 4.75 [4.34, 5.19] | +1 [-0, +2] | -0.12 [-0.26, -0.00] |
| car / range 20–50 m | cut3r_s2/mono_depth.unidepth_v2 | 4074 | 22 [20, 25] | 4.81 [4.41, 5.20] | +0 [-1, +1] | -0.07 [-0.18, +0.02] |
| car / range 20–50 m | cut3r_s4/mono_depth.unidepth_v2 | 4074 | 23 [20, 25] | 4.65 [4.29, 5.07] | +0 [-0, +1] | -0.23 [-0.34, -0.11] |
| car / range 20–50 m | cut3r_shuf/mono_depth.unidepth_v2 | 4074 | 24 [21, 27] | 4.62 [4.22, 5.08] | +1 [+1, +2] | -0.25 [-0.38, -0.15] |
| car / ego under 0.5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 894 | 44 [35, 55] | 2.94 [1.76, 4.44] |  |  |
| car / ego under 0.5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 894 | 47 [38, 58] | 2.39 [1.51, 3.93] | +3 [-0, +6] | -0.55 [-0.83, +0.02] |
| car / ego under 0.5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 894 | 45 [37, 54] | 2.72 [1.69, 4.34] | +1 [-1, +2] | -0.22 [-0.50, +0.08] |
| car / ego under 0.5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 894 | 45 [36, 55] | 2.81 [1.71, 4.45] | +1 [-0, +1] | -0.13 [-0.37, +0.12] |
| car / ego under 0.5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 894 | 45 [36, 56] | 2.84 [1.75, 4.38] | +1 [-0, +2] | -0.10 [-0.28, +0.08] |
| car / ego under 0.5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 894 | 44 [35, 54] | 2.84 [1.74, 4.48] | -0 [-2, +1] | -0.10 [-0.28, +0.19] |
| car / ego under 0.5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 894 | 45 [36, 55] | 2.84 [1.70, 4.32] | +1 [-1, +2] | -0.10 [-0.28, +0.11] |
| car / ego 0.5–5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 1209 | 39 [33, 45] | 3.03 [2.37, 3.99] |  |  |
| car / ego 0.5–5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 1209 | 41 [34, 47] | 2.79 [2.22, 3.45] | +2 [-1, +4] | -0.24 [-0.61, -0.01] |
| car / ego 0.5–5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 1209 | 38 [32, 45] | 2.92 [2.42, 3.76] | -1 [-2, +0] | -0.11 [-0.29, +0.14] |
| car / ego 0.5–5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 1209 | 38 [31, 44] | 3.13 [2.36, 3.93] | -1 [-2, +0] | +0.10 [-0.12, +0.22] |
| car / ego 0.5–5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 1209 | 39 [32, 45] | 3.05 [2.43, 3.82] | -0 [-2, +1] | +0.03 [-0.16, +0.18] |
| car / ego 0.5–5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 1209 | 39 [33, 46] | 2.92 [2.37, 3.76] | +0 [-1, +2] | -0.10 [-0.31, +0.12] |
| car / ego 0.5–5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 1209 | 39 [33, 45] | 2.97 [2.37, 3.84] | +0 [-1, +1] | -0.06 [-0.21, +0.11] |
| car / ego 5 m/s and more | cut3r_n8/mono_depth.unidepth_v2 | 3104 | 32 [29, 35] | 3.72 [3.28, 4.28] |  |  |
| car / ego 5 m/s and more | cut3r_n1/mono_depth.unidepth_v2 | 3104 | 38 [35, 41] | 2.99 [2.70, 3.36] | +6 [+4, +8] | -0.73 [-1.07, -0.45] |
| car / ego 5 m/s and more | cut3r_n2/mono_depth.unidepth_v2 | 3104 | 34 [30, 37] | 3.35 [2.99, 3.89] | +2 [+1, +4] | -0.37 [-0.64, -0.15] |
| car / ego 5 m/s and more | cut3r_n4/mono_depth.unidepth_v2 | 3104 | 33 [29, 36] | 3.64 [3.25, 4.20] | +1 [-0, +2] | -0.09 [-0.28, +0.06] |
| car / ego 5 m/s and more | cut3r_s2/mono_depth.unidepth_v2 | 3104 | 32 [29, 36] | 3.77 [3.39, 4.24] | +0 [-0, +1] | +0.05 [-0.16, +0.18] |
| car / ego 5 m/s and more | cut3r_s4/mono_depth.unidepth_v2 | 3104 | 33 [29, 36] | 3.74 [3.23, 4.13] | +1 [-0, +1] | +0.02 [-0.18, +0.15] |
| car / ego 5 m/s and more | cut3r_shuf/mono_depth.unidepth_v2 | 3104 | 34 [30, 37] | 3.57 [3.15, 4.00] | +2 [+1, +3] | -0.16 [-0.36, -0.03] |
| pedestrian / all | cut3r_n8/mono_depth.unidepth_v2 | 1833 | 47 [41, 53] | 2.21 [1.77, 2.58] |  |  |
| pedestrian / all | cut3r_n1/mono_depth.unidepth_v2 | 1833 | 46 [40, 53] | 2.24 [1.82, 2.81] | -1 [-4, +3] | +0.03 [-0.21, +0.31] |
| pedestrian / all | cut3r_n2/mono_depth.unidepth_v2 | 1833 | 46 [39, 53] | 2.28 [1.80, 2.81] | -1 [-3, +1] | +0.07 [-0.09, +0.28] |
| pedestrian / all | cut3r_n4/mono_depth.unidepth_v2 | 1833 | 47 [40, 54] | 2.24 [1.84, 2.65] | -0 [-2, +1] | +0.03 [-0.08, +0.13] |
| pedestrian / all | cut3r_s2/mono_depth.unidepth_v2 | 1833 | 48 [42, 55] | 2.11 [1.67, 2.61] | +1 [-0, +3] | -0.10 [-0.21, +0.02] |
| pedestrian / all | cut3r_s4/mono_depth.unidepth_v2 | 1833 | 48 [42, 54] | 2.09 [1.75, 2.56] | +1 [-0, +3] | -0.13 [-0.24, +0.04] |
| pedestrian / all | cut3r_shuf/mono_depth.unidepth_v2 | 1833 | 47 [41, 53] | 2.24 [1.78, 2.58] | -0 [-2, +1] | +0.02 [-0.11, +0.10] |
| pedestrian / moving | cut3r_n8/mono_depth.unidepth_v2 | 1153 | 45 [39, 53] | 2.34 [1.83, 2.78] |  |  |
| pedestrian / moving | cut3r_n1/mono_depth.unidepth_v2 | 1153 | 44 [36, 52] | 2.48 [1.88, 3.24] | -2 [-5, +2] | +0.14 [-0.12, +0.55] |
| pedestrian / moving | cut3r_n2/mono_depth.unidepth_v2 | 1153 | 44 [37, 53] | 2.48 [1.80, 3.11] | -1 [-3, +2] | +0.14 [-0.10, +0.39] |
| pedestrian / moving | cut3r_n4/mono_depth.unidepth_v2 | 1153 | 45 [38, 53] | 2.37 [1.86, 2.91] | -0 [-2, +2] | +0.03 [-0.12, +0.14] |
| pedestrian / moving | cut3r_s2/mono_depth.unidepth_v2 | 1153 | 47 [40, 54] | 2.22 [1.70, 2.76] | +1 [-0, +3] | -0.12 [-0.25, +0.03] |
| pedestrian / moving | cut3r_s4/mono_depth.unidepth_v2 | 1153 | 47 [40, 55] | 2.15 [1.71, 2.76] | +2 [-0, +4] | -0.19 [-0.32, +0.03] |
| pedestrian / moving | cut3r_shuf/mono_depth.unidepth_v2 | 1153 | 45 [38, 53] | 2.34 [1.80, 2.78] | -1 [-2, +1] | -0.00 [-0.15, +0.10] |
| pedestrian / static | cut3r_n8/mono_depth.unidepth_v2 | 679 | 50 [41, 57] | 2.02 [1.56, 2.56] |  |  |
| pedestrian / static | cut3r_n1/mono_depth.unidepth_v2 | 679 | 51 [43, 58] | 1.93 [1.59, 2.48] | +1 [-4, +6] | -0.09 [-0.43, +0.26] |
| pedestrian / static | cut3r_n2/mono_depth.unidepth_v2 | 679 | 49 [38, 58] | 2.07 [1.62, 2.63] | -1 [-5, +2] | +0.04 [-0.17, +0.30] |
| pedestrian / static | cut3r_n4/mono_depth.unidepth_v2 | 679 | 49 [40, 57] | 2.02 [1.61, 2.56] | -0 [-3, +2] | -0.00 [-0.13, +0.24] |
| pedestrian / static | cut3r_s2/mono_depth.unidepth_v2 | 679 | 51 [42, 59] | 1.93 [1.57, 2.57] | +1 [-1, +4] | -0.09 [-0.23, +0.12] |
| pedestrian / static | cut3r_s4/mono_depth.unidepth_v2 | 679 | 51 [41, 59] | 1.98 [1.59, 2.58] | +1 [-2, +4] | -0.05 [-0.20, +0.22] |
| pedestrian / static | cut3r_shuf/mono_depth.unidepth_v2 | 679 | 50 [41, 57] | 2.02 [1.56, 2.57] | +0 [-2, +2] | -0.00 [-0.15, +0.18] |
| pedestrian / range 0–20 m | cut3r_n8/mono_depth.unidepth_v2 | 542 | 77 [68, 85] | 1.05 [0.85, 1.35] |  |  |
| pedestrian / range 0–20 m | cut3r_n1/mono_depth.unidepth_v2 | 542 | 74 [65, 81] | 1.12 [0.91, 1.50] | -3 [-8, +1] | +0.07 [-0.02, +0.18] |
| pedestrian / range 0–20 m | cut3r_n2/mono_depth.unidepth_v2 | 542 | 76 [66, 84] | 1.13 [0.91, 1.45] | -1 [-5, +1] | +0.08 [-0.01, +0.19] |
| pedestrian / range 0–20 m | cut3r_n4/mono_depth.unidepth_v2 | 542 | 78 [68, 85] | 1.10 [0.89, 1.39] | +0 [-2, +3] | +0.05 [-0.03, +0.11] |
| pedestrian / range 0–20 m | cut3r_s2/mono_depth.unidepth_v2 | 542 | 79 [69, 85] | 1.04 [0.80, 1.43] | +1 [-1, +3] | -0.02 [-0.10, +0.09] |
| pedestrian / range 0–20 m | cut3r_s4/mono_depth.unidepth_v2 | 542 | 77 [68, 85] | 1.06 [0.83, 1.41] | +0 [-3, +2] | +0.01 [-0.06, +0.11] |
| pedestrian / range 0–20 m | cut3r_shuf/mono_depth.unidepth_v2 | 542 | 78 [69, 85] | 1.06 [0.85, 1.37] | +0 [-1, +2] | +0.01 [-0.08, +0.08] |
| pedestrian / range 20–50 m | cut3r_n8/mono_depth.unidepth_v2 | 1291 | 34 [30, 38] | 3.12 [2.73, 3.57] |  |  |
| pedestrian / range 20–50 m | cut3r_n1/mono_depth.unidepth_v2 | 1291 | 35 [29, 40] | 3.16 [2.66, 4.00] | +1 [-3, +5] | +0.04 [-0.30, +0.55] |
| pedestrian / range 20–50 m | cut3r_n2/mono_depth.unidepth_v2 | 1291 | 33 [28, 39] | 3.16 [2.74, 3.75] | -1 [-3, +2] | +0.03 [-0.20, +0.37] |
| pedestrian / range 20–50 m | cut3r_n4/mono_depth.unidepth_v2 | 1291 | 34 [29, 38] | 3.13 [2.73, 3.62] | -0 [-2, +1] | +0.01 [-0.15, +0.18] |
| pedestrian / range 20–50 m | cut3r_s2/mono_depth.unidepth_v2 | 1291 | 36 [32, 40] | 2.97 [2.67, 3.49] | +2 [-0, +3] | -0.16 [-0.34, +0.05] |
| pedestrian / range 20–50 m | cut3r_s4/mono_depth.unidepth_v2 | 1291 | 36 [32, 40] | 3.06 [2.73, 3.48] | +2 [-0, +4] | -0.06 [-0.29, +0.12] |
| pedestrian / range 20–50 m | cut3r_shuf/mono_depth.unidepth_v2 | 1291 | 34 [29, 39] | 3.09 [2.72, 3.61] | -0 [-3, +2] | -0.04 [-0.20, +0.16] |
| pedestrian / ego under 0.5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 257 | 55 [32, 77] | 1.59 [0.87, 3.92] |  |  |
| pedestrian / ego under 0.5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 257 | 57 [33, 75] | 1.52 [0.91, 3.88] | +2 [-5, +13] | -0.07 [-0.75, +0.48] |
| pedestrian / ego under 0.5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 257 | 56 [32, 77] | 1.74 [0.92, 3.14] | +1 [-3, +5] | +0.14 [-0.51, +0.25] |
| pedestrian / ego under 0.5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 257 | 56 [33, 77] | 1.71 [0.90, 3.34] | +2 [-1, +5] | +0.12 [-0.48, +0.18] |
| pedestrian / ego under 0.5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 257 | 56 [32, 77] | 1.59 [0.86, 3.33] | +1 [-1, +3] | +0.00 [-0.41, +0.10] |
| pedestrian / ego under 0.5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 257 | 55 [31, 76] | 1.71 [0.84, 3.95] | +0 [-4, +3] | +0.12 [-0.31, +0.29] |
| pedestrian / ego under 0.5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 257 | 56 [33, 78] | 1.58 [0.85, 3.88] | +2 [+0, +4] | -0.01 [-0.37, +0.10] |
| pedestrian / ego 0.5–5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 613 | 50 [41, 60] | 1.99 [1.45, 2.64] |  |  |
| pedestrian / ego 0.5–5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 613 | 50 [41, 60] | 2.00 [1.44, 2.73] | +0 [-4, +4] | +0.01 [-0.27, +0.32] |
| pedestrian / ego 0.5–5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 613 | 50 [40, 61] | 2.07 [1.45, 2.76] | -0 [-4, +3] | +0.09 [-0.19, +0.32] |
| pedestrian / ego 0.5–5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 613 | 49 [39, 60] | 2.09 [1.46, 2.79] | -1 [-4, +0] | +0.10 [-0.04, +0.29] |
| pedestrian / ego 0.5–5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 613 | 52 [42, 62] | 1.92 [1.45, 2.59] | +1 [-0, +3] | -0.07 [-0.25, +0.04] |
| pedestrian / ego 0.5–5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 613 | 50 [41, 60] | 1.98 [1.48, 2.66] | +0 [-3, +2] | -0.01 [-0.21, +0.16] |
| pedestrian / ego 0.5–5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 613 | 50 [41, 60] | 2.01 [1.46, 2.57] | -0 [-3, +2] | +0.02 [-0.16, +0.17] |
| pedestrian / ego 5 m/s and more | cut3r_n8/mono_depth.unidepth_v2 | 963 | 42 [37, 48] | 2.51 [2.11, 2.80] |  |  |
| pedestrian / ego 5 m/s and more | cut3r_n1/mono_depth.unidepth_v2 | 963 | 41 [34, 47] | 2.69 [2.14, 3.40] | -2 [-6, +2] | +0.18 [-0.18, +0.66] |
| pedestrian / ego 5 m/s and more | cut3r_n2/mono_depth.unidepth_v2 | 963 | 41 [34, 47] | 2.69 [2.19, 3.28] | -1 [-5, +2] | +0.18 [-0.09, +0.50] |
| pedestrian / ego 5 m/s and more | cut3r_n4/mono_depth.unidepth_v2 | 963 | 43 [37, 48] | 2.48 [2.11, 2.97] | +0 [-2, +2] | -0.03 [-0.15, +0.19] |
| pedestrian / ego 5 m/s and more | cut3r_s2/mono_depth.unidepth_v2 | 963 | 44 [38, 49] | 2.40 [2.05, 2.87] | +2 [-1, +4] | -0.11 [-0.27, +0.11] |
| pedestrian / ego 5 m/s and more | cut3r_s4/mono_depth.unidepth_v2 | 963 | 45 [40, 50] | 2.35 [1.99, 2.86] | +3 [-1, +6] | -0.16 [-0.41, +0.14] |
| pedestrian / ego 5 m/s and more | cut3r_shuf/mono_depth.unidepth_v2 | 963 | 42 [37, 48] | 2.51 [2.21, 2.92] | -1 [-3, +1] | +0.00 [-0.10, +0.22] |
