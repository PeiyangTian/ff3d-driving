# K: predeclared multicamera lifting-head expansion

Use S10's exact nested scene lists `scenes_150.json`, `scenes_300.json`, and
`scenes_700.json`. Enumerate every annotated sample in each selected training
scene, and all six sample camera tokens. No temporal input, interpolated boxes,
validation scenes, or KITTI training boxes enter these new heads. All cameras
use G1's frozen oracle-mask/UniDepth recipe and 22 portable feature columns,
including the documented camera-range intersection with the original scored
nuScenes objects. No feature, calibration, loss, leaf count, or seed changes.

Reference (a) exactly refits the old 700-scene CAM_FRONT list at 300 rounds and
checks its predictions against the frozen G1 M2_700 checkpoint. The expanding
cohorts are (b) CAM_FRONT/all keyframes/700 scenes and (c) six cameras/all
keyframes/150,300,700 scenes. Each expanding cohort chooses only max_iter from
300,600,1200 by pooled annotation-identity OOF R@2, five scene-grouped folds,
seed 543; ties choose fewer rounds. Folds use one fixed shuffle of the 700
scene IDs. GBT absolute error, learning_rate=.05, max_leaf_nodes=15,
min_samples_leaf=40, l2=1, no early stopping; identical S10 polar targets.
Missing training inputs stay misses in OOF R@2 and cannot contribute fit rows.

All heads and settings freeze before any new val prediction. Evaluate the
unchanged 2887 CAM_FRONT references/5767 cars/2143 pedestrians, then G1's
CAM_BACK, CAM_FRONT_LEFT, and KITTI val caches. Bootstrap paired differences
over 150 nuScenes scenes, or the existing KITTI cluster definition, 1000 draws,
seed 0. Main errors retain G1 camera x-z scoring. The optional PGD R1 table
instead transforms all three portable heads to the exact ego-BEV scoring of
S10 F_fair_detector, on identical oracle annotation identities and denominators.
Reuse its published detector numbers, with the immutable Git source recorded.

Reuse pre-existing CAM_FRONT train features only when the current scored
annotation identities match exactly; copy/reorder by annotation ID. This avoids
duplicate model inference and is recorded in image counts. Empty eligible
images remain in image counts; segmentation/depth computation can be omitted
because they contribute no object to a lifting head. Preserve all old outputs.
New caches are one feature NPZ per scene/camera with image-hash sidecars; dense
depth/masks are transient. K changes only the head's supervision volume.

One GPU worker, GPU 1, 12 decimal GB torch cap; four CPU threads, one sequential
training/CV job. Driver hard limit 36 hours, with no polling, waiting on jobs,
package changes, external tracking, or git pull. K4 is attempted only after K1–K3
finish and at least 15 minutes remain. Unit tests and a handful of training
images are smoke checks, excluded from scientific tables.
