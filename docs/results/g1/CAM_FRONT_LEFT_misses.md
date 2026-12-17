CAM_FRONT_LEFT: 2887 images; 150 bootstrap clusters. LiDAR-free inference; oracle SAM 2 masks; fixed annotation identities; camera x-z errors, finite unconditional medians, missing predictions stay misses. 1000 paired cluster draws, seed 0.

| method | class | N images | N images with objects | N objects | misses@2 | missing input | range alone rescues | bearing alone rescues | either rescues | both needed |
|---|---|---|---|---|---|---|---|---|---|---|
| M0 | car | 2887 | 1236 | 3296 | 1244 | 1 | 1176 | 3 | 56 | 8 |
| M0 | pedestrian | 2887 | 788 | 2211 | 595 | 0 | 592 | 0 | 3 | 0 |
| M0 | overall | 2887 | 1623 | 5507 | 1839 | 1 | 1768 | 3 | 59 | 8 |
| M1 | car | 2887 | 1236 | 3296 | 1151 | 1 | 1100 | 2 | 39 | 9 |
| M1 | pedestrian | 2887 | 788 | 2211 | 603 | 0 | 602 | 0 | 1 | 0 |
| M1 | overall | 2887 | 1623 | 5507 | 1754 | 1 | 1702 | 2 | 40 | 9 |
| M2 | car | 2887 | 1236 | 3296 | 1036 | 1 | 1010 | 0 | 16 | 9 |
| M2 | pedestrian | 2887 | 788 | 2211 | 527 | 0 | 526 | 0 | 0 | 1 |
| M2 | overall | 2887 | 1623 | 5507 | 1563 | 1 | 1536 | 0 | 16 | 10 |
| M2_700 | car | 2887 | 1236 | 3296 | 979 | 1 | 958 | 0 | 11 | 9 |
| M2_700 | pedestrian | 2887 | 788 | 2211 | 509 | 0 | 508 | 0 | 0 | 1 |
| M2_700 | overall | 2887 | 1623 | 5507 | 1488 | 1 | 1466 | 0 | 11 | 10 |
| M3 | car | 2887 | 1236 | 3296 | 941 | 1 | 919 | 1 | 14 | 6 |
| M3 | pedestrian | 2887 | 788 | 2211 | 494 | 0 | 493 | 0 | 0 | 1 |
| M3 | overall | 2887 | 1623 | 5507 | 1435 | 1 | 1412 | 1 | 14 | 7 |
