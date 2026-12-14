> Historical experiment record. Current front-camera end-to-end detector references use `nms_front` in [Q_front_reference.md](/docs/results/s10/budget/Q_front_reference.md); native/raw detector rows here are not the current headline comparison.

# Full-val tail anatomy

Oracle masks for heads. S4 frozen detection matching; all GT denominators. 1,000 paired scene draws, seed0. Mask bins are fixed pixel areas; border derives from the mask. No val selection.

| group | bin | class | method | N GT | misses @2 | R@2 [95%] |
|---|---|---|---|---|---|---|
| range | 0-10 | car | primary | 160 | 0 | 100.0 [100.0, 100.0]% |
| range | 0-10 | car | 700 | 160 | 0 | 100.0 [100.0, 100.0]% |
| range | 0-10 | car | pgd | 160 | 0 | 100.0 [100.0, 100.0]% |
| range | 0-10 | car | fcos3d | 160 | 0 | 100.0 [100.0, 100.0]% |
| range | 0-10 | pedestrian | primary | 113 | 0 | 100.0 [100.0, 100.0]% |
| range | 0-10 | pedestrian | 700 | 113 | 1 | 99.1 [96.1, 100.0]% |
| range | 0-10 | pedestrian | pgd | 113 | 0 | 100.0 [100.0, 100.0]% |
| range | 0-10 | pedestrian | fcos3d | 113 | 0 | 100.0 [100.0, 100.0]% |
| range | 10-20 | car | primary | 1129 | 84 | 92.6 [88.7, 96.0]% |
| range | 10-20 | car | 700 | 1129 | 76 | 93.3 [89.2, 96.9]% |
| range | 10-20 | car | pgd | 1129 | 34 | 97.0 [94.5, 98.9]% |
| range | 10-20 | car | fcos3d | 1129 | 49 | 95.7 [91.9, 98.5]% |
| range | 10-20 | pedestrian | primary | 504 | 42 | 91.7 [88.3, 94.4]% |
| range | 10-20 | pedestrian | 700 | 504 | 36 | 92.9 [89.8, 95.3]% |
| range | 10-20 | pedestrian | pgd | 504 | 16 | 96.8 [94.4, 98.6]% |
| range | 10-20 | pedestrian | fcos3d | 504 | 14 | 97.2 [95.1, 98.7]% |
| range | 20-30 | car | primary | 1487 | 268 | 82.0 [77.9, 86.3]% |
| range | 20-30 | car | 700 | 1487 | 238 | 84.0 [80.3, 87.7]% |
| range | 20-30 | car | pgd | 1487 | 82 | 94.5 [92.4, 96.3]% |
| range | 20-30 | car | fcos3d | 1487 | 75 | 95.0 [93.6, 96.4]% |
| range | 20-30 | pedestrian | primary | 731 | 169 | 76.9 [73.3, 80.6]% |
| range | 20-30 | pedestrian | 700 | 731 | 168 | 77.0 [72.9, 81.0]% |
| range | 20-30 | pedestrian | pgd | 731 | 79 | 89.2 [85.5, 92.1]% |
| range | 20-30 | pedestrian | fcos3d | 731 | 96 | 86.9 [82.6, 90.6]% |
| range | 30-40 | car | primary | 1592 | 460 | 71.1 [67.1, 74.9]% |
| range | 30-40 | car | 700 | 1592 | 420 | 73.6 [70.1, 77.1]% |
| range | 30-40 | car | pgd | 1592 | 192 | 87.9 [85.2, 90.2]% |
| range | 30-40 | car | fcos3d | 1592 | 190 | 88.1 [85.6, 90.3]% |
| range | 30-40 | pedestrian | primary | 795 | 309 | 61.1 [57.5, 65.0]% |
| range | 30-40 | pedestrian | 700 | 795 | 292 | 63.3 [59.5, 67.1]% |
| range | 30-40 | pedestrian | pgd | 795 | 228 | 71.3 [65.9, 75.9]% |
| range | 30-40 | pedestrian | fcos3d | 795 | 209 | 73.7 [68.4, 78.0]% |
| range | 40+ | car | primary | 1399 | 543 | 61.2 [58.2, 64.0]% |
| range | 40+ | car | 700 | 1399 | 497 | 64.5 [61.8, 67.4]% |
| range | 40+ | car | pgd | 1399 | 324 | 76.8 [72.5, 80.8]% |
| range | 40+ | car | fcos3d | 1399 | 270 | 80.7 [77.1, 84.2]% |
| range | 40+ | pedestrian | primary | 0 | 0 | -- |
| range | 40+ | pedestrian | 700 | 0 | 0 | -- |
| range | 40+ | pedestrian | pgd | 0 | 0 | -- |
| range | 40+ | pedestrian | fcos3d | 0 | 0 | -- |
| visibility | 1 | car | primary | 846 | 486 | 42.6 [38.0, 47.2]% |
| visibility | 1 | car | 700 | 846 | 468 | 44.7 [40.1, 49.6]% |
| visibility | 1 | car | pgd | 846 | 243 | 71.3 [64.1, 77.9]% |
| visibility | 1 | car | fcos3d | 846 | 222 | 73.8 [66.5, 80.3]% |
| visibility | 1 | pedestrian | primary | 385 | 184 | 52.2 [46.9, 57.2]% |
| visibility | 1 | pedestrian | 700 | 385 | 173 | 55.1 [49.0, 61.5]% |
| visibility | 1 | pedestrian | pgd | 385 | 119 | 69.1 [61.1, 76.0]% |
| visibility | 1 | pedestrian | fcos3d | 385 | 118 | 69.4 [60.6, 76.4]% |
| visibility | 2 | car | primary | 625 | 230 | 63.2 [57.1, 68.8]% |
| visibility | 2 | car | 700 | 625 | 205 | 67.2 [61.8, 71.7]% |
| visibility | 2 | car | pgd | 625 | 76 | 87.8 [84.2, 90.8]% |
| visibility | 2 | car | fcos3d | 625 | 68 | 89.1 [85.4, 92.2]% |
| visibility | 2 | pedestrian | primary | 267 | 77 | 71.2 [64.1, 76.6]% |
| visibility | 2 | pedestrian | 700 | 267 | 71 | 73.4 [66.3, 79.6]% |
| visibility | 2 | pedestrian | pgd | 267 | 43 | 83.9 [74.5, 90.1]% |
| visibility | 2 | pedestrian | fcos3d | 267 | 44 | 83.5 [73.8, 89.6]% |
| visibility | 3 | car | primary | 871 | 205 | 76.5 [71.7, 80.3]% |
| visibility | 3 | car | 700 | 871 | 182 | 79.1 [74.8, 82.6]% |
| visibility | 3 | car | pgd | 871 | 82 | 90.6 [87.7, 93.0]% |
| visibility | 3 | car | fcos3d | 871 | 82 | 90.6 [87.4, 93.3]% |
| visibility | 3 | pedestrian | primary | 295 | 92 | 68.8 [59.0, 76.5]% |
| visibility | 3 | pedestrian | 700 | 295 | 83 | 71.9 [62.9, 78.5]% |
| visibility | 3 | pedestrian | pgd | 295 | 55 | 81.4 [73.0, 87.6]% |
| visibility | 3 | pedestrian | fcos3d | 295 | 52 | 82.4 [73.6, 88.6]% |
| visibility | 4 | car | primary | 3425 | 434 | 87.3 [85.1, 89.3]% |
| visibility | 4 | car | 700 | 3425 | 376 | 89.0 [86.9, 90.9]% |
| visibility | 4 | car | pgd | 3425 | 231 | 93.3 [91.0, 95.0]% |
| visibility | 4 | car | fcos3d | 3425 | 212 | 93.8 [91.9, 95.5]% |
| visibility | 4 | pedestrian | primary | 1196 | 167 | 86.0 [82.5, 89.2]% |
| visibility | 4 | pedestrian | 700 | 1196 | 170 | 85.8 [82.4, 89.1]% |
| visibility | 4 | pedestrian | pgd | 1196 | 106 | 91.1 [87.9, 93.5]% |
| visibility | 4 | pedestrian | fcos3d | 1196 | 105 | 91.2 [88.0, 93.7]% |
| border | False | car | primary | 5048 | 1196 | 76.3 [74.0, 78.6]% |
| border | False | car | 700 | 5048 | 1082 | 78.6 [76.3, 80.8]% |
| border | False | car | pgd | 5048 | 560 | 88.9 [86.8, 90.7]% |
| border | False | car | fcos3d | 5048 | 510 | 89.9 [88.1, 91.7]% |
| border | False | pedestrian | primary | 2009 | 487 | 75.8 [72.1, 79.1]% |
| border | False | pedestrian | 700 | 2009 | 470 | 76.6 [72.7, 80.4]% |
| border | False | pedestrian | pgd | 2009 | 303 | 84.9 [81.5, 87.7]% |
| border | False | pedestrian | fcos3d | 2009 | 297 | 85.2 [81.7, 88.3]% |
| border | True | car | primary | 719 | 159 | 77.9 [73.0, 82.6]% |
| border | True | car | 700 | 719 | 149 | 79.3 [74.4, 83.9]% |
| border | True | car | pgd | 719 | 72 | 90.0 [86.8, 92.9]% |
| border | True | car | fcos3d | 719 | 74 | 89.7 [86.5, 92.5]% |
| border | True | pedestrian | primary | 134 | 33 | 75.4 [66.0, 83.2]% |
| border | True | pedestrian | 700 | 134 | 27 | 79.9 [72.1, 86.7]% |
| border | True | pedestrian | pgd | 134 | 20 | 85.1 [77.3, 91.3]% |
| border | True | pedestrian | fcos3d | 134 | 22 | 83.6 [74.7, 90.3]% |
| mask pixels | 0-256 | car | primary | 0 | 0 | -- |
| mask pixels | 0-256 | car | 700 | 0 | 0 | -- |
| mask pixels | 0-256 | car | pgd | 0 | 0 | -- |
| mask pixels | 0-256 | car | fcos3d | 0 | 0 | -- |
| mask pixels | 0-256 | pedestrian | primary | 4 | 2 | 50.0 [0.0, 100.0]% |
| mask pixels | 0-256 | pedestrian | 700 | 4 | 2 | 50.0 [0.0, 100.0]% |
| mask pixels | 0-256 | pedestrian | pgd | 4 | 1 | 75.0 [0.0, 100.0]% |
| mask pixels | 0-256 | pedestrian | fcos3d | 4 | 1 | 75.0 [0.0, 100.0]% |
| mask pixels | 256-1024 | car | primary | 23 | 19 | 17.4 [4.0, 33.3]% |
| mask pixels | 256-1024 | car | 700 | 23 | 19 | 17.4 [4.0, 33.3]% |
| mask pixels | 256-1024 | car | pgd | 23 | 12 | 47.8 [22.2, 69.6]% |
| mask pixels | 256-1024 | car | fcos3d | 23 | 6 | 73.9 [57.9, 89.5]% |
| mask pixels | 256-1024 | pedestrian | primary | 176 | 87 | 50.6 [43.8, 57.5]% |
| mask pixels | 256-1024 | pedestrian | 700 | 176 | 76 | 56.8 [49.7, 64.3]% |
| mask pixels | 256-1024 | pedestrian | pgd | 176 | 67 | 61.9 [49.4, 72.5]% |
| mask pixels | 256-1024 | pedestrian | fcos3d | 176 | 63 | 64.2 [52.3, 73.8]% |
| mask pixels | 1024-4096 | car | primary | 1556 | 583 | 62.5 [58.6, 66.5]% |
| mask pixels | 1024-4096 | car | 700 | 1556 | 533 | 65.7 [61.5, 69.8]% |
| mask pixels | 1024-4096 | car | pgd | 1556 | 327 | 79.0 [74.6, 82.8]% |
| mask pixels | 1024-4096 | car | fcos3d | 1556 | 302 | 80.6 [76.3, 84.9]% |
| mask pixels | 1024-4096 | pedestrian | primary | 1366 | 386 | 71.7 [68.6, 74.7]% |
| mask pixels | 1024-4096 | pedestrian | 700 | 1366 | 381 | 72.1 [68.6, 75.4]% |
| mask pixels | 1024-4096 | pedestrian | pgd | 1366 | 230 | 83.2 [79.4, 86.2]% |
| mask pixels | 1024-4096 | pedestrian | fcos3d | 1366 | 227 | 83.4 [79.6, 86.6]% |
| mask pixels | 4096-16384 | car | primary | 2738 | 668 | 75.6 [72.5, 78.5]% |
| mask pixels | 4096-16384 | car | 700 | 2738 | 605 | 77.9 [74.8, 80.7]% |
| mask pixels | 4096-16384 | car | pgd | 2738 | 264 | 90.4 [88.2, 92.1]% |
| mask pixels | 4096-16384 | car | fcos3d | 2738 | 249 | 90.9 [89.3, 92.5]% |
| mask pixels | 4096-16384 | pedestrian | primary | 497 | 44 | 91.1 [87.7, 93.9]% |
| mask pixels | 4096-16384 | pedestrian | 700 | 497 | 36 | 92.8 [90.0, 95.1]% |
| mask pixels | 4096-16384 | pedestrian | pgd | 497 | 25 | 95.0 [92.0, 97.0]% |
| mask pixels | 4096-16384 | pedestrian | fcos3d | 497 | 28 | 94.4 [91.4, 96.7]% |
| mask pixels | 16384-inf | car | primary | 1450 | 85 | 94.1 [91.9, 96.2]% |
| mask pixels | 16384-inf | car | 700 | 1450 | 74 | 94.9 [92.5, 96.9]% |
| mask pixels | 16384-inf | car | pgd | 1450 | 29 | 98.0 [96.9, 98.9]% |
| mask pixels | 16384-inf | car | fcos3d | 1450 | 27 | 98.1 [97.0, 99.1]% |
| mask pixels | 16384-inf | pedestrian | primary | 100 | 1 | 99.0 [96.8, 100.0]% |
| mask pixels | 16384-inf | pedestrian | 700 | 100 | 2 | 98.0 [94.1, 100.0]% |
| mask pixels | 16384-inf | pedestrian | pgd | 100 | 0 | 100.0 [100.0, 100.0]% |
| mask pixels | 16384-inf | pedestrian | fcos3d | 100 | 0 | 100.0 [100.0, 100.0]% |
