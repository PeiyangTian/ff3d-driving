Ego-pose-derived geometry / ego-speed metadata: **odometry upper bound** (dataset LiDAR-map localization).

# Localization per frame variant (`center_prior`, rows `s12_val_5b5a92f3e178_vggt_mono_depth_focal`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus vggt_n1/mono_depth_focal on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | vggt_n1/mono_depth_focal | 5207 | 35 [31, 38] | 3.38 [2.98, 3.75] |  |  |
| car / all | vggt_n2/mono_depth_focal | 5207 | 35 [32, 39] | 3.38 [3.02, 3.76] | +1 [-0, +2] | -0.00 [-0.07, +0.12] |
| car / all | vggt_n4/mono_depth_focal | 5207 | 37 [33, 40] | 3.16 [2.80, 3.55] | +2 [+1, +3] | -0.22 [-0.33, -0.07] |
| car / all | vggt_n8/mono_depth_focal | 5207 | 38 [35, 41] | 2.98 [2.67, 3.27] | +3 [+1, +5] | -0.40 [-0.56, -0.21] |
| car / all | vggt_s2/mono_depth_focal | 5207 | 40 [36, 43] | 2.84 [2.51, 3.16] | +5 [+3, +7] | -0.54 [-0.77, -0.32] |
| car / all | vggt_s4/mono_depth_focal | 5207 | 41 [38, 45] | 2.68 [2.40, 3.00] | +7 [+4, +10] | -0.71 [-0.96, -0.42] |
| car / all | vggt_shuf/mono_depth_focal | 5207 | 38 [35, 41] | 2.96 [2.66, 3.29] | +3 [+1, +5] | -0.42 [-0.56, -0.21] |
| car / moving | vggt_n1/mono_depth_focal | 2032 | 37 [33, 41] | 3.25 [2.76, 3.78] |  |  |
| car / moving | vggt_n2/mono_depth_focal | 2032 | 36 [32, 40] | 3.31 [2.89, 3.86] | -1 [-2, +1] | +0.06 [-0.09, +0.26] |
| car / moving | vggt_n4/mono_depth_focal | 2032 | 36 [32, 40] | 3.36 [2.89, 3.78] | -1 [-3, +1] | +0.11 [-0.13, +0.33] |
| car / moving | vggt_n8/mono_depth_focal | 2032 | 35 [31, 39] | 3.34 [2.94, 3.78] | -2 [-4, +1] | +0.10 [-0.16, +0.39] |
| car / moving | vggt_s2/mono_depth_focal | 2032 | 36 [32, 40] | 3.36 [2.87, 3.97] | -1 [-3, +2] | +0.11 [-0.18, +0.54] |
| car / moving | vggt_s4/mono_depth_focal | 2032 | 37 [32, 41] | 3.35 [2.77, 4.09] | -0 [-3, +3] | +0.10 [-0.25, +0.62] |
| car / moving | vggt_shuf/mono_depth_focal | 2032 | 35 [31, 39] | 3.36 [2.94, 3.77] | -2 [-4, +1] | +0.11 [-0.16, +0.38] |
| car / static | vggt_n1/mono_depth_focal | 3162 | 33 [29, 38] | 3.42 [2.91, 3.95] |  |  |
| car / static | vggt_n2/mono_depth_focal | 3162 | 35 [30, 40] | 3.41 [2.88, 3.87] | +1 [+0, +3] | -0.01 [-0.12, +0.10] |
| car / static | vggt_n4/mono_depth_focal | 3162 | 38 [33, 42] | 3.05 [2.59, 3.55] | +4 [+3, +6] | -0.37 [-0.53, -0.22] |
| car / static | vggt_n8/mono_depth_focal | 3162 | 39 [35, 44] | 2.74 [2.39, 3.16] | +6 [+4, +8] | -0.68 [-0.90, -0.43] |
| car / static | vggt_s2/mono_depth_focal | 3162 | 42 [37, 46] | 2.52 [2.23, 2.92] | +8 [+5, +12] | -0.90 [-1.22, -0.59] |
| car / static | vggt_s4/mono_depth_focal | 3162 | 44 [39, 49] | 2.36 [2.06, 2.74] | +11 [+7, +15] | -1.05 [-1.42, -0.68] |
| car / static | vggt_shuf/mono_depth_focal | 3162 | 40 [35, 44] | 2.74 [2.39, 3.16] | +6 [+4, +8] | -0.68 [-0.90, -0.43] |
| car / range 0–20 m | vggt_n1/mono_depth_focal | 1133 | 80 [74, 85] | 0.89 [0.78, 0.99] |  |  |
| car / range 0–20 m | vggt_n2/mono_depth_focal | 1133 | 80 [75, 85] | 0.89 [0.77, 0.98] | +0 [-1, +2] | -0.00 [-0.04, +0.03] |
| car / range 0–20 m | vggt_n4/mono_depth_focal | 1133 | 80 [75, 85] | 0.88 [0.78, 0.99] | +0 [-1, +2] | -0.01 [-0.05, +0.04] |
| car / range 0–20 m | vggt_n8/mono_depth_focal | 1133 | 79 [74, 84] | 0.90 [0.78, 1.02] | -1 [-3, +2] | +0.01 [-0.05, +0.09] |
| car / range 0–20 m | vggt_s2/mono_depth_focal | 1133 | 79 [74, 83] | 0.90 [0.79, 1.03] | -1 [-3, +1] | +0.01 [-0.04, +0.10] |
| car / range 0–20 m | vggt_s4/mono_depth_focal | 1133 | 79 [73, 84] | 0.92 [0.79, 1.04] | -1 [-4, +2] | +0.02 [-0.03, +0.11] |
| car / range 0–20 m | vggt_shuf/mono_depth_focal | 1133 | 80 [74, 84] | 0.90 [0.78, 1.03] | -0 [-3, +2] | +0.01 [-0.05, +0.09] |
| car / range 20–50 m | vggt_n1/mono_depth_focal | 4074 | 22 [19, 25] | 4.35 [4.06, 4.63] |  |  |
| car / range 20–50 m | vggt_n2/mono_depth_focal | 4074 | 23 [20, 26] | 4.38 [3.98, 4.70] | +1 [-0, +2] | +0.02 [-0.08, +0.13] |
| car / range 20–50 m | vggt_n4/mono_depth_focal | 4074 | 25 [22, 28] | 4.06 [3.75, 4.44] | +2 [+1, +4] | -0.29 [-0.43, -0.10] |
| car / range 20–50 m | vggt_n8/mono_depth_focal | 4074 | 26 [23, 29] | 3.80 [3.50, 4.23] | +4 [+2, +6] | -0.55 [-0.76, -0.28] |
| car / range 20–50 m | vggt_s2/mono_depth_focal | 4074 | 29 [25, 32] | 3.74 [3.32, 4.17] | +6 [+4, +9] | -0.61 [-0.92, -0.32] |
| car / range 20–50 m | vggt_s4/mono_depth_focal | 4074 | 31 [27, 35] | 3.48 [3.10, 4.01] | +9 [+5, +12] | -0.87 [-1.17, -0.46] |
| car / range 20–50 m | vggt_shuf/mono_depth_focal | 4074 | 26 [23, 29] | 3.79 [3.49, 4.22] | +4 [+2, +6] | -0.56 [-0.77, -0.29] |
| car / ego under 0.5 m/s | vggt_n1/mono_depth_focal | 894 | 40 [30, 48] | 2.84 [2.16, 3.88] |  |  |
| car / ego under 0.5 m/s | vggt_n2/mono_depth_focal | 894 | 39 [29, 48] | 3.01 [2.24, 4.01] | -1 [-2, +1] | +0.18 [-0.09, +0.33] |
| car / ego under 0.5 m/s | vggt_n4/mono_depth_focal | 894 | 39 [29, 48] | 2.91 [2.20, 3.94] | -1 [-2, +1] | +0.07 [-0.16, +0.25] |
| car / ego under 0.5 m/s | vggt_n8/mono_depth_focal | 894 | 39 [30, 49] | 2.77 [2.15, 3.81] | -0 [-2, +2] | -0.07 [-0.29, +0.09] |
| car / ego under 0.5 m/s | vggt_s2/mono_depth_focal | 894 | 40 [31, 49] | 2.71 [2.12, 3.83] | +0 [-1, +2] | -0.13 [-0.30, +0.13] |
| car / ego under 0.5 m/s | vggt_s4/mono_depth_focal | 894 | 40 [31, 50] | 2.68 [2.06, 4.04] | +1 [-1, +5] | -0.15 [-0.36, +0.31] |
| car / ego under 0.5 m/s | vggt_shuf/mono_depth_focal | 894 | 39 [29, 49] | 2.77 [2.15, 3.84] | -0 [-2, +2] | -0.07 [-0.28, +0.10] |
| car / ego 0.5–5 m/s | vggt_n1/mono_depth_focal | 1209 | 36 [31, 41] | 3.45 [2.86, 4.01] |  |  |
| car / ego 0.5–5 m/s | vggt_n2/mono_depth_focal | 1209 | 36 [32, 42] | 3.48 [2.83, 4.05] | +1 [-1, +2] | +0.03 [-0.14, +0.23] |
| car / ego 0.5–5 m/s | vggt_n4/mono_depth_focal | 1209 | 37 [32, 42] | 3.30 [2.76, 3.84] | +1 [-1, +3] | -0.16 [-0.32, +0.11] |
| car / ego 0.5–5 m/s | vggt_n8/mono_depth_focal | 1209 | 36 [31, 41] | 3.16 [2.69, 3.65] | +0 [-3, +3] | -0.29 [-0.61, +0.03] |
| car / ego 0.5–5 m/s | vggt_s2/mono_depth_focal | 1209 | 37 [32, 41] | 3.07 [2.60, 3.64] | +1 [-2, +4] | -0.39 [-0.67, -0.04] |
| car / ego 0.5–5 m/s | vggt_s4/mono_depth_focal | 1209 | 39 [34, 44] | 2.91 [2.51, 3.43] | +4 [+0, +7] | -0.55 [-0.87, -0.11] |
| car / ego 0.5–5 m/s | vggt_shuf/mono_depth_focal | 1209 | 36 [32, 41] | 3.13 [2.68, 3.63] | +0 [-2, +3] | -0.32 [-0.62, +0.00] |
| car / ego 5 m/s and more | vggt_n1/mono_depth_focal | 3104 | 33 [29, 37] | 3.48 [3.04, 3.96] |  |  |
| car / ego 5 m/s and more | vggt_n2/mono_depth_focal | 3104 | 34 [30, 38] | 3.46 [3.04, 3.92] | +1 [-0, +2] | -0.01 [-0.13, +0.10] |
| car / ego 5 m/s and more | vggt_n4/mono_depth_focal | 3104 | 36 [32, 40] | 3.19 [2.75, 3.61] | +3 [+2, +5] | -0.29 [-0.47, -0.13] |
| car / ego 5 m/s and more | vggt_n8/mono_depth_focal | 3104 | 38 [34, 42] | 2.95 [2.62, 3.37] | +5 [+3, +7] | -0.53 [-0.75, -0.28] |
| car / ego 5 m/s and more | vggt_s2/mono_depth_focal | 3104 | 40 [36, 45] | 2.75 [2.37, 3.19] | +8 [+4, +11] | -0.73 [-1.05, -0.40] |
| car / ego 5 m/s and more | vggt_s4/mono_depth_focal | 3104 | 42 [37, 47] | 2.57 [2.21, 3.02] | +9 [+5, +14] | -0.91 [-1.27, -0.53] |
| car / ego 5 m/s and more | vggt_shuf/mono_depth_focal | 3104 | 38 [34, 42] | 2.95 [2.62, 3.36] | +5 [+3, +7] | -0.53 [-0.76, -0.28] |
| pedestrian / all | vggt_n1/mono_depth_focal | 1833 | 38 [33, 43] | 2.85 [2.50, 3.26] |  |  |
| pedestrian / all | vggt_n2/mono_depth_focal | 1833 | 40 [35, 45] | 2.70 [2.36, 3.18] | +2 [+0, +3] | -0.15 [-0.26, +0.03] |
| pedestrian / all | vggt_n4/mono_depth_focal | 1833 | 42 [37, 47] | 2.52 [2.20, 3.00] | +4 [+1, +6] | -0.32 [-0.46, -0.14] |
| pedestrian / all | vggt_n8/mono_depth_focal | 1833 | 44 [38, 49] | 2.40 [2.09, 2.92] | +6 [+3, +8] | -0.45 [-0.60, -0.22] |
| pedestrian / all | vggt_s2/mono_depth_focal | 1833 | 44 [38, 48] | 2.40 [2.07, 2.84] | +5 [+2, +8] | -0.45 [-0.62, -0.25] |
| pedestrian / all | vggt_s4/mono_depth_focal | 1833 | 45 [40, 50] | 2.31 [2.01, 2.80] | +7 [+3, +10] | -0.54 [-0.71, -0.27] |
| pedestrian / all | vggt_shuf/mono_depth_focal | 1833 | 44 [38, 49] | 2.41 [2.09, 2.94] | +6 [+3, +8] | -0.44 [-0.60, -0.21] |
| pedestrian / moving | vggt_n1/mono_depth_focal | 1153 | 34 [28, 39] | 3.33 [2.88, 3.89] |  |  |
| pedestrian / moving | vggt_n2/mono_depth_focal | 1153 | 35 [29, 41] | 3.29 [2.69, 3.90] | +1 [-0, +3] | -0.04 [-0.25, +0.11] |
| pedestrian / moving | vggt_n4/mono_depth_focal | 1153 | 37 [31, 43] | 3.11 [2.55, 3.70] | +3 [+1, +6] | -0.22 [-0.46, +0.04] |
| pedestrian / moving | vggt_n8/mono_depth_focal | 1153 | 38 [31, 44] | 2.95 [2.39, 3.58] | +4 [+1, +8] | -0.38 [-0.64, -0.06] |
| pedestrian / moving | vggt_s2/mono_depth_focal | 1153 | 38 [31, 44] | 2.92 [2.47, 3.64] | +4 [+0, +8] | -0.40 [-0.64, -0.01] |
| pedestrian / moving | vggt_s4/mono_depth_focal | 1153 | 39 [32, 46] | 2.90 [2.37, 3.59] | +6 [+1, +9] | -0.43 [-0.72, -0.06] |
| pedestrian / moving | vggt_shuf/mono_depth_focal | 1153 | 38 [31, 44] | 2.99 [2.40, 3.62] | +4 [+1, +8] | -0.33 [-0.66, -0.03] |
| pedestrian / static | vggt_n1/mono_depth_focal | 679 | 46 [40, 53] | 2.20 [1.78, 2.57] |  |  |
| pedestrian / static | vggt_n2/mono_depth_focal | 679 | 49 [44, 54] | 2.02 [1.77, 2.48] | +3 [-1, +6] | -0.18 [-0.30, +0.10] |
| pedestrian / static | vggt_n4/mono_depth_focal | 679 | 50 [44, 55] | 1.98 [1.69, 2.25] | +4 [-0, +8] | -0.22 [-0.43, +0.04] |
| pedestrian / static | vggt_n8/mono_depth_focal | 679 | 54 [48, 59] | 1.81 [1.56, 2.08] | +8 [+2, +12] | -0.39 [-0.61, -0.05] |
| pedestrian / static | vggt_s2/mono_depth_focal | 679 | 53 [47, 58] | 1.85 [1.59, 2.07] | +7 [+2, +11] | -0.35 [-0.59, -0.03] |
| pedestrian / static | vggt_s4/mono_depth_focal | 679 | 55 [49, 60] | 1.75 [1.52, 2.05] | +9 [+3, +14] | -0.45 [-0.70, -0.08] |
| pedestrian / static | vggt_shuf/mono_depth_focal | 679 | 54 [48, 59] | 1.81 [1.56, 2.07] | +8 [+3, +12] | -0.40 [-0.61, -0.05] |
| pedestrian / range 0–20 m | vggt_n1/mono_depth_focal | 542 | 57 [46, 66] | 1.72 [1.37, 2.41] |  |  |
| pedestrian / range 0–20 m | vggt_n2/mono_depth_focal | 542 | 61 [50, 69] | 1.52 [1.29, 2.00] | +4 [+1, +6] | -0.20 [-0.40, -0.05] |
| pedestrian / range 0–20 m | vggt_n4/mono_depth_focal | 542 | 63 [53, 72] | 1.40 [1.20, 1.84] | +7 [+3, +10] | -0.32 [-0.58, -0.14] |
| pedestrian / range 0–20 m | vggt_n8/mono_depth_focal | 542 | 65 [54, 73] | 1.34 [1.10, 1.75] | +8 [+2, +13] | -0.38 [-0.65, -0.15] |
| pedestrian / range 0–20 m | vggt_s2/mono_depth_focal | 542 | 62 [51, 72] | 1.45 [1.11, 1.95] | +5 [-1, +10] | -0.27 [-0.51, -0.01] |
| pedestrian / range 0–20 m | vggt_s4/mono_depth_focal | 542 | 60 [48, 70] | 1.51 [1.10, 2.13] | +4 [-1, +8] | -0.20 [-0.42, +0.03] |
| pedestrian / range 0–20 m | vggt_shuf/mono_depth_focal | 542 | 65 [55, 73] | 1.34 [1.10, 1.76] | +8 [+3, +14] | -0.38 [-0.66, -0.16] |
| pedestrian / range 20–50 m | vggt_n1/mono_depth_focal | 1291 | 31 [25, 36] | 3.43 [3.00, 3.82] |  |  |
| pedestrian / range 20–50 m | vggt_n2/mono_depth_focal | 1291 | 32 [27, 36] | 3.43 [3.07, 3.83] | +1 [-1, +3] | -0.00 [-0.17, +0.15] |
| pedestrian / range 20–50 m | vggt_n4/mono_depth_focal | 1291 | 33 [29, 37] | 3.26 [2.80, 3.69] | +2 [-0, +5] | -0.17 [-0.40, +0.06] |
| pedestrian / range 20–50 m | vggt_n8/mono_depth_focal | 1291 | 35 [30, 40] | 3.13 [2.72, 3.58] | +5 [+1, +8] | -0.30 [-0.49, -0.07] |
| pedestrian / range 20–50 m | vggt_s2/mono_depth_focal | 1291 | 36 [31, 40] | 2.96 [2.63, 3.50] | +5 [+2, +9] | -0.47 [-0.67, -0.18] |
| pedestrian / range 20–50 m | vggt_s4/mono_depth_focal | 1291 | 39 [34, 43] | 2.85 [2.52, 3.32] | +8 [+4, +11] | -0.58 [-0.83, -0.27] |
| pedestrian / range 20–50 m | vggt_shuf/mono_depth_focal | 1291 | 35 [30, 39] | 3.13 [2.72, 3.60] | +4 [+1, +7] | -0.30 [-0.48, -0.03] |
| pedestrian / ego under 0.5 m/s | vggt_n1/mono_depth_focal | 257 | 39 [27, 53] | 2.52 [1.68, 3.65] |  |  |
| pedestrian / ego under 0.5 m/s | vggt_n2/mono_depth_focal | 257 | 45 [35, 57] | 2.22 [1.52, 3.21] | +7 [+1, +12] | -0.30 [-0.71, -0.05] |
| pedestrian / ego under 0.5 m/s | vggt_n4/mono_depth_focal | 257 | 48 [37, 60] | 2.12 [1.39, 3.02] | +9 [+3, +13] | -0.40 [-0.89, -0.12] |
| pedestrian / ego under 0.5 m/s | vggt_n8/mono_depth_focal | 257 | 51 [39, 63] | 1.93 [1.25, 2.93] | +13 [+4, +18] | -0.59 [-1.24, -0.11] |
| pedestrian / ego under 0.5 m/s | vggt_s2/mono_depth_focal | 257 | 50 [39, 63] | 1.99 [1.24, 3.19] | +12 [+5, +16] | -0.53 [-0.91, -0.09] |
| pedestrian / ego under 0.5 m/s | vggt_s4/mono_depth_focal | 257 | 47 [34, 61] | 2.17 [1.44, 3.82] | +8 [+0, +16] | -0.35 [-0.70, +0.53] |
| pedestrian / ego under 0.5 m/s | vggt_shuf/mono_depth_focal | 257 | 52 [40, 64] | 1.92 [1.25, 2.94] | +13 [+4, +18] | -0.60 [-1.23, -0.13] |
| pedestrian / ego 0.5–5 m/s | vggt_n1/mono_depth_focal | 613 | 46 [36, 56] | 2.29 [1.78, 3.31] |  |  |
| pedestrian / ego 0.5–5 m/s | vggt_n2/mono_depth_focal | 613 | 49 [38, 59] | 2.08 [1.58, 3.24] | +3 [+1, +5] | -0.21 [-0.40, +0.04] |
| pedestrian / ego 0.5–5 m/s | vggt_n4/mono_depth_focal | 613 | 50 [39, 59] | 2.05 [1.55, 3.22] | +3 [+1, +6] | -0.24 [-0.50, +0.00] |
| pedestrian / ego 0.5–5 m/s | vggt_n8/mono_depth_focal | 613 | 50 [39, 60] | 2.00 [1.50, 2.89] | +4 [+0, +8] | -0.29 [-0.65, -0.04] |
| pedestrian / ego 0.5–5 m/s | vggt_s2/mono_depth_focal | 613 | 51 [40, 61] | 1.98 [1.50, 2.84] | +5 [+1, +8] | -0.31 [-0.69, -0.06] |
| pedestrian / ego 0.5–5 m/s | vggt_s4/mono_depth_focal | 613 | 52 [41, 61] | 1.87 [1.49, 2.90] | +5 [+1, +10] | -0.42 [-0.79, -0.04] |
| pedestrian / ego 0.5–5 m/s | vggt_shuf/mono_depth_focal | 613 | 50 [39, 60] | 1.97 [1.48, 2.88] | +4 [+1, +7] | -0.32 [-0.65, -0.06] |
| pedestrian / ego 5 m/s and more | vggt_n1/mono_depth_focal | 963 | 33 [28, 39] | 3.17 [2.85, 3.62] |  |  |
| pedestrian / ego 5 m/s and more | vggt_n2/mono_depth_focal | 963 | 33 [28, 38] | 3.20 [2.76, 3.56] | +0 [-2, +2] | +0.03 [-0.22, +0.17] |
| pedestrian / ego 5 m/s and more | vggt_n4/mono_depth_focal | 963 | 36 [31, 40] | 2.91 [2.56, 3.38] | +2 [-1, +5] | -0.26 [-0.52, -0.02] |
| pedestrian / ego 5 m/s and more | vggt_n8/mono_depth_focal | 963 | 38 [34, 42] | 2.90 [2.51, 3.27] | +4 [+0, +8] | -0.27 [-0.58, -0.07] |
| pedestrian / ego 5 m/s and more | vggt_s2/mono_depth_focal | 963 | 38 [33, 42] | 2.80 [2.45, 3.27] | +4 [-0, +9] | -0.37 [-0.72, -0.09] |
| pedestrian / ego 5 m/s and more | vggt_s4/mono_depth_focal | 963 | 41 [36, 45] | 2.57 [2.25, 3.11] | +7 [+2, +12] | -0.60 [-0.94, -0.19] |
| pedestrian / ego 5 m/s and more | vggt_shuf/mono_depth_focal | 963 | 38 [34, 42] | 2.90 [2.49, 3.28] | +4 [+0, +8] | -0.27 [-0.57, -0.04] |
