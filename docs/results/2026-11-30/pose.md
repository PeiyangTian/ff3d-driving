# Camera pose against ego poses, 47 clips

Frame pairs within a clip. Direction and AUC use pairs with a true baseline of at least 0.5 m; ATE uses clips where the camera moved at least 1.0 m. Medians unless noted.

| model / clips | clips | rotation (deg) | pairs with baseline | direction (deg) | AUC@5 | AUC@15 | AUC@30 | ATE (m) |
|---|---|---|---|---|---|---|---|---|
| vggt / all | 47 | 0.08 | 796 | 1.71 | 0.693 | 0.897 | 0.948 | 0.020 |
| vggt / camera moved | 36 | 0.11 | 796 | 1.71 | 0.693 | 0.897 | 0.948 | 0.020 |
| vggt / camera still | 11 | 0.02 | 0 | – | – | – | – | – |
| mast3r / all | 47 | 0.22 | 796 | 2.90 | 0.480 | 0.815 | 0.905 | 0.045 |
| mast3r / camera moved | 36 | 0.28 | 796 | 2.90 | 0.480 | 0.815 | 0.905 | 0.045 |
| mast3r / camera still | 11 | 0.10 | 0 | – | – | – | – | – |
| cut3r / all | 47 | 0.19 | 796 | 1.93 | 0.655 | 0.874 | 0.937 | 0.032 |
| cut3r / camera moved | 36 | 0.24 | 796 | 1.93 | 0.655 | 0.874 | 0.937 | 0.032 |
| cut3r / camera still | 11 | 0.06 | 0 | – | – | – | – | – |
| monst3r / all | 47 | 0.35 | 796 | 3.60 | 0.395 | 0.724 | 0.848 | 0.045 |
| monst3r / camera moved | 36 | 0.46 | 796 | 3.60 | 0.395 | 0.724 | 0.848 | 0.045 |
| monst3r / camera still | 11 | 0.07 | 0 | – | – | – | – | – |

## Scale from the baselines

Pose scale is the median of true baseline / predicted baseline per clip (metres per model unit). A model with metric poses has 1. The last columns compare it with the LiDAR-fitted depth scale of the same clip: 1 means poses and depth share one scale.

| model | clips | pose scale, median (IQR) | pose scale / LiDAR scale, median (IQR) | clips within 10% |
|---|---|---|---|---|
| vggt | 36 | 14.023 (12.571–25.986) | 0.921 (0.901–0.962) | 56% |
| mast3r | 36 | 2.223 (1.596–3.356) | 0.995 (0.976–1.031) | 92% |
| cut3r | 36 | 1.229 (1.161–1.370) | 0.967 (0.932–1.016) | 78% |
| monst3r | 36 | 25.091 (23.833–28.676) | 0.962 (0.918–0.978) | 81% |
