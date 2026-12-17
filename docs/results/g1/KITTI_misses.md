KITTI: 3769 images; 45 bootstrap clusters. LiDAR-free inference; oracle SAM 2 masks; fixed annotation identities; camera x-z errors, finite unconditional medians, missing predictions stay misses. 1000 paired cluster draws, seed 0.

| method | class | N images | N images with objects | N objects | misses@2 | missing input | range alone rescues | bearing alone rescues | either rescues | both needed |
|---|---|---|---|---|---|---|---|---|---|---|
| M0 | car | 3769 | 3237 | 12130 | 7519 | 0 | 7281 | 1 | 236 | 1 |
| M0 | pedestrian | 3769 | 748 | 2151 | 413 | 0 | 413 | 0 | 0 | 0 |
| M0 | overall | 3769 | 3584 | 14281 | 7932 | 0 | 7694 | 1 | 236 | 1 |
| M1 | car | 3769 | 3237 | 12130 | 2631 | 0 | 2555 | 0 | 74 | 2 |
| M1 | pedestrian | 3769 | 748 | 2151 | 406 | 0 | 405 | 0 | 1 | 0 |
| M1 | overall | 3769 | 3584 | 14281 | 3037 | 0 | 2960 | 0 | 75 | 2 |
| M2 | car | 3769 | 3237 | 12130 | 3191 | 0 | 3164 | 0 | 27 | 0 |
| M2 | pedestrian | 3769 | 748 | 2151 | 404 | 0 | 404 | 0 | 0 | 0 |
| M2 | overall | 3769 | 3584 | 14281 | 3595 | 0 | 3568 | 0 | 27 | 0 |
| M2_700 | car | 3769 | 3237 | 12130 | 3173 | 0 | 3154 | 0 | 19 | 0 |
| M2_700 | pedestrian | 3769 | 748 | 2151 | 312 | 0 | 312 | 0 | 0 | 0 |
| M2_700 | overall | 3769 | 3584 | 14281 | 3485 | 0 | 3466 | 0 | 19 | 0 |
| M3 | car | 3769 | 3237 | 12130 | 1839 | 0 | 1823 | 0 | 16 | 0 |
| M3 | pedestrian | 3769 | 748 | 2151 | 365 | 0 | 361 | 0 | 4 | 0 |
| M3 | overall | 3769 | 3584 | 14281 | 2204 | 0 | 2184 | 0 | 20 | 0 |
