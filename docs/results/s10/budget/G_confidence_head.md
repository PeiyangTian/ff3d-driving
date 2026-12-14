> Historical experiment record. Current front-camera end-to-end detector references use `nms_front` in [Q_front_reference.md](/docs/results/s10/budget/Q_front_reference.md); native/raw detector rows here are not the current headline comparison.

# Confidence head and BEV duplicate suppression

Largest complete detector-mask training list at launch: 150 scenes; the 150-scene result is also reported (identical entry if150 is largest). Frozen F2 localisation head/centres; only confidence is fitted. Classifier: histogram gradient boosting, native lifting-head tree settings, no random early stopping; five scene-held-out folds, final train-only refit. Ignored training predictions are excluded. Val applied once per final model. No val selection. All val GT:5767cars/2143pedestrians, 150scenes; S4 matching/range/ignore rules. AP2 intervals and paired differences use1,000scene draws,seed0.

## Largest-list present/chosen/reference summary

| class | score | radius m | AP2 [95%] | R at P0.5 | R at P0.7 |
|---|---|---|---|---|---|
| car | present | 0 | 48.6 [44.7, 52.8]% | 72.7% | 48.5% |
| car | chosen: probability | 0 | 62.7 [59.2, 66.2]% | 72.7% | 70.4% |
| car | PGD | 0 | 68.8 [65.5, 71.9]% | 78.5% | 71.6% |
| car | FCOS3D | 0 | 64.2 [60.6, 67.7]% | 76.2% | 68.6% |
| pedestrian | present | 0 | 49.5 [41.9, 56.7]% | 68.7% | 54.1% |
| pedestrian | chosen: probability | 0 | 55.9 [49.5, 61.9]% | 69.0% | 63.0% |
| pedestrian | PGD | 0 | 48.3 [42.5, 53.4]% | 62.4% | 47.7% |
| pedestrian | FCOS3D | 0 | 45.4 [39.2, 51.5]% | 60.1% | 42.5% |

## G4 current 2D-stage R2 coverage

| range m | class | N GT | prompt-box R2 share [95%] | mask-bbox counterpart [95%] |
|---|---|---|---|---|
| all | car | 5767 | 91.4 [89.7, 93.0]% | 91.2 [89.4, 92.8]% |
| all | pedestrian | 2143 | 86.5 [83.1, 89.4]% | 86.0 [82.6, 89.0]% |

[PR figure](G_precision_recall.pdf), [plot data](G_precision_recall.json).

For each score family, radius none/1/2m is selected by mean car/ped OOF AP2; then choose the family by the same training-only objective. Ties prefer box/probability/product, and no suppression/1/2m. Suppression is same-class, same-image greedy score order, strict distance<radius. The untouched present box score/no suppression is retained separately, so box-plus-suppression is not confused with the old baseline. Confidence CV conditions on the frozen150-scene localisation head and S3 calibration; it does not refit them in confidence folds. Training TP/FP labels are from present box-score F2 matching at2m. Matching/ignoring is recomputed after every score/radius change.

Features: stored prompting-box confidence, class, predicted ego range/bearing, BEV correction norm and components, mask area/box dimensions, prompt-box dimensions/centre, depth IQR, border flags, all frozen lifting-head input features and image mask count. Only CAN ego speed is used. No GT association, targets, GT range, visibility or true centres enter classifier inputs.

## Training-only choices

| train scenes | family | chosen radius | OOF mean AP2 | chosen family | fit predictions | ignored excluded |
|---|---|---|---|---|---|---|
| 150 | box | 0 | 46.9% | False | 11921 | 859 |
| 150 | probability | 0 | 55.4% | True | 11921 | 859 |
| 150 | product | 0 | 54.7% | False | 11921 | 859 |

## All predeclared score variants on val

| train scenes | score | class | radius | AP0.5 | AP1 | AP2 [95%] | AP4 | R/P0.3 | R/P0.5 | R/P0.7 | dAP2 present pp | dAP2 PGD pp | dAP2 FCOS3D pp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 150 | present | car | 0 | 7.2% | 25.0% | 48.6 [44.7, 52.8]% | 65.8% | 72.7% | 72.7% | 48.5% | +0.000 [+0.000, +0.000] | -20.145 [-23.172, -16.600] | -15.622 [-18.741, -12.053] |
| 150 | present | pedestrian | 0 | 8.2% | 27.1% | 49.5 [41.9, 56.7]% | 65.5% | 69.3% | 68.7% | 54.1% | +0.000 [+0.000, +0.000] | +1.203 [-4.492, +6.311] | +4.051 [-1.235, +9.482] |
| 150 | box | car | 0 | 7.2% | 25.0% | 48.6 [44.7, 52.8]% | 65.8% | 72.7% | 72.7% | 48.5% | +0.000 [+0.000, +0.000] | -20.145 [-23.172, -16.600] | -15.622 [-18.741, -12.053] |
| 150 | box | pedestrian | 0 | 8.2% | 27.1% | 49.5 [41.9, 56.7]% | 65.5% | 69.3% | 68.7% | 54.1% | +0.000 [+0.000, +0.000] | +1.203 [-4.492, +6.311] | +4.051 [-1.235, +9.482] |
| 150 | probability | car | 0 | 12.0% | 36.4% | 62.7 [59.2, 66.2]% | 77.6% | 72.7% | 72.7% | 70.4% | +14.046 [+12.230, +15.532] | -6.099 [-8.659, -3.530] | -1.577 [-4.379, +0.991] |
| 150 | probability | pedestrian | 0 | 10.3% | 32.2% | 55.9 [49.5, 61.9]% | 71.6% | 69.1% | 69.0% | 63.0% | +6.465 [+3.795, +9.242] | +7.668 [+3.586, +11.631] | +10.515 [+6.157, +14.682] |
| 150 | product | car | 0 | 10.9% | 34.1% | 61.0 [57.4, 64.9]% | 76.8% | 72.7% | 72.7% | 70.3% | +12.372 [+11.018, +13.703] | -7.772 [-10.450, -4.900] | -3.250 [-6.225, -0.342] |
| 150 | product | pedestrian | 0 | 10.2% | 31.8% | 55.3 [48.4, 61.6]% | 71.0% | 69.1% | 68.9% | 62.9% | +5.839 [+3.919, +7.786] | +7.043 [+2.359, +11.394] | +9.890 [+5.278, +14.369] |

## G4 by range

R2's 2D-stage counterpart: a nonempty same-class detector mask with stored prompt-box/oracle-mask-bbox IoU>=0.3. The mask's own bbox counterpart is also shown. No reconstructed depth, predicted-range filter or head-success requirement is used. Association is independent per GT. Uncovered objects describe current2D support missing under this rule, not guaranteed gains from lowering a threshold.

| range m | class | N GT | prompt-box R2 share [95%] | mask-bbox counterpart [95%] |
|---|---|---|---|---|
| all | car | 5767 | 91.4 [89.7, 93.0]% | 91.2 [89.4, 92.8]% |
| all | pedestrian | 2143 | 86.5 [83.1, 89.4]% | 86.0 [82.6, 89.0]% |
| 0-10 | car | 160 | 99.4 [97.7, 100.0]% | 99.4 [97.7, 100.0]% |
| 0-10 | pedestrian | 113 | 98.2 [94.2, 100.0]% | 98.2 [94.1, 100.0]% |
| 10-20 | car | 1129 | 95.9 [93.6, 97.9]% | 96.1 [94.0, 97.9]% |
| 10-20 | pedestrian | 504 | 96.6 [94.4, 98.5]% | 96.2 [94.0, 98.1]% |
| 20-30 | car | 1487 | 92.8 [89.7, 95.2]% | 92.5 [89.3, 95.1]% |
| 20-30 | pedestrian | 731 | 86.5 [83.1, 89.4]% | 85.2 [81.8, 88.4]% |
| 30-40 | car | 1592 | 90.7 [88.1, 92.9]% | 90.8 [88.2, 93.1]% |
| 30-40 | pedestrian | 795 | 78.4 [72.7, 83.4]% | 78.5 [72.9, 83.6]% |
| 40+ | car | 1399 | 86.0 [83.1, 88.6]% | 85.3 [82.4, 87.9]% |
| 40+ | pedestrian | 0 | -- | -- |
