Scale tier: **LiDAR-free**. Ego-pose-derived metadata: **odometry upper bound**.

Only the model/class keys in [the selection manifest](../manifest.json) are the train-selected results; other class/key combinations in these scorer tables are supplemental.

# Localization per frame variant (`center_core`, rows `s12_s2_cut3r_20e07268461b_mono_depth.unidepth_v2`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus cut3r_n1/mono_depth.unidepth_v2 on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | cut3r_n1/mono_depth.unidepth_v2 | 5207 | 44 [40, 48] | 2.41 [2.12, 2.64] |  |  |
| car / all | cut3r_n2/mono_depth.unidepth_v2 | 5207 | 41 [38, 45] | 2.62 [2.33, 2.88] | -3 [-4, -2] | +0.21 [+0.11, +0.34] |
| car / all | cut3r_n4/mono_depth.unidepth_v2 | 5207 | 41 [38, 45] | 2.70 [2.40, 3.03] | -3 [-5, -1] | +0.29 [+0.16, +0.48] |
| car / all | cut3r_n8/mono_depth.unidepth_v2 | 5207 | 41 [37, 44] | 2.74 [2.45, 3.07] | -3 [-5, -2] | +0.33 [+0.17, +0.53] |
| car / all | cut3r_s2/mono_depth.unidepth_v2 | 5207 | 41 [38, 45] | 2.63 [2.36, 2.91] | -3 [-5, -1] | +0.22 [+0.08, +0.41] |
| car / all | cut3r_s4/mono_depth.unidepth_v2 | 5207 | 42 [39, 46] | 2.58 [2.31, 2.88] | -2 [-4, +0] | +0.17 [+0.04, +0.35] |
| car / all | cut3r_shuf/mono_depth.unidepth_v2 | 5207 | 42 [39, 46] | 2.58 [2.31, 2.87] | -2 [-4, -0] | +0.17 [+0.02, +0.35] |
| car / moving | cut3r_n1/mono_depth.unidepth_v2 | 2032 | 45 [40, 50] | 2.33 [2.02, 2.61] |  |  |
| car / moving | cut3r_n2/mono_depth.unidepth_v2 | 2032 | 42 [37, 46] | 2.54 [2.24, 2.85] | -3 [-5, -1] | +0.21 [+0.06, +0.38] |
| car / moving | cut3r_n4/mono_depth.unidepth_v2 | 2032 | 41 [37, 46] | 2.65 [2.25, 3.03] | -4 [-6, -1] | +0.33 [+0.09, +0.56] |
| car / moving | cut3r_n8/mono_depth.unidepth_v2 | 2032 | 41 [37, 45] | 2.63 [2.28, 3.03] | -4 [-7, -1] | +0.30 [+0.07, +0.59] |
| car / moving | cut3r_s2/mono_depth.unidepth_v2 | 2032 | 41 [37, 45] | 2.62 [2.32, 2.95] | -4 [-7, -1] | +0.29 [+0.04, +0.56] |
| car / moving | cut3r_s4/mono_depth.unidepth_v2 | 2032 | 42 [38, 46] | 2.54 [2.27, 2.87] | -3 [-6, +0] | +0.22 [+0.02, +0.46] |
| car / moving | cut3r_shuf/mono_depth.unidepth_v2 | 2032 | 42 [38, 46] | 2.51 [2.23, 2.88] | -3 [-5, +1] | +0.18 [-0.03, +0.46] |
| car / static | cut3r_n1/mono_depth.unidepth_v2 | 3162 | 44 [39, 48] | 2.45 [2.09, 2.78] |  |  |
| car / static | cut3r_n2/mono_depth.unidepth_v2 | 3162 | 41 [37, 46] | 2.69 [2.31, 3.08] | -3 [-4, -1] | +0.24 [+0.12, +0.37] |
| car / static | cut3r_n4/mono_depth.unidepth_v2 | 3162 | 41 [37, 46] | 2.71 [2.32, 3.20] | -2 [-4, -1] | +0.26 [+0.13, +0.50] |
| car / static | cut3r_n8/mono_depth.unidepth_v2 | 3162 | 40 [36, 45] | 2.79 [2.41, 3.23] | -3 [-5, -1] | +0.34 [+0.16, +0.56] |
| car / static | cut3r_s2/mono_depth.unidepth_v2 | 3162 | 41 [37, 46] | 2.63 [2.29, 3.04] | -3 [-5, -1] | +0.18 [+0.03, +0.40] |
| car / static | cut3r_s4/mono_depth.unidepth_v2 | 3162 | 42 [38, 47] | 2.60 [2.19, 3.04] | -2 [-4, +1] | +0.15 [-0.02, +0.36] |
| car / static | cut3r_shuf/mono_depth.unidepth_v2 | 3162 | 42 [38, 47] | 2.60 [2.25, 2.96] | -2 [-4, -0] | +0.15 [+0.00, +0.34] |
| car / range 0–20 m | cut3r_n1/mono_depth.unidepth_v2 | 1133 | 66 [57, 74] | 1.52 [1.27, 1.78] |  |  |
| car / range 0–20 m | cut3r_n2/mono_depth.unidepth_v2 | 1133 | 66 [58, 74] | 1.52 [1.32, 1.72] | +1 [-1, +2] | -0.00 [-0.07, +0.06] |
| car / range 0–20 m | cut3r_n4/mono_depth.unidepth_v2 | 1133 | 66 [57, 74] | 1.51 [1.31, 1.74] | +0 [-1, +2] | -0.01 [-0.08, +0.06] |
| car / range 0–20 m | cut3r_n8/mono_depth.unidepth_v2 | 1133 | 65 [57, 73] | 1.52 [1.30, 1.75] | -0 [-2, +1] | +0.00 [-0.09, +0.07] |
| car / range 0–20 m | cut3r_s2/mono_depth.unidepth_v2 | 1133 | 66 [58, 74] | 1.52 [1.26, 1.73] | +1 [-1, +3] | -0.00 [-0.11, +0.05] |
| car / range 0–20 m | cut3r_s4/mono_depth.unidepth_v2 | 1133 | 68 [61, 76] | 1.49 [1.29, 1.69] | +3 [+0, +5] | -0.02 [-0.14, +0.06] |
| car / range 0–20 m | cut3r_shuf/mono_depth.unidepth_v2 | 1133 | 68 [60, 76] | 1.45 [1.23, 1.68] | +3 [+1, +5] | -0.07 [-0.15, +0.00] |
| car / range 20–50 m | cut3r_n1/mono_depth.unidepth_v2 | 4074 | 38 [34, 42] | 2.92 [2.59, 3.34] |  |  |
| car / range 20–50 m | cut3r_n2/mono_depth.unidepth_v2 | 4074 | 34 [31, 38] | 3.30 [2.93, 3.70] | -4 [-5, -2] | +0.38 [+0.21, +0.51] |
| car / range 20–50 m | cut3r_n4/mono_depth.unidepth_v2 | 4074 | 34 [31, 38] | 3.48 [3.12, 3.92] | -4 [-6, -2] | +0.56 [+0.36, +0.74] |
| car / range 20–50 m | cut3r_n8/mono_depth.unidepth_v2 | 4074 | 34 [31, 37] | 3.56 [3.20, 3.98] | -4 [-7, -2] | +0.64 [+0.41, +0.82] |
| car / range 20–50 m | cut3r_s2/mono_depth.unidepth_v2 | 4074 | 34 [31, 37] | 3.42 [3.08, 3.85] | -4 [-6, -2] | +0.50 [+0.27, +0.72] |
| car / range 20–50 m | cut3r_s4/mono_depth.unidepth_v2 | 4074 | 35 [31, 38] | 3.34 [2.99, 3.81] | -3 [-6, -1] | +0.42 [+0.20, +0.62] |
| car / range 20–50 m | cut3r_shuf/mono_depth.unidepth_v2 | 4074 | 35 [32, 38] | 3.33 [2.95, 3.82] | -3 [-6, -1] | +0.41 [+0.21, +0.61] |
| car / ego under 0.5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 894 | 50 [40, 62] | 2.02 [1.40, 3.48] |  |  |
| car / ego under 0.5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 894 | 47 [36, 59] | 2.32 [1.55, 3.36] | -3 [-5, -1] | +0.30 [-0.22, +0.48] |
| car / ego under 0.5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 894 | 47 [37, 61] | 2.30 [1.55, 3.76] | -2 [-5, +1] | +0.28 [-0.10, +0.66] |
| car / ego under 0.5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 894 | 47 [36, 61] | 2.28 [1.56, 3.80] | -3 [-6, +1] | +0.27 [-0.11, +0.77] |
| car / ego under 0.5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 894 | 48 [37, 61] | 2.18 [1.50, 4.00] | -2 [-5, +2] | +0.16 [-0.18, +0.77] |
| car / ego under 0.5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 894 | 48 [37, 61] | 2.36 [1.51, 4.03] | -2 [-5, +2] | +0.34 [-0.11, +0.84] |
| car / ego under 0.5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 894 | 47 [36, 60] | 2.30 [1.53, 3.89] | -3 [-6, +1] | +0.29 [-0.10, +0.70] |
| car / ego 0.5–5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 1209 | 43 [37, 48] | 2.55 [2.15, 3.01] |  |  |
| car / ego 0.5–5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 1209 | 40 [35, 46] | 2.76 [2.32, 3.30] | -3 [-5, -1] | +0.21 [+0.04, +0.46] |
| car / ego 0.5–5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 1209 | 40 [34, 46] | 2.82 [2.32, 3.34] | -3 [-5, -0] | +0.27 [+0.05, +0.58] |
| car / ego 0.5–5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 1209 | 39 [33, 45] | 2.83 [2.35, 3.46] | -4 [-6, -1] | +0.28 [+0.02, +0.62] |
| car / ego 0.5–5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 1209 | 40 [35, 45] | 2.64 [2.26, 3.37] | -3 [-6, +0] | +0.09 [-0.14, +0.54] |
| car / ego 0.5–5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 1209 | 41 [36, 47] | 2.61 [2.19, 3.17] | -1 [-4, +2] | +0.07 [-0.17, +0.38] |
| car / ego 0.5–5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 1209 | 41 [35, 46] | 2.71 [2.27, 3.33] | -2 [-4, +0] | +0.16 [-0.05, +0.48] |
| car / ego 5 m/s and more | cut3r_n1/mono_depth.unidepth_v2 | 3104 | 43 [39, 47] | 2.42 [2.13, 2.64] |  |  |
| car / ego 5 m/s and more | cut3r_n2/mono_depth.unidepth_v2 | 3104 | 40 [37, 45] | 2.63 [2.35, 2.93] | -3 [-4, -1] | +0.21 [+0.10, +0.38] |
| car / ego 5 m/s and more | cut3r_n4/mono_depth.unidepth_v2 | 3104 | 40 [36, 44] | 2.70 [2.40, 3.09] | -3 [-5, -1] | +0.29 [+0.13, +0.55] |
| car / ego 5 m/s and more | cut3r_n8/mono_depth.unidepth_v2 | 3104 | 39 [36, 43] | 2.79 [2.50, 3.10] | -4 [-6, -1] | +0.37 [+0.17, +0.62] |
| car / ego 5 m/s and more | cut3r_s2/mono_depth.unidepth_v2 | 3104 | 40 [36, 43] | 2.70 [2.46, 2.93] | -3 [-6, -1] | +0.28 [+0.12, +0.50] |
| car / ego 5 m/s and more | cut3r_s4/mono_depth.unidepth_v2 | 3104 | 41 [37, 44] | 2.61 [2.38, 2.87] | -3 [-5, +0] | +0.19 [+0.05, +0.41] |
| car / ego 5 m/s and more | cut3r_shuf/mono_depth.unidepth_v2 | 3104 | 41 [37, 45] | 2.58 [2.31, 2.87] | -2 [-4, +1] | +0.16 [-0.03, +0.39] |
| pedestrian / all | cut3r_n1/mono_depth.unidepth_v2 | 1833 | 44 [37, 50] | 2.43 [1.97, 3.13] |  |  |
| pedestrian / all | cut3r_n2/mono_depth.unidepth_v2 | 1833 | 44 [38, 51] | 2.31 [1.89, 2.96] | +1 [-2, +3] | -0.12 [-0.28, +0.08] |
| pedestrian / all | cut3r_n4/mono_depth.unidepth_v2 | 1833 | 45 [39, 52] | 2.28 [1.86, 2.93] | +2 [-1, +4] | -0.16 [-0.37, +0.09] |
| pedestrian / all | cut3r_n8/mono_depth.unidepth_v2 | 1833 | 47 [41, 54] | 2.24 [1.81, 2.75] | +3 [+1, +6] | -0.20 [-0.47, +0.06] |
| pedestrian / all | cut3r_s2/mono_depth.unidepth_v2 | 1833 | 47 [41, 54] | 2.19 [1.77, 2.67] | +3 [+0, +6] | -0.24 [-0.55, +0.00] |
| pedestrian / all | cut3r_s4/mono_depth.unidepth_v2 | 1833 | 46 [40, 52] | 2.25 [1.89, 2.74] | +2 [-1, +5] | -0.18 [-0.51, +0.05] |
| pedestrian / all | cut3r_shuf/mono_depth.unidepth_v2 | 1833 | 45 [39, 52] | 2.30 [1.87, 2.90] | +2 [-1, +4] | -0.13 [-0.39, +0.10] |
| pedestrian / moving | cut3r_n1/mono_depth.unidepth_v2 | 1153 | 43 [35, 51] | 2.58 [1.94, 3.51] |  |  |
| pedestrian / moving | cut3r_n2/mono_depth.unidepth_v2 | 1153 | 42 [35, 51] | 2.54 [1.91, 3.29] | -0 [-3, +3] | -0.03 [-0.36, +0.14] |
| pedestrian / moving | cut3r_n4/mono_depth.unidepth_v2 | 1153 | 44 [37, 52] | 2.49 [1.88, 3.12] | +1 [-2, +4] | -0.09 [-0.51, +0.17] |
| pedestrian / moving | cut3r_n8/mono_depth.unidepth_v2 | 1153 | 44 [38, 53] | 2.49 [1.86, 2.99] | +2 [-1, +5] | -0.08 [-0.62, +0.18] |
| pedestrian / moving | cut3r_s2/mono_depth.unidepth_v2 | 1153 | 45 [38, 53] | 2.34 [1.81, 2.90] | +2 [-2, +5] | -0.24 [-0.77, +0.04] |
| pedestrian / moving | cut3r_s4/mono_depth.unidepth_v2 | 1153 | 44 [37, 51] | 2.38 [1.90, 2.99] | +1 [-2, +4] | -0.20 [-0.71, +0.09] |
| pedestrian / moving | cut3r_shuf/mono_depth.unidepth_v2 | 1153 | 43 [36, 51] | 2.50 [1.89, 3.23] | +0 [-3, +3] | -0.08 [-0.46, +0.25] |
| pedestrian / static | cut3r_n1/mono_depth.unidepth_v2 | 679 | 46 [37, 52] | 2.22 [1.87, 2.92] |  |  |
| pedestrian / static | cut3r_n2/mono_depth.unidepth_v2 | 679 | 47 [39, 55] | 2.10 [1.72, 2.77] | +2 [-1, +4] | -0.12 [-0.31, +0.06] |
| pedestrian / static | cut3r_n4/mono_depth.unidepth_v2 | 679 | 49 [40, 56] | 2.08 [1.69, 2.81] | +3 [+0, +6] | -0.14 [-0.37, +0.08] |
| pedestrian / static | cut3r_n8/mono_depth.unidepth_v2 | 679 | 51 [43, 58] | 1.90 [1.58, 2.60] | +6 [+2, +9] | -0.32 [-0.54, -0.06] |
| pedestrian / static | cut3r_s2/mono_depth.unidepth_v2 | 679 | 51 [42, 58] | 1.93 [1.55, 2.58] | +5 [+2, +8] | -0.29 [-0.55, -0.00] |
| pedestrian / static | cut3r_s4/mono_depth.unidepth_v2 | 679 | 49 [41, 56] | 2.05 [1.64, 2.69] | +4 [+1, +7] | -0.17 [-0.45, +0.11] |
| pedestrian / static | cut3r_shuf/mono_depth.unidepth_v2 | 679 | 49 [41, 56] | 2.05 [1.64, 2.77] | +4 [+1, +7] | -0.17 [-0.42, +0.03] |
| pedestrian / range 0–20 m | cut3r_n1/mono_depth.unidepth_v2 | 542 | 69 [59, 77] | 1.24 [0.97, 1.57] |  |  |
| pedestrian / range 0–20 m | cut3r_n2/mono_depth.unidepth_v2 | 542 | 70 [60, 78] | 1.22 [1.00, 1.59] | +1 [-3, +4] | -0.02 [-0.10, +0.08] |
| pedestrian / range 0–20 m | cut3r_n4/mono_depth.unidepth_v2 | 542 | 73 [64, 81] | 1.18 [0.94, 1.51] | +4 [+0, +8] | -0.05 [-0.19, +0.05] |
| pedestrian / range 0–20 m | cut3r_n8/mono_depth.unidepth_v2 | 542 | 75 [65, 82] | 1.15 [0.90, 1.47] | +6 [+1, +9] | -0.09 [-0.24, +0.01] |
| pedestrian / range 0–20 m | cut3r_s2/mono_depth.unidepth_v2 | 542 | 73 [63, 81] | 1.11 [0.85, 1.48] | +4 [-0, +7] | -0.13 [-0.25, -0.01] |
| pedestrian / range 0–20 m | cut3r_s4/mono_depth.unidepth_v2 | 542 | 72 [62, 80] | 1.17 [0.87, 1.52] | +3 [-2, +7] | -0.07 [-0.21, +0.05] |
| pedestrian / range 0–20 m | cut3r_shuf/mono_depth.unidepth_v2 | 542 | 73 [64, 81] | 1.15 [0.91, 1.42] | +4 [-0, +7] | -0.09 [-0.28, +0.03] |
| pedestrian / range 20–50 m | cut3r_n1/mono_depth.unidepth_v2 | 1291 | 33 [27, 39] | 3.44 [2.71, 4.57] |  |  |
| pedestrian / range 20–50 m | cut3r_n2/mono_depth.unidepth_v2 | 1291 | 33 [27, 39] | 3.37 [2.73, 4.37] | +0 [-2, +3] | -0.07 [-0.39, +0.19] |
| pedestrian / range 20–50 m | cut3r_n4/mono_depth.unidepth_v2 | 1291 | 34 [29, 39] | 3.38 [2.82, 4.17] | +1 [-2, +3] | -0.06 [-0.55, +0.27] |
| pedestrian / range 20–50 m | cut3r_n8/mono_depth.unidepth_v2 | 1291 | 35 [30, 41] | 3.27 [2.73, 3.88] | +2 [-1, +6] | -0.17 [-0.76, +0.20] |
| pedestrian / range 20–50 m | cut3r_s2/mono_depth.unidepth_v2 | 1291 | 36 [31, 41] | 3.19 [2.64, 3.87] | +3 [-1, +6] | -0.25 [-0.85, +0.11] |
| pedestrian / range 20–50 m | cut3r_s4/mono_depth.unidepth_v2 | 1291 | 35 [30, 39] | 3.13 [2.69, 3.82] | +2 [-1, +5] | -0.30 [-0.87, +0.10] |
| pedestrian / range 20–50 m | cut3r_shuf/mono_depth.unidepth_v2 | 1291 | 34 [28, 39] | 3.44 [2.83, 4.20] | +1 [-3, +4] | +0.00 [-0.52, +0.38] |
| pedestrian / ego under 0.5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 257 | 53 [29, 72] | 1.68 [0.95, 5.99] |  |  |
| pedestrian / ego under 0.5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 257 | 60 [36, 78] | 1.59 [0.99, 5.67] | +7 [+3, +12] | -0.09 [-1.02, +0.16] |
| pedestrian / ego under 0.5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 257 | 59 [34, 78] | 1.52 [0.91, 4.95] | +6 [+2, +10] | -0.16 [-0.95, +0.12] |
| pedestrian / ego under 0.5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 257 | 60 [33, 79] | 1.51 [0.86, 6.59] | +7 [+2, +11] | -0.18 [-0.77, +0.50] |
| pedestrian / ego under 0.5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 257 | 58 [30, 77] | 1.51 [0.85, 6.07] | +5 [-0, +9] | -0.17 [-0.73, +0.52] |
| pedestrian / ego under 0.5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 257 | 58 [30, 77] | 1.54 [0.85, 6.76] | +5 [-0, +9] | -0.14 [-0.57, +0.74] |
| pedestrian / ego under 0.5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 257 | 59 [31, 78] | 1.49 [0.85, 6.79] | +5 [+1, +11] | -0.19 [-0.85, +0.64] |
| pedestrian / ego 0.5–5 m/s | cut3r_n1/mono_depth.unidepth_v2 | 613 | 47 [39, 56] | 2.18 [1.62, 2.88] |  |  |
| pedestrian / ego 0.5–5 m/s | cut3r_n2/mono_depth.unidepth_v2 | 613 | 47 [39, 56] | 2.15 [1.67, 2.85] | +0 [-3, +3] | -0.04 [-0.21, +0.16] |
| pedestrian / ego 0.5–5 m/s | cut3r_n4/mono_depth.unidepth_v2 | 613 | 48 [39, 58] | 2.11 [1.62, 3.11] | +1 [-3, +4] | -0.08 [-0.25, +0.47] |
| pedestrian / ego 0.5–5 m/s | cut3r_n8/mono_depth.unidepth_v2 | 613 | 48 [40, 57] | 2.11 [1.62, 2.89] | +1 [-3, +5] | -0.08 [-0.32, +0.32] |
| pedestrian / ego 0.5–5 m/s | cut3r_s2/mono_depth.unidepth_v2 | 613 | 49 [40, 57] | 2.06 [1.56, 2.68] | +1 [-3, +5] | -0.12 [-0.40, +0.21] |
| pedestrian / ego 0.5–5 m/s | cut3r_s4/mono_depth.unidepth_v2 | 613 | 48 [39, 57] | 2.07 [1.66, 2.73] | +1 [-3, +4] | -0.11 [-0.38, +0.19] |
| pedestrian / ego 0.5–5 m/s | cut3r_shuf/mono_depth.unidepth_v2 | 613 | 48 [40, 56] | 2.14 [1.61, 3.08] | +1 [-3, +5] | -0.05 [-0.28, +0.35] |
| pedestrian / ego 5 m/s and more | cut3r_n1/mono_depth.unidepth_v2 | 963 | 39 [31, 46] | 2.88 [2.18, 3.80] |  |  |
| pedestrian / ego 5 m/s and more | cut3r_n2/mono_depth.unidepth_v2 | 963 | 38 [31, 45] | 2.78 [2.21, 3.75] | -1 [-4, +2] | -0.10 [-0.38, +0.19] |
| pedestrian / ego 5 m/s and more | cut3r_n4/mono_depth.unidepth_v2 | 963 | 40 [33, 47] | 2.66 [2.20, 3.28] | +1 [-2, +4] | -0.22 [-0.63, +0.13] |
| pedestrian / ego 5 m/s and more | cut3r_n8/mono_depth.unidepth_v2 | 963 | 43 [36, 49] | 2.60 [2.06, 3.19] | +4 [+0, +8] | -0.28 [-0.79, +0.12] |
| pedestrian / ego 5 m/s and more | cut3r_s2/mono_depth.unidepth_v2 | 963 | 43 [36, 49] | 2.49 [2.06, 3.07] | +4 [-1, +8] | -0.39 [-0.89, +0.03] |
| pedestrian / ego 5 m/s and more | cut3r_s4/mono_depth.unidepth_v2 | 963 | 41 [36, 46] | 2.59 [2.20, 3.13] | +2 [-2, +6] | -0.29 [-0.84, +0.18] |
| pedestrian / ego 5 m/s and more | cut3r_shuf/mono_depth.unidepth_v2 | 963 | 40 [33, 46] | 2.79 [2.27, 3.38] | +1 [-3, +4] | -0.09 [-0.56, +0.27] |
