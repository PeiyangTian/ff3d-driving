Ego-pose-derived geometry / ego-speed metadata: **odometry upper bound** (dataset LiDAR-map localization).

# Localization per frame variant (`center_prior`, rows `s12_val_a034d83617a3_cut3r_mono_depth.unidepth_v2`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus cut3r_n1/mono_depth.unidepth_v2 on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | cut3r_n1/mono_depth.unidepth_v2 | 5207 | 40 [37, 43] | 2.88 [2.56, 3.25] |  |  |
| car / all | cut3r_n2/mono_depth.unidepth_v2 | 5207 | 37 [34, 40] | 3.18 [2.86, 3.58] | -3 [-4, -2] | +0.29 [+0.17, +0.44] |
| car / all | cut3r_n4/mono_depth.unidepth_v2 | 5207 | 36 [33, 39] | 3.40 [3.01, 3.80] | -4 [-5, -3] | +0.52 [+0.35, +0.67] |
| car / all | cut3r_n8/mono_depth.unidepth_v2 | 5207 | 36 [32, 39] | 3.40 [3.05, 3.95] | -4 [-6, -3] | +0.51 [+0.36, +0.81] |
| car / all | cut3r_s2/mono_depth.unidepth_v2 | 5207 | 36 [33, 39] | 3.49 [3.07, 3.85] | -4 [-6, -2] | +0.60 [+0.41, +0.78] |
| car / all | cut3r_s4/mono_depth.unidepth_v2 | 5207 | 36 [33, 40] | 3.41 [2.98, 3.86] | -4 [-6, -3] | +0.52 [+0.31, +0.76] |
| car / all | cut3r_shuf/mono_depth.unidepth_v2 | 5207 | 37 [33, 40] | 3.31 [2.93, 3.77] | -3 [-5, -2] | +0.43 [+0.27, +0.62] |
| car / moving | cut3r_n1/mono_depth.unidepth_v2 | 2032 | 43 [38, 47] | 2.57 [2.26, 3.03] |  |  |
| car / moving | cut3r_n2/mono_depth.unidepth_v2 | 2032 | 38 [34, 42] | 2.94 [2.55, 3.45] | -5 [-7, -3] | +0.36 [+0.16, +0.55] |
| car / moving | cut3r_n4/mono_depth.unidepth_v2 | 2032 | 38 [33, 42] | 3.13 [2.67, 3.63] | -5 [-7, -3] | +0.56 [+0.31, +0.80] |
| car / moving | cut3r_n8/mono_depth.unidepth_v2 | 2032 | 37 [32, 41] | 3.19 [2.79, 3.79] | -6 [-9, -4] | +0.62 [+0.37, +0.93] |
| car / moving | cut3r_s2/mono_depth.unidepth_v2 | 2032 | 37 [33, 41] | 3.29 [2.85, 3.78] | -6 [-8, -3] | +0.72 [+0.44, +0.99] |
| car / moving | cut3r_s4/mono_depth.unidepth_v2 | 2032 | 37 [32, 41] | 3.23 [2.79, 3.80] | -6 [-9, -4] | +0.66 [+0.38, +0.97] |
| car / moving | cut3r_shuf/mono_depth.unidepth_v2 | 2032 | 38 [33, 42] | 3.15 [2.62, 3.64] | -5 [-8, -3] | +0.58 [+0.28, +0.81] |
| car / static | cut3r_n1/mono_depth.unidepth_v2 | 3162 | 38 [34, 43] | 3.06 [2.60, 3.57] |  |  |
| car / static | cut3r_n2/mono_depth.unidepth_v2 | 3162 | 36 [32, 40] | 3.32 [2.84, 3.95] | -2 [-4, -1] | +0.26 [+0.15, +0.44] |
| car / static | cut3r_n4/mono_depth.unidepth_v2 | 3162 | 35 [31, 40] | 3.54 [2.98, 4.16] | -3 [-5, -2] | +0.48 [+0.31, +0.67] |
| car / static | cut3r_n8/mono_depth.unidepth_v2 | 3162 | 35 [31, 39] | 3.56 [3.03, 4.24] | -3 [-5, -2] | +0.50 [+0.28, +0.79] |
| car / static | cut3r_s2/mono_depth.unidepth_v2 | 3162 | 36 [31, 40] | 3.55 [3.02, 4.11] | -3 [-5, -1] | +0.49 [+0.29, +0.69] |
| car / static | cut3r_s4/mono_depth.unidepth_v2 | 3162 | 36 [31, 40] | 3.51 [2.91, 4.09] | -3 [-4, -1] | +0.44 [+0.18, +0.65] |
| car / static | cut3r_shuf/mono_depth.unidepth_v2 | 3162 | 37 [32, 41] | 3.43 [2.86, 4.00] | -2 [-3, -0] | +0.36 [+0.19, +0.54] |
| car / range 0–20 m | cut3r_n1/mono_depth.unidepth_v2 | 1133 | 82 [77, 87] | 0.85 [0.73, 0.92] |  |  |
| car / range 0–20 m | cut3r_n2/mono_depth.unidepth_v2 | 1133 | 82 [77, 86] | 0.83 [0.75, 0.91] | -0 [-2, +1] | -0.01 [-0.05, +0.03] |
| car / range 0–20 m | cut3r_n4/mono_depth.unidepth_v2 | 1133 | 83 [78, 87] | 0.84 [0.74, 0.94] | +1 [-1, +3] | -0.01 [-0.04, +0.05] |
| car / range 0–20 m | cut3r_n8/mono_depth.unidepth_v2 | 1133 | 84 [79, 88] | 0.85 [0.75, 0.92] | +2 [-1, +4] | -0.00 [-0.05, +0.05] |
| car / range 0–20 m | cut3r_s2/mono_depth.unidepth_v2 | 1133 | 85 [80, 89] | 0.84 [0.75, 0.91] | +3 [+0, +6] | -0.00 [-0.05, +0.04] |
| car / range 0–20 m | cut3r_s4/mono_depth.unidepth_v2 | 1133 | 84 [79, 88] | 0.83 [0.74, 0.93] | +2 [-1, +4] | -0.01 [-0.06, +0.04] |
| car / range 0–20 m | cut3r_shuf/mono_depth.unidepth_v2 | 1133 | 84 [79, 88] | 0.83 [0.74, 0.90] | +2 [-0, +5] | -0.02 [-0.06, +0.03] |
| car / range 20–50 m | cut3r_n1/mono_depth.unidepth_v2 | 4074 | 28 [25, 31] | 3.90 [3.55, 4.32] |  |  |
| car / range 20–50 m | cut3r_n2/mono_depth.unidepth_v2 | 4074 | 24 [22, 27] | 4.53 [4.12, 4.97] | -4 [-5, -3] | +0.63 [+0.50, +0.76] |
| car / range 20–50 m | cut3r_n4/mono_depth.unidepth_v2 | 4074 | 23 [20, 26] | 4.75 [4.34, 5.19] | -5 [-7, -4] | +0.85 [+0.69, +1.01] |
| car / range 20–50 m | cut3r_n8/mono_depth.unidepth_v2 | 4074 | 22 [19, 25] | 4.87 [4.43, 5.31] | -6 [-8, -4] | +0.97 [+0.74, +1.18] |
| car / range 20–50 m | cut3r_s2/mono_depth.unidepth_v2 | 4074 | 22 [20, 25] | 4.81 [4.41, 5.20] | -6 [-8, -4] | +0.90 [+0.65, +1.11] |
| car / range 20–50 m | cut3r_s4/mono_depth.unidepth_v2 | 4074 | 23 [20, 25] | 4.65 [4.29, 5.07] | -6 [-7, -4] | +0.74 [+0.53, +0.94] |
| car / range 20–50 m | cut3r_shuf/mono_depth.unidepth_v2 | 4074 | 24 [21, 27] | 4.62 [4.22, 5.08] | -5 [-6, -3] | +0.72 [+0.54, +0.88] |
| car / ego under 0.5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 894 | 47 [38, 58] | 2.39 [1.51, 3.93] |  |  |
| car / ego under 0.5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 894 | 45 [37, 54] | 2.72 [1.69, 4.34] | -2 [-5, +1] | +0.33 [-0.17, +0.58] |
| car / ego under 0.5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 894 | 45 [36, 55] | 2.81 [1.71, 4.45] | -2 [-5, +0] | +0.42 [-0.07, +0.74] |
| car / ego under 0.5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 894 | 44 [35, 55] | 2.94 [1.76, 4.44] | -3 [-6, +0] | +0.55 [-0.02, +0.83] |
| car / ego under 0.5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 894 | 45 [36, 56] | 2.84 [1.75, 4.38] | -2 [-5, +1] | +0.45 [-0.06, +0.69] |
| car / ego under 0.5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 894 | 44 [35, 54] | 2.84 [1.74, 4.48] | -3 [-6, -1] | +0.45 [-0.05, +0.76] |
| car / ego under 0.5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 894 | 45 [36, 55] | 2.84 [1.70, 4.32] | -2 [-5, +1] | +0.44 [-0.10, +0.73] |
| car / ego 0.5–5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 1209 | 41 [34, 47] | 2.79 [2.22, 3.45] |  |  |
| car / ego 0.5–5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 1209 | 38 [32, 45] | 2.92 [2.42, 3.76] | -2 [-5, -0] | +0.13 [+0.00, +0.47] |
| car / ego 0.5–5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 1209 | 38 [31, 44] | 3.13 [2.36, 3.93] | -3 [-5, -0] | +0.34 [+0.07, +0.59] |
| car / ego 0.5–5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 1209 | 39 [33, 45] | 3.03 [2.37, 3.99] | -2 [-4, +1] | +0.24 [+0.01, +0.61] |
| car / ego 0.5–5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 1209 | 39 [32, 45] | 3.05 [2.43, 3.82] | -2 [-4, +1] | +0.26 [+0.09, +0.57] |
| car / ego 0.5–5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 1209 | 39 [33, 46] | 2.92 [2.37, 3.76] | -1 [-4, +1] | +0.13 [-0.07, +0.49] |
| car / ego 0.5–5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 1209 | 39 [33, 45] | 2.97 [2.37, 3.84] | -2 [-4, +1] | +0.18 [-0.01, +0.53] |
| car / ego 5 m/s and more | cut3r_n1/mono_depth.unidepth_v2 | 3104 | 38 [35, 41] | 2.99 [2.70, 3.36] |  |  |
| car / ego 5 m/s and more | cut3r_n2/mono_depth.unidepth_v2 | 3104 | 34 [30, 37] | 3.35 [2.99, 3.89] | -4 [-5, -3] | +0.36 [+0.22, +0.58] |
| car / ego 5 m/s and more | cut3r_n4/mono_depth.unidepth_v2 | 3104 | 33 [29, 36] | 3.64 [3.25, 4.20] | -5 [-7, -4] | +0.64 [+0.45, +0.91] |
| car / ego 5 m/s and more | cut3r_n8/mono_depth.unidepth_v2 | 3104 | 32 [29, 35] | 3.72 [3.28, 4.28] | -6 [-8, -4] | +0.73 [+0.45, +1.07] |
| car / ego 5 m/s and more | cut3r_s2/mono_depth.unidepth_v2 | 3104 | 32 [29, 36] | 3.77 [3.39, 4.24] | -5 [-8, -3] | +0.78 [+0.55, +1.01] |
| car / ego 5 m/s and more | cut3r_s4/mono_depth.unidepth_v2 | 3104 | 33 [29, 36] | 3.74 [3.23, 4.13] | -5 [-7, -3] | +0.75 [+0.45, +0.98] |
| car / ego 5 m/s and more | cut3r_shuf/mono_depth.unidepth_v2 | 3104 | 34 [30, 37] | 3.57 [3.15, 4.00] | -4 [-6, -2] | +0.58 [+0.34, +0.77] |
| pedestrian / all | cut3r_n1/mono_depth.unidepth_v2 | 1833 | 46 [40, 53] | 2.24 [1.82, 2.81] |  |  |
| pedestrian / all | cut3r_n2/mono_depth.unidepth_v2 | 1833 | 46 [39, 53] | 2.28 [1.80, 2.81] | -0 [-3, +2] | +0.04 [-0.15, +0.21] |
| pedestrian / all | cut3r_n4/mono_depth.unidepth_v2 | 1833 | 47 [40, 54] | 2.24 [1.84, 2.65] | +0 [-2, +3] | -0.00 [-0.26, +0.18] |
| pedestrian / all | cut3r_n8/mono_depth.unidepth_v2 | 1833 | 47 [41, 53] | 2.21 [1.77, 2.58] | +1 [-3, +4] | -0.03 [-0.31, +0.21] |
| pedestrian / all | cut3r_s2/mono_depth.unidepth_v2 | 1833 | 48 [42, 55] | 2.11 [1.67, 2.61] | +2 [-1, +5] | -0.13 [-0.39, +0.12] |
| pedestrian / all | cut3r_s4/mono_depth.unidepth_v2 | 1833 | 48 [42, 54] | 2.09 [1.75, 2.56] | +2 [-1, +5] | -0.16 [-0.42, +0.08] |
| pedestrian / all | cut3r_shuf/mono_depth.unidepth_v2 | 1833 | 47 [41, 53] | 2.24 [1.78, 2.58] | +0 [-2, +3] | -0.01 [-0.32, +0.19] |
| pedestrian / moving | cut3r_n1/mono_depth.unidepth_v2 | 1153 | 44 [36, 52] | 2.48 [1.88, 3.24] |  |  |
| pedestrian / moving | cut3r_n2/mono_depth.unidepth_v2 | 1153 | 44 [37, 53] | 2.48 [1.80, 3.11] | +1 [-2, +3] | +0.01 [-0.25, +0.18] |
| pedestrian / moving | cut3r_n4/mono_depth.unidepth_v2 | 1153 | 45 [38, 53] | 2.37 [1.86, 2.91] | +2 [-2, +4] | -0.11 [-0.50, +0.11] |
| pedestrian / moving | cut3r_n8/mono_depth.unidepth_v2 | 1153 | 45 [39, 53] | 2.34 [1.83, 2.78] | +2 [-2, +5] | -0.14 [-0.55, +0.12] |
| pedestrian / moving | cut3r_s2/mono_depth.unidepth_v2 | 1153 | 47 [40, 54] | 2.22 [1.70, 2.76] | +3 [-1, +7] | -0.25 [-0.58, +0.03] |
| pedestrian / moving | cut3r_s4/mono_depth.unidepth_v2 | 1153 | 47 [40, 55] | 2.15 [1.71, 2.76] | +4 [+0, +7] | -0.33 [-0.64, -0.04] |
| pedestrian / moving | cut3r_shuf/mono_depth.unidepth_v2 | 1153 | 45 [38, 53] | 2.34 [1.80, 2.78] | +1 [-2, +5] | -0.14 [-0.57, +0.11] |
| pedestrian / static | cut3r_n1/mono_depth.unidepth_v2 | 679 | 51 [43, 58] | 1.93 [1.59, 2.48] |  |  |
| pedestrian / static | cut3r_n2/mono_depth.unidepth_v2 | 679 | 49 [38, 58] | 2.07 [1.62, 2.63] | -2 [-6, +2] | +0.14 [-0.10, +0.37] |
| pedestrian / static | cut3r_n4/mono_depth.unidepth_v2 | 679 | 49 [40, 57] | 2.02 [1.61, 2.56] | -1 [-6, +3] | +0.09 [-0.12, +0.36] |
| pedestrian / static | cut3r_n8/mono_depth.unidepth_v2 | 679 | 50 [41, 57] | 2.02 [1.56, 2.56] | -1 [-6, +4] | +0.09 [-0.26, +0.43] |
| pedestrian / static | cut3r_s2/mono_depth.unidepth_v2 | 679 | 51 [42, 59] | 1.93 [1.57, 2.57] | +0 [-5, +5] | +0.00 [-0.30, +0.34] |
| pedestrian / static | cut3r_s4/mono_depth.unidepth_v2 | 679 | 51 [41, 59] | 1.98 [1.59, 2.58] | -0 [-5, +5] | +0.04 [-0.21, +0.41] |
| pedestrian / static | cut3r_shuf/mono_depth.unidepth_v2 | 679 | 50 [41, 57] | 2.02 [1.56, 2.57] | -1 [-6, +3] | +0.09 [-0.23, +0.42] |
| pedestrian / range 0–20 m | cut3r_n1/mono_depth.unidepth_v2 | 542 | 74 [65, 81] | 1.12 [0.91, 1.50] |  |  |
| pedestrian / range 0–20 m | cut3r_n2/mono_depth.unidepth_v2 | 542 | 76 [66, 84] | 1.13 [0.91, 1.45] | +2 [-2, +5] | +0.01 [-0.08, +0.09] |
| pedestrian / range 0–20 m | cut3r_n4/mono_depth.unidepth_v2 | 542 | 78 [68, 85] | 1.10 [0.89, 1.39] | +4 [-1, +7] | -0.02 [-0.13, +0.07] |
| pedestrian / range 0–20 m | cut3r_n8/mono_depth.unidepth_v2 | 542 | 77 [68, 85] | 1.05 [0.85, 1.35] | +3 [-1, +8] | -0.07 [-0.18, +0.02] |
| pedestrian / range 0–20 m | cut3r_s2/mono_depth.unidepth_v2 | 542 | 79 [69, 85] | 1.04 [0.80, 1.43] | +4 [-0, +8] | -0.09 [-0.19, +0.02] |
| pedestrian / range 0–20 m | cut3r_s4/mono_depth.unidepth_v2 | 542 | 77 [68, 85] | 1.06 [0.83, 1.41] | +3 [-1, +8] | -0.06 [-0.15, +0.06] |
| pedestrian / range 0–20 m | cut3r_shuf/mono_depth.unidepth_v2 | 542 | 78 [69, 85] | 1.06 [0.85, 1.37] | +4 [-0, +7] | -0.06 [-0.20, +0.04] |
| pedestrian / range 20–50 m | cut3r_n1/mono_depth.unidepth_v2 | 1291 | 35 [29, 40] | 3.16 [2.66, 4.00] |  |  |
| pedestrian / range 20–50 m | cut3r_n2/mono_depth.unidepth_v2 | 1291 | 33 [28, 39] | 3.16 [2.74, 3.75] | -1 [-4, +2] | -0.00 [-0.32, +0.22] |
| pedestrian / range 20–50 m | cut3r_n4/mono_depth.unidepth_v2 | 1291 | 34 [29, 38] | 3.13 [2.73, 3.62] | -1 [-4, +3] | -0.03 [-0.55, +0.29] |
| pedestrian / range 20–50 m | cut3r_n8/mono_depth.unidepth_v2 | 1291 | 34 [30, 38] | 3.12 [2.73, 3.57] | -1 [-5, +3] | -0.04 [-0.55, +0.30] |
| pedestrian / range 20–50 m | cut3r_s2/mono_depth.unidepth_v2 | 1291 | 36 [32, 40] | 2.97 [2.67, 3.49] | +1 [-3, +5] | -0.19 [-0.70, +0.19] |
| pedestrian / range 20–50 m | cut3r_s4/mono_depth.unidepth_v2 | 1291 | 36 [32, 40] | 3.06 [2.73, 3.48] | +2 [-2, +5] | -0.10 [-0.62, +0.25] |
| pedestrian / range 20–50 m | cut3r_shuf/mono_depth.unidepth_v2 | 1291 | 34 [29, 39] | 3.09 [2.72, 3.61] | -1 [-5, +3] | -0.07 [-0.59, +0.29] |
| pedestrian / ego under 0.5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 257 | 57 [33, 75] | 1.52 [0.91, 3.88] |  |  |
| pedestrian / ego under 0.5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 257 | 56 [32, 77] | 1.74 [0.92, 3.14] | -2 [-11, +6] | +0.21 [-0.54, +0.50] |
| pedestrian / ego under 0.5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 257 | 56 [33, 77] | 1.71 [0.90, 3.34] | -1 [-10, +7] | +0.19 [-0.54, +0.49] |
| pedestrian / ego under 0.5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 257 | 55 [32, 77] | 1.59 [0.87, 3.92] | -2 [-13, +5] | +0.07 [-0.48, +0.75] |
| pedestrian / ego under 0.5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 257 | 56 [32, 77] | 1.59 [0.86, 3.33] | -2 [-10, +5] | +0.07 [-0.52, +0.65] |
| pedestrian / ego under 0.5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 257 | 55 [31, 76] | 1.71 [0.84, 3.95] | -2 [-11, +5] | +0.19 [-0.40, +0.69] |
| pedestrian / ego under 0.5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 257 | 56 [33, 78] | 1.58 [0.85, 3.88] | -1 [-11, +7] | +0.06 [-0.60, +0.66] |
| pedestrian / ego 0.5–5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 613 | 50 [41, 60] | 2.00 [1.44, 2.73] |  |  |
| pedestrian / ego 0.5–5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 613 | 50 [40, 61] | 2.07 [1.45, 2.76] | -0 [-3, +2] | +0.08 [-0.16, +0.23] |
| pedestrian / ego 0.5–5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 613 | 49 [39, 60] | 2.09 [1.46, 2.79] | -1 [-5, +2] | +0.10 [-0.15, +0.39] |
| pedestrian / ego 0.5–5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 613 | 50 [41, 60] | 1.99 [1.45, 2.64] | +0 [-4, +4] | -0.01 [-0.32, +0.27] |
| pedestrian / ego 0.5–5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 613 | 52 [42, 62] | 1.92 [1.45, 2.59] | +1 [-3, +6] | -0.08 [-0.46, +0.19] |
| pedestrian / ego 0.5–5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 613 | 50 [41, 60] | 1.98 [1.48, 2.66] | +0 [-4, +4] | -0.01 [-0.35, +0.24] |
| pedestrian / ego 0.5–5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 613 | 50 [41, 60] | 2.01 [1.46, 2.57] | -0 [-4, +3] | +0.01 [-0.30, +0.21] |
| pedestrian / ego 5 m/s and more | cut3r_n1/mono_depth.unidepth_v2 | 963 | 41 [34, 47] | 2.69 [2.14, 3.40] |  |  |
| pedestrian / ego 5 m/s and more | cut3r_n2/mono_depth.unidepth_v2 | 963 | 41 [34, 47] | 2.69 [2.19, 3.28] | +0 [-3, +4] | +0.01 [-0.26, +0.29] |
| pedestrian / ego 5 m/s and more | cut3r_n4/mono_depth.unidepth_v2 | 963 | 43 [37, 48] | 2.48 [2.11, 2.97] | +2 [-1, +5] | -0.21 [-0.55, +0.16] |
| pedestrian / ego 5 m/s and more | cut3r_n8/mono_depth.unidepth_v2 | 963 | 42 [37, 48] | 2.51 [2.11, 2.80] | +2 [-2, +6] | -0.18 [-0.66, +0.18] |
| pedestrian / ego 5 m/s and more | cut3r_s2/mono_depth.unidepth_v2 | 963 | 44 [38, 49] | 2.40 [2.05, 2.87] | +3 [-2, +8] | -0.29 [-0.68, +0.15] |
| pedestrian / ego 5 m/s and more | cut3r_s4/mono_depth.unidepth_v2 | 963 | 45 [40, 50] | 2.35 [1.99, 2.86] | +5 [-0, +10] | -0.34 [-0.79, +0.14] |
| pedestrian / ego 5 m/s and more | cut3r_shuf/mono_depth.unidepth_v2 | 963 | 42 [37, 48] | 2.51 [2.21, 2.92] | +1 [-3, +5] | -0.18 [-0.61, +0.22] |
