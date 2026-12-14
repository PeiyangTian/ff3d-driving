> Historical experiment record. Current front-camera end-to-end detector references use `nms_front` in [Q_front_reference.md](/docs/results/s10/budget/Q_front_reference.md); native/raw detector rows here are not the current headline comparison.

# Scaled end-to-end localisation and confidence heads

Training-only 700-scene OOF choice: t=015, duplicate radius=0m. Present means per-class frozen S3 thresholds (car0.30,pedestrian0.10); scalar thresholds replace box cuts for all classes, with text cuts/prompts/NMS/checkpoints unchanged. Learned probability ranks outputs. Oracle masks are not pipeline inputs.

Full val:2887clips/150scenes,carN5767/pedN2143,allGT denominators; frozen S4 matching/range/ignore and nuScenesAP. AP2 and paired intervals:1000scene draws,seed0. F-budget recall uses per-class global-val top8781car/3148ped predictions, before ignoring; bootstrap budgets resample itemF counts. No val selection.

## Chosen threshold: scene budgets and references

| class | train scenes / t | AP2 [95%] | R/P0.5 | R/P0.7 | F-budget recall [95%] |
|---|---|---|---|---|---|
| car | 150/015 | 65.0 [61.4, 68.3]% | 74.8% | 70.5% | 74.4 [71.7, 77.1]% |
| car | 300/015 | 65.6 [62.2, 68.9]% | 75.3% | 71.2% | 74.9 [72.1, 77.6]% |
| car | 700/015 | 65.7 [62.2, 69.0]% | 75.4% | 71.5% | 75.0 [72.2, 77.6]% |
| car | G | 62.7 [59.2, 66.2]% | 72.7% | 70.4% | 72.7 [69.9, 75.4]% |
| car | pgd | 68.8 [65.5, 71.9]% | 78.5% | 71.6% | 77.4 [74.7, 79.9]% |
| car | fcos3d | 64.2 [60.6, 67.7]% | 76.2% | 68.6% | 75.9 [73.0, 78.5]% |
| pedestrian | 150/015 | 56.0 [50.0, 62.4]% | 68.5% | 63.3% | 68.8 [64.4, 73.0]% |
| pedestrian | 300/015 | 55.8 [49.4, 61.8]% | 67.8% | 62.1% | 68.2 [64.1, 72.5]% |
| pedestrian | 700/015 | 57.2 [51.3, 63.5]% | 69.8% | 63.9% | 69.9 [65.6, 74.0]% |
| pedestrian | G | 55.9 [49.5, 61.9]% | 69.0% | 63.0% | 69.1 [64.6, 73.4]% |
| pedestrian | pgd | 48.3 [42.5, 53.4]% | 62.4% | 47.7% | 64.9 [60.9, 68.8]% |
| pedestrian | fcos3d | 45.4 [39.2, 51.5]% | 60.1% | 42.5% | 64.1 [59.7, 68.1]% |

## Full predeclared val results

Only the700 training-OOF choice is selected. Other700 thresholds are reported without val selection;150/300 use the same selected t/r. Both heads are cross-fitted together in five scene folds for700 selection. Frozen head tree settings; supervised lifting fits only matched train targets, confidence fits train TP/FP and excludes ignored predictions. Final heads refit on the entire declared training budget. Fixed S3/S2 train calibration is not nested.

| train scenes | t | status | class | r m | AP0.5 | AP1 | AP2 [95%] | AP4 | R/P0.5 | R/P0.7 | F-budget R | dAP2 G pp | dAP2 PGD pp | dAP2 FCOS pp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 150 | 015 | training-selected | car | 0 | 11.8% | 36.2% | 65.0 [61.4, 68.3]% | 82.2% | 74.8% | 70.5% | 74.4 [71.7, 77.1]% | +2.322 [+1.134, +3.175] | -3.777 [-6.193, -1.578] | +0.745 [-2.023, +3.288] |
| 150 | 015 | training-selected | pedestrian | 0 | 11.3% | 31.4% | 56.0 [50.0, 62.4]% | 71.9% | 68.5% | 63.3% | 68.8 [64.4, 73.0]% | +0.064 [-0.624, +1.465] | +7.732 [+4.038, +12.119] | +10.579 [+6.749, +14.897] |
| 300 | 015 | training-selected | car | 0 | 11.6% | 36.7% | 65.6 [62.2, 68.9]% | 82.4% | 75.3% | 71.2% | 74.9 [72.1, 77.6]% | +2.926 [+1.727, +3.787] | -3.173 [-5.433, -1.151] | +1.350 [-1.146, +3.713] |
| 300 | 015 | training-selected | pedestrian | 0 | 10.3% | 31.3% | 55.8 [49.4, 61.8]% | 72.3% | 67.8% | 62.1% | 68.2 [64.1, 72.5]% | -0.177 [-1.813, +1.366] | +7.491 [+3.545, +11.272] | +10.338 [+6.003, +14.476] |
| 700 | 015 | training-selected | car | 0 | 12.4% | 38.2% | 65.7 [62.2, 69.0]% | 82.8% | 75.4% | 71.5% | 75.0 [72.2, 77.6]% | +3.011 [+1.740, +3.950] | -3.088 [-5.343, -0.987] | +1.434 [-1.172, +3.802] |
| 700 | 015 | training-selected | pedestrian | 0 | 11.2% | 32.7% | 57.2 [51.3, 63.5]% | 72.4% | 69.8% | 63.9% | 69.9 [65.6, 74.0]% | +1.225 [-0.122, +3.104] | +8.893 [+5.501, +13.121] | +11.740 [+7.791, +16.319] |
| 700 | present | not selected | car | 0 | 12.9% | 37.9% | 64.0 [60.2, 67.4]% | 77.9% | 73.2% | 71.0% | 73.2 [70.4, 75.9]% | +1.382 [-0.105, +2.297] | -4.717 [-7.107, -2.635] | -0.194 [-3.162, +2.174] |
| 700 | present | not selected | pedestrian | 0 | 10.8% | 32.6% | 57.3 [51.4, 63.4]% | 72.6% | 69.6% | 64.1% | 69.7 [65.6, 73.8]% | +1.310 [-0.123, +3.300] | +8.978 [+5.242, +13.007] | +11.825 [+7.844, +16.300] |
| 700 | 020 | not selected | car | 0 | 12.5% | 37.7% | 65.6 [61.9, 68.9]% | 81.8% | 75.5% | 71.6% | 75.1 [72.3, 77.8]% | +2.921 [+1.509, +3.824] | -3.178 [-5.573, -1.202] | +1.345 [-1.408, +3.681] |
| 700 | 020 | not selected | pedestrian | 0 | 11.6% | 33.8% | 57.3 [51.4, 63.5]% | 72.7% | 69.7% | 64.2% | 69.8 [65.6, 73.9]% | +1.330 [-0.122, +3.410] | +8.998 [+5.311, +13.229] | +11.845 [+7.832, +16.479] |
| 700 | 010 | not selected | car | 0 | 12.4% | 38.0% | 66.3 [63.0, 69.7]% | 83.6% | 75.6% | 71.4% | 75.1 [72.5, 77.7]% | +3.646 [+2.381, +4.788] | -2.453 [-4.508, -0.352] | +2.069 [-0.320, +4.539] |
| 700 | 010 | not selected | pedestrian | 0 | 10.9% | 32.0% | 57.5 [51.6, 63.5]% | 72.5% | 69.5% | 64.6% | 69.5 [65.4, 73.6]% | +1.544 [-0.031, +3.502] | +9.212 [+5.468, +13.176] | +12.059 [+8.044, +16.343] |

## R2 2D-stage coverage

Same-class nonempty detector masks, prompt-box/oracle-mask-bbox IoU>=0.3, no depth success or predicted range gating.

| t | class | N GT | R2 share [95%] |
|---|---|---|---|
| present | car | 5767 | 91.4 [89.7, 93.0]% |
| present | pedestrian | 2143 | 86.5 [83.1, 89.4]% |
| 020 | car | 5767 | 94.9 [93.4, 96.2]% |
| 020 | pedestrian | 2143 | 86.5 [83.1, 89.4]% |
| 015 | car | 5767 | 95.9 [94.6, 97.0]% |
| 015 | pedestrian | 2143 | 86.5 [83.1, 89.4]% |
| 010 | car | 5767 | 96.8 [95.7, 97.8]% |
| 010 | pedestrian | 2143 | 86.5 [83.1, 89.4]% |

H1 control passed on50fixed val clips: above-present subset count unchanged, every corresponding mask IoU=1. This was a mask compatibility control, not val performance selection. Choice fixed in runs/s10/budget_8/CHOICE_BEFORE_VAL.json before any val features/GT/metrics.

New mask inference used6.366548shared-GPU device-wall hours including startup/I/O; at most15GB, two5GB allocator workers, checking GPU free memory and markers before each group. Cached native UniDepth reused; heads CPU-only.

KITTI H5 skipped: no cached S3 detector-mask/G1 feature pack was found in the KITTI output sets. The stored KITTI adapter provides camera/Velodyne transforms and semantic instances, not this end-to-end ego-BEV feature/matching pack. A new mask/feature adapter is outside the cheap cached-adapter path; no KITTI result or measured GPU-hour claim is made.

[PR figure](H_precision_recall.pdf), [plot data](H_precision_recall.json).
