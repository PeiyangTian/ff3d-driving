CAM_BACK: 2887 images; 150 bootstrap clusters. LiDAR-free inference; oracle SAM 2 masks; fixed annotation identities; camera x-z errors, finite unconditional medians, missing predictions stay misses. 1000 paired cluster draws, seed 0.

| method | class | N images | N images with objects | N objects | misses@2 | missing input | range alone rescues | bearing alone rescues | either rescues | both needed |
|---|---|---|---|---|---|---|---|---|---|---|
| M0 | car | 2887 | 2387 | 8353 | 3834 | 10 | 3722 | 1 | 96 | 5 |
| M0 | pedestrian | 2887 | 1152 | 3000 | 1342 | 0 | 1341 | 0 | 1 | 0 |
| M0 | overall | 2887 | 2520 | 11353 | 5176 | 10 | 5063 | 1 | 97 | 5 |
| M1 | car | 2887 | 2387 | 8353 | 2904 | 10 | 2824 | 2 | 64 | 4 |
| M1 | pedestrian | 2887 | 1152 | 3000 | 1353 | 0 | 1353 | 0 | 0 | 0 |
| M1 | overall | 2887 | 2520 | 11353 | 4257 | 10 | 4177 | 2 | 64 | 4 |
| M2 | car | 2887 | 2387 | 8353 | 2508 | 10 | 2472 | 2 | 21 | 3 |
| M2 | pedestrian | 2887 | 1152 | 3000 | 1037 | 0 | 1036 | 0 | 1 | 0 |
| M2 | overall | 2887 | 2520 | 11353 | 3545 | 10 | 3508 | 2 | 22 | 3 |
| M2_700 | car | 2887 | 2387 | 8353 | 2454 | 10 | 2400 | 2 | 39 | 3 |
| M2_700 | pedestrian | 2887 | 1152 | 3000 | 1023 | 0 | 1023 | 0 | 0 | 0 |
| M2_700 | overall | 2887 | 2520 | 11353 | 3477 | 10 | 3423 | 2 | 39 | 3 |
| M3 | car | 2887 | 2387 | 8353 | 2435 | 10 | 2396 | 1 | 24 | 4 |
| M3 | pedestrian | 2887 | 1152 | 3000 | 1017 | 0 | 1016 | 0 | 1 | 0 |
| M3 | overall | 2887 | 2520 | 11353 | 3452 | 10 | 3412 | 1 | 25 | 4 |
