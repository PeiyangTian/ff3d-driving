# Localization per frame variant (`center_prior`, rows `s12_val_e5b8b9bceec0_vggt_mono_depth.unidepth_v2`)

Scale tier: **LiDAR-free (metric monocular depth scale)**. Mini is smoke only; val is reporting only.

2745 scored objects from 50 scenes. Recall at 2 m and median BEV error with 95% scene-bootstrap intervals (1000 resamples); Δ: run minus vggt_n1/mono_depth.unidepth_v2 on the same objects (paired). Median error uses finite lifted predictions; recall counts failed lifts as misses.

| class / objects | run | n | R@2 | median err (m) | ΔR@2 (points) | Δ median err (m) |
|---|---|---|---|---|---|---|
| car / all | vggt_n1/mono_depth.unidepth_v2 | 1658 | 38 [31, 44] | 2.86 [2.47, 3.43] |  |  |
| car / all | vggt_n2/mono_depth.unidepth_v2 | 1658 | 38 [31, 44] | 2.98 [2.46, 3.58] | -0 [-2, +1] | +0.11 [-0.06, +0.25] |
| car / all | vggt_n4/mono_depth.unidepth_v2 | 1658 | 40 [33, 46] | 2.83 [2.31, 3.37] | +2 [-0, +3] | -0.03 [-0.30, +0.12] |
| car / all | vggt_n8/mono_depth.unidepth_v2 | 1658 | 42 [35, 47] | 2.59 [2.21, 3.06] | +3 [-0, +7] | -0.27 [-0.60, -0.02] |
| car / all | vggt_s2/mono_depth.unidepth_v2 | 1658 | 45 [39, 51] | 2.41 [1.93, 3.00] | +7 [+3, +12] | -0.45 [-0.93, -0.09] |
| car / all | vggt_s4/mono_depth.unidepth_v2 | 1658 | 48 [41, 53] | 2.13 [1.78, 2.79] | +9 [+4, +15] | -0.73 [-1.21, -0.31] |
| car / all | vggt_shuf/mono_depth.unidepth_v2 | 1658 | 42 [35, 47] | 2.62 [2.23, 3.06] | +3 [+0, +7] | -0.24 [-0.60, -0.02] |
| car / moving | vggt_n1/mono_depth.unidepth_v2 | 674 | 39 [33, 44] | 2.83 [2.46, 3.40] |  |  |
| car / moving | vggt_n2/mono_depth.unidepth_v2 | 674 | 39 [32, 45] | 2.92 [2.40, 3.61] | +0 [-2, +2] | +0.09 [-0.11, +0.33] |
| car / moving | vggt_n4/mono_depth.unidepth_v2 | 674 | 40 [34, 45] | 2.84 [2.33, 3.46] | +1 [-2, +4] | +0.01 [-0.31, +0.29] |
| car / moving | vggt_n8/mono_depth.unidepth_v2 | 674 | 39 [32, 45] | 2.91 [2.39, 3.55] | +0 [-4, +5] | +0.07 [-0.34, +0.40] |
| car / moving | vggt_s2/mono_depth.unidepth_v2 | 674 | 41 [35, 47] | 2.92 [2.28, 3.57] | +2 [-3, +7] | +0.09 [-0.38, +0.51] |
| car / moving | vggt_s4/mono_depth.unidepth_v2 | 674 | 42 [35, 48] | 2.50 [2.06, 3.25] | +4 [-2, +10] | -0.33 [-0.79, +0.23] |
| car / moving | vggt_shuf/mono_depth.unidepth_v2 | 674 | 39 [33, 45] | 2.90 [2.35, 3.55] | +0 [-4, +5] | +0.07 [-0.33, +0.40] |
| car / static | vggt_n1/mono_depth.unidepth_v2 | 979 | 38 [29, 48] | 2.87 [2.19, 3.66] |  |  |
| car / static | vggt_n2/mono_depth.unidepth_v2 | 979 | 37 [28, 47] | 2.96 [2.26, 3.71] | -1 [-2, +1] | +0.08 [-0.14, +0.26] |
| car / static | vggt_n4/mono_depth.unidepth_v2 | 979 | 40 [31, 49] | 2.80 [2.09, 3.47] | +2 [-1, +4] | -0.08 [-0.43, +0.13] |
| car / static | vggt_n8/mono_depth.unidepth_v2 | 979 | 44 [36, 52] | 2.41 [1.82, 3.01] | +6 [+2, +9] | -0.46 [-0.93, -0.15] |
| car / static | vggt_s2/mono_depth.unidepth_v2 | 979 | 49 [40, 57] | 2.08 [1.51, 2.90] | +11 [+5, +18] | -0.79 [-1.43, -0.33] |
| car / static | vggt_s4/mono_depth.unidepth_v2 | 979 | 52 [43, 60] | 1.84 [1.40, 2.62] | +13 [+7, +21] | -1.03 [-1.68, -0.52] |
| car / static | vggt_shuf/mono_depth.unidepth_v2 | 979 | 44 [35, 52] | 2.41 [1.84, 3.01] | +6 [+2, +9] | -0.46 [-0.92, -0.14] |
| car / range 0–20 m | vggt_n1/mono_depth.unidepth_v2 | 313 | 82 [72, 90] | 0.75 [0.63, 1.04] |  |  |
| car / range 0–20 m | vggt_n2/mono_depth.unidepth_v2 | 313 | 83 [73, 91] | 0.76 [0.68, 1.03] | +1 [-2, +4] | +0.02 [-0.08, +0.10] |
| car / range 0–20 m | vggt_n4/mono_depth.unidepth_v2 | 313 | 84 [74, 92] | 0.76 [0.69, 1.03] | +2 [-2, +5] | +0.02 [-0.19, +0.13] |
| car / range 0–20 m | vggt_n8/mono_depth.unidepth_v2 | 313 | 83 [72, 91] | 0.79 [0.66, 0.98] | +0 [-4, +5] | +0.04 [-0.26, +0.15] |
| car / range 0–20 m | vggt_s2/mono_depth.unidepth_v2 | 313 | 83 [72, 91] | 0.77 [0.67, 0.93] | +1 [-4, +5] | +0.03 [-0.27, +0.14] |
| car / range 0–20 m | vggt_s4/mono_depth.unidepth_v2 | 313 | 84 [72, 92] | 0.76 [0.61, 0.85] | +2 [-4, +6] | +0.01 [-0.35, +0.13] |
| car / range 0–20 m | vggt_shuf/mono_depth.unidepth_v2 | 313 | 83 [72, 91] | 0.79 [0.67, 0.99] | +0 [-4, +5] | +0.04 [-0.26, +0.15] |
| car / range 20–50 m | vggt_n1/mono_depth.unidepth_v2 | 1345 | 28 [22, 34] | 3.61 [3.15, 4.11] |  |  |
| car / range 20–50 m | vggt_n2/mono_depth.unidepth_v2 | 1345 | 27 [21, 33] | 3.71 [3.18, 4.29] | -1 [-2, +1] | +0.11 [-0.06, +0.30] |
| car / range 20–50 m | vggt_n4/mono_depth.unidepth_v2 | 1345 | 29 [24, 35] | 3.46 [3.03, 4.03] | +1 [-1, +3] | -0.15 [-0.41, +0.14] |
| car / range 20–50 m | vggt_n8/mono_depth.unidepth_v2 | 1345 | 32 [27, 37] | 3.13 [2.83, 3.68] | +4 [-0, +8] | -0.48 [-0.82, -0.10] |
| car / range 20–50 m | vggt_s2/mono_depth.unidepth_v2 | 1345 | 37 [30, 43] | 3.04 [2.63, 3.56] | +9 [+4, +15] | -0.57 [-1.03, -0.16] |
| car / range 20–50 m | vggt_s4/mono_depth.unidepth_v2 | 1345 | 39 [32, 45] | 2.79 [2.28, 3.26] | +11 [+5, +18] | -0.82 [-1.43, -0.38] |
| car / range 20–50 m | vggt_shuf/mono_depth.unidepth_v2 | 1345 | 32 [27, 37] | 3.12 [2.84, 3.71] | +4 [+0, +8] | -0.49 [-0.81, -0.10] |
| car / ego under 0.5 m/s | vggt_n1/mono_depth.unidepth_v2 | 305 | 43 [17, 57] | 2.58 [1.20, 5.47] |  |  |
| car / ego under 0.5 m/s | vggt_n2/mono_depth.unidepth_v2 | 305 | 41 [13, 55] | 2.79 [1.38, 5.36] | -2 [-5, -1] | +0.20 [-0.23, +0.52] |
| car / ego under 0.5 m/s | vggt_n4/mono_depth.unidepth_v2 | 305 | 43 [15, 57] | 2.74 [1.36, 5.44] | +0 [-4, +2] | +0.16 [-0.41, +0.52] |
| car / ego under 0.5 m/s | vggt_n8/mono_depth.unidepth_v2 | 305 | 43 [15, 58] | 2.68 [1.39, 4.96] | +0 [-3, +2] | +0.10 [-0.44, +0.49] |
| car / ego under 0.5 m/s | vggt_s2/mono_depth.unidepth_v2 | 305 | 43 [16, 57] | 2.66 [1.33, 5.50] | +0 [-3, +2] | +0.08 [-0.37, +0.48] |
| car / ego under 0.5 m/s | vggt_s4/mono_depth.unidepth_v2 | 305 | 43 [18, 57] | 2.74 [1.35, 5.48] | -1 [-3, +3] | +0.16 [-0.50, +0.39] |
| car / ego under 0.5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 305 | 43 [15, 58] | 2.68 [1.38, 4.93] | +0 [-3, +2] | +0.10 [-0.43, +0.48] |
| car / ego 0.5–5 m/s | vggt_n1/mono_depth.unidepth_v2 | 435 | 41 [33, 50] | 2.56 [2.03, 3.21] |  |  |
| car / ego 0.5–5 m/s | vggt_n2/mono_depth.unidepth_v2 | 435 | 42 [33, 52] | 2.68 [1.91, 3.46] | +1 [-2, +3] | +0.12 [-0.17, +0.51] |
| car / ego 0.5–5 m/s | vggt_n4/mono_depth.unidepth_v2 | 435 | 43 [34, 53] | 2.64 [1.84, 3.46] | +2 [-1, +5] | +0.08 [-0.24, +0.52] |
| car / ego 0.5–5 m/s | vggt_n8/mono_depth.unidepth_v2 | 435 | 42 [33, 51] | 2.42 [1.86, 3.13] | +1 [-4, +6] | -0.14 [-0.41, +0.34] |
| car / ego 0.5–5 m/s | vggt_s2/mono_depth.unidepth_v2 | 435 | 46 [36, 57] | 2.30 [1.71, 3.12] | +5 [-1, +11] | -0.26 [-0.58, +0.29] |
| car / ego 0.5–5 m/s | vggt_s4/mono_depth.unidepth_v2 | 435 | 49 [40, 59] | 2.06 [1.53, 2.86] | +9 [+4, +14] | -0.50 [-0.84, -0.10] |
| car / ego 0.5–5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 435 | 43 [33, 52] | 2.44 [1.91, 3.11] | +2 [-4, +6] | -0.13 [-0.40, +0.35] |
| car / ego 5 m/s and more | vggt_n1/mono_depth.unidepth_v2 | 918 | 35 [29, 42] | 3.27 [2.70, 3.73] |  |  |
| car / ego 5 m/s and more | vggt_n2/mono_depth.unidepth_v2 | 918 | 35 [29, 41] | 3.23 [2.69, 3.82] | -0 [-2, +2] | -0.04 [-0.20, +0.21] |
| car / ego 5 m/s and more | vggt_n4/mono_depth.unidepth_v2 | 918 | 37 [32, 42] | 2.94 [2.47, 3.47] | +2 [-1, +4] | -0.33 [-0.54, -0.02] |
| car / ego 5 m/s and more | vggt_n8/mono_depth.unidepth_v2 | 918 | 41 [34, 45] | 2.65 [2.31, 3.24] | +5 [+0, +11] | -0.63 [-0.98, -0.15] |
| car / ego 5 m/s and more | vggt_s2/mono_depth.unidepth_v2 | 918 | 46 [38, 52] | 2.36 [1.88, 3.21] | +11 [+3, +18] | -0.91 [-1.54, -0.16] |
| car / ego 5 m/s and more | vggt_s4/mono_depth.unidepth_v2 | 918 | 49 [40, 55] | 2.09 [1.68, 2.79] | +13 [+5, +22] | -1.18 [-1.80, -0.49] |
| car / ego 5 m/s and more | vggt_shuf/mono_depth.unidepth_v2 | 918 | 41 [34, 46] | 2.65 [2.31, 3.25] | +5 [+0, +10] | -0.62 [-0.97, -0.15] |
| pedestrian / all | vggt_n1/mono_depth.unidepth_v2 | 1087 | 42 [36, 48] | 2.52 [2.11, 2.99] |  |  |
| pedestrian / all | vggt_n2/mono_depth.unidepth_v2 | 1087 | 44 [37, 49] | 2.39 [2.03, 2.77] | +1 [-0, +3] | -0.14 [-0.29, +0.02] |
| pedestrian / all | vggt_n4/mono_depth.unidepth_v2 | 1087 | 48 [41, 54] | 2.14 [1.80, 2.59] | +6 [+3, +8] | -0.38 [-0.57, -0.21] |
| pedestrian / all | vggt_n8/mono_depth.unidepth_v2 | 1087 | 50 [43, 56] | 2.02 [1.70, 2.52] | +8 [+4, +11] | -0.51 [-0.70, -0.26] |
| pedestrian / all | vggt_s2/mono_depth.unidepth_v2 | 1087 | 50 [42, 56] | 2.02 [1.68, 2.42] | +8 [+4, +12] | -0.51 [-0.73, -0.29] |
| pedestrian / all | vggt_s4/mono_depth.unidepth_v2 | 1087 | 50 [42, 56] | 1.99 [1.64, 2.53] | +8 [+4, +12] | -0.53 [-0.82, -0.21] |
| pedestrian / all | vggt_shuf/mono_depth.unidepth_v2 | 1087 | 50 [43, 56] | 2.01 [1.70, 2.52] | +8 [+4, +11] | -0.51 [-0.70, -0.26] |
| pedestrian / moving | vggt_n1/mono_depth.unidepth_v2 | 638 | 37 [29, 44] | 2.92 [2.44, 3.61] |  |  |
| pedestrian / moving | vggt_n2/mono_depth.unidepth_v2 | 638 | 39 [30, 46] | 2.74 [2.26, 3.57] | +2 [-1, +4] | -0.17 [-0.34, +0.24] |
| pedestrian / moving | vggt_n4/mono_depth.unidepth_v2 | 638 | 43 [34, 50] | 2.58 [1.96, 3.50] | +6 [+2, +9] | -0.34 [-0.60, +0.14] |
| pedestrian / moving | vggt_n8/mono_depth.unidepth_v2 | 638 | 43 [34, 50] | 2.52 [1.98, 3.29] | +6 [+2, +10] | -0.39 [-0.70, +0.01] |
| pedestrian / moving | vggt_s2/mono_depth.unidepth_v2 | 638 | 43 [35, 51] | 2.33 [1.90, 3.29] | +6 [+3, +10] | -0.59 [-0.79, -0.07] |
| pedestrian / moving | vggt_s4/mono_depth.unidepth_v2 | 638 | 45 [37, 53] | 2.46 [1.79, 3.11] | +8 [+4, +13] | -0.46 [-0.89, -0.19] |
| pedestrian / moving | vggt_shuf/mono_depth.unidepth_v2 | 638 | 42 [34, 50] | 2.50 [1.96, 3.38] | +6 [+2, +9] | -0.42 [-0.70, -0.00] |
| pedestrian / static | vggt_n1/mono_depth.unidepth_v2 | 448 | 50 [41, 61] | 2.01 [1.31, 2.43] |  |  |
| pedestrian / static | vggt_n2/mono_depth.unidepth_v2 | 448 | 51 [42, 62] | 1.98 [1.37, 2.33] | +1 [-2, +4] | -0.02 [-0.27, +0.17] |
| pedestrian / static | vggt_n4/mono_depth.unidepth_v2 | 448 | 56 [49, 64] | 1.73 [1.27, 2.07] | +6 [+1, +11] | -0.28 [-0.57, +0.05] |
| pedestrian / static | vggt_n8/mono_depth.unidepth_v2 | 448 | 60 [54, 69] | 1.59 [1.22, 1.85] | +10 [+4, +16] | -0.42 [-0.78, +0.05] |
| pedestrian / static | vggt_s2/mono_depth.unidepth_v2 | 448 | 59 [51, 67] | 1.62 [1.25, 1.96] | +9 [+2, +16] | -0.39 [-0.78, +0.12] |
| pedestrian / static | vggt_s4/mono_depth.unidepth_v2 | 448 | 58 [48, 66] | 1.61 [1.20, 2.12] | +8 [-1, +15] | -0.39 [-0.85, +0.19] |
| pedestrian / static | vggt_shuf/mono_depth.unidepth_v2 | 448 | 60 [54, 68] | 1.59 [1.22, 1.87] | +11 [+5, +17] | -0.42 [-0.80, +0.05] |
| pedestrian / range 0–20 m | vggt_n1/mono_depth.unidepth_v2 | 287 | 59 [40, 71] | 1.58 [1.08, 2.49] |  |  |
| pedestrian / range 0–20 m | vggt_n2/mono_depth.unidepth_v2 | 287 | 61 [42, 73] | 1.44 [1.13, 2.18] | +2 [-2, +5] | -0.14 [-0.37, +0.06] |
| pedestrian / range 0–20 m | vggt_n4/mono_depth.unidepth_v2 | 287 | 70 [57, 78] | 1.18 [0.98, 1.74] | +11 [+3, +21] | -0.39 [-0.84, -0.10] |
| pedestrian / range 0–20 m | vggt_n8/mono_depth.unidepth_v2 | 287 | 72 [61, 79] | 1.16 [0.95, 1.62] | +13 [+5, +25] | -0.42 [-0.98, -0.13] |
| pedestrian / range 0–20 m | vggt_s2/mono_depth.unidepth_v2 | 287 | 70 [57, 77] | 1.13 [0.94, 1.66] | +11 [+3, +23] | -0.45 [-0.97, -0.08] |
| pedestrian / range 0–20 m | vggt_s4/mono_depth.unidepth_v2 | 287 | 71 [60, 78] | 1.10 [0.82, 1.69] | +12 [+4, +23] | -0.48 [-0.94, -0.14] |
| pedestrian / range 0–20 m | vggt_shuf/mono_depth.unidepth_v2 | 287 | 72 [61, 79] | 1.17 [0.93, 1.61] | +13 [+5, +25] | -0.41 [-0.96, -0.13] |
| pedestrian / range 20–50 m | vggt_n1/mono_depth.unidepth_v2 | 800 | 36 [30, 43] | 2.97 [2.47, 3.55] |  |  |
| pedestrian / range 20–50 m | vggt_n2/mono_depth.unidepth_v2 | 800 | 38 [31, 44] | 2.82 [2.43, 3.55] | +1 [-1, +4] | -0.15 [-0.27, +0.21] |
| pedestrian / range 20–50 m | vggt_n4/mono_depth.unidepth_v2 | 800 | 40 [34, 46] | 2.70 [2.22, 3.37] | +4 [+2, +6] | -0.27 [-0.46, +0.02] |
| pedestrian / range 20–50 m | vggt_n8/mono_depth.unidepth_v2 | 800 | 42 [35, 48] | 2.70 [2.07, 3.24] | +6 [+2, +10] | -0.27 [-0.57, -0.02] |
| pedestrian / range 20–50 m | vggt_s2/mono_depth.unidepth_v2 | 800 | 42 [35, 49] | 2.39 [2.07, 3.14] | +6 [+2, +10] | -0.58 [-0.82, -0.10] |
| pedestrian / range 20–50 m | vggt_s4/mono_depth.unidepth_v2 | 800 | 43 [36, 49] | 2.52 [2.08, 3.01] | +7 [+2, +12] | -0.45 [-0.91, -0.03] |
| pedestrian / range 20–50 m | vggt_shuf/mono_depth.unidepth_v2 | 800 | 42 [35, 48] | 2.69 [2.07, 3.21] | +6 [+2, +9] | -0.28 [-0.57, -0.02] |
| pedestrian / ego under 0.5 m/s | vggt_n1/mono_depth.unidepth_v2 | 124 | 45 [22, 70] | 2.57 [0.62, 5.37] |  |  |
| pedestrian / ego under 0.5 m/s | vggt_n2/mono_depth.unidepth_v2 | 124 | 49 [29, 73] | 2.06 [0.67, 4.90] | +4 [+0, +13] | -0.50 [-1.43, +0.30] |
| pedestrian / ego under 0.5 m/s | vggt_n4/mono_depth.unidepth_v2 | 124 | 52 [31, 75] | 1.84 [0.67, 4.79] | +7 [+0, +17] | -0.73 [-1.61, +0.74] |
| pedestrian / ego under 0.5 m/s | vggt_n8/mono_depth.unidepth_v2 | 124 | 52 [24, 76] | 1.74 [0.71, 4.70] | +7 [+0, +12] | -0.83 [-1.36, +0.99] |
| pedestrian / ego under 0.5 m/s | vggt_s2/mono_depth.unidepth_v2 | 124 | 51 [23, 75] | 1.73 [0.70, 4.80] | +6 [+0, +10] | -0.84 [-1.34, +0.91] |
| pedestrian / ego under 0.5 m/s | vggt_s4/mono_depth.unidepth_v2 | 124 | 52 [20, 74] | 1.62 [0.69, 4.96] | +6 [-4, +11] | -0.95 [-1.35, +1.25] |
| pedestrian / ego under 0.5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 124 | 52 [24, 73] | 1.70 [0.71, 4.70] | +6 [-2, +12] | -0.86 [-1.34, +0.97] |
| pedestrian / ego 0.5–5 m/s | vggt_n1/mono_depth.unidepth_v2 | 298 | 49 [29, 64] | 2.09 [1.34, 3.19] |  |  |
| pedestrian / ego 0.5–5 m/s | vggt_n2/mono_depth.unidepth_v2 | 298 | 48 [27, 63] | 2.08 [1.37, 3.44] | -1 [-5, +3] | -0.01 [-0.27, +0.29] |
| pedestrian / ego 0.5–5 m/s | vggt_n4/mono_depth.unidepth_v2 | 298 | 52 [32, 65] | 1.86 [1.26, 3.32] | +3 [-3, +10] | -0.23 [-0.55, +0.24] |
| pedestrian / ego 0.5–5 m/s | vggt_n8/mono_depth.unidepth_v2 | 298 | 54 [33, 70] | 1.80 [1.21, 3.14] | +6 [-1, +13] | -0.28 [-0.65, +0.14] |
| pedestrian / ego 0.5–5 m/s | vggt_s2/mono_depth.unidepth_v2 | 298 | 56 [35, 70] | 1.71 [1.12, 3.12] | +7 [+0, +14] | -0.38 [-0.71, +0.14] |
| pedestrian / ego 0.5–5 m/s | vggt_s4/mono_depth.unidepth_v2 | 298 | 58 [39, 72] | 1.59 [1.01, 2.87] | +9 [+2, +18] | -0.50 [-0.92, -0.09] |
| pedestrian / ego 0.5–5 m/s | vggt_shuf/mono_depth.unidepth_v2 | 298 | 54 [33, 70] | 1.82 [1.19, 3.16] | +6 [-1, +13] | -0.27 [-0.65, +0.15] |
| pedestrian / ego 5 m/s and more | vggt_n1/mono_depth.unidepth_v2 | 665 | 39 [32, 47] | 2.76 [2.15, 3.28] |  |  |
| pedestrian / ego 5 m/s and more | vggt_n2/mono_depth.unidepth_v2 | 665 | 41 [33, 49] | 2.54 [2.10, 3.17] | +2 [-0, +4] | -0.22 [-0.32, +0.06] |
| pedestrian / ego 5 m/s and more | vggt_n4/mono_depth.unidepth_v2 | 665 | 45 [39, 53] | 2.27 [1.81, 2.88] | +7 [+4, +9] | -0.49 [-0.67, -0.22] |
| pedestrian / ego 5 m/s and more | vggt_n8/mono_depth.unidepth_v2 | 665 | 47 [41, 54] | 2.13 [1.83, 2.62] | +9 [+4, +13] | -0.62 [-0.89, -0.21] |
| pedestrian / ego 5 m/s and more | vggt_s2/mono_depth.unidepth_v2 | 665 | 47 [40, 54] | 2.18 [1.83, 2.46] | +8 [+3, +13] | -0.58 [-0.94, -0.20] |
| pedestrian / ego 5 m/s and more | vggt_s4/mono_depth.unidepth_v2 | 665 | 46 [40, 53] | 2.19 [1.82, 2.59] | +8 [+2, +13] | -0.56 [-0.99, -0.08] |
| pedestrian / ego 5 m/s and more | vggt_shuf/mono_depth.unidepth_v2 | 665 | 48 [41, 55] | 2.13 [1.83, 2.64] | +9 [+4, +13] | -0.62 [-0.89, -0.21] |
