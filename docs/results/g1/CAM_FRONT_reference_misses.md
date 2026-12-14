CAM_FRONT_reference: 2887 images; 150 bootstrap clusters. LiDAR-free inference; oracle SAM 2 masks; fixed annotation identities; camera x-z errors, finite unconditional medians, missing predictions stay misses. 1000 paired cluster draws, seed 0.

| method | class | N images | N images with objects | N objects | misses@2 | missing input | range alone rescues | bearing alone rescues | either rescues | both needed |
|---|---|---|---|---|---|---|---|---|---|---|
| M0 | car | 2887 | 2016 | 5767 | 2109 | 0 | 2029 | 0 | 76 | 4 |
| M0 | pedestrian | 2887 | 851 | 2143 | 754 | 0 | 754 | 0 | 0 | 0 |
| M0 | overall | 2887 | 2270 | 7910 | 2863 | 0 | 2783 | 0 | 76 | 4 |
| M1 | car | 2887 | 2016 | 5767 | 1813 | 0 | 1746 | 1 | 63 | 3 |
| M1 | pedestrian | 2887 | 851 | 2143 | 761 | 0 | 759 | 0 | 2 | 0 |
| M1 | overall | 2887 | 2270 | 7910 | 2574 | 0 | 2505 | 1 | 65 | 3 |
| M2 | car | 2887 | 2016 | 5767 | 1416 | 0 | 1397 | 0 | 17 | 2 |
| M2 | pedestrian | 2887 | 851 | 2143 | 559 | 0 | 557 | 0 | 0 | 2 |
| M2 | overall | 2887 | 2270 | 7910 | 1975 | 0 | 1954 | 0 | 17 | 4 |
| M2_700 | car | 2887 | 2016 | 5767 | 1300 | 0 | 1290 | 0 | 8 | 2 |
| M2_700 | pedestrian | 2887 | 851 | 2143 | 537 | 0 | 534 | 0 | 1 | 2 |
| M2_700 | overall | 2887 | 2270 | 7910 | 1837 | 0 | 1824 | 0 | 9 | 4 |
| primary_S10 | car | 2887 | 2016 | 5767 | 1383 | 0 | 1371 | 0 | 11 | 1 |
| primary_S10 | pedestrian | 2887 | 851 | 2143 | 539 | 0 | 536 | 0 | 1 | 2 |
| primary_S10 | overall | 2887 | 2270 | 7910 | 1922 | 0 | 1907 | 0 | 12 | 3 |
