# G1 predeclared transfer protocol

Feature lock, fixed before reading any target data: `is_car`, `log_range`,
`bearing`, `log_depth_median`, `ang_left`, `ang_right`, `ang_width`,
`bearing_offset_bbox`, `elev_top`, `elev_bottom`, `elev_height`, `lateral_m`,
`height_m`, `q05`, `q10`, `q25`, `q75`, `q90`, `q95`, `core_q10`, `core_q50`,
`core_q90`. These are the existing S10 feature definitions: radians, log metres,
metres, class, and dimensionless depth quantile/median ratios. No pixel counts,
pixel coordinates, ring statistics, CAN, S2 estimates, dataset IDs, or camera IDs.
S10's fractional distance-transform core and baseline erosion are retained.

The head uses S10 GBTHead, absolute-error histogram boosting, learning rate .05,
minimum leaf support 40, L2=1, seed 543. Select from S10's four settings
(100/300 iterations × 7/15 leaves) using five grouped folds on CAM_FRONT
traincal, minimum pooled median camera-ground-plane BEV error, deterministic
grid order for ties. Freeze that setting for all M2 and M3 fits; no target
validation selects anything. Fit separate 150-scene and 700-scene M2 copies if
the existing 700-scene features are complete. M3 fits on target train only.

Camera-ground-plane coordinates are (right, forward) = camera (x,z), relative
to each camera optical centre. nuScenes GT is converted at the image timestamp;
KITTI labels start at bottom centre in rectified camera 0, then subtract h/2
in y and add inv(K2) P2[:,3] to reach camera 2. Projection uses full P2.
The main evaluation uses oracle annotation identity, as do the truth controls;
this differs from S10's headline S4 detection reassignment. Recompute the primary
head on the same coordinates/cohort alongside portable heads to expose both
feature and metric effects.
Supervision retains S10's exact ego-BEV target on the anchor-height plane for
nuScenes, and camera xz for KITTI; both use the same polar residual encoding.
The source primary and portable heads therefore use identical training targets.

Range filters: car <=50 m, pedestrian <=40 m in the camera ground plane.
nuScenes retains the project's positive point-count and centre-in-image rules,
all four visibility levels and edge truncation; KITTI has no point-count proxy,
retains occlusion 0/1/2/3 and truncation <=1, centre-in-image and positive depth.
Only exact Car/Pedestrian labels are scored (Van/Person_sitting/DontCare omitted).
No KITTI difficulty minimum pixel height: that would change the range experiment.
The point-count mismatch and camera-versus-ego range filter are deviations.

Report recall with strict error <0.5/1/2/4 m and unconditional finite median
error, all eligible objects in recall denominators, missing masks/depth as misses.
Bins [0,10), [10,20), [20,30), [30,40), [40,infinity).
Paired 1000 cluster bootstrap draws, seed 0, percentile 95% intervals, including
empty scene/image clusters. KITTI devkit raw-drive mapping is preferred; otherwise
explicitly use images. Truth controls replace only range or only bearing relative
to the camera centre; missing input remains a miss.

All inference is LiDAR-free, with privileged box-prompted SAM 2 masks. M0 is
unfitted. M1 applies frozen nuScenes CAM_FRONT traincal fitted class pushes to
the surface median, using the existing S2 3D-ray convention. M2 learns from
nuScenes boxes. M3 learns from target training boxes. No target tuning.
Optional PGD reference is omitted to keep the run bounded.
