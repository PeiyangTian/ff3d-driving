Ego-pose-derived geometry / ego-speed metadata: **odometry upper bound** (dataset LiDAR-map localization).

# Localization per frame variant (`center_prior`, rows `s12_val_e5b8b9bceec0_cut3r_mono_depth.unidepth_v2`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

2745 scored objects from 50 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus cut3r_n1/mono_depth.unidepth_v2 on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | cut3r_n1/mono_depth.unidepth_v2 | 1658 | 42 [35, 48] | 2.58 [2.13, 3.41] |  |  |
| car / all | cut3r_n2/mono_depth.unidepth_v2 | 1658 | 37 [30, 43] | 3.05 [2.53, 3.88] | -5 [-8, -3] | +0.47 [+0.23, +0.64] |
| car / all | cut3r_n4/mono_depth.unidepth_v2 | 1658 | 35 [29, 41] | 3.39 [2.76, 4.26] | -7 [-9, -5] | +0.81 [+0.50, +1.02] |
| car / all | cut3r_n8/mono_depth.unidepth_v2 | 1658 | 34 [27, 40] | 3.49 [2.88, 4.37] | -9 [-11, -6] | +0.91 [+0.56, +1.24] |
| car / all | cut3r_s2/mono_depth.unidepth_v2 | 1658 | 34 [27, 40] | 3.54 [2.91, 4.34] | -8 [-11, -6] | +0.96 [+0.61, +1.21] |
| car / all | cut3r_s4/mono_depth.unidepth_v2 | 1658 | 34 [28, 41] | 3.41 [2.81, 4.17] | -8 [-11, -5] | +0.83 [+0.45, +1.14] |
| car / all | cut3r_shuf/mono_depth.unidepth_v2 | 1658 | 35 [28, 41] | 3.39 [2.79, 4.08] | -7 [-10, -5] | +0.80 [+0.49, +1.05] |
| car / moving | cut3r_n1/mono_depth.unidepth_v2 | 674 | 42 [35, 48] | 2.55 [2.10, 3.32] |  |  |
| car / moving | cut3r_n2/mono_depth.unidepth_v2 | 674 | 35 [28, 42] | 3.02 [2.54, 4.28] | -7 [-11, -3] | +0.47 [+0.17, +1.09] |
| car / moving | cut3r_n4/mono_depth.unidepth_v2 | 674 | 34 [28, 40] | 3.37 [2.75, 4.40] | -8 [-12, -4] | +0.82 [+0.42, +1.52] |
| car / moving | cut3r_n8/mono_depth.unidepth_v2 | 674 | 31 [24, 37] | 3.61 [3.03, 4.63] | -11 [-16, -7] | +1.06 [+0.61, +1.80] |
| car / moving | cut3r_s2/mono_depth.unidepth_v2 | 674 | 31 [25, 38] | 3.65 [2.96, 4.54] | -10 [-14, -7] | +1.10 [+0.65, +1.64] |
| car / moving | cut3r_s4/mono_depth.unidepth_v2 | 674 | 32 [25, 38] | 3.56 [2.90, 4.40] | -10 [-15, -5] | +1.01 [+0.54, +1.58] |
| car / moving | cut3r_shuf/mono_depth.unidepth_v2 | 674 | 32 [26, 38] | 3.59 [2.84, 4.47] | -10 [-14, -6] | +1.04 [+0.50, +1.59] |
| car / static | cut3r_n1/mono_depth.unidepth_v2 | 979 | 43 [33, 53] | 2.64 [1.83, 3.76] |  |  |
| car / static | cut3r_n2/mono_depth.unidepth_v2 | 979 | 38 [29, 48] | 3.05 [2.13, 4.17] | -4 [-6, -2] | +0.41 [+0.16, +0.61] |
| car / static | cut3r_n4/mono_depth.unidepth_v2 | 979 | 36 [27, 46] | 3.39 [2.18, 4.42] | -6 [-9, -4] | +0.75 [+0.32, +0.90] |
| car / static | cut3r_n8/mono_depth.unidepth_v2 | 979 | 36 [26, 47] | 3.38 [2.32, 4.51] | -7 [-10, -3] | +0.73 [+0.31, +1.04] |
| car / static | cut3r_s2/mono_depth.unidepth_v2 | 979 | 36 [27, 46] | 3.46 [2.35, 4.43] | -7 [-10, -4] | +0.82 [+0.38, +1.10] |
| car / static | cut3r_s4/mono_depth.unidepth_v2 | 979 | 36 [27, 47] | 3.22 [2.36, 4.28] | -6 [-9, -3] | +0.58 [+0.22, +0.97] |
| car / static | cut3r_shuf/mono_depth.unidepth_v2 | 979 | 38 [28, 48] | 3.25 [2.11, 4.16] | -5 [-8, -2] | +0.61 [+0.24, +0.78] |
| car / range 0–20 m | cut3r_n1/mono_depth.unidepth_v2 | 313 | 86 [76, 93] | 0.81 [0.63, 0.95] |  |  |
| car / range 0–20 m | cut3r_n2/mono_depth.unidepth_v2 | 313 | 82 [73, 90] | 0.81 [0.65, 0.90] | -4 [-6, -1] | -0.00 [-0.07, +0.08] |
| car / range 0–20 m | cut3r_n4/mono_depth.unidepth_v2 | 313 | 84 [74, 92] | 0.82 [0.65, 0.94] | -2 [-5, +2] | +0.01 [-0.05, +0.09] |
| car / range 0–20 m | cut3r_n8/mono_depth.unidepth_v2 | 313 | 85 [75, 94] | 0.81 [0.64, 0.93] | -1 [-4, +3] | +0.01 [-0.08, +0.09] |
| car / range 0–20 m | cut3r_s2/mono_depth.unidepth_v2 | 313 | 85 [76, 94] | 0.81 [0.65, 0.94] | -0 [-3, +4] | +0.01 [-0.09, +0.09] |
| car / range 0–20 m | cut3r_s4/mono_depth.unidepth_v2 | 313 | 84 [75, 93] | 0.81 [0.65, 0.97] | -2 [-4, +2] | +0.00 [-0.09, +0.09] |
| car / range 0–20 m | cut3r_shuf/mono_depth.unidepth_v2 | 313 | 85 [76, 94] | 0.81 [0.64, 0.91] | -1 [-4, +4] | +0.00 [-0.12, +0.09] |
| car / range 20–50 m | cut3r_n1/mono_depth.unidepth_v2 | 1345 | 32 [27, 37] | 3.49 [2.86, 4.19] |  |  |
| car / range 20–50 m | cut3r_n2/mono_depth.unidepth_v2 | 1345 | 26 [21, 32] | 4.02 [3.24, 4.95] | -6 [-9, -3] | +0.53 [+0.25, +0.84] |
| car / range 20–50 m | cut3r_n4/mono_depth.unidepth_v2 | 1345 | 24 [19, 29] | 4.37 [3.70, 5.20] | -8 [-11, -5] | +0.88 [+0.62, +1.21] |
| car / range 20–50 m | cut3r_n8/mono_depth.unidepth_v2 | 1345 | 22 [17, 27] | 4.60 [3.89, 5.26] | -10 [-14, -7] | +1.10 [+0.68, +1.43] |
| car / range 20–50 m | cut3r_s2/mono_depth.unidepth_v2 | 1345 | 22 [17, 27] | 4.54 [3.90, 5.18] | -10 [-14, -7] | +1.04 [+0.67, +1.38] |
| car / range 20–50 m | cut3r_s4/mono_depth.unidepth_v2 | 1345 | 23 [18, 28] | 4.35 [3.81, 5.03] | -9 [-13, -5] | +0.86 [+0.51, +1.23] |
| car / range 20–50 m | cut3r_shuf/mono_depth.unidepth_v2 | 1345 | 23 [18, 29] | 4.27 [3.75, 4.97] | -9 [-12, -6] | +0.77 [+0.51, +1.10] |
| car / ego under 0.5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 305 | 49 [26, 61] | 2.05 [1.22, 4.43] |  |  |
| car / ego under 0.5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 305 | 45 [25, 55] | 2.80 [1.52, 5.37] | -5 [-7, +0] | +0.75 [-0.01, +1.44] |
| car / ego under 0.5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 305 | 44 [22, 56] | 2.86 [1.63, 5.68] | -5 [-9, +1] | +0.81 [+0.05, +1.59] |
| car / ego under 0.5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 305 | 43 [19, 55] | 3.03 [1.76, 5.85] | -7 [-10, -1] | +0.98 [+0.13, +1.61] |
| car / ego under 0.5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 305 | 43 [19, 56] | 2.85 [1.66, 6.02] | -6 [-11, -2] | +0.80 [+0.06, +1.69] |
| car / ego under 0.5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 305 | 42 [18, 55] | 2.85 [1.64, 5.86] | -7 [-11, -4] | +0.80 [+0.10, +1.64] |
| car / ego under 0.5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 305 | 43 [20, 55] | 2.93 [1.70, 5.63] | -6 [-10, -1] | +0.88 [+0.06, +1.52] |
| car / ego 0.5–5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 435 | 42 [31, 52] | 2.51 [1.83, 3.79] |  |  |
| car / ego 0.5–5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 435 | 38 [26, 49] | 2.84 [2.05, 4.32] | -4 [-9, +1] | +0.33 [-0.05, +0.69] |
| car / ego 0.5–5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 435 | 38 [26, 49] | 3.05 [2.03, 4.35] | -4 [-10, +1] | +0.53 [-0.03, +0.93] |
| car / ego 0.5–5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 435 | 39 [27, 51] | 2.95 [1.91, 4.42] | -3 [-8, +2] | +0.44 [-0.10, +0.91] |
| car / ego 0.5–5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 435 | 40 [27, 51] | 2.93 [1.90, 4.24] | -3 [-7, +2] | +0.41 [-0.03, +0.81] |
| car / ego 0.5–5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 435 | 39 [26, 50] | 2.92 [1.93, 4.32] | -3 [-9, +2] | +0.40 [-0.08, +0.93] |
| car / ego 0.5–5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 435 | 40 [27, 51] | 2.97 [1.92, 4.35] | -3 [-9, +3] | +0.46 [-0.04, +1.00] |
| car / ego 5 m/s and more | cut3r_n1/mono_depth.unidepth_v2 | 918 | 40 [34, 45] | 2.77 [2.31, 3.51] |  |  |
| car / ego 5 m/s and more | cut3r_n2/mono_depth.unidepth_v2 | 918 | 33 [26, 39] | 3.20 [2.73, 4.26] | -6 [-9, -4] | +0.43 [+0.25, +0.81] |
| car / ego 5 m/s and more | cut3r_n4/mono_depth.unidepth_v2 | 918 | 31 [25, 36] | 3.69 [3.09, 4.59] | -9 [-11, -6] | +0.92 [+0.60, +1.39] |
| car / ego 5 m/s and more | cut3r_n8/mono_depth.unidepth_v2 | 918 | 28 [22, 34] | 3.97 [3.31, 4.78] | -12 [-15, -9] | +1.20 [+0.73, +1.68] |
| car / ego 5 m/s and more | cut3r_s2/mono_depth.unidepth_v2 | 918 | 28 [23, 33] | 4.06 [3.44, 4.76] | -12 [-15, -8] | +1.30 [+0.81, +1.70] |
| car / ego 5 m/s and more | cut3r_s4/mono_depth.unidepth_v2 | 918 | 30 [23, 35] | 3.94 [3.13, 4.43] | -10 [-14, -7] | +1.17 [+0.54, +1.44] |
| car / ego 5 m/s and more | cut3r_shuf/mono_depth.unidepth_v2 | 918 | 30 [24, 36] | 3.67 [3.10, 4.43] | -10 [-12, -7] | +0.90 [+0.55, +1.23] |
| pedestrian / all | cut3r_n1/mono_depth.unidepth_v2 | 1087 | 45 [35, 53] | 2.38 [1.86, 3.48] |  |  |
| pedestrian / all | cut3r_n2/mono_depth.unidepth_v2 | 1087 | 44 [34, 54] | 2.45 [1.82, 3.32] | -0 [-5, +4] | +0.06 [-0.30, +0.31] |
| pedestrian / all | cut3r_n4/mono_depth.unidepth_v2 | 1087 | 45 [36, 54] | 2.34 [1.85, 2.83] | +1 [-3, +5] | -0.04 [-0.70, +0.21] |
| pedestrian / all | cut3r_n8/mono_depth.unidepth_v2 | 1087 | 45 [37, 52] | 2.34 [1.83, 2.77] | +0 [-5, +5] | -0.05 [-0.79, +0.27] |
| pedestrian / all | cut3r_s2/mono_depth.unidepth_v2 | 1087 | 47 [38, 55] | 2.20 [1.70, 2.79] | +2 [-3, +7] | -0.19 [-0.83, +0.18] |
| pedestrian / all | cut3r_s4/mono_depth.unidepth_v2 | 1087 | 47 [39, 55] | 2.20 [1.78, 2.91] | +2 [-2, +7] | -0.19 [-0.78, +0.26] |
| pedestrian / all | cut3r_shuf/mono_depth.unidepth_v2 | 1087 | 45 [38, 52] | 2.33 [1.82, 2.81] | +0 [-4, +5] | -0.05 [-0.78, +0.26] |
| pedestrian / moving | cut3r_n1/mono_depth.unidepth_v2 | 638 | 38 [29, 47] | 2.96 [2.18, 4.08] |  |  |
| pedestrian / moving | cut3r_n2/mono_depth.unidepth_v2 | 638 | 39 [30, 48] | 2.92 [2.19, 3.75] | +1 [-4, +5] | -0.04 [-0.49, +0.27] |
| pedestrian / moving | cut3r_n4/mono_depth.unidepth_v2 | 638 | 40 [33, 48] | 2.61 [2.15, 3.22] | +2 [-3, +7] | -0.35 [-1.11, +0.08] |
| pedestrian / moving | cut3r_n8/mono_depth.unidepth_v2 | 638 | 41 [34, 47] | 2.55 [2.14, 3.05] | +3 [-3, +9] | -0.41 [-1.26, +0.05] |
| pedestrian / moving | cut3r_s2/mono_depth.unidepth_v2 | 638 | 43 [35, 51] | 2.40 [1.93, 2.93] | +5 [-1, +10] | -0.56 [-1.29, -0.05] |
| pedestrian / moving | cut3r_s4/mono_depth.unidepth_v2 | 638 | 43 [36, 50] | 2.47 [1.99, 3.15] | +5 [-0, +10] | -0.50 [-1.10, -0.05] |
| pedestrian / moving | cut3r_shuf/mono_depth.unidepth_v2 | 638 | 40 [34, 46] | 2.53 [2.14, 2.98] | +2 [-3, +8] | -0.44 [-1.27, +0.05] |
| pedestrian / static | cut3r_n1/mono_depth.unidepth_v2 | 448 | 54 [42, 63] | 1.77 [1.37, 2.58] |  |  |
| pedestrian / static | cut3r_n2/mono_depth.unidepth_v2 | 448 | 52 [36, 64] | 1.91 [1.42, 2.87] | -2 [-10, +4] | +0.14 [-0.09, +0.55] |
| pedestrian / static | cut3r_n4/mono_depth.unidepth_v2 | 448 | 53 [38, 63] | 1.92 [1.45, 2.65] | -2 [-9, +4] | +0.14 [-0.14, +0.44] |
| pedestrian / static | cut3r_n8/mono_depth.unidepth_v2 | 448 | 51 [38, 61] | 1.87 [1.45, 2.68] | -3 [-10, +3] | +0.09 [-0.20, +0.60] |
| pedestrian / static | cut3r_s2/mono_depth.unidepth_v2 | 448 | 52 [38, 64] | 1.85 [1.47, 2.73] | -2 [-9, +5] | +0.07 [-0.24, +0.56] |
| pedestrian / static | cut3r_s4/mono_depth.unidepth_v2 | 448 | 53 [38, 64] | 1.89 [1.45, 2.86] | -2 [-9, +5] | +0.11 [-0.18, +0.69] |
| pedestrian / static | cut3r_shuf/mono_depth.unidepth_v2 | 448 | 52 [38, 62] | 1.85 [1.44, 2.78] | -3 [-10, +3] | +0.08 [-0.19, +0.61] |
| pedestrian / range 0–20 m | cut3r_n1/mono_depth.unidepth_v2 | 287 | 71 [58, 79] | 1.35 [1.10, 1.68] |  |  |
| pedestrian / range 0–20 m | cut3r_n2/mono_depth.unidepth_v2 | 287 | 75 [59, 84] | 1.35 [1.08, 1.72] | +3 [-4, +8] | -0.00 [-0.13, +0.16] |
| pedestrian / range 0–20 m | cut3r_n4/mono_depth.unidepth_v2 | 287 | 76 [63, 85] | 1.29 [1.02, 1.62] | +5 [-2, +11] | -0.06 [-0.25, +0.11] |
| pedestrian / range 0–20 m | cut3r_n8/mono_depth.unidepth_v2 | 287 | 76 [63, 84] | 1.21 [1.01, 1.61] | +4 [-5, +12] | -0.14 [-0.37, +0.07] |
| pedestrian / range 0–20 m | cut3r_s2/mono_depth.unidepth_v2 | 287 | 78 [65, 86] | 1.27 [0.95, 1.61] | +7 [-2, +14] | -0.08 [-0.31, +0.10] |
| pedestrian / range 0–20 m | cut3r_s4/mono_depth.unidepth_v2 | 287 | 76 [65, 84] | 1.25 [1.04, 1.67] | +5 [-3, +13] | -0.10 [-0.28, +0.17] |
| pedestrian / range 0–20 m | cut3r_shuf/mono_depth.unidepth_v2 | 287 | 76 [64, 84] | 1.26 [1.00, 1.54] | +5 [-2, +12] | -0.09 [-0.36, +0.09] |
| pedestrian / range 20–50 m | cut3r_n1/mono_depth.unidepth_v2 | 800 | 35 [26, 43] | 3.25 [2.44, 4.81] |  |  |
| pedestrian / range 20–50 m | cut3r_n2/mono_depth.unidepth_v2 | 800 | 34 [26, 41] | 3.27 [2.68, 4.28] | -2 [-6, +4] | +0.03 [-0.59, +0.35] |
| pedestrian / range 20–50 m | cut3r_n4/mono_depth.unidepth_v2 | 800 | 34 [28, 40] | 3.03 [2.62, 3.74] | -1 [-6, +4] | -0.21 [-1.16, +0.32] |
| pedestrian / range 20–50 m | cut3r_n8/mono_depth.unidepth_v2 | 800 | 34 [29, 39] | 3.07 [2.65, 3.59] | -1 [-7, +5] | -0.17 [-1.28, +0.38] |
| pedestrian / range 20–50 m | cut3r_s2/mono_depth.unidepth_v2 | 800 | 36 [30, 41] | 2.88 [2.56, 3.59] | +0 [-5, +7] | -0.36 [-1.32, +0.32] |
| pedestrian / range 20–50 m | cut3r_s4/mono_depth.unidepth_v2 | 800 | 37 [31, 41] | 3.02 [2.61, 3.61] | +2 [-4, +8] | -0.22 [-1.25, +0.37] |
| pedestrian / range 20–50 m | cut3r_shuf/mono_depth.unidepth_v2 | 800 | 34 [28, 40] | 3.07 [2.68, 3.84] | -1 [-7, +5] | -0.18 [-1.20, +0.43] |
| pedestrian / ego under 0.5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 124 | 48 [14, 73] | 2.08 [0.72, 6.41] |  |  |
| pedestrian / ego under 0.5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 124 | 41 [16, 77] | 2.47 [0.96, 6.01] | -7 [-20, +7] | +0.39 [-0.68, +0.66] |
| pedestrian / ego under 0.5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 124 | 41 [18, 75] | 2.48 [0.94, 5.22] | -7 [-21, +7] | +0.40 [-1.30, +0.70] |
| pedestrian / ego under 0.5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 124 | 40 [16, 74] | 2.70 [0.90, 4.99] | -9 [-23, +6] | +0.62 [-1.33, +0.92] |
| pedestrian / ego under 0.5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 124 | 41 [14, 76] | 2.71 [0.87, 5.42] | -7 [-20, +6] | +0.63 [-1.04, +0.83] |
| pedestrian / ego under 0.5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 124 | 40 [15, 71] | 2.76 [0.85, 6.00] | -9 [-20, +2] | +0.68 [-0.56, +0.91] |
| pedestrian / ego under 0.5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 124 | 41 [16, 76] | 2.62 [0.88, 5.16] | -7 [-21, +8] | +0.55 [-1.24, +0.86] |
| pedestrian / ego 0.5–5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 298 | 48 [32, 64] | 2.24 [1.41, 3.57] |  |  |
| pedestrian / ego 0.5–5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 298 | 48 [30, 65] | 2.23 [1.46, 3.54] | +0 [-5, +4] | -0.01 [-0.31, +0.39] |
| pedestrian / ego 0.5–5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 298 | 46 [29, 64] | 2.36 [1.39, 3.79] | -2 [-8, +5] | +0.12 [-0.56, +0.60] |
| pedestrian / ego 0.5–5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 298 | 46 [29, 64] | 2.19 [1.45, 3.51] | -2 [-8, +5] | -0.05 [-0.69, +0.41] |
| pedestrian / ego 0.5–5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 298 | 48 [29, 66] | 2.08 [1.40, 3.69] | +0 [-8, +8] | -0.17 [-0.82, +0.53] |
| pedestrian / ego 0.5–5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 298 | 47 [29, 66] | 2.15 [1.42, 3.72] | -0 [-7, +6] | -0.10 [-0.45, +0.55] |
| pedestrian / ego 0.5–5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 298 | 48 [33, 63] | 2.11 [1.46, 3.65] | +0 [-5, +7] | -0.13 [-0.67, +0.50] |
| pedestrian / ego 5 m/s and more | cut3r_n1/mono_depth.unidepth_v2 | 665 | 43 [33, 52] | 2.48 [1.87, 3.86] |  |  |
| pedestrian / ego 5 m/s and more | cut3r_n2/mono_depth.unidepth_v2 | 665 | 44 [35, 53] | 2.56 [1.90, 3.46] | +1 [-4, +6] | +0.09 [-0.41, +0.35] |
| pedestrian / ego 5 m/s and more | cut3r_n4/mono_depth.unidepth_v2 | 665 | 46 [38, 53] | 2.26 [1.90, 2.87] | +3 [-1, +8] | -0.21 [-1.05, +0.11] |
| pedestrian / ego 5 m/s and more | cut3r_n8/mono_depth.unidepth_v2 | 665 | 45 [39, 52] | 2.28 [1.84, 2.78] | +3 [-2, +8] | -0.19 [-1.17, +0.19] |
| pedestrian / ego 5 m/s and more | cut3r_s2/mono_depth.unidepth_v2 | 665 | 47 [40, 54] | 2.18 [1.81, 2.80] | +5 [-2, +12] | -0.29 [-1.19, +0.13] |
| pedestrian / ego 5 m/s and more | cut3r_s4/mono_depth.unidepth_v2 | 665 | 48 [42, 55] | 2.12 [1.81, 2.78] | +6 [-1, +14] | -0.35 [-1.26, +0.14] |
| pedestrian / ego 5 m/s and more | cut3r_shuf/mono_depth.unidepth_v2 | 665 | 45 [38, 52] | 2.35 [1.82, 2.88] | +2 [-3, +7] | -0.13 [-1.08, +0.21] |
