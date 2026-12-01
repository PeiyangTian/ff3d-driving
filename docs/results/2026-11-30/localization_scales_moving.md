# Localization, masks = oracle_gt, 36 clips from 4 scenes

`lifted`: share of scored ground-truth objects with a matched 3D centre (within 4 m when masks come from the detector). R@t: share within t metres in the ground plane. Error statistics are over those objects only. Radial < 0 means nearer to the camera than the box centre. Only the 36 of 47 clips where every listed run has a scale are scored.

## Surface median (`center`)

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / car | 162 | 93% | 0% | 10% | 58% | 77% | 1.85 | -1.63 | 0.39 |
| lidar_oracle/native / pedestrian | 86 | 95% | 66% | 72% | 80% | 90% | 0.14 | -0.06 | 0.07 |
| vggt/lidar / car | 162 | 100% | 2% | 13% | 33% | 60% | 3.07 | -2.60 | 0.25 |
| vggt/lidar / pedestrian | 86 | 100% | 16% | 30% | 52% | 72% | 1.85 | -0.07 | 0.06 |
| vggt/ego_motion / car | 162 | 100% | 4% | 9% | 27% | 54% | 3.59 | -3.18 | 0.24 |
| vggt/ego_motion / pedestrian | 86 | 100% | 8% | 17% | 43% | 64% | 2.64 | -0.76 | 0.06 |
| vggt/mono_depth_focal / car | 162 | 100% | 6% | 12% | 27% | 49% | 4.08 | -3.61 | 0.23 |
| vggt/mono_depth_focal / pedestrian | 86 | 100% | 14% | 24% | 44% | 67% | 2.26 | -0.21 | 0.05 |
| vggt/ground_plane / car | 162 | 100% | 1% | 1% | 9% | 32% | 5.95 | -5.74 | 0.20 |
| vggt/ground_plane / pedestrian | 86 | 100% | 6% | 16% | 24% | 65% | 3.05 | -2.59 | 0.05 |
| vggt/mono_depth / car | 162 | 100% | 3% | 5% | 15% | 37% | 4.90 | +4.51 | 0.32 |
| vggt/mono_depth / pedestrian | 86 | 100% | 5% | 9% | 14% | 30% | 7.21 | +6.98 | 0.07 |
| mast3r/lidar / car | 162 | 100% | 2% | 15% | 38% | 64% | 2.72 | -1.95 | 0.25 |
| mast3r/lidar / pedestrian | 86 | 100% | 16% | 31% | 56% | 70% | 1.78 | +0.18 | 0.05 |
| mast3r/ego_motion / car | 162 | 100% | 6% | 20% | 39% | 62% | 2.92 | -1.66 | 0.25 |
| mast3r/ego_motion / pedestrian | 86 | 100% | 9% | 19% | 41% | 70% | 2.39 | +0.14 | 0.06 |
| mast3r/mono_depth_focal / car | 162 | 100% | 6% | 12% | 31% | 52% | 3.77 | -2.92 | 0.24 |
| mast3r/mono_depth_focal / pedestrian | 86 | 100% | 7% | 19% | 36% | 62% | 3.31 | -0.63 | 0.05 |
| mast3r/ground_plane / car | 162 | 100% | 3% | 12% | 23% | 50% | 4.01 | -3.20 | 0.23 |
| mast3r/ground_plane / pedestrian | 86 | 100% | 7% | 13% | 35% | 64% | 3.01 | -0.94 | 0.06 |
| mast3r/mono_depth / car | 162 | 100% | 2% | 3% | 9% | 26% | 6.13 | +5.48 | 0.34 |
| mast3r/mono_depth / pedestrian | 86 | 100% | 3% | 5% | 6% | 21% | 7.37 | +7.22 | 0.06 |
| cut3r/lidar / car | 162 | 100% | 2% | 9% | 25% | 54% | 3.52 | -3.38 | 0.23 |
| cut3r/lidar / pedestrian | 86 | 100% | 15% | 27% | 48% | 71% | 2.08 | +0.40 | 0.05 |
| cut3r/ego_motion / car | 162 | 100% | 2% | 10% | 22% | 47% | 4.27 | -4.21 | 0.22 |
| cut3r/ego_motion / pedestrian | 86 | 100% | 12% | 27% | 47% | 70% | 2.18 | -0.46 | 0.05 |
| cut3r/mono_depth_focal / car | 162 | 100% | 4% | 15% | 27% | 52% | 3.59 | -3.44 | 0.22 |
| cut3r/mono_depth_focal / pedestrian | 86 | 100% | 3% | 17% | 33% | 52% | 3.75 | -0.02 | 0.05 |
| cut3r/ground_plane / car | 162 | 100% | 2% | 4% | 6% | 25% | 6.78 | -6.77 | 0.18 |
| cut3r/ground_plane / pedestrian | 86 | 100% | 6% | 12% | 27% | 59% | 2.92 | -2.50 | 0.04 |
| cut3r/mono_depth / car | 162 | 100% | 1% | 6% | 22% | 48% | 4.27 | +3.36 | 0.30 |
| cut3r/mono_depth / pedestrian | 86 | 100% | 1% | 2% | 8% | 29% | 7.72 | +7.28 | 0.06 |
| monst3r/lidar / car | 162 | 100% | 1% | 14% | 40% | 71% | 2.67 | -2.03 | 0.27 |
| monst3r/lidar / pedestrian | 86 | 100% | 9% | 16% | 42% | 69% | 2.51 | +1.64 | 0.06 |
| monst3r/ego_motion / car | 162 | 100% | 2% | 9% | 30% | 60% | 3.12 | -2.52 | 0.25 |
| monst3r/ego_motion / pedestrian | 86 | 100% | 9% | 15% | 38% | 69% | 2.94 | +1.61 | 0.06 |
| monst3r/mono_depth_focal / car | 162 | 100% | 1% | 8% | 30% | 61% | 3.03 | -2.63 | 0.26 |
| monst3r/mono_depth_focal / pedestrian | 86 | 100% | 1% | 12% | 26% | 60% | 3.08 | +1.56 | 0.06 |
| monst3r/ground_plane / car | 162 | 100% | 1% | 7% | 22% | 49% | 4.04 | -3.85 | 0.24 |
| monst3r/ground_plane / pedestrian | 86 | 100% | 8% | 19% | 34% | 69% | 2.81 | +0.35 | 0.05 |
| monst3r/mono_depth / car | 162 | 100% | 1% | 7% | 15% | 33% | 5.55 | +5.32 | 0.36 |
| monst3r/mono_depth / pedestrian | 86 | 100% | 6% | 7% | 10% | 19% | 8.86 | +8.69 | 0.08 |

95% intervals from 1000 bootstrap resamples of the 36 clips. Objects in one clip are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| lidar_oracle/native / car | 10% [6%, 14%] | 58% [51%, 65%] | 77% [72%, 84%] | 1.85 [1.74, 1.97] |
| lidar_oracle/native / pedestrian | 72% [63%, 79%] | 80% [69%, 88%] | 90% [81%, 95%] | 0.14 [0.12, 0.19] |
| vggt/lidar / car | 13% [8%, 17%] | 33% [26%, 41%] | 60% [52%, 68%] | 3.07 [2.61, 3.81] |
| vggt/lidar / pedestrian | 30% [12%, 50%] | 52% [30%, 73%] | 72% [52%, 88%] | 1.85 [1.01, 3.76] |
| vggt/ego_motion / car | 9% [3%, 15%] | 27% [18%, 35%] | 54% [45%, 63%] | 3.59 [2.94, 4.68] |
| vggt/ego_motion / pedestrian | 17% [6%, 29%] | 43% [26%, 59%] | 64% [45%, 82%] | 2.64 [1.45, 5.11] |
| vggt/mono_depth_focal / car | 12% [5%, 22%] | 27% [19%, 37%] | 49% [41%, 58%] | 4.08 [3.31, 4.92] |
| vggt/mono_depth_focal / pedestrian | 24% [14%, 36%] | 44% [29%, 56%] | 67% [47%, 83%] | 2.26 [1.56, 4.93] |
| vggt/ground_plane / car | 1% [0%, 3%] | 9% [5%, 15%] | 32% [24%, 42%] | 5.95 [5.03, 7.04] |
| vggt/ground_plane / pedestrian | 16% [7%, 30%] | 24% [13%, 42%] | 65% [45%, 80%] | 3.05 [2.43, 5.02] |
| vggt/mono_depth / car | 5% [1%, 9%] | 15% [8%, 23%] | 37% [26%, 48%] | 4.90 [4.07, 5.87] |
| vggt/mono_depth / pedestrian | 9% [3%, 17%] | 14% [5%, 26%] | 30% [16%, 48%] | 7.21 [4.18, 8.48] |
| mast3r/lidar / car | 15% [9%, 21%] | 38% [29%, 48%] | 64% [54%, 73%] | 2.72 [2.25, 3.31] |
| mast3r/lidar / pedestrian | 31% [17%, 42%] | 56% [39%, 69%] | 70% [56%, 79%] | 1.78 [1.49, 3.47] |
| mast3r/ego_motion / car | 20% [12%, 30%] | 39% [28%, 51%] | 62% [52%, 72%] | 2.92 [1.85, 3.85] |
| mast3r/ego_motion / pedestrian | 19% [11%, 25%] | 41% [28%, 51%] | 70% [55%, 80%] | 2.39 [1.97, 3.48] |
| mast3r/mono_depth_focal / car | 12% [5%, 20%] | 31% [23%, 42%] | 52% [42%, 61%] | 3.77 [2.72, 4.76] |
| mast3r/mono_depth_focal / pedestrian | 19% [6%, 29%] | 36% [17%, 51%] | 62% [41%, 76%] | 3.31 [1.85, 5.75] |
| mast3r/ground_plane / car | 12% [6%, 18%] | 23% [14%, 34%] | 50% [41%, 60%] | 4.01 [2.86, 4.96] |
| mast3r/ground_plane / pedestrian | 13% [5%, 24%] | 35% [22%, 47%] | 64% [48%, 77%] | 3.01 [2.24, 4.04] |
| mast3r/mono_depth / car | 3% [1%, 6%] | 9% [5%, 13%] | 26% [17%, 35%] | 6.13 [5.20, 6.83] |
| mast3r/mono_depth / pedestrian | 5% [1%, 9%] | 6% [2%, 11%] | 21% [10%, 33%] | 7.37 [5.12, 9.28] |
| cut3r/lidar / car | 9% [6%, 14%] | 25% [19%, 32%] | 54% [46%, 64%] | 3.52 [2.93, 4.79] |
| cut3r/lidar / pedestrian | 27% [19%, 37%] | 48% [33%, 59%] | 71% [56%, 84%] | 2.08 [1.62, 3.19] |
| cut3r/ego_motion / car | 10% [5%, 16%] | 22% [15%, 31%] | 47% [39%, 56%] | 4.27 [3.47, 5.44] |
| cut3r/ego_motion / pedestrian | 27% [16%, 38%] | 47% [31%, 60%] | 70% [52%, 85%] | 2.18 [1.41, 3.66] |
| cut3r/mono_depth_focal / car | 15% [8%, 24%] | 27% [19%, 38%] | 52% [43%, 62%] | 3.59 [2.84, 5.15] |
| cut3r/mono_depth_focal / pedestrian | 17% [9%, 29%] | 33% [19%, 48%] | 52% [37%, 68%] | 3.75 [2.24, 5.02] |
| cut3r/ground_plane / car | 4% [1%, 8%] | 6% [1%, 12%] | 25% [16%, 35%] | 6.78 [5.57, 9.00] |
| cut3r/ground_plane / pedestrian | 12% [3%, 24%] | 27% [12%, 39%] | 59% [42%, 75%] | 2.92 [2.19, 4.72] |
| cut3r/mono_depth / car | 6% [3%, 10%] | 22% [14%, 30%] | 48% [40%, 58%] | 4.27 [3.42, 4.94] |
| cut3r/mono_depth / pedestrian | 2% [0%, 8%] | 8% [0%, 22%] | 29% [12%, 54%] | 7.72 [3.77, 11.02] |
| monst3r/lidar / car | 14% [8%, 19%] | 40% [32%, 48%] | 71% [64%, 78%] | 2.67 [2.19, 2.98] |
| monst3r/lidar / pedestrian | 16% [11%, 21%] | 42% [30%, 52%] | 69% [56%, 79%] | 2.51 [1.94, 3.60] |
| monst3r/ego_motion / car | 9% [4%, 13%] | 30% [22%, 38%] | 60% [53%, 69%] | 3.12 [2.54, 3.79] |
| monst3r/ego_motion / pedestrian | 15% [9%, 21%] | 38% [25%, 49%] | 69% [58%, 78%] | 2.94 [2.04, 3.52] |
| monst3r/mono_depth_focal / car | 8% [4%, 12%] | 30% [23%, 39%] | 61% [54%, 69%] | 3.03 [2.63, 3.50] |
| monst3r/mono_depth_focal / pedestrian | 12% [5%, 19%] | 26% [15%, 38%] | 60% [51%, 69%] | 3.08 [2.41, 3.93] |
| monst3r/ground_plane / car | 7% [3%, 12%] | 22% [13%, 31%] | 49% [39%, 60%] | 4.04 [3.08, 4.68] |
| monst3r/ground_plane / pedestrian | 19% [10%, 26%] | 34% [19%, 47%] | 69% [57%, 78%] | 2.81 [2.29, 3.73] |
| monst3r/mono_depth / car | 7% [3%, 11%] | 15% [10%, 21%] | 33% [25%, 41%] | 5.55 [4.80, 6.44] |
| monst3r/mono_depth / pedestrian | 7% [0%, 15%] | 10% [1%, 24%] | 19% [5%, 39%] | 8.86 [5.67, 10.69] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| vggt/lidar − vggt/ego_motion / car | +7 [-1, +15] | -0.53 [-1.19, +0.02] |
| vggt/lidar − vggt/ego_motion / pedestrian | +9 [-4, +20] | -0.80 [-1.86, -0.05] |
| vggt/lidar − vggt/mono_depth_focal / car | +6 [+0, +13] | -1.01 [-1.72, -0.22] |
| vggt/lidar − vggt/mono_depth_focal / pedestrian | +8 [-7, +22] | -0.41 [-1.26, +0.48] |
| vggt/lidar − vggt/ground_plane / car | +24 [+18, +31] | -2.89 [-3.54, -2.29] |
| vggt/lidar − vggt/ground_plane / pedestrian | +28 [+0, +52] | -1.20 [-2.18, +0.05] |
| vggt/lidar − vggt/mono_depth / car | +19 [+7, +30] | -1.83 [-3.09, -0.41] |
| vggt/lidar − vggt/mono_depth / pedestrian | +38 [+6, +65] | -5.36 [-7.34, -0.68] |
| vggt/ego_motion − vggt/mono_depth_focal / car | -1 [-11, +9] | -0.49 [-1.31, +0.67] |
| vggt/ego_motion − vggt/mono_depth_focal / pedestrian | -1 [-16, +12] | +0.38 [-0.58, +1.71] |
| vggt/ego_motion − vggt/ground_plane / car | +17 [+10, +25] | -2.36 [-3.21, -1.47] |
| vggt/ego_motion − vggt/ground_plane / pedestrian | +19 [-3, +39] | -0.41 [-1.35, +1.18] |
| vggt/ego_motion − vggt/mono_depth / car | +12 [+2, +22] | -1.30 [-2.51, +0.03] |
| vggt/ego_motion − vggt/mono_depth / pedestrian | +29 [+3, +52] | -4.56 [-6.89, +0.53] |
| vggt/mono_depth_focal − vggt/ground_plane / car | +18 [+10, +27] | -1.87 [-2.76, -1.08] |
| vggt/mono_depth_focal − vggt/ground_plane / pedestrian | +20 [+0, +35] | -0.79 [-1.93, +0.62] |
| vggt/mono_depth_focal − vggt/mono_depth / car | +12 [-1, +26] | -0.82 [-2.27, +0.56] |
| vggt/mono_depth_focal − vggt/mono_depth / pedestrian | +30 [+4, +49] | -4.95 [-6.61, +0.13] |
| vggt/ground_plane − vggt/mono_depth / car | -6 [-15, +3] | +1.06 [-0.44, +2.56] |
| vggt/ground_plane − vggt/mono_depth / pedestrian | +10 [-6, +30] | -4.16 [-5.77, +0.15] |
| mast3r/lidar − mast3r/ego_motion / car | -1 [-7, +5] | -0.20 [-0.69, +0.34] |
| mast3r/lidar − mast3r/ego_motion / pedestrian | +15 [+3, +23] | -0.62 [-0.89, +0.71] |
| mast3r/lidar − mast3r/mono_depth_focal / car | +7 [-2, +15] | -1.06 [-1.68, -0.35] |
| mast3r/lidar − mast3r/mono_depth_focal / pedestrian | +20 [+7, +34] | -1.53 [-2.89, -0.15] |
| mast3r/lidar − mast3r/ground_plane / car | +15 [+8, +21] | -1.29 [-1.85, -0.63] |
| mast3r/lidar − mast3r/ground_plane / pedestrian | +21 [+6, +34] | -1.23 [-1.95, +0.12] |
| mast3r/lidar − mast3r/mono_depth / car | +30 [+19, +40] | -3.41 [-4.17, -2.51] |
| mast3r/lidar − mast3r/mono_depth / pedestrian | +50 [+30, +64] | -5.59 [-7.51, -2.56] |
| mast3r/ego_motion − mast3r/mono_depth_focal / car | +7 [-2, +18] | -0.85 [-1.63, -0.20] |
| mast3r/ego_motion − mast3r/mono_depth_focal / pedestrian | +5 [-8, +19] | -0.92 [-3.06, +0.39] |
| mast3r/ego_motion − mast3r/ground_plane / car | +15 [+8, +24] | -1.09 [-1.81, -0.41] |
| mast3r/ego_motion − mast3r/ground_plane / pedestrian | +6 [-1, +13] | -0.62 [-1.58, +0.18] |
| mast3r/ego_motion − mast3r/mono_depth / car | +30 [+19, +42] | -3.21 [-4.31, -2.16] |
| mast3r/ego_motion − mast3r/mono_depth / pedestrian | +35 [+20, +47] | -4.97 [-6.87, -2.53] |
| mast3r/mono_depth_focal − mast3r/ground_plane / car | +8 [+0, +17] | -0.24 [-1.02, +0.69] |
| mast3r/mono_depth_focal − mast3r/ground_plane / pedestrian | +1 [-14, +14] | +0.30 [-0.78, +2.31] |
| mast3r/mono_depth_focal − mast3r/mono_depth / car | +23 [+13, +33] | -2.36 [-3.44, -1.40] |
| mast3r/mono_depth_focal − mast3r/mono_depth / pedestrian | +30 [+8, +47] | -4.06 [-7.00, -0.48] |
| mast3r/ground_plane − mast3r/mono_depth / car | +15 [+5, +26] | -2.12 [-3.35, -1.04] |
| mast3r/ground_plane − mast3r/mono_depth / pedestrian | +29 [+13, +44] | -4.36 [-6.70, -1.30] |
| cut3r/lidar − cut3r/ego_motion / car | +4 [-6, +13] | -0.76 [-1.33, +0.03] |
| cut3r/lidar − cut3r/ego_motion / pedestrian | +1 [-6, +7] | -0.10 [-0.73, +0.55] |
| cut3r/lidar − cut3r/mono_depth_focal / car | -2 [-10, +5] | -0.07 [-0.95, +0.63] |
| cut3r/lidar − cut3r/mono_depth_focal / pedestrian | +15 [-6, +36] | -1.67 [-2.94, +0.04] |
| cut3r/lidar − cut3r/ground_plane / car | +19 [+13, +25] | -3.26 [-4.73, -2.23] |
| cut3r/lidar − cut3r/ground_plane / pedestrian | +21 [+1, +40] | -0.84 [-2.28, +0.29] |
| cut3r/lidar − cut3r/mono_depth / car | +4 [-9, +16] | -0.75 [-1.75, +0.77] |
| cut3r/lidar − cut3r/mono_depth / pedestrian | +40 [+23, +54] | -5.64 [-8.73, -1.71] |
| cut3r/ego_motion − cut3r/mono_depth_focal / car | -6 [-13, +2] | +0.69 [-0.47, +1.45] |
| cut3r/ego_motion − cut3r/mono_depth_focal / pedestrian | +14 [-7, +35] | -1.57 [-2.87, +0.29] |
| cut3r/ego_motion − cut3r/ground_plane / car | +15 [+5, +26] | -2.50 [-4.33, -1.25] |
| cut3r/ego_motion − cut3r/ground_plane / pedestrian | +20 [-1, +37] | -0.74 [-2.16, +0.75] |
| cut3r/ego_motion − cut3r/mono_depth / car | +0 [-13, +14] | +0.00 [-1.24, +1.50] |
| cut3r/ego_motion − cut3r/mono_depth / pedestrian | +38 [+19, +55] | -5.54 [-9.22, -1.40] |
| cut3r/mono_depth_focal − cut3r/ground_plane / car | +21 [+13, +31] | -3.19 [-4.67, -2.07] |
| cut3r/mono_depth_focal − cut3r/ground_plane / pedestrian | +6 [-8, +25] | +0.84 [-1.02, +1.60] |
| cut3r/mono_depth_focal − cut3r/mono_depth / car | +6 [-9, +21] | -0.68 [-1.99, +1.36] |
| cut3r/mono_depth_focal − cut3r/mono_depth / pedestrian | +24 [-1, +45] | -3.97 [-7.06, +1.13] |
| cut3r/ground_plane − cut3r/mono_depth / car | -15 [-26, -5] | +2.51 [+0.98, +4.83] |
| cut3r/ground_plane − cut3r/mono_depth / pedestrian | +19 [-7, +36] | -4.81 [-8.48, +0.48] |
| monst3r/lidar − monst3r/ego_motion / car | +10 [+2, +18] | -0.45 [-0.98, -0.07] |
| monst3r/lidar − monst3r/ego_motion / pedestrian | +3 [-4, +15] | -0.43 [-0.95, +0.35] |
| monst3r/lidar − monst3r/mono_depth_focal / car | +9 [+1, +18] | -0.36 [-0.80, +0.01] |
| monst3r/lidar − monst3r/mono_depth_focal / pedestrian | +16 [+0, +33] | -0.57 [-1.16, +0.57] |
| monst3r/lidar − monst3r/ground_plane / car | +18 [+9, +26] | -1.37 [-1.86, -0.66] |
| monst3r/lidar − monst3r/ground_plane / pedestrian | +8 [-3, +23] | -0.30 [-1.22, +0.96] |
| monst3r/lidar − monst3r/mono_depth / car | +25 [+15, +34] | -2.88 [-3.82, -2.15] |
| monst3r/lidar − monst3r/mono_depth / pedestrian | +31 [+12, +47] | -6.35 [-8.25, -2.74] |
| monst3r/ego_motion − monst3r/mono_depth_focal / car | -1 [-11, +9] | +0.09 [-0.37, +0.57] |
| monst3r/ego_motion − monst3r/mono_depth_focal / pedestrian | +13 [-6, +29] | -0.14 [-1.08, +0.85] |
| monst3r/ego_motion − monst3r/ground_plane / car | +8 [-2, +18] | -0.92 [-1.39, -0.16] |
| monst3r/ego_motion − monst3r/ground_plane / pedestrian | +5 [-5, +15] | +0.13 [-1.09, +0.92] |
| monst3r/ego_motion − monst3r/mono_depth / car | +15 [+5, +25] | -2.43 [-3.49, -1.47] |
| monst3r/ego_motion − monst3r/mono_depth / pedestrian | +28 [+9, +43] | -5.91 [-8.21, -2.57] |
| monst3r/mono_depth_focal − monst3r/ground_plane / car | +9 [+0, +16] | -1.01 [-1.49, -0.23] |
| monst3r/mono_depth_focal − monst3r/ground_plane / pedestrian | -8 [-28, +11] | +0.27 [-0.82, +1.08] |
| monst3r/mono_depth_focal − monst3r/mono_depth / car | +15 [+6, +27] | -2.52 [-3.45, -1.73] |
| monst3r/mono_depth_focal − monst3r/mono_depth / pedestrian | +15 [-3, +31] | -5.77 [-7.46, -2.10] |
| monst3r/ground_plane − monst3r/mono_depth / car | +7 [-3, +17] | -1.51 [-2.61, -0.62] |
| monst3r/ground_plane − monst3r/mono_depth / pedestrian | +23 [-2, +43] | -6.04 [-8.34, -2.01] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / 0–10 | 4 | 100% | 50% | 50% | 100% | 100% | 0.95 | -0.93 | 0.23 |
| lidar_oracle/native / 10–20 | 63 | 100% | 33% | 46% | 84% | 98% | 1.07 | -1.00 | 0.16 |
| lidar_oracle/native / 20–30 | 95 | 97% | 27% | 38% | 73% | 85% | 1.42 | -0.99 | 0.16 |
| lidar_oracle/native / 30–50 | 86 | 85% | 9% | 13% | 43% | 64% | 1.99 | -1.63 | 0.36 |
| vggt/lidar / 0–10 | 4 | 100% | 25% | 50% | 75% | 75% | 0.79 | +0.63 | 0.28 |
| vggt/lidar / 10–20 | 63 | 100% | 19% | 38% | 81% | 90% | 1.23 | -0.63 | 0.12 |
| vggt/lidar / 20–30 | 95 | 100% | 2% | 16% | 34% | 67% | 2.70 | -2.03 | 0.12 |
| vggt/lidar / 30–50 | 86 | 100% | 2% | 7% | 15% | 41% | 5.26 | -4.78 | 0.17 |
| vggt/ego_motion / 0–10 | 4 | 100% | 50% | 50% | 75% | 75% | 1.14 | +1.06 | 0.32 |
| vggt/ego_motion / 10–20 | 63 | 100% | 10% | 17% | 57% | 86% | 1.66 | -1.26 | 0.12 |
| vggt/ego_motion / 20–30 | 95 | 100% | 5% | 16% | 36% | 59% | 3.28 | -1.80 | 0.11 |
| vggt/ego_motion / 30–50 | 86 | 100% | 1% | 1% | 8% | 34% | 5.44 | -4.86 | 0.17 |
| vggt/mono_depth_focal / 0–10 | 4 | 100% | 25% | 25% | 75% | 75% | 1.59 | +0.91 | 0.22 |
| vggt/mono_depth_focal / 10–20 | 63 | 100% | 14% | 35% | 65% | 89% | 1.60 | -0.13 | 0.11 |
| vggt/mono_depth_focal / 20–30 | 95 | 100% | 8% | 16% | 32% | 60% | 3.28 | -2.70 | 0.12 |
| vggt/mono_depth_focal / 30–50 | 86 | 100% | 3% | 3% | 9% | 24% | 6.88 | -6.75 | 0.16 |
| vggt/ground_plane / 0–10 | 4 | 100% | 50% | 75% | 75% | 75% | 0.55 | +0.36 | 0.27 |
| vggt/ground_plane / 10–20 | 63 | 100% | 5% | 13% | 27% | 84% | 2.59 | -2.41 | 0.11 |
| vggt/ground_plane / 20–30 | 95 | 100% | 1% | 5% | 16% | 43% | 4.90 | -4.68 | 0.11 |
| vggt/ground_plane / 30–50 | 86 | 100% | 0% | 0% | 1% | 13% | 9.82 | -9.61 | 0.16 |
| vggt/mono_depth / 0–10 | 4 | 100% | 0% | 25% | 25% | 50% | 4.29 | +4.29 | 0.30 |
| vggt/mono_depth / 10–20 | 63 | 100% | 5% | 6% | 14% | 38% | 5.07 | +5.07 | 0.16 |
| vggt/mono_depth / 20–30 | 95 | 100% | 2% | 4% | 13% | 31% | 5.50 | +5.09 | 0.17 |
| vggt/mono_depth / 30–50 | 86 | 100% | 5% | 8% | 16% | 36% | 5.68 | +4.92 | 0.22 |
| mast3r/lidar / 0–10 | 4 | 100% | 25% | 50% | 75% | 100% | 1.29 | -0.58 | 0.13 |
| mast3r/lidar / 10–20 | 63 | 100% | 14% | 37% | 70% | 89% | 1.31 | -0.62 | 0.11 |
| mast3r/lidar / 20–30 | 95 | 100% | 7% | 20% | 51% | 67% | 2.00 | -1.06 | 0.10 |
| mast3r/lidar / 30–50 | 86 | 100% | 1% | 8% | 17% | 45% | 4.23 | -3.36 | 0.19 |
| mast3r/ego_motion / 0–10 | 4 | 100% | 25% | 50% | 75% | 100% | 0.99 | -0.26 | 0.14 |
| mast3r/ego_motion / 10–20 | 63 | 100% | 6% | 29% | 60% | 86% | 1.53 | -0.50 | 0.12 |
| mast3r/ego_motion / 20–30 | 95 | 100% | 11% | 21% | 43% | 72% | 2.53 | -0.89 | 0.10 |
| mast3r/ego_motion / 30–50 | 86 | 100% | 3% | 10% | 19% | 40% | 4.90 | -3.97 | 0.19 |
| mast3r/mono_depth_focal / 0–10 | 4 | 100% | 0% | 25% | 75% | 75% | 1.06 | +0.03 | 0.09 |
| mast3r/mono_depth_focal / 10–20 | 63 | 100% | 6% | 24% | 62% | 79% | 1.61 | -0.77 | 0.10 |
| mast3r/mono_depth_focal / 20–30 | 95 | 100% | 9% | 14% | 32% | 64% | 3.09 | -1.64 | 0.10 |
| mast3r/mono_depth_focal / 30–50 | 86 | 100% | 2% | 7% | 12% | 27% | 5.81 | -5.24 | 0.19 |
| mast3r/ground_plane / 0–10 | 4 | 100% | 25% | 50% | 100% | 100% | 0.94 | -0.34 | 0.18 |
| mast3r/ground_plane / 10–20 | 63 | 100% | 0% | 10% | 46% | 84% | 2.06 | -1.39 | 0.12 |
| mast3r/ground_plane / 20–30 | 95 | 100% | 6% | 17% | 29% | 63% | 3.06 | -1.81 | 0.10 |
| mast3r/ground_plane / 30–50 | 86 | 100% | 5% | 7% | 8% | 22% | 6.91 | -6.12 | 0.18 |
| mast3r/mono_depth / 0–10 | 4 | 100% | 0% | 0% | 25% | 50% | 4.00 | +3.11 | 0.13 |
| mast3r/mono_depth / 10–20 | 63 | 100% | 2% | 6% | 17% | 40% | 4.60 | +4.24 | 0.14 |
| mast3r/mono_depth / 20–30 | 95 | 100% | 1% | 1% | 1% | 17% | 6.87 | +6.29 | 0.14 |
| mast3r/mono_depth / 30–50 | 86 | 100% | 5% | 5% | 7% | 20% | 7.25 | +6.76 | 0.26 |
| cut3r/lidar / 0–10 | 4 | 100% | 0% | 25% | 100% | 100% | 1.67 | -0.60 | 0.12 |
| cut3r/lidar / 10–20 | 63 | 100% | 11% | 27% | 63% | 97% | 1.66 | -0.96 | 0.12 |
| cut3r/lidar / 20–30 | 95 | 100% | 7% | 18% | 32% | 66% | 3.08 | -2.08 | 0.10 |
| cut3r/lidar / 30–50 | 86 | 100% | 3% | 3% | 9% | 24% | 6.98 | -6.37 | 0.13 |
| cut3r/ego_motion / 0–10 | 4 | 100% | 0% | 25% | 75% | 100% | 1.51 | -0.50 | 0.12 |
| cut3r/ego_motion / 10–20 | 63 | 100% | 8% | 22% | 60% | 94% | 1.65 | -1.23 | 0.10 |
| cut3r/ego_motion / 20–30 | 95 | 100% | 7% | 21% | 27% | 55% | 3.63 | -2.92 | 0.11 |
| cut3r/ego_motion / 30–50 | 86 | 100% | 1% | 5% | 9% | 24% | 7.04 | -6.90 | 0.13 |
| cut3r/mono_depth_focal / 0–10 | 4 | 100% | 0% | 25% | 50% | 100% | 1.72 | +0.10 | 0.10 |
| cut3r/mono_depth_focal / 10–20 | 63 | 100% | 6% | 29% | 56% | 86% | 1.82 | -0.58 | 0.11 |
| cut3r/mono_depth_focal / 20–30 | 95 | 100% | 6% | 18% | 32% | 62% | 3.19 | -2.42 | 0.11 |
| cut3r/mono_depth_focal / 30–50 | 86 | 100% | 0% | 3% | 6% | 15% | 7.65 | -7.25 | 0.13 |
| cut3r/ground_plane / 0–10 | 4 | 100% | 0% | 25% | 50% | 100% | 1.75 | -1.73 | 0.10 |
| cut3r/ground_plane / 10–20 | 63 | 100% | 6% | 11% | 24% | 76% | 2.68 | -2.67 | 0.10 |
| cut3r/ground_plane / 20–30 | 95 | 100% | 3% | 7% | 14% | 34% | 5.28 | -5.15 | 0.09 |
| cut3r/ground_plane / 30–50 | 86 | 100% | 1% | 1% | 3% | 9% | 12.00 | -11.99 | 0.12 |
| cut3r/mono_depth / 0–10 | 4 | 100% | 0% | 0% | 25% | 50% | 3.22 | +3.17 | 0.14 |
| cut3r/mono_depth / 10–20 | 63 | 100% | 3% | 6% | 14% | 44% | 4.60 | +4.47 | 0.15 |
| cut3r/mono_depth / 20–30 | 95 | 100% | 0% | 3% | 7% | 34% | 6.36 | +5.16 | 0.15 |
| cut3r/mono_depth / 30–50 | 86 | 100% | 1% | 6% | 29% | 48% | 4.44 | +2.37 | 0.17 |
| monst3r/lidar / 0–10 | 4 | 100% | 25% | 50% | 100% | 100% | 1.22 | -0.14 | 0.19 |
| monst3r/lidar / 10–20 | 63 | 100% | 5% | 25% | 63% | 94% | 1.75 | -0.67 | 0.14 |
| monst3r/lidar / 20–30 | 95 | 100% | 4% | 13% | 44% | 71% | 2.39 | -0.97 | 0.11 |
| monst3r/lidar / 30–50 | 86 | 100% | 1% | 7% | 16% | 51% | 3.96 | -3.38 | 0.16 |
| monst3r/ego_motion / 0–10 | 4 | 100% | 25% | 50% | 100% | 100% | 0.96 | -0.18 | 0.19 |
| monst3r/ego_motion / 10–20 | 63 | 100% | 8% | 17% | 48% | 89% | 2.06 | -0.95 | 0.12 |
| monst3r/ego_motion / 20–30 | 95 | 100% | 4% | 9% | 36% | 67% | 2.96 | -0.98 | 0.11 |
| monst3r/ego_motion / 30–50 | 86 | 100% | 2% | 6% | 15% | 38% | 4.96 | -4.27 | 0.15 |
| monst3r/mono_depth_focal / 0–10 | 4 | 100% | 0% | 25% | 100% | 100% | 1.43 | -0.05 | 0.17 |
| monst3r/mono_depth_focal / 10–20 | 63 | 100% | 2% | 19% | 54% | 90% | 1.68 | -0.85 | 0.13 |
| monst3r/mono_depth_focal / 20–30 | 95 | 100% | 0% | 5% | 24% | 64% | 3.07 | -1.90 | 0.11 |
| monst3r/mono_depth_focal / 30–50 | 86 | 100% | 2% | 6% | 12% | 34% | 5.29 | -4.77 | 0.16 |
| monst3r/ground_plane / 0–10 | 4 | 100% | 25% | 25% | 100% | 100% | 1.45 | -0.84 | 0.16 |
| monst3r/ground_plane / 10–20 | 63 | 100% | 8% | 17% | 44% | 89% | 2.22 | -1.39 | 0.13 |
| monst3r/ground_plane / 20–30 | 95 | 100% | 2% | 9% | 21% | 60% | 3.65 | -2.46 | 0.10 |
| monst3r/ground_plane / 30–50 | 86 | 100% | 1% | 7% | 14% | 26% | 6.88 | -6.87 | 0.14 |
| monst3r/mono_depth / 0–10 | 4 | 100% | 0% | 25% | 50% | 50% | 3.04 | +2.96 | 0.23 |
| monst3r/mono_depth / 10–20 | 63 | 100% | 3% | 14% | 22% | 46% | 4.76 | +4.76 | 0.18 |
| monst3r/mono_depth / 20–30 | 95 | 100% | 2% | 3% | 8% | 23% | 6.54 | +6.33 | 0.15 |
| monst3r/mono_depth / 30–50 | 86 | 100% | 2% | 5% | 10% | 19% | 8.35 | +7.89 | 0.22 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / 0–40% | 42 | 83% | 10% | 19% | 33% | 52% | 2.34 | -1.92 | 0.19 |
| lidar_oracle/native / 40–60% | 33 | 91% | 12% | 21% | 61% | 76% | 1.81 | -1.11 | 0.45 |
| lidar_oracle/native / 60–80% | 40 | 88% | 25% | 32% | 75% | 78% | 1.37 | -1.05 | 0.29 |
| lidar_oracle/native / 80–100% | 133 | 99% | 29% | 38% | 74% | 93% | 1.55 | -1.06 | 0.15 |
| vggt/lidar / 0–40% | 42 | 100% | 0% | 12% | 17% | 38% | 5.26 | -4.82 | 0.13 |
| vggt/lidar / 40–60% | 33 | 100% | 3% | 6% | 21% | 45% | 4.88 | -4.20 | 0.29 |
| vggt/lidar / 60–80% | 40 | 100% | 12% | 32% | 48% | 72% | 2.09 | -1.64 | 0.24 |
| vggt/lidar / 80–100% | 133 | 100% | 8% | 20% | 50% | 74% | 2.04 | -1.19 | 0.10 |
| vggt/ego_motion / 0–40% | 42 | 100% | 2% | 7% | 17% | 33% | 6.03 | -5.48 | 0.12 |
| vggt/ego_motion / 40–60% | 33 | 100% | 0% | 6% | 21% | 30% | 5.41 | -5.38 | 0.33 |
| vggt/ego_motion / 60–80% | 40 | 100% | 5% | 10% | 32% | 72% | 2.51 | -2.12 | 0.24 |
| vggt/ego_motion / 80–100% | 133 | 100% | 8% | 15% | 40% | 67% | 2.83 | -1.57 | 0.09 |
| vggt/mono_depth_focal / 0–40% | 42 | 100% | 2% | 5% | 10% | 31% | 6.25 | -6.08 | 0.13 |
| vggt/mono_depth_focal / 40–60% | 33 | 100% | 3% | 9% | 21% | 33% | 5.42 | -5.31 | 0.27 |
| vggt/mono_depth_focal / 60–80% | 40 | 100% | 8% | 15% | 38% | 62% | 2.83 | -1.88 | 0.23 |
| vggt/mono_depth_focal / 80–100% | 133 | 100% | 12% | 23% | 42% | 66% | 2.76 | -1.44 | 0.10 |
| vggt/ground_plane / 0–40% | 42 | 100% | 0% | 0% | 5% | 19% | 7.35 | -7.33 | 0.10 |
| vggt/ground_plane / 40–60% | 33 | 100% | 0% | 3% | 3% | 21% | 8.37 | -8.36 | 0.24 |
| vggt/ground_plane / 60–80% | 40 | 100% | 5% | 5% | 12% | 48% | 4.50 | -3.83 | 0.20 |
| vggt/ground_plane / 80–100% | 133 | 100% | 3% | 10% | 21% | 56% | 3.62 | -3.10 | 0.09 |
| vggt/mono_depth / 0–40% | 42 | 100% | 5% | 7% | 21% | 45% | 4.47 | +2.65 | 0.18 |
| vggt/mono_depth / 40–60% | 33 | 100% | 9% | 12% | 24% | 42% | 4.64 | +4.49 | 0.37 |
| vggt/mono_depth / 60–80% | 40 | 100% | 0% | 5% | 8% | 32% | 5.53 | +5.51 | 0.32 |
| vggt/mono_depth / 80–100% | 133 | 100% | 3% | 5% | 12% | 30% | 5.82 | +5.61 | 0.13 |
| mast3r/lidar / 0–40% | 42 | 100% | 2% | 5% | 17% | 38% | 4.42 | -3.46 | 0.17 |
| mast3r/lidar / 40–60% | 33 | 100% | 6% | 15% | 24% | 42% | 4.48 | -4.04 | 0.28 |
| mast3r/lidar / 60–80% | 40 | 100% | 10% | 28% | 50% | 80% | 1.91 | -1.28 | 0.24 |
| mast3r/lidar / 80–100% | 133 | 100% | 8% | 25% | 56% | 76% | 1.82 | -0.91 | 0.09 |
| mast3r/ego_motion / 0–40% | 42 | 100% | 2% | 10% | 12% | 38% | 5.16 | -3.48 | 0.18 |
| mast3r/ego_motion / 40–60% | 33 | 100% | 0% | 9% | 24% | 42% | 5.18 | -3.63 | 0.28 |
| mast3r/ego_motion / 60–80% | 40 | 100% | 5% | 22% | 52% | 82% | 1.84 | -1.06 | 0.25 |
| mast3r/ego_motion / 80–100% | 133 | 100% | 11% | 25% | 48% | 73% | 2.07 | -0.83 | 0.09 |
| mast3r/mono_depth_focal / 0–40% | 42 | 100% | 2% | 7% | 17% | 33% | 5.02 | -4.33 | 0.16 |
| mast3r/mono_depth_focal / 40–60% | 33 | 100% | 0% | 9% | 12% | 33% | 5.14 | -4.76 | 0.28 |
| mast3r/mono_depth_focal / 60–80% | 40 | 100% | 2% | 18% | 42% | 70% | 2.53 | -1.31 | 0.23 |
| mast3r/mono_depth_focal / 80–100% | 133 | 100% | 10% | 17% | 41% | 63% | 2.66 | -1.36 | 0.09 |
| mast3r/ground_plane / 0–40% | 42 | 100% | 2% | 10% | 12% | 24% | 5.88 | -4.46 | 0.16 |
| mast3r/ground_plane / 40–60% | 33 | 100% | 0% | 6% | 18% | 30% | 6.90 | -6.24 | 0.28 |
| mast3r/ground_plane / 60–80% | 40 | 100% | 2% | 8% | 32% | 65% | 2.97 | -2.04 | 0.22 |
| mast3r/ground_plane / 80–100% | 133 | 100% | 7% | 16% | 33% | 68% | 2.81 | -1.79 | 0.09 |
| mast3r/mono_depth / 0–40% | 42 | 100% | 2% | 7% | 7% | 29% | 7.36 | +4.18 | 0.22 |
| mast3r/mono_depth / 40–60% | 33 | 100% | 0% | 0% | 6% | 30% | 5.08 | +4.74 | 0.39 |
| mast3r/mono_depth / 60–80% | 40 | 100% | 5% | 5% | 5% | 22% | 6.41 | +6.01 | 0.32 |
| mast3r/mono_depth / 80–100% | 133 | 100% | 2% | 3% | 9% | 22% | 6.58 | +6.26 | 0.12 |
| cut3r/lidar / 0–40% | 42 | 100% | 0% | 2% | 10% | 38% | 6.33 | -4.91 | 0.15 |
| cut3r/lidar / 40–60% | 33 | 100% | 0% | 9% | 27% | 39% | 5.78 | -5.70 | 0.21 |
| cut3r/lidar / 60–80% | 40 | 100% | 8% | 20% | 42% | 65% | 2.73 | -1.63 | 0.23 |
| cut3r/lidar / 80–100% | 133 | 100% | 11% | 20% | 39% | 71% | 2.35 | -1.76 | 0.09 |
| cut3r/ego_motion / 0–40% | 42 | 100% | 2% | 7% | 10% | 24% | 7.00 | -5.05 | 0.13 |
| cut3r/ego_motion / 40–60% | 33 | 100% | 3% | 9% | 18% | 30% | 7.72 | -7.68 | 0.19 |
| cut3r/ego_motion / 60–80% | 40 | 100% | 2% | 12% | 48% | 65% | 2.11 | -1.70 | 0.23 |
| cut3r/ego_motion / 80–100% | 133 | 100% | 8% | 21% | 35% | 68% | 2.82 | -2.20 | 0.09 |
| cut3r/mono_depth_focal / 0–40% | 42 | 100% | 0% | 2% | 2% | 24% | 5.72 | -5.10 | 0.15 |
| cut3r/mono_depth_focal / 40–60% | 33 | 100% | 0% | 9% | 18% | 42% | 5.77 | -5.69 | 0.21 |
| cut3r/mono_depth_focal / 60–80% | 40 | 100% | 2% | 20% | 40% | 52% | 3.22 | -1.10 | 0.22 |
| cut3r/mono_depth_focal / 80–100% | 133 | 100% | 7% | 20% | 37% | 64% | 2.84 | -2.08 | 0.09 |
| cut3r/ground_plane / 0–40% | 42 | 100% | 2% | 2% | 2% | 17% | 9.46 | -9.46 | 0.13 |
| cut3r/ground_plane / 40–60% | 33 | 100% | 0% | 6% | 9% | 27% | 10.26 | -10.24 | 0.17 |
| cut3r/ground_plane / 60–80% | 40 | 100% | 2% | 2% | 10% | 35% | 4.96 | -4.94 | 0.18 |
| cut3r/ground_plane / 80–100% | 133 | 100% | 5% | 9% | 19% | 47% | 4.26 | -4.14 | 0.08 |
| cut3r/mono_depth / 0–40% | 42 | 100% | 0% | 5% | 14% | 36% | 5.44 | +2.61 | 0.21 |
| cut3r/mono_depth / 40–60% | 33 | 100% | 0% | 9% | 33% | 45% | 4.73 | +2.88 | 0.28 |
| cut3r/mono_depth / 60–80% | 40 | 100% | 0% | 0% | 10% | 35% | 5.63 | +5.57 | 0.30 |
| cut3r/mono_depth / 80–100% | 133 | 100% | 2% | 5% | 16% | 44% | 4.64 | +4.40 | 0.12 |
| monst3r/lidar / 0–40% | 42 | 100% | 2% | 2% | 14% | 55% | 3.69 | -2.57 | 0.14 |
| monst3r/lidar / 40–60% | 33 | 100% | 0% | 9% | 36% | 61% | 3.65 | -1.73 | 0.31 |
| monst3r/lidar / 60–80% | 40 | 100% | 0% | 18% | 48% | 75% | 2.09 | -0.78 | 0.24 |
| monst3r/lidar / 80–100% | 133 | 100% | 6% | 19% | 47% | 76% | 2.27 | -1.25 | 0.10 |
| monst3r/ego_motion / 0–40% | 42 | 100% | 2% | 2% | 17% | 43% | 4.24 | -3.23 | 0.12 |
| monst3r/ego_motion / 40–60% | 33 | 100% | 0% | 9% | 30% | 52% | 3.99 | -2.23 | 0.29 |
| monst3r/ego_motion / 60–80% | 40 | 100% | 0% | 10% | 38% | 70% | 2.59 | -1.82 | 0.24 |
| monst3r/ego_motion / 80–100% | 133 | 100% | 8% | 14% | 37% | 71% | 2.54 | -1.74 | 0.10 |
| monst3r/mono_depth_focal / 0–40% | 42 | 100% | 0% | 0% | 7% | 38% | 4.22 | -3.47 | 0.13 |
| monst3r/mono_depth_focal / 40–60% | 33 | 100% | 0% | 3% | 21% | 52% | 3.96 | -2.62 | 0.29 |
| monst3r/mono_depth_focal / 60–80% | 40 | 100% | 2% | 12% | 32% | 70% | 2.66 | -1.15 | 0.24 |
| monst3r/mono_depth_focal / 80–100% | 133 | 100% | 2% | 13% | 36% | 68% | 2.65 | -1.80 | 0.10 |
| monst3r/ground_plane / 0–40% | 42 | 100% | 2% | 14% | 21% | 38% | 5.12 | -4.86 | 0.12 |
| monst3r/ground_plane / 40–60% | 33 | 100% | 3% | 12% | 30% | 42% | 5.96 | -4.22 | 0.27 |
| monst3r/ground_plane / 60–80% | 40 | 100% | 0% | 10% | 30% | 60% | 3.23 | -2.33 | 0.23 |
| monst3r/ground_plane / 80–100% | 133 | 100% | 5% | 10% | 25% | 64% | 3.12 | -2.52 | 0.09 |
| monst3r/mono_depth / 0–40% | 42 | 100% | 0% | 2% | 7% | 24% | 9.33 | +6.46 | 0.19 |
| monst3r/mono_depth / 40–60% | 33 | 100% | 3% | 6% | 12% | 18% | 6.85 | +6.80 | 0.40 |
| monst3r/mono_depth / 60–80% | 40 | 100% | 5% | 5% | 8% | 28% | 6.87 | +6.85 | 0.33 |
| monst3r/mono_depth / 80–100% | 133 | 100% | 2% | 9% | 17% | 32% | 5.67 | +5.59 | 0.13 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / car, static | 130 | 92% | 0% | 10% | 59% | 73% | 1.77 | -1.58 | 0.40 |
| lidar_oracle/native / car, moving | 32 | 97% | 0% | 9% | 53% | 94% | 1.99 | -1.97 | 0.28 |
| lidar_oracle/native / pedestrian, static | 30 | 97% | 67% | 77% | 83% | 90% | 0.12 | -0.08 | 0.05 |
| lidar_oracle/native / pedestrian, moving | 56 | 95% | 66% | 70% | 79% | 89% | 0.14 | -0.04 | 0.08 |
| vggt/lidar / car, static | 130 | 100% | 0% | 10% | 28% | 58% | 3.39 | -3.12 | 0.27 |
| vggt/lidar / car, moving | 32 | 100% | 9% | 25% | 53% | 69% | 1.94 | -0.35 | 0.20 |
| vggt/lidar / pedestrian, static | 30 | 100% | 30% | 50% | 70% | 73% | 1.02 | +0.04 | 0.04 |
| vggt/lidar / pedestrian, moving | 56 | 100% | 9% | 20% | 43% | 71% | 2.42 | -0.44 | 0.06 |
| vggt/ego_motion / car, static | 130 | 100% | 3% | 8% | 25% | 52% | 3.75 | -3.65 | 0.26 |
| vggt/ego_motion / car, moving | 32 | 100% | 9% | 12% | 31% | 62% | 3.24 | -1.54 | 0.21 |
| vggt/ego_motion / pedestrian, static | 30 | 100% | 13% | 27% | 60% | 73% | 1.55 | -0.99 | 0.04 |
| vggt/ego_motion / pedestrian, moving | 56 | 100% | 5% | 12% | 34% | 59% | 3.42 | -0.64 | 0.06 |
| vggt/mono_depth_focal / car, static | 130 | 100% | 6% | 11% | 22% | 44% | 4.46 | -4.46 | 0.26 |
| vggt/mono_depth_focal / car, moving | 32 | 100% | 3% | 19% | 50% | 69% | 2.02 | -0.65 | 0.20 |
| vggt/mono_depth_focal / pedestrian, static | 30 | 100% | 13% | 23% | 43% | 70% | 2.43 | +1.17 | 0.04 |
| vggt/mono_depth_focal / pedestrian, moving | 56 | 100% | 14% | 25% | 45% | 66% | 2.19 | -1.36 | 0.06 |
| vggt/ground_plane / car, static | 130 | 100% | 0% | 0% | 7% | 26% | 6.68 | -6.67 | 0.23 |
| vggt/ground_plane / car, moving | 32 | 100% | 3% | 6% | 19% | 56% | 3.20 | -2.56 | 0.18 |
| vggt/ground_plane / pedestrian, static | 30 | 100% | 10% | 17% | 20% | 73% | 2.95 | -2.59 | 0.04 |
| vggt/ground_plane / pedestrian, moving | 56 | 100% | 4% | 16% | 27% | 61% | 3.08 | -2.65 | 0.05 |
| vggt/mono_depth / car, static | 130 | 100% | 4% | 5% | 16% | 41% | 4.50 | +4.08 | 0.36 |
| vggt/mono_depth / car, moving | 32 | 100% | 0% | 3% | 9% | 22% | 8.63 | +8.62 | 0.28 |
| vggt/mono_depth / pedestrian, static | 30 | 100% | 7% | 7% | 7% | 20% | 8.24 | +8.07 | 0.06 |
| vggt/mono_depth / pedestrian, moving | 56 | 100% | 4% | 11% | 18% | 36% | 6.35 | +6.35 | 0.08 |
| mast3r/lidar / car, static | 130 | 100% | 2% | 15% | 37% | 63% | 2.72 | -2.39 | 0.28 |
| mast3r/lidar / car, moving | 32 | 100% | 6% | 16% | 44% | 66% | 2.66 | -0.25 | 0.17 |
| mast3r/lidar / pedestrian, static | 30 | 100% | 23% | 40% | 73% | 83% | 1.37 | +0.14 | 0.04 |
| mast3r/lidar / pedestrian, moving | 56 | 100% | 12% | 27% | 46% | 62% | 2.35 | +0.25 | 0.05 |
| mast3r/ego_motion / car, static | 130 | 100% | 5% | 20% | 39% | 60% | 2.97 | -1.99 | 0.28 |
| mast3r/ego_motion / car, moving | 32 | 100% | 9% | 22% | 38% | 69% | 2.52 | -0.44 | 0.16 |
| mast3r/ego_motion / pedestrian, static | 30 | 100% | 10% | 20% | 53% | 83% | 1.91 | +1.22 | 0.04 |
| mast3r/ego_motion / pedestrian, moving | 56 | 100% | 9% | 18% | 34% | 62% | 2.58 | -0.78 | 0.06 |
| mast3r/mono_depth_focal / car, static | 130 | 100% | 3% | 9% | 26% | 50% | 3.95 | -3.63 | 0.26 |
| mast3r/mono_depth_focal / car, moving | 32 | 100% | 16% | 22% | 53% | 59% | 1.99 | -0.36 | 0.16 |
| mast3r/mono_depth_focal / pedestrian, static | 30 | 100% | 13% | 33% | 57% | 83% | 1.63 | +0.86 | 0.04 |
| mast3r/mono_depth_focal / pedestrian, moving | 56 | 100% | 4% | 11% | 25% | 50% | 3.87 | -2.33 | 0.05 |
| mast3r/ground_plane / car, static | 130 | 100% | 2% | 10% | 22% | 45% | 4.26 | -3.90 | 0.26 |
| mast3r/ground_plane / car, moving | 32 | 100% | 9% | 19% | 31% | 69% | 2.55 | -0.82 | 0.15 |
| mast3r/ground_plane / pedestrian, static | 30 | 100% | 7% | 13% | 53% | 83% | 1.87 | -1.30 | 0.04 |
| mast3r/ground_plane / pedestrian, moving | 56 | 100% | 7% | 12% | 25% | 54% | 3.67 | -0.19 | 0.07 |
| mast3r/mono_depth / car, static | 130 | 100% | 2% | 2% | 6% | 25% | 5.94 | +5.24 | 0.37 |
| mast3r/mono_depth / car, moving | 32 | 100% | 3% | 6% | 19% | 31% | 7.11 | +7.11 | 0.21 |
| mast3r/mono_depth / pedestrian, static | 30 | 100% | 3% | 7% | 7% | 13% | 7.60 | +7.52 | 0.06 |
| mast3r/mono_depth / pedestrian, moving | 56 | 100% | 4% | 4% | 5% | 25% | 6.66 | +6.15 | 0.06 |
| cut3r/lidar / car, static | 130 | 100% | 3% | 9% | 24% | 50% | 4.06 | -3.84 | 0.25 |
| cut3r/lidar / car, moving | 32 | 100% | 0% | 9% | 31% | 72% | 2.54 | -2.52 | 0.15 |
| cut3r/lidar / pedestrian, static | 30 | 100% | 10% | 27% | 60% | 87% | 1.86 | +1.60 | 0.05 |
| cut3r/lidar / pedestrian, moving | 56 | 100% | 18% | 27% | 41% | 62% | 2.48 | -0.06 | 0.05 |
| cut3r/ego_motion / car, static | 130 | 100% | 2% | 9% | 22% | 42% | 4.78 | -4.70 | 0.23 |
| cut3r/ego_motion / car, moving | 32 | 100% | 0% | 12% | 22% | 69% | 2.95 | -2.95 | 0.14 |
| cut3r/ego_motion / pedestrian, static | 30 | 100% | 17% | 33% | 60% | 90% | 1.49 | +0.92 | 0.05 |
| cut3r/ego_motion / pedestrian, moving | 56 | 100% | 9% | 23% | 39% | 59% | 2.72 | -1.13 | 0.05 |
| cut3r/mono_depth_focal / car, static | 130 | 100% | 5% | 15% | 26% | 48% | 4.54 | -4.12 | 0.24 |
| cut3r/mono_depth_focal / car, moving | 32 | 100% | 3% | 12% | 31% | 72% | 2.69 | -2.67 | 0.14 |
| cut3r/mono_depth_focal / pedestrian, static | 30 | 100% | 3% | 10% | 23% | 57% | 3.70 | +3.06 | 0.05 |
| cut3r/mono_depth_focal / pedestrian, moving | 56 | 100% | 4% | 21% | 38% | 50% | 4.08 | -1.21 | 0.04 |
| cut3r/ground_plane / car, static | 130 | 100% | 2% | 4% | 6% | 23% | 7.61 | -7.60 | 0.21 |
| cut3r/ground_plane / car, moving | 32 | 100% | 3% | 3% | 6% | 34% | 4.60 | -4.60 | 0.13 |
| cut3r/ground_plane / pedestrian, static | 30 | 100% | 7% | 13% | 37% | 80% | 2.19 | -2.15 | 0.04 |
| cut3r/ground_plane / pedestrian, moving | 56 | 100% | 5% | 11% | 21% | 48% | 4.18 | -2.81 | 0.04 |
| cut3r/mono_depth / car, static | 130 | 100% | 0% | 5% | 18% | 43% | 4.73 | +3.51 | 0.33 |
| cut3r/mono_depth / car, moving | 32 | 100% | 6% | 12% | 34% | 69% | 2.71 | +2.63 | 0.19 |
| cut3r/mono_depth / pedestrian, static | 30 | 100% | 0% | 0% | 7% | 13% | 10.68 | +10.52 | 0.07 |
| cut3r/mono_depth / pedestrian, moving | 56 | 100% | 2% | 4% | 9% | 38% | 6.10 | +6.10 | 0.06 |
| monst3r/lidar / car, static | 130 | 100% | 1% | 12% | 40% | 69% | 2.73 | -1.97 | 0.29 |
| monst3r/lidar / car, moving | 32 | 100% | 0% | 19% | 38% | 78% | 2.54 | -2.23 | 0.16 |
| monst3r/lidar / pedestrian, static | 30 | 100% | 3% | 7% | 47% | 67% | 2.26 | +1.95 | 0.05 |
| monst3r/lidar / pedestrian, moving | 56 | 100% | 12% | 21% | 39% | 70% | 2.79 | +0.49 | 0.06 |
| monst3r/ego_motion / car, static | 130 | 100% | 1% | 8% | 32% | 58% | 3.18 | -2.44 | 0.28 |
| monst3r/ego_motion / car, moving | 32 | 100% | 9% | 12% | 22% | 72% | 3.06 | -2.90 | 0.17 |
| monst3r/ego_motion / pedestrian, static | 30 | 100% | 7% | 10% | 43% | 67% | 2.38 | +1.92 | 0.05 |
| monst3r/ego_motion / pedestrian, moving | 56 | 100% | 11% | 18% | 36% | 70% | 3.25 | +0.14 | 0.06 |
| monst3r/mono_depth_focal / car, static | 130 | 100% | 1% | 8% | 28% | 58% | 3.21 | -2.78 | 0.28 |
| monst3r/mono_depth_focal / car, moving | 32 | 100% | 3% | 9% | 38% | 72% | 2.50 | -2.21 | 0.17 |
| monst3r/mono_depth_focal / pedestrian, static | 30 | 100% | 0% | 7% | 20% | 60% | 3.06 | +2.97 | 0.05 |
| monst3r/mono_depth_focal / pedestrian, moving | 56 | 100% | 2% | 14% | 29% | 61% | 3.24 | -0.86 | 0.06 |
| monst3r/ground_plane / car, static | 130 | 100% | 2% | 8% | 23% | 48% | 4.14 | -3.92 | 0.26 |
| monst3r/ground_plane / car, moving | 32 | 100% | 0% | 0% | 16% | 53% | 3.91 | -3.51 | 0.16 |
| monst3r/ground_plane / pedestrian, static | 30 | 100% | 7% | 20% | 50% | 73% | 2.07 | +1.52 | 0.05 |
| monst3r/ground_plane / pedestrian, moving | 56 | 100% | 9% | 18% | 25% | 66% | 3.50 | -2.37 | 0.05 |
| monst3r/mono_depth / car, static | 130 | 100% | 0% | 3% | 8% | 26% | 5.96 | +5.53 | 0.39 |
| monst3r/mono_depth / car, moving | 32 | 100% | 3% | 22% | 41% | 59% | 3.39 | +3.34 | 0.23 |
| monst3r/mono_depth / pedestrian, static | 30 | 100% | 0% | 0% | 3% | 3% | 10.38 | +10.37 | 0.07 |
| monst3r/mono_depth / pedestrian, moving | 56 | 100% | 9% | 11% | 14% | 27% | 6.75 | +6.75 | 0.08 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| lidar_oracle/native / 0.5–5 m/s | 120 | 93% | 23% | 32% | 72% | 82% | 1.44 | -1.07 | 0.20 |
| lidar_oracle/native / 5 m/s and more | 128 | 94% | 23% | 31% | 60% | 80% | 1.72 | -1.37 | 0.19 |
| vggt/lidar / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| vggt/lidar / 0.5–5 m/s | 120 | 100% | 9% | 24% | 47% | 70% | 2.17 | -1.37 | 0.15 |
| vggt/lidar / 5 m/s and more | 128 | 100% | 5% | 14% | 34% | 59% | 3.11 | -2.61 | 0.12 |
| vggt/ego_motion / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| vggt/ego_motion / 0.5–5 m/s | 120 | 100% | 8% | 17% | 42% | 65% | 2.38 | -1.30 | 0.16 |
| vggt/ego_motion / 5 m/s and more | 128 | 100% | 4% | 7% | 23% | 50% | 4.02 | -3.53 | 0.11 |
| vggt/mono_depth_focal / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| vggt/mono_depth_focal / 0.5–5 m/s | 120 | 100% | 10% | 20% | 35% | 62% | 3.02 | -2.20 | 0.15 |
| vggt/mono_depth_focal / 5 m/s and more | 128 | 100% | 7% | 13% | 31% | 49% | 4.17 | -3.51 | 0.11 |
| vggt/ground_plane / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| vggt/ground_plane / 0.5–5 m/s | 120 | 100% | 4% | 8% | 15% | 54% | 3.61 | -3.22 | 0.12 |
| vggt/ground_plane / 5 m/s and more | 128 | 100% | 1% | 5% | 14% | 34% | 6.28 | -5.92 | 0.10 |
| vggt/mono_depth / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| vggt/mono_depth / 0.5–5 m/s | 120 | 100% | 6% | 9% | 20% | 39% | 4.84 | +4.48 | 0.21 |
| vggt/mono_depth / 5 m/s and more | 128 | 100% | 2% | 4% | 9% | 30% | 5.90 | +5.54 | 0.16 |
| mast3r/lidar / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| mast3r/lidar / 0.5–5 m/s | 120 | 100% | 8% | 22% | 45% | 68% | 2.34 | -0.97 | 0.17 |
| mast3r/lidar / 5 m/s and more | 128 | 100% | 6% | 20% | 44% | 63% | 2.62 | -1.68 | 0.11 |
| mast3r/ego_motion / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| mast3r/ego_motion / 0.5–5 m/s | 120 | 100% | 8% | 21% | 42% | 68% | 2.54 | -0.41 | 0.17 |
| mast3r/ego_motion / 5 m/s and more | 128 | 100% | 6% | 19% | 38% | 61% | 2.85 | -2.00 | 0.10 |
| mast3r/mono_depth_focal / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| mast3r/mono_depth_focal / 0.5–5 m/s | 120 | 100% | 7% | 16% | 36% | 55% | 3.37 | -1.37 | 0.15 |
| mast3r/mono_depth_focal / 5 m/s and more | 128 | 100% | 5% | 12% | 30% | 55% | 3.53 | -2.57 | 0.11 |
| mast3r/ground_plane / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| mast3r/ground_plane / 0.5–5 m/s | 120 | 100% | 4% | 14% | 38% | 62% | 2.86 | -1.10 | 0.16 |
| mast3r/ground_plane / 5 m/s and more | 128 | 100% | 5% | 10% | 18% | 48% | 4.15 | -3.50 | 0.10 |
| mast3r/mono_depth / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| mast3r/mono_depth / 0.5–5 m/s | 120 | 100% | 2% | 4% | 10% | 27% | 6.38 | +5.14 | 0.21 |
| mast3r/mono_depth / 5 m/s and more | 128 | 100% | 3% | 3% | 5% | 22% | 6.59 | +6.21 | 0.15 |
| cut3r/lidar / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| cut3r/lidar / 0.5–5 m/s | 120 | 100% | 6% | 18% | 44% | 73% | 2.38 | -1.52 | 0.15 |
| cut3r/lidar / 5 m/s and more | 128 | 100% | 8% | 12% | 23% | 48% | 4.17 | -3.40 | 0.09 |
| cut3r/ego_motion / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| cut3r/ego_motion / 0.5–5 m/s | 120 | 100% | 8% | 20% | 41% | 65% | 2.74 | -2.42 | 0.15 |
| cut3r/ego_motion / 5 m/s and more | 128 | 100% | 3% | 12% | 20% | 45% | 4.75 | -3.40 | 0.10 |
| cut3r/mono_depth_focal / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| cut3r/mono_depth_focal / 0.5–5 m/s | 120 | 100% | 5% | 22% | 37% | 62% | 2.87 | -1.74 | 0.15 |
| cut3r/mono_depth_focal / 5 m/s and more | 128 | 100% | 3% | 9% | 22% | 44% | 4.74 | -3.81 | 0.10 |
| cut3r/ground_plane / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| cut3r/ground_plane / 0.5–5 m/s | 120 | 100% | 4% | 9% | 17% | 51% | 3.82 | -3.76 | 0.13 |
| cut3r/ground_plane / 5 m/s and more | 128 | 100% | 2% | 4% | 10% | 24% | 6.78 | -6.69 | 0.08 |
| cut3r/mono_depth / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| cut3r/mono_depth / 0.5–5 m/s | 120 | 100% | 1% | 5% | 16% | 41% | 5.40 | +4.74 | 0.21 |
| cut3r/mono_depth / 5 m/s and more | 128 | 100% | 2% | 5% | 18% | 42% | 4.93 | +3.73 | 0.13 |
| monst3r/lidar / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| monst3r/lidar / 0.5–5 m/s | 120 | 100% | 2% | 12% | 44% | 75% | 2.45 | -0.83 | 0.18 |
| monst3r/lidar / 5 m/s and more | 128 | 100% | 5% | 16% | 37% | 66% | 3.01 | -1.77 | 0.12 |
| monst3r/ego_motion / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| monst3r/ego_motion / 0.5–5 m/s | 120 | 100% | 2% | 8% | 34% | 68% | 2.84 | -1.27 | 0.16 |
| monst3r/ego_motion / 5 m/s and more | 128 | 100% | 7% | 13% | 31% | 59% | 3.37 | -2.16 | 0.11 |
| monst3r/mono_depth_focal / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| monst3r/mono_depth_focal / 0.5–5 m/s | 120 | 100% | 0% | 5% | 30% | 65% | 3.06 | -1.35 | 0.17 |
| monst3r/mono_depth_focal / 5 m/s and more | 128 | 100% | 2% | 13% | 27% | 57% | 3.22 | -2.35 | 0.11 |
| monst3r/ground_plane / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| monst3r/ground_plane / 0.5–5 m/s | 120 | 100% | 3% | 14% | 33% | 66% | 2.69 | -1.95 | 0.17 |
| monst3r/ground_plane / 5 m/s and more | 128 | 100% | 4% | 8% | 19% | 47% | 4.11 | -3.94 | 0.10 |
| monst3r/mono_depth / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| monst3r/mono_depth / 0.5–5 m/s | 120 | 100% | 2% | 10% | 18% | 37% | 5.70 | +5.65 | 0.24 |
| monst3r/mono_depth / 5 m/s and more | 128 | 100% | 2% | 4% | 9% | 20% | 6.66 | +6.42 | 0.15 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / none | 53 | 96% | 0% | 11% | 57% | 75% | 1.83 | -1.61 | 0.49 |
| lidar_oracle/native / up to 2% | 34 | 85% | 18% | 21% | 68% | 82% | 1.71 | -1.63 | 0.19 |
| lidar_oracle/native / over 2% | 161 | 94% | 32% | 40% | 68% | 83% | 1.26 | -0.52 | 0.13 |
| vggt/lidar / none | 53 | 100% | 0% | 11% | 36% | 55% | 3.66 | -3.66 | 0.29 |
| vggt/lidar / up to 2% | 34 | 100% | 9% | 21% | 38% | 71% | 2.62 | -2.35 | 0.16 |
| vggt/lidar / over 2% | 161 | 100% | 9% | 21% | 42% | 66% | 2.46 | -1.29 | 0.10 |
| vggt/ego_motion / none | 53 | 100% | 0% | 0% | 21% | 45% | 4.80 | -4.77 | 0.27 |
| vggt/ego_motion / up to 2% | 34 | 100% | 6% | 9% | 35% | 65% | 2.65 | -2.40 | 0.16 |
| vggt/ego_motion / over 2% | 161 | 100% | 7% | 16% | 35% | 60% | 3.28 | -1.43 | 0.10 |
| vggt/mono_depth_focal / none | 53 | 100% | 11% | 17% | 34% | 58% | 3.48 | -3.47 | 0.29 |
| vggt/mono_depth_focal / up to 2% | 34 | 100% | 9% | 18% | 29% | 59% | 3.60 | -3.60 | 0.16 |
| vggt/mono_depth_focal / over 2% | 161 | 100% | 7% | 16% | 34% | 53% | 3.36 | -2.05 | 0.10 |
| vggt/ground_plane / none | 53 | 100% | 0% | 0% | 6% | 30% | 6.26 | -6.18 | 0.26 |
| vggt/ground_plane / up to 2% | 34 | 100% | 9% | 12% | 24% | 38% | 6.05 | -6.04 | 0.15 |
| vggt/ground_plane / over 2% | 161 | 100% | 2% | 7% | 16% | 49% | 4.29 | -3.43 | 0.09 |
| vggt/mono_depth / none | 53 | 100% | 2% | 2% | 9% | 34% | 4.83 | +4.40 | 0.39 |
| vggt/mono_depth / up to 2% | 34 | 100% | 3% | 6% | 9% | 32% | 5.53 | +5.50 | 0.22 |
| vggt/mono_depth / over 2% | 161 | 100% | 4% | 8% | 17% | 35% | 5.61 | +5.30 | 0.13 |
| mast3r/lidar / none | 53 | 100% | 0% | 13% | 34% | 62% | 2.95 | -2.93 | 0.28 |
| mast3r/lidar / up to 2% | 34 | 100% | 3% | 18% | 47% | 68% | 2.22 | -1.86 | 0.14 |
| mast3r/lidar / over 2% | 161 | 100% | 11% | 24% | 47% | 66% | 2.31 | -0.62 | 0.10 |
| mast3r/ego_motion / none | 53 | 100% | 4% | 17% | 38% | 64% | 3.06 | -2.94 | 0.28 |
| mast3r/ego_motion / up to 2% | 34 | 100% | 9% | 21% | 50% | 68% | 1.95 | -1.33 | 0.14 |
| mast3r/ego_motion / over 2% | 161 | 100% | 8% | 20% | 38% | 64% | 2.59 | -0.58 | 0.10 |
| mast3r/mono_depth_focal / none | 53 | 100% | 4% | 11% | 40% | 62% | 3.40 | -3.39 | 0.27 |
| mast3r/mono_depth_focal / up to 2% | 34 | 100% | 9% | 9% | 21% | 62% | 3.33 | -2.57 | 0.13 |
| mast3r/mono_depth_focal / over 2% | 161 | 100% | 6% | 16% | 34% | 52% | 3.62 | -1.64 | 0.09 |
| mast3r/ground_plane / none | 53 | 100% | 0% | 6% | 17% | 40% | 4.82 | -4.82 | 0.25 |
| mast3r/ground_plane / up to 2% | 34 | 100% | 6% | 6% | 29% | 62% | 3.06 | -2.68 | 0.14 |
| mast3r/ground_plane / over 2% | 161 | 100% | 6% | 16% | 30% | 58% | 3.39 | -1.27 | 0.10 |
| mast3r/mono_depth / none | 53 | 100% | 2% | 4% | 6% | 34% | 4.95 | +4.87 | 0.37 |
| mast3r/mono_depth / up to 2% | 34 | 100% | 0% | 0% | 0% | 15% | 7.04 | +7.04 | 0.19 |
| mast3r/mono_depth / over 2% | 161 | 100% | 3% | 4% | 10% | 23% | 6.63 | +6.20 | 0.13 |
| cut3r/lidar / none | 53 | 100% | 2% | 8% | 28% | 49% | 4.17 | -4.14 | 0.25 |
| cut3r/lidar / up to 2% | 34 | 100% | 12% | 15% | 24% | 65% | 2.79 | -2.69 | 0.13 |
| cut3r/lidar / over 2% | 161 | 100% | 7% | 18% | 37% | 63% | 2.93 | -1.77 | 0.09 |
| cut3r/ego_motion / none | 53 | 100% | 2% | 9% | 25% | 40% | 5.08 | -5.07 | 0.25 |
| cut3r/ego_motion / up to 2% | 34 | 100% | 0% | 12% | 26% | 56% | 3.63 | -3.57 | 0.13 |
| cut3r/ego_motion / over 2% | 161 | 100% | 7% | 19% | 33% | 60% | 3.17 | -2.22 | 0.09 |
| cut3r/mono_depth_focal / none | 53 | 100% | 6% | 23% | 38% | 57% | 3.19 | -2.98 | 0.24 |
| cut3r/mono_depth_focal / up to 2% | 34 | 100% | 6% | 18% | 26% | 59% | 3.64 | -3.33 | 0.14 |
| cut3r/mono_depth_focal / over 2% | 161 | 100% | 3% | 13% | 27% | 50% | 4.06 | -2.42 | 0.09 |
| cut3r/ground_plane / none | 53 | 100% | 4% | 6% | 6% | 25% | 7.78 | -7.77 | 0.18 |
| cut3r/ground_plane / up to 2% | 34 | 100% | 0% | 0% | 0% | 18% | 6.49 | -6.48 | 0.11 |
| cut3r/ground_plane / over 2% | 161 | 100% | 4% | 8% | 19% | 45% | 4.34 | -4.14 | 0.08 |
| cut3r/mono_depth / none | 53 | 100% | 0% | 2% | 13% | 34% | 4.94 | +3.76 | 0.32 |
| cut3r/mono_depth / up to 2% | 34 | 100% | 0% | 3% | 18% | 47% | 5.86 | +5.82 | 0.19 |
| cut3r/mono_depth / over 2% | 161 | 100% | 2% | 6% | 18% | 43% | 5.04 | +4.29 | 0.12 |
| monst3r/lidar / none | 53 | 100% | 2% | 9% | 38% | 70% | 2.78 | -2.24 | 0.32 |
| monst3r/lidar / up to 2% | 34 | 100% | 0% | 15% | 41% | 74% | 2.37 | -1.95 | 0.14 |
| monst3r/lidar / over 2% | 161 | 100% | 5% | 16% | 41% | 70% | 2.72 | -0.37 | 0.10 |
| monst3r/ego_motion / none | 53 | 100% | 0% | 6% | 25% | 51% | 3.99 | -2.89 | 0.33 |
| monst3r/ego_motion / up to 2% | 34 | 100% | 6% | 12% | 35% | 74% | 2.56 | -2.06 | 0.14 |
| monst3r/ego_motion / over 2% | 161 | 100% | 6% | 12% | 35% | 65% | 3.10 | -0.80 | 0.10 |
| monst3r/mono_depth_focal / none | 53 | 100% | 2% | 9% | 36% | 62% | 2.71 | -2.07 | 0.34 |
| monst3r/mono_depth_focal / up to 2% | 34 | 100% | 0% | 9% | 26% | 71% | 3.00 | -2.81 | 0.14 |
| monst3r/mono_depth_focal / over 2% | 161 | 100% | 1% | 9% | 27% | 58% | 3.10 | -1.80 | 0.10 |
| monst3r/ground_plane / none | 53 | 100% | 0% | 4% | 17% | 45% | 4.34 | -4.34 | 0.31 |
| monst3r/ground_plane / up to 2% | 34 | 100% | 0% | 6% | 24% | 56% | 3.49 | -3.45 | 0.14 |
| monst3r/ground_plane / over 2% | 161 | 100% | 6% | 14% | 29% | 60% | 3.33 | -2.46 | 0.09 |
| monst3r/mono_depth / none | 53 | 100% | 0% | 4% | 8% | 34% | 5.25 | +4.77 | 0.47 |
| monst3r/mono_depth / up to 2% | 34 | 100% | 0% | 0% | 0% | 12% | 7.18 | +7.18 | 0.19 |
| monst3r/mono_depth / over 2% | 161 | 100% | 4% | 9% | 18% | 29% | 6.60 | +6.40 | 0.14 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / day | 199 | 92% | 21% | 30% | 64% | 80% | 1.63 | -1.24 | 0.22 |
| lidar_oracle/native / night | 49 | 98% | 31% | 39% | 73% | 88% | 1.33 | -0.26 | 0.13 |
| vggt/lidar / day | 199 | 100% | 7% | 19% | 39% | 60% | 2.88 | -2.08 | 0.14 |
| vggt/lidar / night | 49 | 100% | 6% | 18% | 43% | 80% | 2.43 | -1.37 | 0.11 |
| vggt/ego_motion / day | 199 | 100% | 6% | 11% | 32% | 57% | 3.32 | -2.61 | 0.14 |
| vggt/ego_motion / night | 49 | 100% | 4% | 14% | 35% | 57% | 3.50 | +0.26 | 0.11 |
| vggt/mono_depth_focal / day | 199 | 100% | 9% | 16% | 33% | 54% | 3.60 | -2.84 | 0.14 |
| vggt/mono_depth_focal / night | 49 | 100% | 8% | 18% | 33% | 59% | 2.79 | -2.74 | 0.09 |
| vggt/ground_plane / day | 199 | 100% | 3% | 5% | 14% | 38% | 5.49 | -5.37 | 0.12 |
| vggt/ground_plane / night | 49 | 100% | 2% | 14% | 18% | 65% | 3.07 | -2.84 | 0.10 |
| vggt/mono_depth / day | 199 | 100% | 3% | 4% | 11% | 34% | 5.54 | +5.35 | 0.20 |
| vggt/mono_depth / night | 49 | 100% | 8% | 16% | 29% | 39% | 4.79 | +4.15 | 0.13 |
| mast3r/lidar / day | 199 | 100% | 8% | 22% | 47% | 70% | 2.38 | -1.42 | 0.13 |
| mast3r/lidar / night | 49 | 100% | 4% | 16% | 33% | 49% | 4.00 | +0.15 | 0.10 |
| mast3r/ego_motion / day | 199 | 100% | 8% | 22% | 42% | 68% | 2.38 | -1.35 | 0.14 |
| mast3r/ego_motion / night | 49 | 100% | 6% | 12% | 29% | 51% | 3.97 | +1.38 | 0.11 |
| mast3r/mono_depth_focal / day | 199 | 100% | 7% | 17% | 38% | 63% | 2.99 | -1.81 | 0.14 |
| mast3r/mono_depth_focal / night | 49 | 100% | 2% | 4% | 14% | 22% | 7.20 | -5.34 | 0.09 |
| mast3r/ground_plane / day | 199 | 100% | 5% | 12% | 28% | 56% | 3.50 | -2.99 | 0.13 |
| mast3r/ground_plane / night | 49 | 100% | 2% | 14% | 27% | 49% | 4.06 | +2.51 | 0.12 |
| mast3r/mono_depth / day | 199 | 100% | 2% | 4% | 8% | 24% | 6.59 | +6.22 | 0.19 |
| mast3r/mono_depth / night | 49 | 100% | 4% | 4% | 8% | 27% | 6.26 | +0.22 | 0.12 |
| cut3r/lidar / day | 199 | 100% | 7% | 14% | 31% | 58% | 3.31 | -2.57 | 0.12 |
| cut3r/lidar / night | 49 | 100% | 8% | 20% | 41% | 69% | 2.35 | -1.78 | 0.10 |
| cut3r/ego_motion / day | 199 | 100% | 4% | 15% | 30% | 52% | 3.70 | -2.75 | 0.12 |
| cut3r/ego_motion / night | 49 | 100% | 10% | 18% | 33% | 67% | 2.92 | -2.83 | 0.10 |
| cut3r/mono_depth_focal / day | 199 | 100% | 4% | 16% | 29% | 52% | 3.76 | -2.76 | 0.12 |
| cut3r/mono_depth_focal / night | 49 | 100% | 6% | 16% | 29% | 53% | 3.28 | -3.05 | 0.10 |
| cut3r/ground_plane / day | 199 | 100% | 3% | 5% | 11% | 37% | 5.67 | -5.50 | 0.10 |
| cut3r/ground_plane / night | 49 | 100% | 6% | 14% | 22% | 37% | 5.07 | -4.99 | 0.09 |
| cut3r/mono_depth / day | 199 | 100% | 1% | 5% | 17% | 40% | 5.07 | +4.40 | 0.17 |
| cut3r/mono_depth / night | 49 | 100% | 2% | 6% | 16% | 47% | 4.43 | +3.76 | 0.14 |
| monst3r/lidar / day | 199 | 100% | 3% | 13% | 40% | 69% | 2.58 | -1.59 | 0.14 |
| monst3r/lidar / night | 49 | 100% | 6% | 20% | 41% | 76% | 2.80 | -0.49 | 0.13 |
| monst3r/ego_motion / day | 199 | 100% | 4% | 9% | 32% | 62% | 2.99 | -2.15 | 0.13 |
| monst3r/ego_motion / night | 49 | 100% | 8% | 18% | 35% | 69% | 3.20 | -0.03 | 0.14 |
| monst3r/mono_depth_focal / day | 199 | 100% | 2% | 9% | 28% | 61% | 3.04 | -1.90 | 0.14 |
| monst3r/mono_depth_focal / night | 49 | 100% | 0% | 12% | 31% | 59% | 3.16 | -2.32 | 0.11 |
| monst3r/ground_plane / day | 199 | 100% | 2% | 8% | 25% | 55% | 3.52 | -3.02 | 0.13 |
| monst3r/ground_plane / night | 49 | 100% | 12% | 22% | 31% | 59% | 3.47 | -2.43 | 0.11 |
| monst3r/mono_depth / day | 199 | 100% | 2% | 6% | 10% | 25% | 6.60 | +6.44 | 0.20 |
| monst3r/mono_depth / night | 49 | 100% | 6% | 12% | 27% | 41% | 5.09 | +5.09 | 0.16 |

## Surface median pushed along the ray by the class prior (`center_prior`)

| run / class | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / car | 162 | 93% | 10% | 44% | 73% | 78% | 1.02 | -0.65 | 0.41 |
| lidar_oracle/native / pedestrian | 86 | 95% | 65% | 76% | 81% | 90% | 0.34 | +0.28 | 0.07 |
| vggt/lidar / car | 162 | 100% | 14% | 26% | 48% | 66% | 2.16 | -1.62 | 0.25 |
| vggt/lidar / pedestrian | 86 | 100% | 19% | 31% | 51% | 71% | 1.92 | +0.27 | 0.06 |
| vggt/ego_motion / car | 162 | 100% | 6% | 15% | 35% | 60% | 2.81 | -2.20 | 0.25 |
| vggt/ego_motion / pedestrian | 86 | 100% | 10% | 22% | 41% | 65% | 2.50 | -0.42 | 0.06 |
| vggt/mono_depth_focal / car | 162 | 100% | 9% | 19% | 33% | 59% | 3.21 | -2.63 | 0.24 |
| vggt/mono_depth_focal / pedestrian | 86 | 100% | 8% | 23% | 44% | 69% | 2.49 | +0.13 | 0.05 |
| vggt/ground_plane / car | 162 | 100% | 2% | 7% | 21% | 39% | 5.31 | -4.76 | 0.21 |
| vggt/ground_plane / pedestrian | 86 | 100% | 10% | 17% | 31% | 65% | 2.74 | -2.25 | 0.05 |
| vggt/mono_depth / car | 162 | 100% | 1% | 2% | 9% | 27% | 5.74 | +5.48 | 0.33 |
| vggt/mono_depth / pedestrian | 86 | 100% | 2% | 9% | 15% | 26% | 7.55 | +7.32 | 0.07 |
| mast3r/lidar / car | 162 | 100% | 14% | 27% | 49% | 69% | 2.04 | -0.97 | 0.27 |
| mast3r/lidar / pedestrian | 86 | 100% | 14% | 29% | 50% | 72% | 1.98 | +0.52 | 0.05 |
| mast3r/ego_motion / car | 162 | 100% | 11% | 29% | 47% | 66% | 2.22 | -0.68 | 0.27 |
| mast3r/ego_motion / pedestrian | 86 | 100% | 8% | 21% | 44% | 70% | 2.20 | +0.48 | 0.06 |
| mast3r/mono_depth_focal / car | 162 | 100% | 10% | 22% | 36% | 62% | 3.04 | -1.94 | 0.26 |
| mast3r/mono_depth_focal / pedestrian | 86 | 100% | 13% | 17% | 36% | 63% | 3.14 | -0.29 | 0.05 |
| mast3r/ground_plane / car | 162 | 100% | 6% | 14% | 35% | 57% | 3.38 | -2.22 | 0.25 |
| mast3r/ground_plane / pedestrian | 86 | 100% | 8% | 19% | 34% | 67% | 2.94 | -0.60 | 0.06 |
| mast3r/mono_depth / car | 162 | 100% | 0% | 2% | 5% | 18% | 7.00 | +6.46 | 0.35 |
| mast3r/mono_depth / pedestrian | 86 | 100% | 1% | 3% | 7% | 17% | 7.64 | +7.56 | 0.06 |
| cut3r/lidar / car | 162 | 100% | 4% | 17% | 39% | 59% | 2.89 | -2.40 | 0.25 |
| cut3r/lidar / pedestrian | 86 | 100% | 12% | 28% | 44% | 70% | 2.32 | +0.74 | 0.05 |
| cut3r/ego_motion / car | 162 | 100% | 7% | 17% | 34% | 56% | 3.50 | -3.23 | 0.23 |
| cut3r/ego_motion / pedestrian | 86 | 100% | 15% | 23% | 49% | 69% | 2.09 | -0.12 | 0.05 |
| cut3r/mono_depth_focal / car | 162 | 100% | 7% | 16% | 38% | 58% | 2.85 | -2.46 | 0.23 |
| cut3r/mono_depth_focal / pedestrian | 86 | 100% | 10% | 16% | 31% | 49% | 4.04 | +0.32 | 0.05 |
| cut3r/ground_plane / car | 162 | 100% | 0% | 2% | 16% | 33% | 5.80 | -5.79 | 0.18 |
| cut3r/ground_plane / pedestrian | 86 | 100% | 8% | 16% | 35% | 63% | 2.64 | -2.16 | 0.04 |
| cut3r/mono_depth / car | 162 | 100% | 3% | 6% | 14% | 37% | 4.77 | +4.34 | 0.31 |
| cut3r/mono_depth / pedestrian | 86 | 100% | 2% | 2% | 8% | 26% | 8.06 | +7.62 | 0.06 |
| monst3r/lidar / car | 162 | 100% | 9% | 27% | 51% | 77% | 1.97 | -1.05 | 0.28 |
| monst3r/lidar / pedestrian | 86 | 100% | 7% | 14% | 33% | 66% | 2.75 | +1.98 | 0.06 |
| monst3r/ego_motion / car | 162 | 100% | 4% | 20% | 41% | 69% | 2.47 | -1.54 | 0.27 |
| monst3r/ego_motion / pedestrian | 86 | 100% | 10% | 14% | 33% | 69% | 3.11 | +1.95 | 0.06 |
| monst3r/mono_depth_focal / car | 162 | 100% | 10% | 27% | 44% | 69% | 2.33 | -1.65 | 0.28 |
| monst3r/mono_depth_focal / pedestrian | 86 | 100% | 6% | 12% | 27% | 59% | 3.36 | +1.90 | 0.06 |
| monst3r/ground_plane / car | 162 | 100% | 6% | 13% | 38% | 62% | 3.17 | -2.87 | 0.26 |
| monst3r/ground_plane / pedestrian | 86 | 100% | 8% | 16% | 31% | 66% | 2.94 | +0.69 | 0.05 |
| monst3r/mono_depth / car | 162 | 100% | 1% | 1% | 7% | 23% | 6.53 | +6.30 | 0.38 |
| monst3r/mono_depth / pedestrian | 86 | 100% | 5% | 6% | 9% | 17% | 9.03 | +9.03 | 0.08 |

95% intervals from 1000 bootstrap resamples of the 36 clips. Objects in one clip are kept together; with clips as the unit, clips of one scene still count as independent, so the intervals are too narrow.

| run / class | R@1 | R@2 | R@4 | median err (m) |
|---|---|---|---|---|
| lidar_oracle/native / car | 44% [35%, 53%] | 73% [67%, 80%] | 78% [72%, 84%] | 1.02 [0.98, 1.09] |
| lidar_oracle/native / pedestrian | 76% [64%, 84%] | 81% [69%, 90%] | 90% [81%, 95%] | 0.34 [0.29, 0.42] |
| vggt/lidar / car | 26% [19%, 33%] | 48% [40%, 56%] | 66% [58%, 75%] | 2.16 [1.65, 2.85] |
| vggt/lidar / pedestrian | 31% [13%, 47%] | 51% [30%, 71%] | 71% [51%, 86%] | 1.92 [1.15, 3.81] |
| vggt/ego_motion / car | 15% [10%, 22%] | 35% [27%, 44%] | 60% [52%, 69%] | 2.81 [2.39, 3.78] |
| vggt/ego_motion / pedestrian | 22% [7%, 39%] | 41% [24%, 58%] | 65% [46%, 82%] | 2.50 [1.63, 4.77] |
| vggt/mono_depth_focal / car | 19% [13%, 25%] | 33% [24%, 43%] | 59% [50%, 67%] | 3.21 [2.59, 3.99] |
| vggt/mono_depth_focal / pedestrian | 23% [12%, 37%] | 44% [32%, 57%] | 69% [48%, 85%] | 2.49 [1.68, 4.59] |
| vggt/ground_plane / car | 7% [3%, 11%] | 21% [14%, 30%] | 39% [30%, 48%] | 5.31 [4.09, 6.22] |
| vggt/ground_plane / pedestrian | 17% [9%, 30%] | 31% [19%, 46%] | 65% [45%, 81%] | 2.74 [2.25, 5.07] |
| vggt/mono_depth / car | 2% [1%, 5%] | 9% [3%, 16%] | 27% [17%, 38%] | 5.74 [5.03, 6.80] |
| vggt/mono_depth / pedestrian | 9% [2%, 19%] | 15% [6%, 28%] | 26% [12%, 43%] | 7.55 [4.52, 8.82] |
| mast3r/lidar / car | 27% [19%, 36%] | 49% [41%, 60%] | 69% [61%, 76%] | 2.04 [1.55, 2.86] |
| mast3r/lidar / pedestrian | 29% [13%, 41%] | 50% [35%, 60%] | 72% [59%, 81%] | 1.98 [1.29, 3.58] |
| mast3r/ego_motion / car | 29% [21%, 39%] | 47% [37%, 57%] | 66% [56%, 75%] | 2.22 [1.44, 3.18] |
| mast3r/ego_motion / pedestrian | 21% [11%, 31%] | 44% [33%, 55%] | 70% [56%, 79%] | 2.20 [1.78, 3.35] |
| mast3r/mono_depth_focal / car | 22% [15%, 31%] | 36% [27%, 45%] | 62% [51%, 71%] | 3.04 [2.23, 3.90] |
| mast3r/mono_depth_focal / pedestrian | 17% [6%, 27%] | 36% [15%, 51%] | 63% [41%, 78%] | 3.14 [1.93, 5.52] |
| mast3r/ground_plane / car | 14% [7%, 23%] | 35% [24%, 46%] | 57% [45%, 68%] | 3.38 [2.48, 4.56] |
| mast3r/ground_plane / pedestrian | 19% [6%, 31%] | 34% [18%, 47%] | 67% [52%, 78%] | 2.94 [2.02, 3.82] |
| mast3r/mono_depth / car | 2% [0%, 4%] | 5% [2%, 9%] | 18% [12%, 24%] | 7.00 [6.06, 7.57] |
| mast3r/mono_depth / pedestrian | 3% [0%, 7%] | 7% [3%, 13%] | 17% [8%, 28%] | 7.64 [5.46, 9.62] |
| cut3r/lidar / car | 17% [11%, 24%] | 39% [31%, 47%] | 59% [49%, 69%] | 2.89 [2.30, 4.08] |
| cut3r/lidar / pedestrian | 28% [19%, 39%] | 44% [32%, 58%] | 70% [54%, 83%] | 2.32 [1.74, 3.40] |
| cut3r/ego_motion / car | 17% [11%, 26%] | 34% [26%, 43%] | 56% [46%, 66%] | 3.50 [2.66, 4.66] |
| cut3r/ego_motion / pedestrian | 23% [14%, 33%] | 49% [32%, 63%] | 69% [51%, 82%] | 2.09 [1.42, 4.00] |
| cut3r/mono_depth_focal / car | 16% [11%, 23%] | 38% [29%, 47%] | 58% [48%, 68%] | 2.85 [2.14, 4.21] |
| cut3r/mono_depth_focal / pedestrian | 16% [8%, 28%] | 31% [18%, 45%] | 49% [33%, 68%] | 4.04 [2.38, 5.36] |
| cut3r/ground_plane / car | 2% [0%, 4%] | 16% [9%, 25%] | 33% [25%, 43%] | 5.80 [4.71, 8.03] |
| cut3r/ground_plane / pedestrian | 16% [7%, 28%] | 35% [16%, 50%] | 63% [48%, 76%] | 2.64 [2.00, 4.47] |
| cut3r/mono_depth / car | 6% [2%, 12%] | 14% [8%, 20%] | 37% [28%, 47%] | 4.77 [4.20, 5.80] |
| cut3r/mono_depth / pedestrian | 2% [0%, 8%] | 8% [0%, 25%] | 26% [10%, 47%] | 8.06 [4.11, 11.14] |
| monst3r/lidar / car | 27% [20%, 34%] | 51% [43%, 59%] | 77% [70%, 83%] | 1.97 [1.71, 2.27] |
| monst3r/lidar / pedestrian | 14% [7%, 22%] | 33% [21%, 43%] | 66% [53%, 77%] | 2.75 [2.14, 3.91] |
| monst3r/ego_motion / car | 20% [14%, 27%] | 41% [34%, 49%] | 69% [62%, 76%] | 2.47 [2.01, 3.09] |
| monst3r/ego_motion / pedestrian | 14% [6%, 23%] | 33% [22%, 42%] | 69% [58%, 79%] | 3.11 [2.15, 3.64] |
| monst3r/mono_depth_focal / car | 27% [19%, 35%] | 44% [37%, 53%] | 69% [62%, 76%] | 2.33 [1.81, 3.06] |
| monst3r/mono_depth_focal / pedestrian | 12% [4%, 21%] | 27% [14%, 41%] | 59% [48%, 69%] | 3.36 [2.50, 4.19] |
| monst3r/ground_plane / car | 13% [6%, 22%] | 38% [28%, 49%] | 62% [53%, 71%] | 3.17 [2.18, 3.78] |
| monst3r/ground_plane / pedestrian | 16% [10%, 23%] | 31% [18%, 43%] | 66% [55%, 76%] | 2.94 [2.18, 3.54] |
| monst3r/mono_depth / car | 1% [0%, 2%] | 7% [4%, 12%] | 23% [16%, 30%] | 6.53 [5.78, 7.41] |
| monst3r/mono_depth / pedestrian | 6% [0%, 12%] | 9% [0%, 22%] | 17% [5%, 35%] | 9.03 [6.01, 11.03] |

Paired differences (first minus second) on the same objects, same bootstrap. An interval that excludes 0 separates the two runs.

| runs / class | ΔR@2 (points) | Δ median err (m) |
|---|---|---|
| vggt/lidar − vggt/ego_motion / car | +12 [+5, +20] | -0.64 [-1.41, -0.15] |
| vggt/lidar − vggt/ego_motion / pedestrian | +10 [-1, +19] | -0.58 [-1.76, +0.22] |
| vggt/lidar − vggt/mono_depth_focal / car | +14 [+7, +21] | -1.05 [-1.63, -0.34] |
| vggt/lidar − vggt/mono_depth_focal / pedestrian | +7 [-13, +28] | -0.56 [-1.25, +0.59] |
| vggt/lidar − vggt/ground_plane / car | +27 [+20, +32] | -3.15 [-3.72, -2.23] |
| vggt/lidar − vggt/ground_plane / pedestrian | +20 [-4, +39] | -0.82 [-1.87, +0.29] |
| vggt/lidar − vggt/mono_depth / car | +39 [+30, +49] | -3.58 [-4.85, -2.30] |
| vggt/lidar − vggt/mono_depth / pedestrian | +36 [+6, +63] | -5.62 [-7.53, -0.84] |
| vggt/ego_motion − vggt/mono_depth_focal / car | +2 [-8, +12] | -0.40 [-1.03, +0.69] |
| vggt/ego_motion − vggt/mono_depth_focal / pedestrian | -3 [-22, +15] | +0.02 [-0.82, +1.72] |
| vggt/ego_motion − vggt/ground_plane / car | +14 [+5, +24] | -2.50 [-3.26, -1.26] |
| vggt/ego_motion − vggt/ground_plane / pedestrian | +9 [-9, +25] | -0.24 [-1.30, +1.45] |
| vggt/ego_motion − vggt/mono_depth / car | +27 [+15, +38] | -2.93 [-4.03, -1.69] |
| vggt/ego_motion − vggt/mono_depth / pedestrian | +26 [-3, +50] | -5.04 [-7.06, +0.15] |
| vggt/mono_depth_focal − vggt/ground_plane / car | +12 [+5, +19] | -2.10 [-2.89, -1.14] |
| vggt/mono_depth_focal − vggt/ground_plane / pedestrian | +13 [+0, +27] | -0.25 [-1.61, +0.51] |
| vggt/mono_depth_focal − vggt/mono_depth / car | +25 [+11, +37] | -2.53 [-3.93, -1.24] |
| vggt/mono_depth_focal − vggt/mono_depth / pedestrian | +29 [+8, +48] | -5.06 [-6.76, -0.55] |
| vggt/ground_plane − vggt/mono_depth / car | +12 [+2, +23] | -0.43 [-2.15, +0.89] |
| vggt/ground_plane − vggt/mono_depth / pedestrian | +16 [-5, +36] | -4.80 [-6.44, -0.22] |
| mast3r/lidar − mast3r/ego_motion / car | +2 [-5, +10] | -0.18 [-0.71, +0.31] |
| mast3r/lidar − mast3r/ego_motion / pedestrian | +6 [-8, +16] | -0.22 [-0.97, +0.49] |
| mast3r/lidar − mast3r/mono_depth_focal / car | +14 [+7, +20] | -1.00 [-1.55, -0.35] |
| mast3r/lidar − mast3r/mono_depth_focal / pedestrian | +14 [+3, +26] | -1.17 [-2.84, -0.18] |
| mast3r/lidar − mast3r/ground_plane / car | +15 [+7, +22] | -1.34 [-2.08, -0.55] |
| mast3r/lidar − mast3r/ground_plane / pedestrian | +16 [+6, +26] | -0.96 [-1.71, +0.11] |
| mast3r/lidar − mast3r/mono_depth / car | +44 [+35, +55] | -4.96 [-5.59, -4.01] |
| mast3r/lidar − mast3r/mono_depth / pedestrian | +43 [+23, +56] | -5.67 [-7.81, -2.64] |
| mast3r/ego_motion − mast3r/mono_depth_focal / car | +11 [+4, +17] | -0.82 [-1.30, -0.12] |
| mast3r/ego_motion − mast3r/mono_depth_focal / pedestrian | +8 [-7, +29] | -0.94 [-2.66, +0.23] |
| mast3r/ego_motion − mast3r/ground_plane / car | +12 [+5, +20] | -1.17 [-1.92, -0.50] |
| mast3r/ego_motion − mast3r/ground_plane / pedestrian | +10 [-4, +29] | -0.74 [-1.76, +0.28] |
| mast3r/ego_motion − mast3r/mono_depth / car | +42 [+31, +53] | -4.79 [-5.60, -3.63] |
| mast3r/ego_motion − mast3r/mono_depth / pedestrian | +37 [+23, +49] | -5.44 [-7.48, -2.75] |
| mast3r/mono_depth_focal − mast3r/ground_plane / car | +1 [-7, +10] | -0.35 [-1.19, +0.41] |
| mast3r/mono_depth_focal − mast3r/ground_plane / pedestrian | +2 [-6, +10] | +0.20 [-0.67, +2.06] |
| mast3r/mono_depth_focal − mast3r/mono_depth / car | +31 [+22, +41] | -3.96 [-4.76, -2.88] |
| mast3r/mono_depth_focal − mast3r/mono_depth / pedestrian | +29 [+4, +48] | -4.50 [-7.25, -0.61] |
| mast3r/ground_plane − mast3r/mono_depth / car | +30 [+18, +42] | -3.62 [-4.70, -2.33] |
| mast3r/ground_plane − mast3r/mono_depth / pedestrian | +27 [+6, +43] | -4.70 [-7.08, -1.61] |
| cut3r/lidar − cut3r/ego_motion / car | +5 [-3, +12] | -0.61 [-1.23, +0.02] |
| cut3r/lidar − cut3r/ego_motion / pedestrian | -5 [-17, +6] | +0.23 [-0.74, +0.81] |
| cut3r/lidar − cut3r/mono_depth_focal / car | +1 [-5, +7] | +0.04 [-0.83, +0.54] |
| cut3r/lidar − cut3r/mono_depth_focal / pedestrian | +13 [-3, +32] | -1.72 [-2.94, +0.23] |
| cut3r/lidar − cut3r/ground_plane / car | +23 [+15, +31] | -2.91 [-4.54, -2.03] |
| cut3r/lidar − cut3r/ground_plane / pedestrian | +9 [-11, +37] | -0.32 [-2.04, +0.64] |
| cut3r/lidar − cut3r/mono_depth / car | +25 [+13, +37] | -1.88 [-3.34, -0.59] |
| cut3r/lidar − cut3r/mono_depth / pedestrian | +36 [+24, +51] | -5.74 [-8.79, -1.80] |
| cut3r/ego_motion − cut3r/mono_depth_focal / car | -4 [-11, +4] | +0.65 [-0.38, +1.33] |
| cut3r/ego_motion − cut3r/mono_depth_focal / pedestrian | +17 [-4, +38] | -1.95 [-3.08, +0.32] |
| cut3r/ego_motion − cut3r/ground_plane / car | +18 [+7, +28] | -2.30 [-4.15, -1.18] |
| cut3r/ego_motion − cut3r/ground_plane / pedestrian | +14 [-4, +35] | -0.55 [-2.08, +1.05] |
| cut3r/ego_motion − cut3r/mono_depth / car | +20 [+9, +33] | -1.27 [-2.91, +0.20] |
| cut3r/ego_motion − cut3r/mono_depth / pedestrian | +41 [+22, +59] | -5.98 [-9.51, -1.84] |
| cut3r/mono_depth_focal − cut3r/ground_plane / car | +22 [+13, +31] | -2.95 [-4.46, -2.02] |
| cut3r/mono_depth_focal − cut3r/ground_plane / pedestrian | -3 [-21, +16] | +1.40 [-0.87, +2.04] |
| cut3r/mono_depth_focal − cut3r/mono_depth / car | +24 [+12, +36] | -1.92 [-3.53, -0.12] |
| cut3r/mono_depth_focal − cut3r/mono_depth / pedestrian | +23 [-4, +44] | -4.03 [-7.08, +0.69] |
| cut3r/ground_plane − cut3r/mono_depth / car | +2 [-8, +14] | +1.02 [-0.79, +3.26] |
| cut3r/ground_plane − cut3r/mono_depth / pedestrian | +27 [-5, +48] | -5.43 [-8.88, -0.10] |
| monst3r/lidar − monst3r/ego_motion / car | +9 [+3, +16] | -0.50 [-1.09, -0.16] |
| monst3r/lidar − monst3r/ego_motion / pedestrian | +0 [-7, +9] | -0.36 [-0.94, +0.36] |
| monst3r/lidar − monst3r/mono_depth_focal / car | +6 [+1, +12] | -0.37 [-0.97, -0.01] |
| monst3r/lidar − monst3r/mono_depth_focal / pedestrian | +6 [-9, +19] | -0.61 [-1.22, +0.48] |
| monst3r/lidar − monst3r/ground_plane / car | +13 [+5, +21] | -1.20 [-1.67, -0.37] |
| monst3r/lidar − monst3r/ground_plane / pedestrian | +1 [-14, +20] | -0.19 [-1.09, +0.91] |
| monst3r/lidar − monst3r/mono_depth / car | +43 [+34, +52] | -4.56 [-5.53, -3.90] |
| monst3r/lidar − monst3r/mono_depth / pedestrian | +23 [+9, +37] | -6.28 [-8.35, -2.99] |
| monst3r/ego_motion − monst3r/mono_depth_focal / car | -3 [-10, +4] | +0.13 [-0.33, +0.66] |
| monst3r/ego_motion − monst3r/mono_depth_focal / pedestrian | +6 [-8, +19] | -0.25 [-1.17, +0.89] |
| monst3r/ego_motion − monst3r/ground_plane / car | +4 [-6, +12] | -0.70 [-1.16, +0.18] |
| monst3r/ego_motion − monst3r/ground_plane / pedestrian | +1 [-13, +18] | +0.17 [-0.92, +0.82] |
| monst3r/ego_motion − monst3r/mono_depth / car | +34 [+25, +44] | -4.06 [-5.08, -3.00] |
| monst3r/ego_motion − monst3r/mono_depth / pedestrian | +23 [+12, +32] | -5.92 [-8.41, -2.83] |
| monst3r/mono_depth_focal − monst3r/ground_plane / car | +7 [-3, +15] | -0.83 [-1.25, +0.00] |
| monst3r/mono_depth_focal − monst3r/ground_plane / pedestrian | -5 [-26, +15] | +0.42 [-0.73, +1.19] |
| monst3r/mono_depth_focal − monst3r/mono_depth / car | +37 [+28, +47] | -4.20 [-5.21, -3.33] |
| monst3r/mono_depth_focal − monst3r/mono_depth / pedestrian | +17 [+0, +35] | -5.67 [-7.58, -2.42] |
| monst3r/ground_plane − monst3r/mono_depth / car | +30 [+21, +41] | -3.36 [-4.49, -2.46] |
| monst3r/ground_plane − monst3r/mono_depth / pedestrian | +22 [-3, +40] | -6.09 [-8.43, -2.62] |

| run / range (m) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / 0–10 | 4 | 100% | 50% | 75% | 100% | 100% | 0.61 | -0.27 | 0.27 |
| lidar_oracle/native / 10–20 | 63 | 100% | 43% | 79% | 92% | 98% | 0.58 | -0.09 | 0.16 |
| lidar_oracle/native / 20–30 | 95 | 97% | 35% | 59% | 81% | 86% | 0.81 | -0.05 | 0.17 |
| lidar_oracle/native / 30–50 | 86 | 85% | 12% | 31% | 58% | 64% | 1.22 | -0.65 | 0.37 |
| vggt/lidar / 0–10 | 4 | 100% | 0% | 25% | 75% | 75% | 1.34 | +1.28 | 0.31 |
| vggt/lidar / 10–20 | 63 | 100% | 37% | 67% | 79% | 89% | 0.78 | +0.12 | 0.13 |
| vggt/lidar / 20–30 | 95 | 100% | 13% | 18% | 46% | 72% | 2.19 | -1.05 | 0.12 |
| vggt/lidar / 30–50 | 86 | 100% | 5% | 10% | 28% | 48% | 4.52 | -3.80 | 0.18 |
| vggt/ego_motion / 0–10 | 4 | 100% | 25% | 50% | 50% | 75% | 1.76 | +1.72 | 0.35 |
| vggt/ego_motion / 10–20 | 63 | 100% | 14% | 37% | 65% | 87% | 1.34 | -0.45 | 0.12 |
| vggt/ego_motion / 20–30 | 95 | 100% | 9% | 16% | 40% | 61% | 2.70 | -0.88 | 0.12 |
| vggt/ego_motion / 30–50 | 86 | 100% | 0% | 5% | 13% | 44% | 4.47 | -3.88 | 0.18 |
| vggt/mono_depth_focal / 0–10 | 4 | 100% | 0% | 50% | 75% | 75% | 1.32 | +1.25 | 0.25 |
| vggt/mono_depth_focal / 10–20 | 63 | 100% | 14% | 38% | 63% | 90% | 1.23 | +0.60 | 0.12 |
| vggt/mono_depth_focal / 20–30 | 95 | 100% | 9% | 19% | 39% | 71% | 2.71 | -1.77 | 0.12 |
| vggt/mono_depth_focal / 30–50 | 86 | 100% | 3% | 7% | 14% | 31% | 5.90 | -5.77 | 0.16 |
| vggt/ground_plane / 0–10 | 4 | 100% | 25% | 50% | 75% | 75% | 1.07 | +1.01 | 0.30 |
| vggt/ground_plane / 10–20 | 63 | 100% | 8% | 21% | 49% | 89% | 2.07 | -1.68 | 0.12 |
| vggt/ground_plane / 20–30 | 95 | 100% | 7% | 12% | 23% | 49% | 4.06 | -3.90 | 0.11 |
| vggt/ground_plane / 30–50 | 86 | 100% | 0% | 0% | 6% | 15% | 8.84 | -8.63 | 0.16 |
| vggt/mono_depth / 0–10 | 4 | 100% | 0% | 0% | 25% | 50% | 4.63 | +4.63 | 0.33 |
| vggt/mono_depth / 10–20 | 63 | 100% | 0% | 2% | 8% | 25% | 5.73 | +5.73 | 0.16 |
| vggt/mono_depth / 20–30 | 95 | 100% | 0% | 5% | 9% | 25% | 6.47 | +6.07 | 0.17 |
| vggt/mono_depth / 30–50 | 86 | 100% | 3% | 7% | 14% | 28% | 6.41 | +5.75 | 0.22 |
| mast3r/lidar / 0–10 | 4 | 100% | 0% | 50% | 75% | 100% | 1.03 | +0.08 | 0.16 |
| mast3r/lidar / 10–20 | 63 | 100% | 25% | 48% | 71% | 87% | 1.01 | +0.19 | 0.12 |
| mast3r/lidar / 20–30 | 95 | 100% | 15% | 29% | 55% | 72% | 1.78 | -0.26 | 0.10 |
| mast3r/lidar / 30–50 | 86 | 100% | 6% | 10% | 27% | 55% | 3.57 | -2.38 | 0.20 |
| mast3r/ego_motion / 0–10 | 4 | 100% | 0% | 50% | 100% | 100% | 1.00 | +0.39 | 0.16 |
| mast3r/ego_motion / 10–20 | 63 | 100% | 13% | 38% | 65% | 84% | 1.41 | +0.48 | 0.12 |
| mast3r/ego_motion / 20–30 | 95 | 100% | 12% | 31% | 49% | 72% | 2.11 | -0.19 | 0.10 |
| mast3r/ego_motion / 30–50 | 86 | 100% | 7% | 12% | 26% | 49% | 4.05 | -2.99 | 0.20 |
| mast3r/mono_depth_focal / 0–10 | 4 | 100% | 0% | 25% | 75% | 100% | 1.37 | +0.69 | 0.12 |
| mast3r/mono_depth_focal / 10–20 | 63 | 100% | 22% | 43% | 62% | 79% | 1.40 | +0.02 | 0.11 |
| mast3r/mono_depth_focal / 20–30 | 95 | 100% | 13% | 19% | 36% | 69% | 2.86 | -1.06 | 0.10 |
| mast3r/mono_depth_focal / 30–50 | 86 | 100% | 1% | 6% | 15% | 40% | 5.16 | -4.26 | 0.20 |
| mast3r/ground_plane / 0–10 | 4 | 100% | 25% | 75% | 100% | 100% | 0.71 | +0.32 | 0.20 |
| mast3r/ground_plane / 10–20 | 63 | 100% | 10% | 27% | 60% | 84% | 1.57 | -0.81 | 0.12 |
| mast3r/ground_plane / 20–30 | 95 | 100% | 9% | 16% | 35% | 73% | 2.85 | -0.93 | 0.10 |
| mast3r/ground_plane / 30–50 | 86 | 100% | 1% | 5% | 12% | 28% | 6.21 | -5.18 | 0.19 |
| mast3r/mono_depth / 0–10 | 4 | 100% | 0% | 0% | 0% | 50% | 3.82 | +3.76 | 0.15 |
| mast3r/mono_depth / 10–20 | 63 | 100% | 2% | 3% | 10% | 30% | 5.14 | +5.14 | 0.15 |
| mast3r/mono_depth / 20–30 | 95 | 100% | 0% | 1% | 1% | 9% | 7.44 | +7.13 | 0.14 |
| mast3r/mono_depth / 30–50 | 86 | 100% | 0% | 3% | 8% | 16% | 8.05 | +7.66 | 0.27 |
| cut3r/lidar / 0–10 | 4 | 100% | 0% | 75% | 100% | 100% | 0.89 | +0.06 | 0.13 |
| cut3r/lidar / 10–20 | 63 | 100% | 13% | 41% | 76% | 97% | 1.23 | -0.00 | 0.12 |
| cut3r/lidar / 20–30 | 95 | 100% | 8% | 21% | 40% | 71% | 2.54 | -1.30 | 0.11 |
| cut3r/lidar / 30–50 | 86 | 100% | 1% | 3% | 13% | 27% | 6.08 | -5.41 | 0.14 |
| cut3r/ego_motion / 0–10 | 4 | 100% | 0% | 25% | 100% | 100% | 1.34 | +0.15 | 0.13 |
| cut3r/ego_motion / 10–20 | 63 | 100% | 17% | 37% | 76% | 95% | 1.38 | -0.26 | 0.11 |
| cut3r/ego_motion / 20–30 | 95 | 100% | 13% | 20% | 35% | 64% | 3.14 | -2.01 | 0.11 |
| cut3r/ego_motion / 30–50 | 86 | 100% | 1% | 6% | 14% | 28% | 6.09 | -5.92 | 0.13 |
| cut3r/mono_depth_focal / 0–10 | 4 | 100% | 0% | 25% | 50% | 100% | 1.76 | +0.76 | 0.11 |
| cut3r/mono_depth_focal / 10–20 | 63 | 100% | 14% | 29% | 65% | 84% | 1.56 | +0.20 | 0.11 |
| cut3r/mono_depth_focal / 20–30 | 95 | 100% | 11% | 20% | 39% | 64% | 2.62 | -1.46 | 0.11 |
| cut3r/mono_depth_focal / 30–50 | 86 | 100% | 1% | 2% | 9% | 21% | 6.97 | -6.68 | 0.13 |
| cut3r/ground_plane / 0–10 | 4 | 100% | 0% | 25% | 100% | 100% | 1.29 | -1.07 | 0.12 |
| cut3r/ground_plane / 10–20 | 63 | 100% | 6% | 10% | 51% | 83% | 1.96 | -1.95 | 0.10 |
| cut3r/ground_plane / 20–30 | 95 | 100% | 2% | 7% | 18% | 43% | 4.71 | -4.28 | 0.09 |
| cut3r/ground_plane / 30–50 | 86 | 100% | 1% | 3% | 3% | 13% | 11.18 | -11.16 | 0.13 |
| cut3r/mono_depth / 0–10 | 4 | 100% | 25% | 25% | 25% | 50% | 3.87 | +3.82 | 0.15 |
| cut3r/mono_depth / 10–20 | 63 | 100% | 2% | 2% | 6% | 33% | 5.38 | +5.37 | 0.16 |
| cut3r/mono_depth / 20–30 | 95 | 100% | 1% | 3% | 7% | 21% | 7.26 | +6.14 | 0.15 |
| cut3r/mono_depth / 30–50 | 86 | 100% | 5% | 8% | 20% | 45% | 4.63 | +3.10 | 0.18 |
| monst3r/lidar / 0–10 | 4 | 100% | 25% | 75% | 75% | 100% | 0.81 | +0.52 | 0.21 |
| monst3r/lidar / 10–20 | 63 | 100% | 14% | 35% | 70% | 94% | 1.49 | +0.26 | 0.14 |
| monst3r/lidar / 20–30 | 95 | 100% | 8% | 24% | 45% | 72% | 2.08 | -0.15 | 0.12 |
| monst3r/lidar / 30–50 | 86 | 100% | 2% | 8% | 23% | 58% | 3.62 | -2.40 | 0.17 |
| monst3r/ego_motion / 0–10 | 4 | 100% | 25% | 75% | 75% | 100% | 0.62 | +0.48 | 0.21 |
| monst3r/ego_motion / 10–20 | 63 | 100% | 6% | 21% | 63% | 94% | 1.56 | -0.09 | 0.14 |
| monst3r/ego_motion / 20–30 | 95 | 100% | 7% | 20% | 40% | 71% | 2.42 | -0.16 | 0.12 |
| monst3r/ego_motion / 30–50 | 86 | 100% | 5% | 12% | 16% | 47% | 4.33 | -3.41 | 0.16 |
| monst3r/mono_depth_focal / 0–10 | 4 | 100% | 0% | 50% | 75% | 100% | 1.02 | +0.61 | 0.19 |
| monst3r/mono_depth_focal / 10–20 | 63 | 100% | 21% | 41% | 63% | 92% | 1.41 | +0.03 | 0.15 |
| monst3r/mono_depth_focal / 20–30 | 95 | 100% | 5% | 18% | 39% | 66% | 2.49 | -1.03 | 0.11 |
| monst3r/mono_depth_focal / 30–50 | 86 | 100% | 3% | 9% | 17% | 43% | 4.46 | -3.79 | 0.17 |
| monst3r/ground_plane / 0–10 | 4 | 100% | 25% | 50% | 100% | 100% | 0.95 | -0.18 | 0.18 |
| monst3r/ground_plane / 10–20 | 63 | 100% | 16% | 29% | 67% | 94% | 1.68 | -0.41 | 0.14 |
| monst3r/ground_plane / 20–30 | 95 | 100% | 3% | 11% | 32% | 68% | 3.04 | -1.61 | 0.10 |
| monst3r/ground_plane / 30–50 | 86 | 100% | 2% | 6% | 14% | 34% | 6.03 | -5.89 | 0.15 |
| monst3r/mono_depth / 0–10 | 4 | 100% | 0% | 0% | 25% | 50% | 3.68 | +3.62 | 0.25 |
| monst3r/mono_depth / 10–20 | 63 | 100% | 0% | 2% | 14% | 35% | 5.51 | +5.51 | 0.20 |
| monst3r/mono_depth / 20–30 | 95 | 100% | 2% | 2% | 4% | 17% | 7.40 | +6.86 | 0.15 |
| monst3r/mono_depth / 30–50 | 86 | 100% | 3% | 3% | 7% | 14% | 9.10 | +8.87 | 0.23 |

| run / visibility | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / 0–40% | 42 | 83% | 12% | 19% | 40% | 57% | 2.00 | -0.94 | 0.21 |
| lidar_oracle/native / 40–60% | 33 | 91% | 15% | 42% | 67% | 73% | 1.04 | -0.19 | 0.46 |
| lidar_oracle/native / 60–80% | 40 | 88% | 30% | 68% | 78% | 78% | 0.59 | -0.11 | 0.30 |
| lidar_oracle/native / 80–100% | 133 | 99% | 38% | 65% | 89% | 93% | 0.73 | -0.15 | 0.16 |
| vggt/lidar / 0–40% | 42 | 100% | 2% | 10% | 26% | 43% | 4.65 | -3.84 | 0.14 |
| vggt/lidar / 40–60% | 33 | 100% | 12% | 12% | 33% | 52% | 3.90 | -3.23 | 0.30 |
| vggt/lidar / 60–80% | 40 | 100% | 18% | 40% | 65% | 75% | 1.40 | -0.66 | 0.25 |
| vggt/lidar / 80–100% | 133 | 100% | 20% | 34% | 55% | 77% | 1.50 | -0.36 | 0.10 |
| vggt/ego_motion / 0–40% | 42 | 100% | 0% | 2% | 14% | 40% | 5.33 | -4.82 | 0.13 |
| vggt/ego_motion / 40–60% | 33 | 100% | 0% | 6% | 27% | 39% | 4.51 | -4.40 | 0.34 |
| vggt/ego_motion / 60–80% | 40 | 100% | 10% | 22% | 50% | 78% | 2.04 | -1.14 | 0.24 |
| vggt/ego_motion / 80–100% | 133 | 100% | 11% | 24% | 43% | 70% | 2.26 | -0.85 | 0.09 |
| vggt/mono_depth_focal / 0–40% | 42 | 100% | 0% | 2% | 14% | 43% | 5.63 | -5.25 | 0.13 |
| vggt/mono_depth_focal / 40–60% | 33 | 100% | 3% | 9% | 24% | 45% | 4.44 | -4.33 | 0.27 |
| vggt/mono_depth_focal / 60–80% | 40 | 100% | 5% | 20% | 40% | 70% | 2.60 | -1.22 | 0.24 |
| vggt/mono_depth_focal / 80–100% | 133 | 100% | 14% | 29% | 47% | 70% | 2.30 | -0.63 | 0.10 |
| vggt/ground_plane / 0–40% | 42 | 100% | 2% | 5% | 10% | 24% | 6.69 | -6.67 | 0.11 |
| vggt/ground_plane / 40–60% | 33 | 100% | 0% | 0% | 15% | 24% | 7.39 | -7.38 | 0.24 |
| vggt/ground_plane / 60–80% | 40 | 100% | 8% | 10% | 25% | 52% | 3.95 | -2.85 | 0.21 |
| vggt/ground_plane / 80–100% | 133 | 100% | 7% | 15% | 32% | 60% | 3.18 | -2.43 | 0.09 |
| vggt/mono_depth / 0–40% | 42 | 100% | 0% | 7% | 14% | 40% | 4.88 | +3.31 | 0.18 |
| vggt/mono_depth / 40–60% | 33 | 100% | 0% | 6% | 21% | 36% | 5.60 | +5.47 | 0.38 |
| vggt/mono_depth / 60–80% | 40 | 100% | 5% | 5% | 8% | 20% | 6.50 | +6.47 | 0.32 |
| vggt/mono_depth / 80–100% | 133 | 100% | 1% | 4% | 8% | 22% | 6.62 | +6.59 | 0.13 |
| mast3r/lidar / 0–40% | 42 | 100% | 2% | 7% | 21% | 55% | 3.79 | -2.48 | 0.18 |
| mast3r/lidar / 40–60% | 33 | 100% | 9% | 15% | 24% | 52% | 3.70 | -3.48 | 0.30 |
| mast3r/lidar / 60–80% | 40 | 100% | 12% | 38% | 70% | 80% | 1.49 | -0.34 | 0.24 |
| mast3r/lidar / 80–100% | 133 | 100% | 20% | 35% | 59% | 77% | 1.53 | -0.14 | 0.09 |
| mast3r/ego_motion / 0–40% | 42 | 100% | 2% | 5% | 24% | 48% | 4.59 | -2.57 | 0.18 |
| mast3r/ego_motion / 40–60% | 33 | 100% | 9% | 12% | 21% | 45% | 4.78 | -2.65 | 0.30 |
| mast3r/ego_motion / 60–80% | 40 | 100% | 5% | 28% | 55% | 82% | 1.79 | -0.08 | 0.26 |
| mast3r/ego_motion / 80–100% | 133 | 100% | 14% | 36% | 56% | 74% | 1.73 | +0.08 | 0.09 |
| mast3r/mono_depth_focal / 0–40% | 42 | 100% | 2% | 5% | 14% | 45% | 4.25 | -3.40 | 0.17 |
| mast3r/mono_depth_focal / 40–60% | 33 | 100% | 0% | 9% | 15% | 48% | 4.16 | -3.92 | 0.29 |
| mast3r/mono_depth_focal / 60–80% | 40 | 100% | 10% | 28% | 52% | 72% | 1.89 | -0.52 | 0.24 |
| mast3r/mono_depth_focal / 80–100% | 133 | 100% | 17% | 26% | 43% | 68% | 2.46 | -0.47 | 0.09 |
| mast3r/ground_plane / 0–40% | 42 | 100% | 0% | 5% | 10% | 36% | 6.04 | -3.48 | 0.17 |
| mast3r/ground_plane / 40–60% | 33 | 100% | 3% | 3% | 18% | 36% | 6.44 | -5.69 | 0.28 |
| mast3r/ground_plane / 60–80% | 40 | 100% | 5% | 20% | 42% | 72% | 2.55 | -1.20 | 0.23 |
| mast3r/ground_plane / 80–100% | 133 | 100% | 11% | 21% | 44% | 71% | 2.24 | -1.03 | 0.09 |
| mast3r/mono_depth / 0–40% | 42 | 100% | 0% | 2% | 10% | 24% | 7.73 | +5.08 | 0.23 |
| mast3r/mono_depth / 40–60% | 33 | 100% | 0% | 0% | 6% | 18% | 5.90 | +5.68 | 0.39 |
| mast3r/mono_depth / 60–80% | 40 | 100% | 0% | 2% | 5% | 12% | 7.01 | +6.78 | 0.33 |
| mast3r/mono_depth / 80–100% | 133 | 100% | 1% | 3% | 5% | 17% | 7.24 | +7.17 | 0.12 |
| cut3r/lidar / 0–40% | 42 | 100% | 0% | 2% | 12% | 38% | 5.68 | -4.12 | 0.16 |
| cut3r/lidar / 40–60% | 33 | 100% | 9% | 21% | 24% | 45% | 4.83 | -4.72 | 0.22 |
| cut3r/lidar / 60–80% | 40 | 100% | 10% | 22% | 42% | 70% | 2.33 | -0.79 | 0.24 |
| cut3r/lidar / 80–100% | 133 | 100% | 8% | 26% | 53% | 72% | 1.94 | -0.80 | 0.09 |
| cut3r/ego_motion / 0–40% | 42 | 100% | 2% | 2% | 12% | 33% | 6.05 | -4.40 | 0.14 |
| cut3r/ego_motion / 40–60% | 33 | 100% | 9% | 12% | 21% | 36% | 6.75 | -6.70 | 0.20 |
| cut3r/ego_motion / 60–80% | 40 | 100% | 10% | 32% | 50% | 72% | 1.87 | -0.99 | 0.23 |
| cut3r/ego_motion / 80–100% | 133 | 100% | 12% | 23% | 49% | 71% | 2.01 | -1.49 | 0.09 |
| cut3r/mono_depth_focal / 0–40% | 42 | 100% | 0% | 0% | 12% | 31% | 5.87 | -4.19 | 0.16 |
| cut3r/mono_depth_focal / 40–60% | 33 | 100% | 3% | 6% | 21% | 42% | 4.82 | -4.71 | 0.22 |
| cut3r/mono_depth_focal / 60–80% | 40 | 100% | 10% | 22% | 38% | 55% | 2.81 | -0.12 | 0.23 |
| cut3r/mono_depth_focal / 80–100% | 133 | 100% | 11% | 22% | 46% | 65% | 2.33 | -1.12 | 0.09 |
| cut3r/ground_plane / 0–40% | 42 | 100% | 0% | 2% | 5% | 19% | 8.80 | -8.80 | 0.13 |
| cut3r/ground_plane / 40–60% | 33 | 100% | 3% | 6% | 21% | 30% | 9.29 | -9.27 | 0.17 |
| cut3r/ground_plane / 60–80% | 40 | 100% | 0% | 5% | 20% | 50% | 4.15 | -4.13 | 0.18 |
| cut3r/ground_plane / 80–100% | 133 | 100% | 5% | 9% | 29% | 53% | 3.32 | -3.24 | 0.08 |
| cut3r/mono_depth / 0–40% | 42 | 100% | 2% | 5% | 7% | 33% | 6.16 | +3.59 | 0.22 |
| cut3r/mono_depth / 40–60% | 33 | 100% | 6% | 15% | 27% | 42% | 4.73 | +3.22 | 0.30 |
| cut3r/mono_depth / 60–80% | 40 | 100% | 2% | 2% | 10% | 28% | 6.60 | +6.55 | 0.31 |
| cut3r/mono_depth / 80–100% | 133 | 100% | 2% | 3% | 10% | 32% | 5.27 | +5.17 | 0.12 |
| monst3r/lidar / 0–40% | 42 | 100% | 2% | 5% | 17% | 57% | 3.72 | -1.68 | 0.14 |
| monst3r/lidar / 40–60% | 33 | 100% | 9% | 18% | 42% | 64% | 2.84 | -0.75 | 0.32 |
| monst3r/lidar / 60–80% | 40 | 100% | 5% | 20% | 48% | 82% | 2.03 | +0.20 | 0.25 |
| monst3r/lidar / 80–100% | 133 | 100% | 11% | 29% | 53% | 77% | 1.89 | -0.27 | 0.10 |
| monst3r/ego_motion / 0–40% | 42 | 100% | 2% | 7% | 12% | 50% | 3.95 | -2.25 | 0.13 |
| monst3r/ego_motion / 40–60% | 33 | 100% | 0% | 15% | 36% | 48% | 4.07 | -1.25 | 0.30 |
| monst3r/ego_motion / 60–80% | 40 | 100% | 8% | 20% | 42% | 80% | 2.14 | -0.84 | 0.25 |
| monst3r/ego_motion / 80–100% | 133 | 100% | 9% | 22% | 46% | 76% | 2.15 | -0.83 | 0.10 |
| monst3r/mono_depth_focal / 0–40% | 42 | 100% | 0% | 5% | 12% | 50% | 4.10 | -2.65 | 0.14 |
| monst3r/mono_depth_focal / 40–60% | 33 | 100% | 3% | 15% | 30% | 55% | 3.76 | -1.64 | 0.30 |
| monst3r/mono_depth_focal / 60–80% | 40 | 100% | 10% | 30% | 45% | 72% | 2.64 | -0.17 | 0.25 |
| monst3r/mono_depth_focal / 80–100% | 133 | 100% | 12% | 26% | 47% | 71% | 2.10 | -0.82 | 0.10 |
| monst3r/ground_plane / 0–40% | 42 | 100% | 0% | 7% | 19% | 43% | 4.74 | -3.88 | 0.13 |
| monst3r/ground_plane / 40–60% | 33 | 100% | 3% | 12% | 33% | 48% | 4.98 | -3.24 | 0.27 |
| monst3r/ground_plane / 60–80% | 40 | 100% | 8% | 18% | 42% | 68% | 2.59 | -1.35 | 0.24 |
| monst3r/ground_plane / 80–100% | 133 | 100% | 9% | 16% | 39% | 72% | 2.71 | -1.83 | 0.09 |
| monst3r/mono_depth / 0–40% | 42 | 100% | 2% | 2% | 5% | 24% | 9.25 | +7.19 | 0.19 |
| monst3r/mono_depth / 40–60% | 33 | 100% | 3% | 3% | 6% | 15% | 7.83 | +7.78 | 0.41 |
| monst3r/mono_depth / 60–80% | 40 | 100% | 5% | 5% | 5% | 15% | 7.85 | +7.83 | 0.34 |
| monst3r/mono_depth / 80–100% | 133 | 100% | 1% | 2% | 11% | 23% | 6.40 | +6.37 | 0.14 |

| run / class, motion (ground-truth box speed above 0.5 m/s = moving) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / car, static | 130 | 92% | 11% | 45% | 69% | 74% | 1.01 | -0.60 | 0.41 |
| lidar_oracle/native / car, moving | 32 | 97% | 6% | 38% | 91% | 94% | 1.03 | -0.99 | 0.29 |
| lidar_oracle/native / pedestrian, static | 30 | 97% | 70% | 83% | 87% | 90% | 0.31 | +0.26 | 0.05 |
| lidar_oracle/native / pedestrian, moving | 56 | 95% | 62% | 71% | 79% | 89% | 0.35 | +0.30 | 0.08 |
| vggt/lidar / car, static | 130 | 100% | 13% | 25% | 45% | 65% | 2.41 | -2.14 | 0.28 |
| vggt/lidar / car, moving | 32 | 100% | 19% | 28% | 59% | 72% | 1.38 | +0.62 | 0.21 |
| vggt/lidar / pedestrian, static | 30 | 100% | 30% | 47% | 67% | 73% | 1.12 | +0.38 | 0.05 |
| vggt/lidar / pedestrian, moving | 56 | 100% | 12% | 23% | 43% | 70% | 2.35 | -0.10 | 0.06 |
| vggt/ego_motion / car, static | 130 | 100% | 7% | 15% | 35% | 59% | 2.98 | -2.67 | 0.27 |
| vggt/ego_motion / car, moving | 32 | 100% | 3% | 19% | 34% | 66% | 2.48 | -0.56 | 0.22 |
| vggt/ego_motion / pedestrian, static | 30 | 100% | 20% | 30% | 60% | 73% | 1.65 | -0.65 | 0.04 |
| vggt/ego_motion / pedestrian, moving | 56 | 100% | 5% | 18% | 30% | 61% | 3.31 | -0.30 | 0.06 |
| vggt/mono_depth_focal / car, static | 130 | 100% | 5% | 15% | 28% | 56% | 3.48 | -3.48 | 0.27 |
| vggt/mono_depth_focal / car, moving | 32 | 100% | 22% | 31% | 53% | 69% | 1.80 | +0.33 | 0.21 |
| vggt/mono_depth_focal / pedestrian, static | 30 | 100% | 7% | 20% | 37% | 70% | 2.77 | +1.51 | 0.04 |
| vggt/mono_depth_focal / pedestrian, moving | 56 | 100% | 9% | 25% | 48% | 68% | 2.25 | -1.02 | 0.06 |
| vggt/ground_plane / car, static | 130 | 100% | 2% | 6% | 18% | 32% | 5.70 | -5.69 | 0.24 |
| vggt/ground_plane / car, moving | 32 | 100% | 6% | 9% | 34% | 66% | 2.51 | -1.58 | 0.19 |
| vggt/ground_plane / pedestrian, static | 30 | 100% | 13% | 13% | 30% | 77% | 2.61 | -2.25 | 0.04 |
| vggt/ground_plane / pedestrian, moving | 56 | 100% | 9% | 20% | 32% | 59% | 2.97 | -2.31 | 0.06 |
| vggt/mono_depth / car, static | 130 | 100% | 1% | 3% | 10% | 30% | 5.43 | +5.06 | 0.37 |
| vggt/mono_depth / car, moving | 32 | 100% | 0% | 0% | 3% | 16% | 9.60 | +9.60 | 0.29 |
| vggt/mono_depth / pedestrian, static | 30 | 100% | 0% | 7% | 7% | 17% | 8.58 | +8.41 | 0.06 |
| vggt/mono_depth / pedestrian, moving | 56 | 100% | 4% | 11% | 20% | 30% | 6.69 | +6.69 | 0.08 |
| mast3r/lidar / car, static | 130 | 100% | 15% | 28% | 51% | 71% | 1.95 | -1.41 | 0.29 |
| mast3r/lidar / car, moving | 32 | 100% | 9% | 25% | 44% | 62% | 2.40 | +0.73 | 0.18 |
| mast3r/lidar / pedestrian, static | 30 | 100% | 23% | 37% | 67% | 83% | 1.32 | +0.48 | 0.05 |
| mast3r/lidar / pedestrian, moving | 56 | 100% | 9% | 25% | 41% | 66% | 2.15 | +0.59 | 0.05 |
| mast3r/ego_motion / car, static | 130 | 100% | 13% | 28% | 45% | 67% | 2.35 | -1.02 | 0.30 |
| mast3r/ego_motion / car, moving | 32 | 100% | 3% | 31% | 53% | 62% | 1.81 | +0.54 | 0.18 |
| mast3r/ego_motion / pedestrian, static | 30 | 100% | 7% | 20% | 47% | 80% | 2.08 | +1.56 | 0.04 |
| mast3r/ego_motion / pedestrian, moving | 56 | 100% | 9% | 21% | 43% | 64% | 2.69 | -0.44 | 0.06 |
| mast3r/mono_depth_focal / car, static | 130 | 100% | 8% | 18% | 32% | 62% | 3.20 | -2.65 | 0.27 |
| mast3r/mono_depth_focal / car, moving | 32 | 100% | 16% | 41% | 50% | 62% | 1.64 | +0.62 | 0.17 |
| mast3r/mono_depth_focal / pedestrian, static | 30 | 100% | 20% | 27% | 57% | 87% | 1.80 | +1.20 | 0.04 |
| mast3r/mono_depth_focal / pedestrian, moving | 56 | 100% | 9% | 12% | 25% | 50% | 3.86 | -1.99 | 0.05 |
| mast3r/ground_plane / car, static | 130 | 100% | 6% | 13% | 31% | 55% | 3.53 | -2.92 | 0.27 |
| mast3r/ground_plane / car, moving | 32 | 100% | 6% | 19% | 50% | 62% | 2.05 | +0.16 | 0.16 |
| mast3r/ground_plane / pedestrian, static | 30 | 100% | 10% | 23% | 53% | 83% | 1.79 | -0.96 | 0.04 |
| mast3r/ground_plane / pedestrian, moving | 56 | 100% | 7% | 16% | 23% | 59% | 3.52 | +0.15 | 0.07 |
| mast3r/mono_depth / car, static | 130 | 100% | 0% | 1% | 4% | 16% | 6.83 | +6.22 | 0.38 |
| mast3r/mono_depth / car, moving | 32 | 100% | 0% | 6% | 9% | 25% | 8.08 | +8.08 | 0.23 |
| mast3r/mono_depth / pedestrian, static | 30 | 100% | 0% | 3% | 7% | 10% | 7.94 | +7.86 | 0.06 |
| mast3r/mono_depth / pedestrian, moving | 56 | 100% | 2% | 4% | 7% | 21% | 6.88 | +6.49 | 0.06 |
| cut3r/lidar / car, static | 130 | 100% | 5% | 15% | 34% | 55% | 3.21 | -2.86 | 0.26 |
| cut3r/lidar / car, moving | 32 | 100% | 0% | 28% | 59% | 72% | 1.67 | -1.54 | 0.16 |
| cut3r/lidar / pedestrian, static | 30 | 100% | 13% | 23% | 43% | 87% | 2.20 | +1.94 | 0.05 |
| cut3r/lidar / pedestrian, moving | 56 | 100% | 11% | 30% | 45% | 61% | 2.73 | +0.27 | 0.05 |
| cut3r/ego_motion / car, static | 130 | 100% | 5% | 18% | 30% | 50% | 4.00 | -3.73 | 0.25 |
| cut3r/ego_motion / car, moving | 32 | 100% | 12% | 16% | 50% | 78% | 1.97 | -1.97 | 0.15 |
| cut3r/ego_motion / pedestrian, static | 30 | 100% | 17% | 20% | 60% | 87% | 1.58 | +1.26 | 0.05 |
| cut3r/ego_motion / pedestrian, moving | 56 | 100% | 14% | 25% | 43% | 59% | 2.62 | -0.79 | 0.05 |
| cut3r/mono_depth_focal / car, static | 130 | 100% | 5% | 14% | 33% | 52% | 3.76 | -3.15 | 0.25 |
| cut3r/mono_depth_focal / car, moving | 32 | 100% | 12% | 25% | 56% | 81% | 1.86 | -1.69 | 0.16 |
| cut3r/mono_depth_focal / pedestrian, static | 30 | 100% | 7% | 7% | 20% | 47% | 4.04 | +3.40 | 0.05 |
| cut3r/mono_depth_focal / pedestrian, moving | 56 | 100% | 12% | 21% | 38% | 50% | 4.10 | -0.87 | 0.04 |
| cut3r/ground_plane / car, static | 130 | 100% | 0% | 2% | 13% | 28% | 6.64 | -6.62 | 0.22 |
| cut3r/ground_plane / car, moving | 32 | 100% | 0% | 0% | 28% | 53% | 3.63 | -3.62 | 0.14 |
| cut3r/ground_plane / pedestrian, static | 30 | 100% | 10% | 13% | 57% | 80% | 1.90 | -1.81 | 0.04 |
| cut3r/ground_plane / pedestrian, moving | 56 | 100% | 7% | 18% | 23% | 54% | 3.84 | -2.47 | 0.04 |
| cut3r/mono_depth / car, static | 130 | 100% | 2% | 5% | 12% | 33% | 5.32 | +4.49 | 0.34 |
| cut3r/mono_depth / car, moving | 32 | 100% | 6% | 9% | 19% | 53% | 3.67 | +3.61 | 0.22 |
| cut3r/mono_depth / pedestrian, static | 30 | 100% | 0% | 0% | 3% | 13% | 11.02 | +10.86 | 0.07 |
| cut3r/mono_depth / pedestrian, moving | 56 | 100% | 4% | 4% | 11% | 32% | 6.44 | +6.44 | 0.06 |
| monst3r/lidar / car, static | 130 | 100% | 8% | 26% | 48% | 75% | 2.06 | -0.99 | 0.30 |
| monst3r/lidar / car, moving | 32 | 100% | 9% | 28% | 62% | 84% | 1.78 | -1.26 | 0.17 |
| monst3r/lidar / pedestrian, static | 30 | 100% | 3% | 3% | 20% | 67% | 2.60 | +2.29 | 0.05 |
| monst3r/lidar / pedestrian, moving | 56 | 100% | 9% | 20% | 39% | 66% | 2.75 | +0.83 | 0.06 |
| monst3r/ego_motion / car, static | 130 | 100% | 5% | 22% | 40% | 65% | 2.75 | -1.47 | 0.29 |
| monst3r/ego_motion / car, moving | 32 | 100% | 3% | 16% | 47% | 84% | 2.09 | -1.92 | 0.17 |
| monst3r/ego_motion / pedestrian, static | 30 | 100% | 7% | 7% | 27% | 67% | 2.72 | +2.26 | 0.05 |
| monst3r/ego_motion / pedestrian, moving | 56 | 100% | 12% | 18% | 36% | 70% | 3.29 | +0.48 | 0.06 |
| monst3r/mono_depth_focal / car, static | 130 | 100% | 10% | 25% | 42% | 65% | 2.60 | -1.80 | 0.29 |
| monst3r/mono_depth_focal / car, moving | 32 | 100% | 9% | 31% | 56% | 84% | 1.70 | -1.23 | 0.17 |
| monst3r/mono_depth_focal / pedestrian, static | 30 | 100% | 7% | 7% | 13% | 57% | 3.40 | +3.31 | 0.05 |
| monst3r/mono_depth_focal / pedestrian, moving | 56 | 100% | 5% | 14% | 34% | 61% | 3.18 | -0.52 | 0.06 |
| monst3r/ground_plane / car, static | 130 | 100% | 5% | 14% | 38% | 59% | 3.23 | -2.94 | 0.27 |
| monst3r/ground_plane / car, moving | 32 | 100% | 6% | 9% | 38% | 72% | 2.93 | -2.53 | 0.16 |
| monst3r/ground_plane / pedestrian, static | 30 | 100% | 13% | 17% | 47% | 73% | 2.18 | +1.86 | 0.05 |
| monst3r/ground_plane / pedestrian, moving | 56 | 100% | 5% | 16% | 23% | 62% | 3.21 | -2.03 | 0.06 |
| monst3r/mono_depth / car, static | 130 | 100% | 1% | 1% | 4% | 17% | 6.94 | +6.51 | 0.40 |
| monst3r/mono_depth / car, moving | 32 | 100% | 0% | 0% | 22% | 47% | 4.36 | +4.31 | 0.24 |
| monst3r/mono_depth / pedestrian, static | 30 | 100% | 0% | 0% | 3% | 3% | 10.72 | +10.71 | 0.07 |
| monst3r/mono_depth / pedestrian, moving | 56 | 100% | 7% | 9% | 12% | 25% | 7.09 | +7.09 | 0.08 |

| run / ego speed over the clip | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| lidar_oracle/native / 0.5–5 m/s | 120 | 93% | 31% | 60% | 77% | 83% | 0.74 | -0.18 | 0.21 |
| lidar_oracle/native / 5 m/s and more | 128 | 94% | 27% | 50% | 76% | 80% | 0.98 | -0.44 | 0.20 |
| vggt/lidar / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| vggt/lidar / 0.5–5 m/s | 120 | 100% | 21% | 35% | 56% | 74% | 1.64 | -0.44 | 0.15 |
| vggt/lidar / 5 m/s and more | 128 | 100% | 11% | 21% | 42% | 62% | 2.47 | -1.63 | 0.12 |
| vggt/ego_motion / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| vggt/ego_motion / 0.5–5 m/s | 120 | 100% | 8% | 20% | 44% | 69% | 2.28 | -0.49 | 0.17 |
| vggt/ego_motion / 5 m/s and more | 128 | 100% | 7% | 16% | 30% | 55% | 3.66 | -2.72 | 0.11 |
| vggt/mono_depth_focal / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| vggt/mono_depth_focal / 0.5–5 m/s | 120 | 100% | 4% | 18% | 39% | 68% | 2.70 | -1.42 | 0.16 |
| vggt/mono_depth_focal / 5 m/s and more | 128 | 100% | 12% | 23% | 35% | 56% | 3.41 | -2.60 | 0.12 |
| vggt/ground_plane / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| vggt/ground_plane / 0.5–5 m/s | 120 | 100% | 7% | 12% | 32% | 58% | 3.14 | -2.50 | 0.13 |
| vggt/ground_plane / 5 m/s and more | 128 | 100% | 4% | 9% | 18% | 38% | 5.51 | -5.14 | 0.11 |
| vggt/mono_depth / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| vggt/mono_depth / 0.5–5 m/s | 120 | 100% | 1% | 7% | 15% | 32% | 5.51 | +5.39 | 0.21 |
| vggt/mono_depth / 5 m/s and more | 128 | 100% | 2% | 3% | 7% | 22% | 6.83 | +6.52 | 0.16 |
| mast3r/lidar / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| mast3r/lidar / 0.5–5 m/s | 120 | 100% | 12% | 24% | 52% | 73% | 1.90 | -0.09 | 0.18 |
| mast3r/lidar / 5 m/s and more | 128 | 100% | 16% | 31% | 47% | 67% | 2.15 | -0.76 | 0.11 |
| mast3r/ego_motion / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| mast3r/ego_motion / 0.5–5 m/s | 120 | 100% | 10% | 22% | 46% | 69% | 2.26 | +0.48 | 0.18 |
| mast3r/ego_motion / 5 m/s and more | 128 | 100% | 10% | 30% | 46% | 66% | 2.16 | -1.45 | 0.11 |
| mast3r/mono_depth_focal / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| mast3r/mono_depth_focal / 0.5–5 m/s | 120 | 100% | 9% | 20% | 34% | 61% | 3.15 | -0.39 | 0.17 |
| mast3r/mono_depth_focal / 5 m/s and more | 128 | 100% | 12% | 21% | 38% | 63% | 3.03 | -1.71 | 0.11 |
| mast3r/ground_plane / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| mast3r/ground_plane / 0.5–5 m/s | 120 | 100% | 9% | 21% | 38% | 66% | 2.71 | -0.33 | 0.17 |
| mast3r/ground_plane / 5 m/s and more | 128 | 100% | 5% | 11% | 30% | 55% | 3.52 | -2.80 | 0.10 |
| mast3r/mono_depth / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| mast3r/mono_depth / 0.5–5 m/s | 120 | 100% | 0% | 2% | 6% | 22% | 6.91 | +6.11 | 0.23 |
| mast3r/mono_depth / 5 m/s and more | 128 | 100% | 1% | 2% | 5% | 13% | 7.50 | +7.16 | 0.15 |
| cut3r/lidar / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| cut3r/lidar / 0.5–5 m/s | 120 | 100% | 7% | 26% | 50% | 76% | 1.99 | -0.75 | 0.16 |
| cut3r/lidar / 5 m/s and more | 128 | 100% | 7% | 16% | 32% | 50% | 3.76 | -2.45 | 0.10 |
| cut3r/ego_motion / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| cut3r/ego_motion / 0.5–5 m/s | 120 | 100% | 12% | 26% | 50% | 71% | 2.02 | -1.59 | 0.15 |
| cut3r/ego_motion / 5 m/s and more | 128 | 100% | 8% | 13% | 29% | 50% | 4.08 | -2.42 | 0.10 |
| cut3r/mono_depth_focal / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| cut3r/mono_depth_focal / 0.5–5 m/s | 120 | 100% | 8% | 19% | 42% | 61% | 2.34 | -0.76 | 0.17 |
| cut3r/mono_depth_focal / 5 m/s and more | 128 | 100% | 9% | 13% | 29% | 49% | 4.20 | -3.08 | 0.10 |
| cut3r/ground_plane / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| cut3r/ground_plane / 0.5–5 m/s | 120 | 100% | 3% | 8% | 33% | 57% | 3.28 | -2.98 | 0.14 |
| cut3r/ground_plane / 5 m/s and more | 128 | 100% | 2% | 5% | 12% | 31% | 6.03 | -5.76 | 0.08 |
| cut3r/mono_depth / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| cut3r/mono_depth / 0.5–5 m/s | 120 | 100% | 2% | 4% | 12% | 32% | 5.90 | +5.65 | 0.22 |
| cut3r/mono_depth / 5 m/s and more | 128 | 100% | 3% | 5% | 12% | 34% | 5.13 | +4.64 | 0.14 |
| monst3r/lidar / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| monst3r/lidar / 0.5–5 m/s | 120 | 100% | 8% | 23% | 48% | 77% | 2.03 | +0.09 | 0.18 |
| monst3r/lidar / 5 m/s and more | 128 | 100% | 8% | 21% | 41% | 70% | 2.32 | -0.87 | 0.12 |
| monst3r/ego_motion / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| monst3r/ego_motion / 0.5–5 m/s | 120 | 100% | 6% | 16% | 39% | 72% | 2.43 | -0.48 | 0.17 |
| monst3r/ego_motion / 5 m/s and more | 128 | 100% | 7% | 20% | 38% | 66% | 2.98 | -1.28 | 0.12 |
| monst3r/mono_depth_focal / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| monst3r/mono_depth_focal / 0.5–5 m/s | 120 | 100% | 8% | 23% | 38% | 68% | 2.98 | -0.57 | 0.18 |
| monst3r/mono_depth_focal / 5 m/s and more | 128 | 100% | 9% | 20% | 39% | 62% | 2.57 | -1.52 | 0.12 |
| monst3r/ground_plane / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| monst3r/ground_plane / 0.5–5 m/s | 120 | 100% | 7% | 16% | 46% | 70% | 2.51 | -0.98 | 0.17 |
| monst3r/ground_plane / 5 m/s and more | 128 | 100% | 6% | 12% | 26% | 57% | 3.40 | -3.21 | 0.11 |
| monst3r/mono_depth / under 0.5 m/s | 0 | – | – | – | – | – | – | – | – |
| monst3r/mono_depth / 0.5–5 m/s | 120 | 100% | 2% | 2% | 12% | 29% | 6.54 | +6.43 | 0.24 |
| monst3r/mono_depth / 5 m/s and more | 128 | 100% | 2% | 2% | 4% | 13% | 7.54 | +7.31 | 0.16 |

| run / image share covered by moving objects (2D boxes) | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / none | 53 | 96% | 11% | 40% | 72% | 79% | 1.06 | -0.63 | 0.53 |
| lidar_oracle/native / up to 2% | 34 | 85% | 21% | 59% | 79% | 82% | 0.82 | -0.65 | 0.20 |
| lidar_oracle/native / over 2% | 161 | 94% | 37% | 59% | 77% | 83% | 0.73 | +0.20 | 0.13 |
| vggt/lidar / none | 53 | 100% | 13% | 32% | 45% | 62% | 2.68 | -2.68 | 0.30 |
| vggt/lidar / up to 2% | 34 | 100% | 24% | 35% | 50% | 76% | 2.02 | -1.37 | 0.17 |
| vggt/lidar / over 2% | 161 | 100% | 15% | 25% | 50% | 68% | 2.05 | -0.67 | 0.10 |
| vggt/ego_motion / none | 53 | 100% | 8% | 19% | 34% | 53% | 3.83 | -3.79 | 0.28 |
| vggt/ego_motion / up to 2% | 34 | 100% | 6% | 18% | 44% | 74% | 2.69 | -1.42 | 0.17 |
| vggt/ego_motion / over 2% | 161 | 100% | 8% | 17% | 37% | 63% | 2.74 | -0.97 | 0.10 |
| vggt/mono_depth_focal / none | 53 | 100% | 9% | 25% | 42% | 68% | 2.50 | -2.49 | 0.29 |
| vggt/mono_depth_focal / up to 2% | 34 | 100% | 6% | 18% | 35% | 68% | 2.94 | -2.62 | 0.17 |
| vggt/mono_depth_focal / over 2% | 161 | 100% | 9% | 19% | 36% | 59% | 3.19 | -1.42 | 0.10 |
| vggt/ground_plane / none | 53 | 100% | 0% | 4% | 17% | 40% | 5.30 | -5.21 | 0.27 |
| vggt/ground_plane / up to 2% | 34 | 100% | 15% | 21% | 32% | 38% | 5.07 | -5.06 | 0.15 |
| vggt/ground_plane / over 2% | 161 | 100% | 5% | 11% | 25% | 53% | 3.66 | -2.76 | 0.09 |
| vggt/mono_depth / none | 53 | 100% | 0% | 0% | 6% | 23% | 5.81 | +5.38 | 0.40 |
| vggt/mono_depth / up to 2% | 34 | 100% | 3% | 3% | 6% | 21% | 6.29 | +6.27 | 0.23 |
| vggt/mono_depth / over 2% | 161 | 100% | 1% | 7% | 14% | 29% | 6.36 | +5.73 | 0.14 |
| mast3r/lidar / none | 53 | 100% | 17% | 28% | 49% | 72% | 2.07 | -1.95 | 0.30 |
| mast3r/lidar / up to 2% | 34 | 100% | 15% | 32% | 59% | 71% | 1.60 | -0.88 | 0.15 |
| mast3r/lidar / over 2% | 161 | 100% | 13% | 27% | 48% | 70% | 2.14 | -0.16 | 0.10 |
| mast3r/ego_motion / none | 53 | 100% | 11% | 30% | 45% | 72% | 2.17 | -1.96 | 0.30 |
| mast3r/ego_motion / up to 2% | 34 | 100% | 15% | 35% | 59% | 71% | 1.63 | -0.36 | 0.15 |
| mast3r/ego_motion / over 2% | 161 | 100% | 9% | 23% | 43% | 65% | 2.67 | +0.14 | 0.10 |
| mast3r/mono_depth_focal / none | 53 | 100% | 17% | 32% | 43% | 72% | 2.61 | -2.41 | 0.29 |
| mast3r/mono_depth_focal / up to 2% | 34 | 100% | 3% | 15% | 35% | 74% | 2.96 | -1.60 | 0.14 |
| mast3r/mono_depth_focal / over 2% | 161 | 100% | 11% | 18% | 34% | 57% | 3.40 | -1.13 | 0.10 |
| mast3r/ground_plane / none | 53 | 100% | 8% | 13% | 26% | 51% | 3.84 | -3.84 | 0.26 |
| mast3r/ground_plane / up to 2% | 34 | 100% | 6% | 18% | 41% | 65% | 2.41 | -1.70 | 0.14 |
| mast3r/ground_plane / over 2% | 161 | 100% | 7% | 16% | 35% | 63% | 3.05 | -0.85 | 0.11 |
| mast3r/mono_depth / none | 53 | 100% | 0% | 2% | 6% | 21% | 5.92 | +5.85 | 0.39 |
| mast3r/mono_depth / up to 2% | 34 | 100% | 0% | 0% | 3% | 9% | 7.81 | +7.78 | 0.19 |
| mast3r/mono_depth / over 2% | 161 | 100% | 1% | 3% | 6% | 19% | 7.24 | +6.97 | 0.13 |
| cut3r/lidar / none | 53 | 100% | 8% | 21% | 38% | 53% | 3.20 | -3.16 | 0.25 |
| cut3r/lidar / up to 2% | 34 | 100% | 9% | 15% | 47% | 76% | 2.17 | -1.71 | 0.14 |
| cut3r/lidar / over 2% | 161 | 100% | 6% | 22% | 40% | 63% | 2.60 | -0.83 | 0.09 |
| cut3r/ego_motion / none | 53 | 100% | 6% | 23% | 32% | 47% | 4.31 | -4.09 | 0.26 |
| cut3r/ego_motion / up to 2% | 34 | 100% | 12% | 24% | 35% | 65% | 2.87 | -2.59 | 0.14 |
| cut3r/ego_motion / over 2% | 161 | 100% | 11% | 17% | 42% | 63% | 2.69 | -1.59 | 0.09 |
| cut3r/mono_depth_focal / none | 53 | 100% | 8% | 19% | 38% | 57% | 2.32 | -2.01 | 0.25 |
| cut3r/mono_depth_focal / up to 2% | 34 | 100% | 12% | 21% | 35% | 68% | 2.72 | -2.46 | 0.14 |
| cut3r/mono_depth_focal / over 2% | 161 | 100% | 7% | 14% | 35% | 52% | 3.92 | -1.57 | 0.09 |
| cut3r/ground_plane / none | 53 | 100% | 0% | 2% | 15% | 30% | 6.81 | -6.79 | 0.19 |
| cut3r/ground_plane / up to 2% | 34 | 100% | 0% | 0% | 6% | 29% | 5.72 | -5.71 | 0.12 |
| cut3r/ground_plane / over 2% | 161 | 100% | 4% | 10% | 29% | 51% | 3.91 | -3.24 | 0.08 |
| cut3r/mono_depth / none | 53 | 100% | 0% | 2% | 8% | 28% | 5.54 | +4.74 | 0.33 |
| cut3r/mono_depth / up to 2% | 34 | 100% | 9% | 12% | 12% | 29% | 6.84 | +6.80 | 0.19 |
| cut3r/mono_depth / over 2% | 161 | 100% | 2% | 4% | 13% | 35% | 5.56 | +5.08 | 0.13 |
| monst3r/lidar / none | 53 | 100% | 13% | 30% | 49% | 74% | 2.10 | -1.26 | 0.34 |
| monst3r/lidar / up to 2% | 34 | 100% | 6% | 24% | 56% | 79% | 1.82 | -0.97 | 0.14 |
| monst3r/lidar / over 2% | 161 | 100% | 7% | 19% | 40% | 71% | 2.22 | +0.28 | 0.11 |
| monst3r/ego_motion / none | 53 | 100% | 6% | 21% | 38% | 64% | 3.02 | -1.91 | 0.34 |
| monst3r/ego_motion / up to 2% | 34 | 100% | 3% | 24% | 47% | 76% | 2.25 | -1.08 | 0.14 |
| monst3r/ego_motion / over 2% | 161 | 100% | 7% | 16% | 37% | 68% | 2.83 | -0.09 | 0.10 |
| monst3r/mono_depth_focal / none | 53 | 100% | 15% | 32% | 51% | 68% | 1.96 | -1.09 | 0.35 |
| monst3r/mono_depth_focal / up to 2% | 34 | 100% | 9% | 24% | 35% | 76% | 2.24 | -1.83 | 0.14 |
| monst3r/mono_depth_focal / over 2% | 161 | 100% | 6% | 17% | 35% | 62% | 3.18 | -0.86 | 0.10 |
| monst3r/ground_plane / none | 53 | 100% | 8% | 11% | 34% | 58% | 3.61 | -3.36 | 0.32 |
| monst3r/ground_plane / up to 2% | 34 | 100% | 6% | 21% | 32% | 71% | 2.98 | -2.47 | 0.14 |
| monst3r/ground_plane / over 2% | 161 | 100% | 6% | 14% | 37% | 63% | 2.92 | -1.83 | 0.09 |
| monst3r/mono_depth / none | 53 | 100% | 2% | 2% | 6% | 19% | 6.22 | +5.75 | 0.48 |
| monst3r/mono_depth / up to 2% | 34 | 100% | 0% | 0% | 0% | 9% | 7.96 | +7.95 | 0.20 |
| monst3r/mono_depth / over 2% | 161 | 100% | 2% | 3% | 11% | 24% | 7.40 | +6.94 | 0.14 |

| run / time of day | N | lifted | R@0.5 | R@1 | R@2 | R@4 | median err (m) | median radial (m) | median abs lateral (m) |
|---|---|---|---|---|---|---|---|---|---|
| lidar_oracle/native / day | 199 | 92% | 28% | 53% | 74% | 80% | 0.91 | -0.39 | 0.23 |
| lidar_oracle/native / night | 49 | 98% | 35% | 63% | 84% | 88% | 0.80 | +0.30 | 0.13 |
| vggt/lidar / day | 199 | 100% | 16% | 29% | 47% | 65% | 2.26 | -1.14 | 0.15 |
| vggt/lidar / night | 49 | 100% | 14% | 24% | 57% | 78% | 1.86 | -0.67 | 0.11 |
| vggt/ego_motion / day | 199 | 100% | 9% | 19% | 39% | 63% | 2.68 | -1.86 | 0.14 |
| vggt/ego_motion / night | 49 | 100% | 2% | 14% | 29% | 57% | 3.35 | +0.78 | 0.11 |
| vggt/mono_depth_focal / day | 199 | 100% | 9% | 20% | 36% | 62% | 3.08 | -1.86 | 0.15 |
| vggt/mono_depth_focal / night | 49 | 100% | 8% | 22% | 41% | 63% | 2.85 | -1.94 | 0.09 |
| vggt/ground_plane / day | 199 | 100% | 6% | 10% | 23% | 42% | 5.08 | -4.43 | 0.13 |
| vggt/ground_plane / night | 49 | 100% | 4% | 12% | 31% | 71% | 2.64 | -2.15 | 0.11 |
| vggt/mono_depth / day | 199 | 100% | 1% | 3% | 7% | 24% | 6.51 | +6.08 | 0.20 |
| vggt/mono_depth / night | 49 | 100% | 2% | 12% | 29% | 37% | 5.06 | +4.61 | 0.13 |
| mast3r/lidar / day | 199 | 100% | 16% | 31% | 53% | 75% | 1.78 | -0.67 | 0.14 |
| mast3r/lidar / night | 49 | 100% | 8% | 14% | 37% | 51% | 3.78 | +0.49 | 0.10 |
| mast3r/ego_motion / day | 199 | 100% | 11% | 30% | 50% | 71% | 1.98 | -0.62 | 0.14 |
| mast3r/ego_motion / night | 49 | 100% | 6% | 12% | 29% | 51% | 3.89 | +2.36 | 0.11 |
| mast3r/mono_depth_focal / day | 199 | 100% | 13% | 24% | 43% | 71% | 2.61 | -1.17 | 0.14 |
| mast3r/mono_depth_focal / night | 49 | 100% | 2% | 6% | 8% | 27% | 7.30 | -4.58 | 0.09 |
| mast3r/ground_plane / day | 199 | 100% | 8% | 17% | 37% | 64% | 2.86 | -2.21 | 0.13 |
| mast3r/ground_plane / night | 49 | 100% | 4% | 10% | 24% | 47% | 4.40 | +3.23 | 0.12 |
| mast3r/mono_depth / day | 199 | 100% | 1% | 2% | 5% | 16% | 7.36 | +7.13 | 0.20 |
| mast3r/mono_depth / night | 49 | 100% | 0% | 6% | 8% | 27% | 5.99 | +0.91 | 0.13 |
| cut3r/lidar / day | 199 | 100% | 7% | 21% | 39% | 61% | 2.79 | -1.59 | 0.12 |
| cut3r/lidar / night | 49 | 100% | 6% | 22% | 49% | 69% | 2.33 | -1.09 | 0.10 |
| cut3r/ego_motion / day | 199 | 100% | 11% | 20% | 38% | 57% | 3.25 | -1.96 | 0.12 |
| cut3r/ego_motion / night | 49 | 100% | 6% | 16% | 43% | 73% | 2.39 | -2.01 | 0.10 |
| cut3r/mono_depth_focal / day | 199 | 100% | 9% | 17% | 35% | 55% | 3.42 | -1.86 | 0.12 |
| cut3r/mono_depth_focal / night | 49 | 100% | 4% | 12% | 39% | 53% | 3.16 | -2.07 | 0.10 |
| cut3r/ground_plane / day | 199 | 100% | 2% | 5% | 21% | 43% | 4.91 | -4.59 | 0.10 |
| cut3r/ground_plane / night | 49 | 100% | 6% | 16% | 29% | 47% | 4.40 | -4.01 | 0.09 |
| cut3r/mono_depth / day | 199 | 100% | 2% | 4% | 10% | 33% | 5.62 | +5.26 | 0.17 |
| cut3r/mono_depth / night | 49 | 100% | 6% | 8% | 18% | 33% | 4.82 | +4.46 | 0.14 |
| monst3r/lidar / day | 199 | 100% | 9% | 22% | 45% | 72% | 2.11 | -0.61 | 0.15 |
| monst3r/lidar / night | 49 | 100% | 6% | 24% | 43% | 76% | 2.32 | +0.28 | 0.14 |
| monst3r/ego_motion / day | 199 | 100% | 6% | 18% | 39% | 67% | 2.45 | -1.17 | 0.14 |
| monst3r/ego_motion / night | 49 | 100% | 10% | 18% | 35% | 73% | 3.08 | +0.64 | 0.14 |
| monst3r/mono_depth_focal / day | 199 | 100% | 10% | 22% | 37% | 65% | 2.72 | -0.96 | 0.15 |
| monst3r/mono_depth_focal / night | 49 | 100% | 4% | 20% | 43% | 67% | 2.97 | -1.64 | 0.12 |
| monst3r/ground_plane / day | 199 | 100% | 7% | 14% | 35% | 62% | 3.07 | -2.07 | 0.14 |
| monst3r/ground_plane / night | 49 | 100% | 6% | 14% | 39% | 67% | 2.95 | -1.64 | 0.11 |
| monst3r/mono_depth / day | 199 | 100% | 2% | 2% | 6% | 18% | 7.53 | +7.24 | 0.20 |
| monst3r/mono_depth / night | 49 | 100% | 4% | 4% | 16% | 35% | 5.76 | +5.76 | 0.16 |

