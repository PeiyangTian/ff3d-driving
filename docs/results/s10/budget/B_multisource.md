# B_multisource

LiDAR-free inputs; oracle masks and fixed annotation identities, all GT denominators. Frozen native train-CV GBT configuration, five scene-grouped training folds, then refit traincal only. No val selection. Paired scene bootstrap 1,000 draws seed0.

| class | N GT | new head R@2 [95%] | single source R@2 [95%] | paired points [95%] |
|---|---|---|---|---|
| car | 5767 | 76.7 [74.3, 78.8]% | 76.0 [73.8, 78.2]% | +0.642 [-0.000, +1.244] |
| pedestrian | 2143 | 75.6 [72.0, 79.1]% | 74.8 [71.0, 78.3]% | +0.887 [-0.530, +2.295] |
