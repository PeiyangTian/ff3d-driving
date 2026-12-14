# S2 measurement protocol

These are oracle-mask localisation experiments. `oracle_gt` masks are SAM masks prompted using projected
GT boxes; they are not detections from a LiDAR-independent perception system. The new centre estimators
use the mask and its own bounding box, never the stored amodal `boxes` field. Oracle association uses
annotation tokens and does not rematch in 3D.

Scored objects are cars within 50 m and pedestrians within 40 m, with at least one annotated LiDAR/radar
return and their box centre inside the reference image. Recall uses strict BEV distance `< threshold`.
Missing estimates are misses. Absolute error medians use each run's finite estimates; paired error
differences use the common finite objects. Three-scale comparisons additionally require all three estimates.

Depth is camera z-depth in metres, with original-resolution intrinsics and nearest-neighbour resizing
of cached depth. OpenCV camera coordinates are converted into the ego frame at the reference camera
timestamp. LiDAR projection compensates for the different LiDAR and camera timestamps through the global
frame. Object range bins use GT BEV range from the ego origin; radial/tangential errors use the viewing
ray from the camera origin. Depth-ratio bins use camera z-depth. These bin axes are different.

`radial_bias` is the median signed error along the camera-to-GT viewing ray; negative means too near.
`abs_radial` and `abs_tangential` are medians of the absolute components. Their medians do not add
in quadrature to the median BEV error. The squared radial share uses sums of squared errors instead.

Depth-table **objects** means the union of the target oracle masks. **Background** means outside that
union dilated by 5 pixels; it is not a guarantee of static background or exclusion of every unmasked class.
LiDAR scale fitting uses the same excluded target-mask region. Clip-weighted depth ratios and AbsRel
are distinct from pixel-pooled summaries. Training heterogeneity tables require at least 20 points per
clip/bin; validation paired depth summaries retain clip/bins with pixels in both versions.

Offsets, quantiles, fallback rules, range curves, fusion parameters, constants and key/source selections
use official train scenes only. Class dimensions use all 700 official train scenes. Centre keys maximise
traincal R@1 at LiDAR scale, tie by finite median error and fixed key order. Scale sources maximise the
traincal share within 10% of LiDAR scale; missing estimates are misses, ties use median absolute log error.
Pose-model candidates are CAN, metric depth, ground plane, class size, and the median/weighted CAN fusions;
authorised UniDepth sources add their single/fused alternatives. DAV2 candidates are focal-corrected
metric depth, ground plane and class size. UniDepth's own metric-model row prescribes native scale.
Constant scale is a separate reference. Dataset-pose and corrected-depth methods are not source-selection candidates.
The range curve is chosen by five-fold held-out training-scene background AbsRel. Val never selects a fit.

All scientific intervals are 95% percentile intervals from 1000 whole-scene draws, seed 0, including
declared scenes with no objects in a subset. Paired differences reuse the same draws. Undefined draws
are excluded from percentiles. Fits and choices remain fixed, so intervals describe reporting-scene
variation rather than uncertainty in the calibration fit. Staged cohorts are partial; avoid model rankings
across different cohorts.

Scale tiers describe the scale input: LiDAR; odometry upper bound using dataset poses; LiDAR-free using
CAN wheels, metric depth, ground plane, class size, or a constant calibrated on train. A `_rc` method uses
one train-LiDAR-fitted curve without test LiDAR. Pi3 native units are arbitrary. The
[test-input access control](test_lidar_independence.md) verifies non-LiDAR methods need neither test point
clouds nor test LiDAR lifted references. [Split audit](split_audit.json), development-exclusion tables and
the main README disclose the earlier mini-development exposure and D1-D10.

D11 concerns legacy downstream readers only: their exported common centre base is the first VGGT
train fit, with each model's first train-fitted quantiles/curves/fusion parameters. All source cohorts
and hashes are recorded in `runs/s2/compatibility.json` and the immutable snapshot it identifies.
Use `s2_compat.load_bundle` for a coherent multi-file snapshot. These consumer re-lifts are separate
from the frozen S2 tables. Full-training exports check that every model shares the same centre base.
