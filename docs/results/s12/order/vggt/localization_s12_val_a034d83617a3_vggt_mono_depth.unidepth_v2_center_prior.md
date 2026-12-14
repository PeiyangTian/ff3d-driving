Scale tier: **LiDAR-free**; ego-pose metadata: **odometry upper bound**. Baseline is chronological n8.

# Localization per frame variant (`center_prior`, rows `s12_val_a034d83617a3_vggt_mono_depth.unidepth_v2`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

7040 scored objects from 150 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus vggt_n8/mono_depth.unidepth_v2 on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | vggt_n8/mono_depth.unidepth_v2 | 5207 | 42 [39, 46] | 2.64 [2.34, 2.95] |  |  |
| car / all | vggt_n1/mono_depth.unidepth_v2 | 5207 | 39 [35, 42] | 3.02 [2.70, 3.42] | -4 [-5, -2] | +0.38 [+0.23, +0.59] |
| car / all | vggt_n2/mono_depth.unidepth_v2 | 5207 | 39 [35, 43] | 3.00 [2.69, 3.41] | -4 [-5, -2] | +0.36 [+0.24, +0.57] |
| car / all | vggt_n4/mono_depth.unidepth_v2 | 5207 | 40 [37, 44] | 2.85 [2.53, 3.20] | -2 [-3, -1] | +0.21 [+0.11, +0.32] |
| car / all | vggt_s2/mono_depth.unidepth_v2 | 5207 | 45 [42, 49] | 2.41 [2.12, 2.77] | +3 [+2, +4] | -0.22 [-0.33, -0.10] |
| car / all | vggt_s4/mono_depth.unidepth_v2 | 5207 | 47 [43, 50] | 2.23 [1.98, 2.57] | +4 [+3, +6] | -0.41 [-0.55, -0.24] |
| car / all | vggt_shuf/mono_depth.unidepth_v2 | 5207 | 43 [39, 46] | 2.63 [2.34, 2.93] | +0 [+0, +0] | -0.01 [-0.02, +0.02] |
| car / moving | vggt_n8/mono_depth.unidepth_v2 | 2032 | 38 [34, 42] | 3.13 [2.76, 3.74] |  |  |
| car / moving | vggt_n1/mono_depth.unidepth_v2 | 2032 | 38 [34, 42] | 3.11 [2.67, 3.61] | +0 [-3, +3] | -0.02 [-0.38, +0.27] |
| car / moving | vggt_n2/mono_depth.unidepth_v2 | 2032 | 38 [34, 42] | 3.24 [2.76, 3.76] | -0 [-3, +2] | +0.11 [-0.20, +0.32] |
| car / moving | vggt_n4/mono_depth.unidepth_v2 | 2032 | 38 [34, 42] | 3.21 [2.72, 3.60] | +0 [-2, +2] | +0.08 [-0.19, +0.16] |
| car / moving | vggt_s2/mono_depth.unidepth_v2 | 2032 | 39 [35, 44] | 3.15 [2.69, 3.78] | +1 [-1, +3] | +0.02 [-0.20, +0.16] |
| car / moving | vggt_s4/mono_depth.unidepth_v2 | 2032 | 39 [35, 44] | 2.97 [2.55, 3.69] | +1 [-1, +3] | -0.16 [-0.42, +0.09] |
| car / moving | vggt_shuf/mono_depth.unidepth_v2 | 2032 | 38 [34, 42] | 3.11 [2.75, 3.71] | +0 [-0, +0] | -0.02 [-0.04, +0.04] |
| car / static | vggt_n8/mono_depth.unidepth_v2 | 3162 | 45 [41, 50] | 2.34 [2.02, 2.76] |  |  |
| car / static | vggt_n1/mono_depth.unidepth_v2 | 3162 | 39 [35, 44] | 2.94 [2.59, 3.45] | -6 [-8, -4] | +0.60 [+0.44, +0.84] |
| car / static | vggt_n2/mono_depth.unidepth_v2 | 3162 | 40 [35, 44] | 2.89 [2.49, 3.36] | -6 [-8, -4] | +0.55 [+0.40, +0.76] |
| car / static | vggt_n4/mono_depth.unidepth_v2 | 3162 | 42 [37, 47] | 2.65 [2.26, 3.10] | -3 [-5, -2] | +0.31 [+0.17, +0.44] |
| car / static | vggt_s2/mono_depth.unidepth_v2 | 3162 | 49 [45, 54] | 2.06 [1.73, 2.44] | +4 [+2, +6] | -0.28 [-0.40, -0.16] |
| car / static | vggt_s4/mono_depth.unidepth_v2 | 3162 | 52 [47, 57] | 1.86 [1.59, 2.19] | +6 [+4, +9] | -0.48 [-0.63, -0.33] |
| car / static | vggt_shuf/mono_depth.unidepth_v2 | 3162 | 46 [41, 50] | 2.33 [1.99, 2.75] | +0 [+0, +0] | -0.00 [-0.03, +0.02] |
| car / range 0–20 m | vggt_n8/mono_depth.unidepth_v2 | 1133 | 82 [77, 86] | 0.81 [0.75, 0.87] |  |  |
| car / range 0–20 m | vggt_n1/mono_depth.unidepth_v2 | 1133 | 80 [75, 84] | 0.86 [0.77, 0.96] | -2 [-4, -0] | +0.05 [-0.02, +0.15] |
| car / range 0–20 m | vggt_n2/mono_depth.unidepth_v2 | 1133 | 82 [77, 86] | 0.85 [0.77, 0.94] | -0 [-2, +1] | +0.04 [-0.02, +0.11] |
| car / range 0–20 m | vggt_n4/mono_depth.unidepth_v2 | 1133 | 83 [78, 87] | 0.82 [0.74, 0.92] | +1 [-0, +2] | +0.01 [-0.02, +0.06] |
| car / range 0–20 m | vggt_s2/mono_depth.unidepth_v2 | 1133 | 82 [77, 86] | 0.79 [0.73, 0.86] | +0 [-1, +1] | -0.02 [-0.05, +0.00] |
| car / range 0–20 m | vggt_s4/mono_depth.unidepth_v2 | 1133 | 82 [77, 86] | 0.78 [0.70, 0.86] | +0 [-2, +2] | -0.03 [-0.07, +0.01] |
| car / range 0–20 m | vggt_shuf/mono_depth.unidepth_v2 | 1133 | 82 [77, 86] | 0.81 [0.75, 0.88] | +0 [-0, +0] | +0.00 [-0.01, +0.01] |
| car / range 20–50 m | vggt_n8/mono_depth.unidepth_v2 | 4074 | 31 [28, 35] | 3.47 [3.09, 3.88] |  |  |
| car / range 20–50 m | vggt_n1/mono_depth.unidepth_v2 | 4074 | 27 [24, 31] | 3.95 [3.59, 4.35] | -4 [-6, -2] | +0.49 [+0.27, +0.73] |
| car / range 20–50 m | vggt_n2/mono_depth.unidepth_v2 | 4074 | 27 [24, 30] | 3.94 [3.57, 4.33] | -5 [-7, -3] | +0.47 [+0.27, +0.69] |
| car / range 20–50 m | vggt_n4/mono_depth.unidepth_v2 | 4074 | 29 [26, 32] | 3.70 [3.36, 4.09] | -3 [-4, -1] | +0.23 [+0.11, +0.39] |
| car / range 20–50 m | vggt_s2/mono_depth.unidepth_v2 | 4074 | 35 [31, 39] | 3.22 [2.91, 3.69] | +4 [+2, +5] | -0.24 [-0.33, -0.11] |
| car / range 20–50 m | vggt_s4/mono_depth.unidepth_v2 | 4074 | 37 [33, 41] | 2.95 [2.64, 3.45] | +6 [+4, +7] | -0.52 [-0.65, -0.32] |
| car / range 20–50 m | vggt_shuf/mono_depth.unidepth_v2 | 4074 | 32 [28, 35] | 3.46 [3.10, 3.87] | +0 [+0, +0] | -0.01 [-0.03, +0.03] |
| car / ego under 0.5 m/s | vggt_n8/mono_depth.unidepth_v2 | 894 | 43 [34, 54] | 2.82 [1.64, 4.07] |  |  |
| car / ego under 0.5 m/s | vggt_n1/mono_depth.unidepth_v2 | 894 | 43 [34, 52] | 2.79 [1.81, 4.23] | -1 [-2, +1] | -0.03 [-0.14, +0.38] |
| car / ego under 0.5 m/s | vggt_n2/mono_depth.unidepth_v2 | 894 | 42 [32, 52] | 2.94 [1.82, 4.19] | -1 [-2, -0] | +0.13 [+0.01, +0.38] |
| car / ego under 0.5 m/s | vggt_n4/mono_depth.unidepth_v2 | 894 | 43 [33, 54] | 2.87 [1.66, 4.12] | -0 [-1, +1] | +0.06 [-0.08, +0.26] |
| car / ego under 0.5 m/s | vggt_s2/mono_depth.unidepth_v2 | 894 | 44 [35, 54] | 2.75 [1.62, 4.03] | +1 [-0, +2] | -0.06 [-0.19, +0.14] |
| car / ego under 0.5 m/s | vggt_s4/mono_depth.unidepth_v2 | 894 | 43 [34, 53] | 2.80 [1.63, 4.13] | +0 [-1, +2] | -0.02 [-0.17, +0.23] |
| car / ego under 0.5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 894 | 44 [34, 54] | 2.81 [1.65, 4.06] | +0 [+0, +0] | -0.01 [-0.03, +0.03] |
| car / ego 0.5–5 m/s | vggt_n8/mono_depth.unidepth_v2 | 1209 | 42 [37, 47] | 2.51 [2.15, 3.00] |  |  |
| car / ego 0.5–5 m/s | vggt_n1/mono_depth.unidepth_v2 | 1209 | 41 [36, 45] | 2.83 [2.39, 3.30] | -1 [-4, +2] | +0.32 [-0.02, +0.53] |
| car / ego 0.5–5 m/s | vggt_n2/mono_depth.unidepth_v2 | 1209 | 41 [36, 46] | 2.78 [2.34, 3.32] | -1 [-4, +2] | +0.27 [-0.01, +0.51] |
| car / ego 0.5–5 m/s | vggt_n4/mono_depth.unidepth_v2 | 1209 | 43 [38, 48] | 2.60 [2.09, 3.24] | +1 [-1, +4] | +0.09 [-0.13, +0.32] |
| car / ego 0.5–5 m/s | vggt_s2/mono_depth.unidepth_v2 | 1209 | 46 [40, 51] | 2.35 [1.97, 2.96] | +4 [+2, +6] | -0.16 [-0.32, +0.06] |
| car / ego 0.5–5 m/s | vggt_s4/mono_depth.unidepth_v2 | 1209 | 47 [41, 51] | 2.22 [1.90, 2.73] | +5 [+2, +7] | -0.28 [-0.49, -0.09] |
| car / ego 0.5–5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 1209 | 42 [37, 47] | 2.48 [2.16, 3.03] | +0 [+0, +1] | -0.02 [-0.06, +0.04] |
| car / ego 5 m/s and more | vggt_n8/mono_depth.unidepth_v2 | 3104 | 42 [38, 46] | 2.64 [2.31, 3.00] |  |  |
| car / ego 5 m/s and more | vggt_n1/mono_depth.unidepth_v2 | 3104 | 37 [33, 41] | 3.17 [2.77, 3.61] | -6 [-8, -3] | +0.53 [+0.32, +0.77] |
| car / ego 5 m/s and more | vggt_n2/mono_depth.unidepth_v2 | 3104 | 37 [33, 41] | 3.16 [2.75, 3.58] | -5 [-8, -3] | +0.52 [+0.29, +0.73] |
| car / ego 5 m/s and more | vggt_n4/mono_depth.unidepth_v2 | 3104 | 39 [35, 42] | 2.91 [2.56, 3.30] | -4 [-5, -2] | +0.27 [+0.14, +0.40] |
| car / ego 5 m/s and more | vggt_s2/mono_depth.unidepth_v2 | 3104 | 45 [41, 50] | 2.36 [2.02, 2.77] | +3 [+1, +5] | -0.29 [-0.42, -0.13] |
| car / ego 5 m/s and more | vggt_s4/mono_depth.unidepth_v2 | 3104 | 48 [43, 52] | 2.13 [1.82, 2.53] | +6 [+3, +8] | -0.51 [-0.68, -0.29] |
| car / ego 5 m/s and more | vggt_shuf/mono_depth.unidepth_v2 | 3104 | 42 [38, 46] | 2.63 [2.30, 3.01] | +0 [-0, +0] | -0.01 [-0.03, +0.03] |
| pedestrian / all | vggt_n8/mono_depth.unidepth_v2 | 1833 | 47 [42, 52] | 2.23 [1.91, 2.63] |  |  |
| pedestrian / all | vggt_n1/mono_depth.unidepth_v2 | 1833 | 41 [36, 46] | 2.65 [2.31, 2.99] | -6 [-9, -3] | +0.42 [+0.22, +0.62] |
| pedestrian / all | vggt_n2/mono_depth.unidepth_v2 | 1833 | 43 [38, 47] | 2.50 [2.24, 2.83] | -4 [-8, -1] | +0.28 [+0.06, +0.47] |
| pedestrian / all | vggt_n4/mono_depth.unidepth_v2 | 1833 | 46 [41, 50] | 2.29 [2.02, 2.75] | -2 [-3, +0] | +0.06 [-0.05, +0.23] |
| pedestrian / all | vggt_s2/mono_depth.unidepth_v2 | 1833 | 47 [41, 52] | 2.20 [1.92, 2.66] | -1 [-2, +1] | -0.03 [-0.14, +0.11] |
| pedestrian / all | vggt_s4/mono_depth.unidepth_v2 | 1833 | 47 [41, 52] | 2.21 [1.91, 2.72] | -0 [-2, +2] | -0.01 [-0.16, +0.22] |
| pedestrian / all | vggt_shuf/mono_depth.unidepth_v2 | 1833 | 47 [42, 52] | 2.23 [1.93, 2.63] | -0 [-1, +0] | +0.00 [-0.02, +0.04] |
| pedestrian / moving | vggt_n8/mono_depth.unidepth_v2 | 1153 | 41 [35, 47] | 2.79 [2.30, 3.50] |  |  |
| pedestrian / moving | vggt_n1/mono_depth.unidepth_v2 | 1153 | 36 [31, 41] | 3.13 [2.73, 3.73] | -5 [-8, -2] | +0.35 [+0.01, +0.59] |
| pedestrian / moving | vggt_n2/mono_depth.unidepth_v2 | 1153 | 38 [32, 43] | 2.99 [2.55, 3.63] | -3 [-6, -0] | +0.20 [-0.09, +0.52] |
| pedestrian / moving | vggt_n4/mono_depth.unidepth_v2 | 1153 | 40 [34, 46] | 2.87 [2.29, 3.50] | -1 [-3, +1] | +0.08 [-0.16, +0.26] |
| pedestrian / moving | vggt_s2/mono_depth.unidepth_v2 | 1153 | 40 [34, 46] | 2.82 [2.20, 3.64] | -1 [-2, +1] | +0.03 [-0.23, +0.30] |
| pedestrian / moving | vggt_s4/mono_depth.unidepth_v2 | 1153 | 41 [35, 47] | 2.85 [2.26, 3.48] | -0 [-3, +3] | +0.06 [-0.31, +0.33] |
| pedestrian / moving | vggt_shuf/mono_depth.unidepth_v2 | 1153 | 40 [34, 46] | 2.85 [2.29, 3.54] | -1 [-1, -0] | +0.07 [-0.06, +0.07] |
| pedestrian / static | vggt_n8/mono_depth.unidepth_v2 | 679 | 58 [53, 64] | 1.62 [1.39, 1.87] |  |  |
| pedestrian / static | vggt_n1/mono_depth.unidepth_v2 | 679 | 51 [44, 58] | 1.93 [1.49, 2.38] | -8 [-12, -2] | +0.31 [-0.04, +0.64] |
| pedestrian / static | vggt_n2/mono_depth.unidepth_v2 | 679 | 52 [45, 59] | 1.92 [1.47, 2.24] | -7 [-12, -1] | +0.29 [-0.10, +0.55] |
| pedestrian / static | vggt_n4/mono_depth.unidepth_v2 | 679 | 55 [49, 61] | 1.75 [1.46, 2.03] | -3 [-6, -0] | +0.13 [-0.03, +0.24] |
| pedestrian / static | vggt_s2/mono_depth.unidepth_v2 | 679 | 58 [51, 64] | 1.63 [1.36, 1.94] | -1 [-3, +1] | +0.01 [-0.12, +0.10] |
| pedestrian / static | vggt_s4/mono_depth.unidepth_v2 | 679 | 58 [51, 63] | 1.61 [1.30, 1.93] | -1 [-3, +2] | -0.02 [-0.18, +0.15] |
| pedestrian / static | vggt_shuf/mono_depth.unidepth_v2 | 679 | 59 [53, 64] | 1.64 [1.37, 1.87] | +0 [-0, +1] | +0.01 [-0.04, +0.04] |
| pedestrian / range 0–20 m | vggt_n8/mono_depth.unidepth_v2 | 542 | 66 [57, 73] | 1.32 [1.11, 1.70] |  |  |
| pedestrian / range 0–20 m | vggt_n1/mono_depth.unidepth_v2 | 542 | 54 [42, 64] | 1.78 [1.37, 2.43] | -12 [-19, -6] | +0.46 [+0.19, +0.86] |
| pedestrian / range 0–20 m | vggt_n2/mono_depth.unidepth_v2 | 542 | 58 [46, 67] | 1.58 [1.28, 2.16] | -8 [-14, -3] | +0.26 [+0.09, +0.58] |
| pedestrian / range 0–20 m | vggt_n4/mono_depth.unidepth_v2 | 542 | 63 [54, 71] | 1.38 [1.18, 1.77] | -3 [-5, +0] | +0.06 [-0.02, +0.20] |
| pedestrian / range 0–20 m | vggt_s2/mono_depth.unidepth_v2 | 542 | 62 [53, 70] | 1.40 [1.12, 1.91] | -4 [-6, -2] | +0.08 [-0.03, +0.25] |
| pedestrian / range 0–20 m | vggt_s4/mono_depth.unidepth_v2 | 542 | 62 [52, 70] | 1.51 [1.13, 1.93] | -4 [-9, -0] | +0.19 [-0.04, +0.40] |
| pedestrian / range 0–20 m | vggt_shuf/mono_depth.unidepth_v2 | 542 | 66 [56, 72] | 1.32 [1.11, 1.68] | -0 [-1, +0] | +0.00 [-0.02, +0.03] |
| pedestrian / range 20–50 m | vggt_n8/mono_depth.unidepth_v2 | 1291 | 39 [35, 44] | 2.83 [2.49, 3.26] |  |  |
| pedestrian / range 20–50 m | vggt_n1/mono_depth.unidepth_v2 | 1291 | 36 [31, 40] | 3.11 [2.69, 3.52] | -4 [-6, -1] | +0.27 [+0.04, +0.45] |
| pedestrian / range 20–50 m | vggt_n2/mono_depth.unidepth_v2 | 1291 | 37 [32, 41] | 3.03 [2.58, 3.50] | -3 [-6, +0] | +0.19 [-0.04, +0.44] |
| pedestrian / range 20–50 m | vggt_n4/mono_depth.unidepth_v2 | 1291 | 38 [33, 43] | 2.87 [2.47, 3.35] | -1 [-3, +1] | +0.04 [-0.11, +0.20] |
| pedestrian / range 20–50 m | vggt_s2/mono_depth.unidepth_v2 | 1291 | 40 [35, 45] | 2.73 [2.31, 3.21] | +1 [-1, +2] | -0.11 [-0.29, +0.07] |
| pedestrian / range 20–50 m | vggt_s4/mono_depth.unidepth_v2 | 1291 | 41 [36, 45] | 2.72 [2.40, 3.11] | +1 [-1, +4] | -0.12 [-0.37, +0.14] |
| pedestrian / range 20–50 m | vggt_shuf/mono_depth.unidepth_v2 | 1291 | 39 [34, 44] | 2.85 [2.47, 3.29] | -0 [-1, +0] | +0.02 [-0.05, +0.06] |
| pedestrian / ego under 0.5 m/s | vggt_n8/mono_depth.unidepth_v2 | 257 | 53 [39, 64] | 1.70 [1.28, 4.00] |  |  |
| pedestrian / ego under 0.5 m/s | vggt_n1/mono_depth.unidepth_v2 | 257 | 43 [31, 55] | 2.57 [1.52, 4.07] | -10 [-16, -4] | +0.87 [-0.08, +1.46] |
| pedestrian / ego under 0.5 m/s | vggt_n2/mono_depth.unidepth_v2 | 257 | 48 [37, 60] | 2.20 [1.42, 4.08] | -5 [-9, +1] | +0.50 [-0.29, +1.08] |
| pedestrian / ego under 0.5 m/s | vggt_n4/mono_depth.unidepth_v2 | 257 | 51 [39, 62] | 1.93 [1.31, 4.04] | -2 [-6, +3] | +0.23 [-0.27, +0.57] |
| pedestrian / ego under 0.5 m/s | vggt_s2/mono_depth.unidepth_v2 | 257 | 51 [38, 63] | 1.92 [1.25, 3.95] | -2 [-5, +1] | +0.21 [-0.18, +0.89] |
| pedestrian / ego under 0.5 m/s | vggt_s4/mono_depth.unidepth_v2 | 257 | 48 [35, 61] | 2.21 [1.25, 4.23] | -5 [-12, +1] | +0.51 [-0.28, +1.53] |
| pedestrian / ego under 0.5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 257 | 52 [39, 63] | 1.70 [1.30, 3.98] | -1 [-2, +0] | +0.00 [-0.05, +0.13] |
| pedestrian / ego 0.5–5 m/s | vggt_n8/mono_depth.unidepth_v2 | 613 | 51 [40, 60] | 1.97 [1.51, 2.73] |  |  |
| pedestrian / ego 0.5–5 m/s | vggt_n1/mono_depth.unidepth_v2 | 613 | 47 [36, 56] | 2.25 [1.64, 3.06] | -4 [-9, -1] | +0.29 [+0.00, +0.52] |
| pedestrian / ego 0.5–5 m/s | vggt_n2/mono_depth.unidepth_v2 | 613 | 47 [37, 56] | 2.18 [1.61, 3.13] | -4 [-7, -1] | +0.21 [-0.05, +0.46] |
| pedestrian / ego 0.5–5 m/s | vggt_n4/mono_depth.unidepth_v2 | 613 | 49 [39, 58] | 2.03 [1.58, 2.87] | -2 [-4, +1] | +0.07 [-0.09, +0.30] |
| pedestrian / ego 0.5–5 m/s | vggt_s2/mono_depth.unidepth_v2 | 613 | 52 [41, 61] | 1.91 [1.51, 2.79] | +0 [-2, +2] | -0.06 [-0.18, +0.15] |
| pedestrian / ego 0.5–5 m/s | vggt_s4/mono_depth.unidepth_v2 | 613 | 53 [42, 63] | 1.80 [1.40, 2.62] | +2 [-1, +5] | -0.17 [-0.31, +0.13] |
| pedestrian / ego 0.5–5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 613 | 51 [40, 60] | 1.96 [1.49, 2.74] | -0 [-1, +0] | -0.01 [-0.04, +0.07] |
| pedestrian / ego 5 m/s and more | vggt_n8/mono_depth.unidepth_v2 | 963 | 43 [38, 48] | 2.56 [2.07, 2.97] |  |  |
| pedestrian / ego 5 m/s and more | vggt_n1/mono_depth.unidepth_v2 | 963 | 37 [32, 43] | 2.91 [2.43, 3.34] | -6 [-10, -2] | +0.35 [+0.13, +0.63] |
| pedestrian / ego 5 m/s and more | vggt_n2/mono_depth.unidepth_v2 | 963 | 38 [33, 44] | 2.74 [2.37, 3.34] | -5 [-9, -1] | +0.18 [-0.02, +0.56] |
| pedestrian / ego 5 m/s and more | vggt_n4/mono_depth.unidepth_v2 | 963 | 42 [36, 47] | 2.56 [2.13, 3.03] | -2 [-4, +1] | -0.00 [-0.16, +0.25] |
| pedestrian / ego 5 m/s and more | vggt_s2/mono_depth.unidepth_v2 | 963 | 43 [37, 48] | 2.42 [2.10, 2.98] | -1 [-3, +1] | -0.14 [-0.26, +0.11] |
| pedestrian / ego 5 m/s and more | vggt_s4/mono_depth.unidepth_v2 | 963 | 43 [38, 48] | 2.49 [2.14, 2.96] | -0 [-3, +2] | -0.07 [-0.29, +0.24] |
| pedestrian / ego 5 m/s and more | vggt_shuf/mono_depth.unidepth_v2 | 963 | 43 [38, 48] | 2.58 [2.06, 2.95] | +0 [-1, +1] | +0.02 [-0.05, +0.06] |
