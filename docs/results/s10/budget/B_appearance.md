# B_appearance

LiDAR-free inputs; oracle masks and fixed annotation identities, all GT denominators. Frozen native train-CV GBT configuration, five scene-grouped training folds, then refit traincal only. No val selection. Paired scene bootstrap 1,000 draws seed0.

| class | N GT | new head R@2 [95%] | single source R@2 [95%] | paired points [95%] |
|---|---|---|---|---|
| car | 5767 | 76.4 [74.0, 78.8]% | 76.0 [73.8, 78.2]% | +0.364 [-0.435, +1.140] |
| pedestrian | 2143 | 75.3 [71.7, 78.8]% | 74.8 [71.0, 78.3]% | +0.560 [-0.678, +1.916] |
