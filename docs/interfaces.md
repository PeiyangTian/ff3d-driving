# Interfaces between perception, geometry and eval

S15 keeps the dense reconstruction schema unchanged under isolated output sets
`s15_z{0,1,2,3}_{traincal,val}/recon/unidepth_v2/<clip>.npz`. Z0/Z1 link the
frozen baseline caches; Z2/Z3 store original-size float32 metric camera z-depth,
seconds, vram_mb and metadata_json. Metadata records every crop xyxy, its shifted
K, actual encoder H,W, official camera resize factor, effective zoom and the
log-depth border blend. Only reference RGB and K enter crop inference.
`runs/s15/depth_pixels/<scene>.npz` is a training-only diagnostic: aligned
occlusion-filtered LiDAR z, ego-ground point range, target-mask membership and
Z0/Z2/Z3 predicted z. It never enters lifting inference. S10 feature, head and
lifted formats are reused without changes; all derived files stay in S15 sets.

S16 surround image lists are JSONL at `outputs/s16_surround/manifest_{val,traincal}.jsonl`.
Every line is an image; the first also carries `manifest_metadata.scene_names` and
`scene_tokens` (the exact cohort), counts and its readiness gate. Each row supplies
`sample_token`, `camera_channel`, `sample_data_token`, `image_path`, `cache_path`,
`calibrated_sensor_token`, the image's own `K`, dimensions and camera/sample timestamps.
It includes standard clip keys: `clip_id=sample_data_token`, `sample_data_tokens=[token]`,
`ref_index=0`, `dataset=nuscenes`, `scene` and `camera`. Required depth keys/units are
unchanged; linked CAM_FRONT caches retain their original metadata input index, recorded
as `reuse_input_ref_index` with `reuse_cache_path`. Ordinary output-set aliases are
`s16_surround_val` and `s16_surround_traincal`; the run is `metric3d_v2/native`.

S16 (`geometry/recon_s16.py`) retains the standard `recon/<model>/<clip>.npz`
contract in private output sets `s16_traincal`, `s16_val` and `s16_kitti_val`:
`depth` is original-resolution float32 camera z in native metres; zero marks
invalid model pixels. `seconds`, `vram_mb`, and `metadata_json` record reference
input order, RGB preprocessing, calibration, precision and pinned model revision.
E1 uses the same layout, with member IDs and the log-median rule in metadata.
Only S16-owned reconstruction directories are writable; the two old backbones
and oracle masks are linked read-only as inputs. S16 per-object NPZ tables under
`runs/s16/rows/<split>` hold full eligible GT identity (`clip`, `ann`, `scene`,
`label`, `range`, `truth`) and BEV `err`; missing predictions have infinite error.
Detector rows additionally retain threshold-specific `hit1`/`hit2` from S4.
`s16_kitti_val/portable/<model>/<image>.npz` stores G1's 22 locked portable
features `X`, camera xyz `anchor`, camera xz `m0`/`m1`, and annotation IDs.
Packed oracle masks and exact calibration are in its private `masks/oracle_gt`.
Source-fitted primary and portable heads and their provenance are under
`runs/s16/heads` and `runs/s16/kitti_heads`; no S16 array changes a shared schema.

Agree on these before changing either side. If a format has to change, update this file in the same commit.

G1 K (`analysis/g1_multicamera_k.py`) stores the same G1 per-object feature/target
columns, concatenated per training scene/camera, in
`outputs/g1_K_3/train/<scene>__<camera>.npz`. Its JSON sidecar records every
image token/hash, eligible/usable/class counts, reused source images, and the
NPZ SHA-256; empty images remain in this image inventory. Dense depth and masks
are transient. The camera and scene are fixed by the shard filename. K's
source-only folds, OOF hit counts, selected round counts, heads and cohort
provenance live under `runs/g1/K_3/`. No existing G1 or S10 cache is modified.

G1 transfer adds isolated `$FF3D_ROOT/outputs/g1_1/<target>/<split>/<image>.npz`
files (`analysis/g1_generalization.py`). One row per eligible annotation: `X` follows
`geometry/g1_transfer.FEATURES`, `anchor` is camera xyz, `truth`, `m0`, `m1` are
camera xz in metres, `target` is S10's polar residual supervision (anchor-height
ego BEV for nuScenes, camera xz for KITTI), `label`, `ann`, `image`, `cluster` identify rows, and `range`
is true camera-ground-plane range. Missing inputs have NaN predictions/features
and remain in recall denominators. `masks_packbits` packs each SAM mask flattened
in row-major order, with original shape `mask_hw`; `prompt_boxes`, `K`, and
`image_sha256` retain inference provenance. No dense depth is persisted; exact
object depth statistics are in `X`. Empty images are retained in cohort JSONs
under `$P/runs/g1/cohorts/`, including empty bootstrap clusters. These G1 arrays
use camera 2 for KITTI, including the full `inv(K2) P2[:,3]` translation, and
the image-timestamp camera for nuScenes. They do not alter shared stage formats.

## Conventions

S14 uses the unchanged S5 reconstruction NPZ layout under
`outputs/{val,traincal}/recon/unidepth_v2_ft/`: one reference image, given K,
native metric z-depth restored to the original image. `recon_unidepth_v2.py
--checkpoint PATH --name unidepth_v2_ft` loads the S14 last-step checkpoint and
merges encoder-attention LoRA before official inference. Its torch checkpoint
stores `model`, `step`, `rank`, `lora_targets`, `trainable`, optimizer/scaler/RNG
state and the complete `config`; the run record lives under `$P/runs/s14/`.
`gates/s14_recon_ready` certifies all 2887 val and 2898 traincal caches. S14's
private `outputs/s14_{val,traincal}/lifted/oracle_gt/` variants reuse producer
masks/recon read-only. Tier: LiDAR-free at inference, depth model trained with
nuScenes train LiDAR depth. Its recorded split explicitly excludes traincal;
the inherited S7 30 monitoring scenes are never redrawn or used for selection.
The optional `--dependency-path` appends S5's frozen UniDepth site-packages as a
read-only fallback for missing imports while running the requested ff3d Python.

- Units: meters. Timestamps: nuScenes microseconds.
- Each clip has one **reference frame** (the last keyframe by default). All 3D outputs are in the
  **ego frame of the reference frame**: x forward, y left, z up (nuScenes ego convention).
  This is the ego pose of the reference **camera** `sample_data` (image timestamp), not the sample's
  LiDAR pose. The image is taken about 35 ms before the sample timestamp, and the two poses were 0.2 m
  apart in the first clip we checked. Ground truth goes global -> this ego frame with the same pose
  (`nusc.get_sample_data(camera_token)` already does that).
- Images keep their original resolution (1600x900 for nuScenes). Models that resize must map
  their outputs back.

## 1. `clips.json`: datasets → everyone

```json
[{"clip_id": "scene-0061_CAM_FRONT_000",
  "dataset": "nuscenes", "scene": "scene-0061", "camera": "CAM_FRONT",
  "sample_data_tokens": ["...", "..."],
  "ref_index": 7}]
```

Everything below lives under `outputs/`. `clips.json` is written by `datasets/make_clips.py`; its
`sample_data_tokens` may be non-keyframe sweeps, only the reference frame has to be a keyframe.

The unchanged defaults select `v1.0-mini`, `$FF3D_ROOT/data/nuscenes` and `$FF3D_ROOT/outputs`.
`FF3D_NUSC_VERSION`, `FF3D_DATAROOT`, and `FF3D_OUTPUT_SET` select a metadata version, data location,
and `$FF3D_ROOT/outputs/<set>` respectively. `FF3D_CLIPS` overrides the clip-list path.
`make_clips.py --split val|traincal --every 2` uses the official splits; `--available-only` requires
every input image and the reference sample's LiDAR file on disk. `--all-out` records the full intended
list alongside the available subset. Traincal uses seed 543 and metadata-only location × night × rain
stratification to choose 150 official train scenes. Night/rain use case-insensitive word patterns
`\bnight(?:time)?\b` and `\brain(?:y|ing|fall|s)?\b` in the description. “After rain” counts as rain;
“train” does not. The exclusive condition is night, otherwise rain, otherwise day_clear (all descriptions
without those words, including overcast/dusk). `--scene-table` records scene, split, location, both
booleans, condition, keyframe count, list and description.

Stage workers may set `FF3D_SHARDS=N`, `FF3D_SHARD=i` to process `clips[i::N]`; the parent evaluation
must unset both so it scores the entire declared list. Camera-timestamp GT JSON and projected LiDAR NPZ
are cached in `outputs/<set>/cache/nusc_v1_<version>_<dataroot-hash>/gt|lidar/`. The key includes the
camera token and the LiDAR occlusion flag; `v1` pins the conversion and z-buffer recipe. Cache writes
are atomic. Localization row CSVs add `rain`, `condition` and `location` for breakdowns.

KITTI clips (stream S6, `datasets/make_kitti_clips.py`, written to `outputs/kitti/clips.json` with
`FF3D_OUTPUT_SET=kitti`) use the same keys with `"dataset": "kitti"`, `"scene"` the odometry sequence
(`"08"`), `"camera": "image_2"`, clip ids `kitti_<seq>_<ref:06d>` and frame tokens `"<seq>/<frame index>"`
(`datasets/kitti_io.py frame()`). The recon scripts get image paths through `nuscenes_io.clip_image_paths`,
the only dataset switch; a clip without `dataset` is nuScenes. `eval/depth_kitti.py` caches the projected
reference scan in `outputs/kitti/lidar/<clip_id>.npz` (uv, z, SemanticKITTI semantic and instance ids).

S6 evaluation writes `eval/<variant>/<run>.json`, `instances_<run>.csv`, `clips_<run>.csv`,
`summary.md` and `manifest.json`. The manifest records code revision, dirty state, seed, configuration,
dependency versions and the clip-list content hash. `clips_*.csv` has one row per clip and scale fit
(`static` or `all`): `moving_area` is the fraction of original-image pixels hit by visible moving LiDAR
returns below 80 m, dilated by 5×9 pixels; `moving_point_share` is the fraction of returns that move;
`background_abs_rel` is the mean error over valid background returns (requires 100). Coverage is a sparse
return proxy, not a dense image segmentation. Fixed bins are 0, (0,1%], (1%,5%], (5%,100%]. Differences
compare against zero-coverage clips within sequence, with paired 100-frame block bootstrap intervals.
Scale tiers: `static`/`all`/`background` use LiDAR, `ego_motion` is an odometry upper bound, and
`ground_plane`/`native` use no test-time LiDAR. An `_rc` row applies a frozen S2 traincal curve after its
base scale and retains that scale's tier (the curve itself was fitted with training LiDAR).
The transfer helper `eval/transfer_kitti.py` checks S2's official-train provenance and snapshots exact
parameter bytes by SHA256 before scoring. `correction_effects` in the result JSON gives corrected-minus-
original AbsRel and a paired block-bootstrap interval for each category/range on identical point counts.

## 2. `masks/<source>/<clip_id>.npz`: perception → geometry

`<source>` is `gdino_sam2` (the detector) or `oracle_gt` (ground-truth 3D boxes projected to 2D and
used as SAM 2 prompts, to measure localization without the detector's misses).

| key | shape | meaning |
|---|---|---|
| `masks` | (T, K, H, W) bool | instance masks per frame; K is the number of tracks |
| `track_ids` | (K,) int | stable ids across the clip |
| `labels` | (K,) str | nuScenes detection class names (`car`, `pedestrian`, ...) |
| `scores` | (T, K) float | detector score, 0 where the track is absent |
| `boxes` | (K, 4) float | optional: xyxy prompt boxes in the reference frame |
| `gt_ann_tokens`, `gt_instance_tokens` | (K,) str | `oracle_gt` only: the ground-truth box behind each mask |

Until tracking exists, only the reference frame is filled; the other frames are empty with score 0.

## 3. `lifted/<source>/<model>/<scale_method>/<clip_id>.json`: geometry → eval

```json
{"clip_id": "...", "model": "vggt",
 "scale_method": "lidar | ego_motion | ego_or_ground | mono_depth | mono_depth_focal | ground_plane | native",
 "scale": 12.3, "scale_source": "ego_motion",
 "objects": [{"track_id": 3, "label": "car", "center": [x, y, z], "n_points": 812,
              "center_prior": [x, y, z], "score": 0.61, "depth_iqr": 0.4, "gt_ann_token": "..."}]}
```

`center` is the robust 3D center in the reference ego frame: the median of the points in the mask, so
it lies on the **visible surface**, not at the box center (for cars it is about 1.6 m short even with
LiDAR depth). `center_prior` moves it along the viewing ray by a fixed per-class offset. `native`
means the model's own units without scaling. `score`, `depth_iqr` and `gt_ann_token` (`oracle_gt`
only) are optional. Eval matches centers to ground-truth boxes and reports BEV center error and recall
at 0.5, 1, 2 and 4 m. `scale` is null, with no objects, when the scale method does not apply to the
clip (for example `ego_motion` while the car stands still). `scale_source` (optional) names the method
that produced the scale, which matters for `ego_or_ground`.

Box-centre estimators (`geometry/center.py`, stream S2) add keys to each object, all [x, y, z] in the same
ego frame. They use only the mask, its own bounding box, the depth inside it, the intrinsics and class
constants fitted on train scenes (`geometry/fit_center.py`; the file is named by the top-level
`center_params`, null when none was found). Never the `boxes` of `oracle_gt` masks, which are projected
ground truth.

| key | meaning |
|---|---|
| `surface_bbox` | the surface depth on the ray through the centre column of the mask's bounding box (always written) |
| `center_prior_fit` | `center` pushed along its viewing ray by a per-class distance fitted on train scenes |
| `center_bbox_ray` | `surface_bbox` pushed along its viewing ray by a per-class distance fitted on train scenes |
| `center_extent` | `surface_bbox` pushed by the offset of a class-mean box whose heading explains the mask's width |
| `center_lshape` | centre of a class-mean box placed against a BEV rectangle fit to the points (`center_extent` with fewer than 10 points) |

Diagnostics per object: `extent_m` (mask width in metres), `extent_push_m`, `extent_heading_deg`,
`extent_candidates`, `extent_status` (`ok`, `border`: cut off by the image edge, `occluded`: touches a nearer
mask), `lshape_status`, `lshape_heading_deg`.

Scale methods added by stream S2 (each is its own `<scale_method>` folder; see the docstring of
`geometry/lift.py`):

| scale method | meaning | extra top-level keys |
|---|---|---|
| `ego_motion_can` | ego-motion scale with wheel odometry (CAN bus `zoe_veh_info`) instead of the dataset's ego poses; `scale` null for scenes without CAN data | `can_available`, `ego_frames_used` |
| `mono_depth.<name>` | `mono_depth` with `recon/<name>` (a metric depth model that takes the intrinsics) | |
| `class_size` | class-size prior: for each mask that touches neither the image border nor a nearer mask, train-annotation mean height of its class / (mask height px × median predicted depth / fy); median over objects. Uses the scored objects' masks but no ground truth; needs `FF3D_CENTER_PARAMS` (class dims) | `class_size_objects` (objects used per class) |
| `fused_median`, `fused_weighted` (and `_can`) | one scale from the ego-motion, focal-corrected metric depth, ground-plane and class-size runs of the same model (`geometry/scale_fusion.py`, weights and gates fitted on train scenes; `_can`: wheel odometry and a wheel-speed gate) | `fusion_inputs` |
| `fused_<rule>.<name>` | the same with `mono_depth.<name>` (for example UniDepth V2) as the metric-depth member | `fusion_inputs` |
| `constant` | one scalar per model, median of its per-clip LiDAR scales on traincal; LiDAR-free at test time | |
| `<any>_rc` | the scale method, then a monotone depth correction fitted with train LiDAR | `depth_correction` |

Tiers: the dataset's ego poses come from LiDAR-map localisation, so `ego_motion`, `ego_or_ground`,
`fused_median` and `fused_weighted` are an *odometry upper bound*, not LiDAR-free. LiDAR-free are
`ego_motion_can`, `fused_*_can[.<name>]`, `mono_depth_focal`, `mono_depth.<name>`, `ground_plane`,
`class_size` (`scale_fusion.is_lidar_free`); the LiDAR-free scale of the headline tables is chosen among those.

Fitted constants live in small JSON files (copies under `geometry/params/`), read only from the files that
`FF3D_CENTER_PARAMS`, `FF3D_DEPTH_PARAMS` and `FF3D_FUSION_PARAMS` name; there is no default. Without
`FF3D_CENTER_PARAMS`, lift.py writes only the parameter-free keys (`center`, `center_prior`, `surface_bbox`,
`surface_q`, `surface_core`), and `class_size`, `_rc` and `fused_weighted` refuse to run. Each file records the
split, the clips and the commit it was fitted with.

Per object, lift.py also writes `surface_z` (camera z of `center`), `depth_q` and `core_depth_q` (the depth
quantiles 0.05, 0.10, …, 0.95 of the eroded mask and of its core; `core_depth_q` null when the core has fewer
than 5 depths) and `core_status`. `center_q` / `center_core` are `center_extent` from a per-class, per-model
quantile of those depths (`depth_quantile` in the centre parameters, fitted on train scenes against the LiDAR
surface; without a fit `surface_q` equals `surface_bbox` and the core uses its median).

Learned lifting head (stream S10, `geometry/lift_head.py`, `training/lift_head_*.py`): a scale method
`<scale_method>+head` (for example `vggt/lidar+head`) holds the source run's lifted JSON with every key it had, plus
centre keys predicted by small regressors trained on train scenes (never written for clips of training scenes).
Features: the mask and its own bounding box, the scaled depth inside, around and in the core of the mask, the
ground-contact range of the mask's bottom row, the scale diagnostics, ego speed and the training-free keys above;
never the `boxes` of `oracle_gt` masks. Top-level `head` records the heads (file, sha256, training run, split,
objects, commit) and `head_src` the output set of the source run.

| key | meaning |
|---|---|
| `center_head` | gradient-boosted trees on all features |
| `center_head_mlp` | a two-layer MLP on all features |
| `center_head_no_ground`, `_median_only`, `_no_ring`, `_no_s2`, `_no_scale`, `_no_depth_shape`, `_class_only` | trees without a feature group; median-only / no-depth-shape also remove quantile, extent-orientation and L-shape information from S2 keys |
| `center_head_shuffled` | trees trained on shuffled targets (control) |
| `center_head_x_<model>_<scale>` | the `center_head` trees of another run applied to this run's features |
| `control_truth` | positive control: the ground-truth centre through the same target decoding (scores near 0 m) |

The head's intermediate files stay in the stream's output set: `features/<mask_source>/<model>__<scale>/shard<i>of<N>.npz`
(per-object features and targets, format in `training/lift_head_features.py`) and
`heads/<mask_source>/<model>__<scale>/` (`heads.pkl`, `cv.md`, `cv.json`, `oof.npz`).
Each feature shard has a `.npz.json` cohort-hash sidecar. Real E6 cohorts and S2 parameters are frozen in
`runs/s10/cohorts/<id>/`; their output sets are `s10_e6_<id>_traincal` and `s10_e6_<id>_val`.
LiDAR-free inputs always use CAN speed, including cross-source heads trained with dataset-pose speed.
`training/lift_head_score.py` calls the unchanged shared `eval/localization.evaluate` to write rows;
`lift_head_report.py` computes the scene-bootstrap tables once, including empty scene clusters.
Feature sidecars with `schema=2` store an exact ego-BEV target: camera x-z is solved on the retained
anchor-height plane so decoding and camera-to-ego conversion reproduce the GT x-y centre exactly.
`true_xy`, `bev_basis`, `bev_offset`, `camera_xy`, and `s2_xy` preserve the full-precision CV geometry;
`true_xz` is this projected target, rather than the box's unadjusted camera x-z. No GT coordinate is an
input feature. Legacy mini/schema-1 artifacts retain their recorded camera-BEV approximation.
Priority real sets are `s10_p1_<model>_{traincal,val}`, frozen records in `runs/s10/priority/<model>/`.
`training/lift_head_compare.py` additionally calls S4's frozen scorer in detection mode on the identical
7910 eligible full-val GT observations; this comparison is separate from oracle-correspondence metrics.

**Historical S2 prototype paths.** S1's `outputs/<set>/lifted/` hold the runs lifted without parameter files
(only the parameter-free keys). Stream S2's runs with the traincal-fitted parameters are in their own output
sets, `outputs/s2_traincal/` and `outputs/s2_val/` (`FF3D_OUTPUT_SET=s2_val`; `clips.json`, `masks`, `recon`
and `cache` there are symlinks to S1's `outputs/<set>/`): `outputs/s2_val/lifted/oracle_gt/<model>/<scale>/`.
Every file there has `"center_params": "center_traincal"`, and every object has `center_extent` and
`center_q`. Per model, the scored clips are `$P/runs/s2/clips/s2_<set>_<model>.json` (clips that have oracle
masks and the model's and dav2_metric's reconstructions). The parameter files are
`$P/runs/s2/params/{center,depth,scale_fusion}_traincal.json`, copied into `geometry/params/` when final. The
LiDAR-free scale chosen per model on traincal is in `$P/runs/s2/best_free_traincal.txt` (`<model> <scale>`).
The prototype gates were `gates/s2_traincal_fitted` and `gates/s2_val_tables` (text: the models done).
These prototype paths are preserved; the successor's authoritative generation paths and final gates are below.

**Legacy training-parameter exports.** After a successful train-only `choose` phase,
`geometry/s2_compat.py` supplies `runs/s2/params/{center,depth,scale_fusion}_traincal.json`,
`runs/s2/best_free_traincal.txt`, and `runs/s2/state/traincal_<model>` for S6/S7/S10 readers.
`runs/s2/compatibility.json` pins an immutable `parameter_exports/<hash>/` snapshot with source-cohort
and parameter hashes. Multi-file consumers should call `s2_compat.load_bundle(run)` and freeze its
returned snapshot bytes, rather than read several changing legacy files independently.
The partial compatibility bundle fixes the first VGGT class offsets/fallbacks and merges each model's
first completed train fits; `center.s2_component_provenance` records every quantile cohort. Its legacy
scalar fit metadata describes the anchor. These consumer re-lifts may differ from S2's per-generation
tables (D11); no generation parameter or result is modified. All components are checked official train.
Once all seven training fits are full, the exporter selects full fits and checks identical centre bases.
Only when all seven traincal/val scientific runs are full are the old output roots aliased to their
completed generation trees and the final gates written. Real prototype directories are moved intact
to `parameter_exports/preserved_outputs/`, recorded in `compatibility_output_aliases.json`.

S2 paired localisation differences retain all common GT rows for recalls, including missing estimates as
misses. Paired error medians and radial/tangential statistics use the intersection finite in both runs;
paired rows give both GT and finite-error counts. Absolute error medians retain each run's finite rows.
Only `lidar_oracle` and `lidar[_rc]` need test LiDAR points in lifting. Other methods skip that unused read;
LiDAR-free fusion can operate without a test `lidar` lifted-file reference. Dataset-pose sources remain
an odometry upper bound even though they do not read a test point cloud.

**Staged S2 successor runs.** `setup/s2_watch.py` polls the S1/S5 JSON gates at intervals of at least
600 seconds. Each model/cohort generation is frozen under `$P/runs/s2/generations/<model>_<hash>/`;
its input lists are immutable and its independent outputs are `outputs/s2_traincal_<tag>/` and
`outputs/s2_val_<tag>/`. The generation contains fitted parameters, exact phase commands/revisions,
dirty state, dependency versions, seeds, source-weight manifest paths, raw object CSVs and tables.
`$P/runs/s2/published.json` indexes the latest completed generation per model, including its run directory.
Pi3 uses recovered scale and the same scale-source protocol as the other pose models; native units
are never assumed metric. UniDepth V2 is also a metric scale source when both S5 gates authorize it.

`params/best_centers.json` freezes one key per model/class selected by traincal R@1 at LiDAR scale
(ties: finite median error, then fixed key order). `best_free_traincal.txt` freezes the LiDAR-free
source selected on a fixed traincal cohort by share within 10% of LiDAR scale, missing estimates
counting as misses (ties: median absolute log ratio). Neither selection reads val metrics.

`geometry/depth_calib.py measure` CSV rows add `abs_rel` and the aggregate `0-80` bin. For `_rc`
sources the stored correction is applied before measurement. `eval/s2_tables.py` reports clip-weighted
depth statistics and exact scene bootstrap intervals (1000 draws, seed 0), paired on the same clips.
Object statistics use the existing oracle associations and scored GT rules; error medians exclude
missing estimates, while recall counts them as misses. Three-way scale comparisons intersect the
objects with finite estimates in all three runs, with the excluded count reported. Every tier is
labelled; constant is LiDAR-free at test time with one train LiDAR calibration.

Completed staged paper tables and compact provenance go to `docs/results/s2/stages/<tag>/`;
`docs/results/s2/README.md` indexes the latest measured cohorts. Each publication writes a numbered
server hand-back and a merge request to the integrator, and continues. The final S2 gates are JSON
maps of the seven completed model records, written only on complete intended cohorts.
Completion also requires every pose model to include the UniDepth scale-source comparison; a late S5
gate refreshes any earlier full-data run that had only the DAV2 metric-depth source.
An integrator request already being tested is preserved; the latest subsequent descendant commit
waits in `MERGE_REQUEST_NEXT` and is promoted after the integrator renames the current request.

## 4. `recon/<model>/<clip_id>.npz`: geometry → eval

The reconstruction cache, which eval needs for depth and pose error.

| key | shape | meaning |
|---|---|---|
| `depth` | (h, w) float | camera z-depth of the reference frame at the model's resolution, in the model's own units; multiply by `scale` from `lifted/` to get meters |
| `cam_to_world` | (T, 4, 4) float | optional: predicted camera poses per clip frame, OpenCV camera axes (x right, y down, z forward), any world frame, model units; NaN rows for frames the model did not use |
| `conf`, `K_pred`, `seconds`, `vram_mb` | | optional: confidence map, predicted intrinsics at model resolution, forward time, peak GPU memory |

S5 adapters may also save `metadata_json`, a scalar JSON string recording the seed, input order,
original/input image sizes, preprocessing, precision, depth units/type and pose direction. A plain
resize is recorded as the 3x3 `original_to_input` pixel transform. This metadata does not change lifting.
Pi3 caches use the original model's local point-map z component, never its world point-map z component.

S5 uses the shared `geometry/lift.py` method `mono_depth.unidepth_v2` with
`recon/unidepth_v2` as its metric source. Its fixed background median-ratio fit matches the retired
S5 implementation on finite caches: metric depth below 50 m, one quarter of pixels, at least 1000
fit pixels, no focal correction, and no LiDAR values in the fit. The shared stage still loads the
projected LiDAR input, which this method does not use. Initial mini files under the old method
name are preserved as provenance; new outputs and paper tables use the shared name only.

`da3_metric` stores DA3 Metric's canonical z-depth converted to metres by the official
`mean(fx,fy)/300` rule using calibrated intrinsics at processed resolution. Its regime is analytic
focal conversion, distinct from neural camera conditioning in `unidepth_v2`; it uses one reference image.

### S12 / E8 frame variants and analysis

The CPU-only `analysis/parallax_s2_selected.py` supplement freezes S2's pinned completed
train components in `runs/s12/s2_selected/frozen.json`, with original parameter, choice
and official-train cohort hashes. Each model uses its own generation centre base and
the class key selected on train; quantile lookup aliases are identical for all seven
frame variants. It writes separate `outputs/s12_s2_<model>_<hash>/` fitted lifts, raw
localization rows, configuration and `s12/selected_report.json`. The latter includes
GT and finite counts, scene intervals, paired n1 differences and paired differences
against `center_prior`; paired error medians use the intersection of finite objects.
The first five mini clips check exact canonical/n8 alias lifting before val reporting.
The original unfitted A/B/C outputs and their geometry definitions stay fixed.
Direct shuffled-minus-chronological n8 contrasts are in `docs/results/s12/order/`;
`analysis/parallax_order.py` reuses the cached point/object data and existing reporters
on the original joint support, with no inference, fit or preferred-order selection.
The selective CPU entry `parallax_s2_lift.py` retains the frozen estimator union,
omits unrequested L-shape work/output and requires exact comparisons to full stock
mini lifting. Its shard locks and skip-existing semantics are the original S12 worker's.

`analysis/parallax_clips.py` writes `s12/clips_{n1,n2,n4,n8,s2,s4,shuf}.json` and
`clips_common.json`. All keep eight token slots and `ref_index=7`; `frames_used` selects the last
1/2/4/8 standard tokens, or eight stride-2/4 tokens. `context_order` is the order of non-reference
indices; shuffling uses SHA256(`543:<clip_id>`) and excludes the identity permutation. A clip enters
every list only when every variant has files and its full prev-chain stays in the same scene.
`clips_summary.json` records the input list hash and every exclusion. Mini is smoke only.

`geometry/recon_frames.py` writes `recon/<model>_<variant>/<clip_id>.npz`, with the section 4 keys.
`cam_to_world` remains `(8,4,4)`, with NaN rows for unused token slots. For s2/s4 those rows refer to
the strided tokens: pose evaluation must use that variant's list. `sample_data_tokens` and
`input_order` record the mapping. VGGT gets the reference first; CUT3R and Pi3 get it last.
On val, `<model>_n8` aliases S1/S5's standard cache; mini positive controls check the actual wrapper.

`s12/collect/<tag>/shard<i>of<N>.npz` has aligned LiDAR-point columns (`z`, mask/background flags,
`par1/par2/par4`, `foe`, `clip`, `e:<run>`); its JSON stores run names, clip scale and IQR, and object
motion/predicted/measured biases. Errors are log(scaled prediction / LiDAR z). Background scale uses
the shared LiDAR-fit rule; Part B excludes all annotated boxes enlarged by 20%. Part C requires
three returns inside both box x1.1 and oracle mask. The fixed epipolar-plane predictor clips ratios
to [0.25,4], uses context baselines >=0.5 m and medians over frames and points. Reports use 1000
scene bootstrap draws, seed 0; frame sampling/inference seed is 543. A collect tag is immutable and
must change with its lists or run names. Stage manifests record code, dirty state, dependencies,
weights, list hashes and gates. All tables label their scale tier; ego-pose geometry is an odometry
upper-bound diagnostic even when a localization scale is LiDAR-free.

S12 stage-start `configuration_<timestamp>.json` records code revision, dirty state, source hashes, list hash
and seeds before inference/scoring. `gpu_attempt_<timestamp>.json` records shared GPU reservation seconds,
excluding queue wait, including failed attempts; `inference_timing.json` also keeps end-to-end elapsed time.
`VAL_COMPLETE` marks full core A/B/C reporting; `FITTED_COMPLETE` additionally marks the conditional S2
official-train centre-key phase. The watcher keeps the GPU released while waiting for that dependency.

The optional S12 manifest `input_availability_audit` records the public S1 full-list path/hash, exact
official-val scene membership, agreement with earlier clip records, required-cache filename counts and
sampled format checks. It is separate from the raw upstream gate snapshot and asserts input availability,
not successful scoring. The D5 record is `docs/results/s12/verification/full_input_readiness.json`.
GPU resident-memory peaks are nullable: NVIDIA host/container PID mismatch means attribution is unavailable,
not zero usage. `gpu_memory_accounting_note` records this D6 limitation; allocator caps and GPU reservation
seconds remain recorded separately.
S12's CPU-only ready lane can score a model before the other models finish reconstruction. The primary
watcher reuses `s12/pipeline_done/<immutable_tag>.json` only when its clip/configuration/source fingerprint
matches and all expected reports exist. A per-output-set CPU-lane lock serializes pipelines, and lift-shard
locks prevent overlapping cache writes. Scientific inputs and metric definitions are unchanged.
Published manifests include available `cpu_pipeline_records`, retaining each model's actual pipeline
configuration, numerical-source hashes and completion fingerprint separately from publication-time Git state.
`FF3D_CUT3R_COMPACT_CPU=1` is an optional S12 transfer-only path: the official forward and FP32 are
unchanged, but only reference depth/confidence and all camera encodings are copied to CPU. It is disabled
by default. The all-variant mini control was exact, but timing did not establish a useful gain, so validation
keeps it off. NPZ `metadata_json.compact_cpu_transfer` records
the active path; standard S1 caches are untouched.

## 5. E4 input masking (S9)

S9 reads S3's `masks/movable_union_gdino_v1/<clip>.npz`, key `movable_union` (T,H,W bool).
S3 owns that detector/SAM union; S9 does not regenerate it. S9 writes
`masks/s9_oracle_moving_v1/<clip>.npz`: `movable_union` for boxes with devkit xy speed >0.5 m/s,
`annotated_union` for all vehicle/human/animal boxes, `frame_tokens` (T,), and `boxes_json` with
per-frame projected rectangles, annotation/instance tokens, speed (null if unknown), category and
keyframe flag. Boxes come from devkit `get_boxes`, including non-keyframe interpolation, and use
each camera sample_data's ego pose; edges are clipped at camera z=0.1 m before projecting. Rectangles
include both endpoints, clipped to the image. These are oracle BOX masks, not SAM silhouettes.
Both unions have shape (T,H,W) bool at original resolution. Unknown speed does not imply static.

`recon/<base>_s9_<det|oracle|zero>_<all|ctx>_<mean|blur>/<clip>.npz` preserves the base reconstruction
interface. Painting happens in original uint8 RGB before the unchanged native model loader. `ctx`
leaves the reference file untouched; any zero-area frame uses its original file (no recompression).
An in-memory PIL opener supplies nonzero painted RGB directly to native loaders, avoiding NAS
temporary images. `--input-transport png` retains the original lossless PNG control route;
native input tensors from both routes must match exactly (`setup/s9_transport_check.py`).
Mean fill is frozen from official-train mini frames; blur uses Gaussian radius 25 original pixels.
All new mask/reconstruction files carry scalar JSON `metadata` with revision, dirty state, seed,
configuration and dependencies; recon metadata includes mean/mask hashes and S1 weight identities.
`control` JSON stores zero-area comparisons of depth/conf/intrinsics/poses, excluding timing/memory.

S9 paired diagnostic CSV/JSON files report macro clip means using the existing pose/depth primitives,
and standard oracle localization with `center_prior`. Every interval jointly resamples scenes
(1000 draws, seed 0).
The paired summary distinguishes `scenes_with_data` from `scenes` (all declared bootstrap clusters,
including empty ones in a split). Empty bootstrap resamples do not contribute an undefined statistic.
Static-background depth uses common LiDAR pixels outside the union of all annotated movable boxes,
scored oracle masks and S3 movable masks, dilated 5 px. Dynamic-share bins
use the mean moving-box area over all clip frames: 0, (0,.02], (.02,.10], (.10,1]. Ego stationary is
<0.5 m/s. Scale ratios use the standard `lift.py` oracle-mask LiDAR fit; within10 means
1/1.1 < ratio < 1.1. Scale availability is reported separately. Localization errors use objects
finite in both runs; recalls include all scored objects. Outputs remain separate from baseline tables.
Gallery `extremes.json` directions contain up to 20 strictly negative/positive paired changes;
zero changes never fill a direction. `extremes_counts.json` records eligible, excluded, decreased,
increased, unchanged and displayed counts per metric. Archived mini gallery corrections preserve
the original indices and hash the unchanged metric/clip/manifest files.
For partial validation, S9 accepts S3's explicit `s3_video_masks_partial_ready` only for its
hash-verified immutable `clip_list` with matching clip/scene counts and matching S1 definitions.
The partial gate does not certify unrelated files or full-val completeness. Each S9 phase archives
its readiness marker and both streams' certified list hashes; tables retain partial coverage labels.
`natural_zero_controls.json` audits cached inputs with exactly zero effective painted area (the
seven context frames for `ctx`, all frames otherwise), against native unmasked arrays. It records
declared and eligible clip/scene/array counts, existing exact/close comparisons, inference revisions
and the weight identities recorded in every cache's metadata; it runs no new inference or fitting.
`review_boards/index.json` maps deduplicated ranked reference panels back to the original gallery
pages, per-metric ranks and SHA256 board images. Generation records `reviewed=false`; visual review
must be recorded separately. Each variant retains its own coverage, including the blur subset.

## 5. Track fusion (stream S8): `tracks/`, `track_params/` and `lifted/<source>/<model>/<scale>+<method>/`

`geometry/track_fusion.py` reads a lifted run and writes one new lifted run per method, with the same clips and
objects and the same keys, so `eval/localization.py` and `eval/tracks.py` score them unchanged:
`<scale>+kf` (causal Kalman filter: this frame and earlier ones), `<scale>+kfs` (RTS-smoothed over the whole
track: offline), `<scale>+debias`, `<scale>+kfb`, `<scale>+kfbs` (per-track range-bias state), `<scale>+clipscale`,
`<scale>+kfc`, `<scale>+kfcs` (per-clip range correction from the other tracks), `<scale>+lastk` and
`<scale>+median` (baselines). The measurement keys are chosen at fit time (`--keys`, default `center_prior`);
each is fused separately and keeps its name, other keys are copied unchanged (`fusion.keys` lists the fused
ones). Global x/y change; global z is retained from the current measurement, followed by the full inverse
reference-camera ego pose. Ego z can therefore change under pitch/roll; scoring uses ego x/y only. Added per object:
`track` (global track id), `n_obs` (observations of the track so far, this one included), `track_len`, `fused`
(false when its class has no fitted parameters); per file: `fusion` (method, source run, tracks, params path).

- Track map, `tracks/<source>/<tracker>.json`: `{clip_id: {str(track_id): global track id}}`, where
  `track_id` is the object's id in the masks / lifted file. `oracle` (written by the fusion run) maps oracle
  masks to the ground-truth instance token. Another tracker plugs in with `--tracks <name>=<path>`, and its
  outputs are named `<scale>+<method>-<name>`. Objects missing from the map are one-observation tracks.
- Parameters, `track_params/<source>/<model>/<scale>.json`: fitted per run, centre key and class on training
  scenes only (`fit --split traincal|train|mini_train`; val scenes are refused): radial and lateral noise
  `sigma(r) = sqrt(a^2 + (b r)^2)` (radial also per scale source), process noise `q`, gate, `k`, `v_static`,
  the training scenes and the code commit. Parameters fitted in one output set (traincal) are passed to
  another (val) with `--params <path>`.
- Global frame: each reference camera's `ego_pose` from the dataset (the odometry the ego-motion scale uses).
- Where: S8 writes only into its own output sets (`outputs/s8_traincal`, `outputs/s8_val`; `outputs/mini_tracks`
  for the mini smoke). The single-frame runs it fuses may live in another set (S1's `outputs/<set>`, S2's
  `outputs/s2_<set>`, S10's `outputs/s10_val`): `--source-root <that set's folder>` in `track_fusion.py` and
  `eval/tracks.py`; each fused file records it in `fusion.source_root`.

S8 real-data additions: each object has `fusion_by_key[<key>] = {n_obs, track_len, fused}`. Missing or
nonfinite keys do not create observations for that estimator. Legacy `n_obs`/`track_len` describe
`center_prior` when present. `run --methods ...` writes only requested variants; `_s8_inputs.json` in
each variant folder pins the clip list, parameter and association hashes and source root. A changed
cohort must use a new S8 output set, since additional frames change offline smoothing of earlier frames.
Writes are atomic and completed files are skipped. Parameter files also record dirty state, deterministic
fit, seed, dependency versions and the clip-list content hash.

`eval/tracks.py` writes `<name>_summary.json` with full precision metrics and paired 95% scene-bootstrap
intervals for every reported group/method (overall, class, motion, range, observations so far and total
track length), plus revision, dirty state, bootstrap seed and clip-list hash. The bootstrap uses exact
scene multiplicities, including zero-object scenes; it is equivalent to materialising repeated objects.
Paired median-error differences use the common finite reference-object rows (`n_error_pairs`), so a lost
detector match cannot create an apparent error improvement. Recall always uses the full common GT rows.
Every result labels the input/method tier: temporal fusion uses dataset ego poses, so a LiDAR-free input
becomes an **odometry upper bound**. Total track length is an offline reporting stratum, never a filter
input. Detector runs use `--tracker <name>` and require `--association-map <json>`: a frozen, evaluation-only
`{clip_id: {gt_ann_token: local_track_id}}` map used solely to attach history strata. It must be constructed
without choosing matches from fused 3D errors. The end-to-end scorer still matches predictions normally.

Single-frame `debias` also uses dataset ego poses through its global-BEV implementation; it is an
odometry upper bound for free input scales. Only the unprocessed `single` row keeps the free input tier.
`eval/s8_tier_correction.py` can relabel existing S8 reports without repeating numeric experiments only
after proving that the complete scientific-source difference is this one tier-classification line.
It preserves the original raw reports, hashes both versions, checks every numeric row unchanged, and
records exact old/new code hashes in `runs/s8/tier_equivalence.json`. Cache reuse is restricted to that
proven pair of full source hashes and identical inputs, keys, methods and association/head identities.
The complete train/val clip records must also match exactly; new cohort and noise-fit identities include
their canonical content hashes, since frame tokens and timestamps are inputs to temporal geometry.
Class-specific keys are retained when at least one class has calibration support. Batch provenance lists
`fitted_classes` per key; a class without fitted noise is copied unchanged (`fused=false`). Missing keys
remain absent and count as misses under the standard scorer; they never create a track observation.

`eval/s8_diagnostics.py` reads completed S8 cohorts and immutable measurement snapshots without tuning
their parameters. Internal extracted arrays are saved as one NPZ per source/split under
`runs/s8/diagnosis/<hash>/`; `diagnostics.json` records variance components, residual autocorrelation,
traincal-only range-trend fits, exact KF/RTS replay checks, motion lag and pre-gate NIS consistency.
GT-input and GT-conditioned stationary-prior controls are explicitly LiDAR oracle diagnostics.
Current scientific reports live in `docs/results/s8/diagnosis/real/`; `--smoke` uses two complete scenes
per split and writes separately to `diagnosis/smoke/`. The protocol fixes cadence, support and intervals.

`eval/s8_priority_followup.py --project <P> --watch` requires the delivered-diagnosis marker and consumes
completed S2 per-model generations (`done_choose`, `done_val_lifts`) and matching S10 CV/OOF/final-head
artifacts. It does not wait for S2's eventual all-model gate. Priority models are VGGT, UniDepth V2 and
Pi3; S2's traincal-selected class keys plus `center_prior` are scored with only KF/RTS, and UniDepth's
native metric scale is distinguished from Pi3's arbitrary native units. Per-generation parameters,
class/scale choices and weight manifests are retained; head noise uses OOF official-traincal predictions.
S10's fixed full-val priority heads also use `mono_depth.unidepth_v2` for VGGT/Pi3; the priority
producer's `apply.done` is required before consuming its val directory, to avoid starting on a live write.
The driver holds the same S8 worker lock, uses <=2 CPU workers, polls at >=600 s, and preserves the
diagnosis link in the current summary. Pending integration requests are queued as `MERGE_REQUEST_NEXT`.
The targeted driver also retains the gated S3 detector continuation (KF/RTS only); its persisted
`priority_s3_checked.json` limits S3 gate reads to at least 600 seconds apart, including restarts.
`docs/results/s8/PRIORITY.md` displays S2's traincal-selected key for each class and S10's fixed
`center_head`, with same-key paired differences; the full cohort folders retain all evaluated keys.
After each head phase, `eval/s8_head_residuals.py --project <P> --batch-tag <tag>` replays the fixed
head/noise snapshot without fitting, reporting val persistence and pre-gate NIS under
`docs/results/s8/diagnosis/heads/<tag>/`; extracted arrays remain in `runs/s8/diagnosis/heads/<tag>/`.
Quota-mode successor: `eval/s8_unattended.py --project <P> --job 20261211`, described in
`docs/results/s8/UNATTENDED_PROTOCOL.md`. One nohup bootstrap lets the old watcher finish its active
phase before acquiring the same worker lock. Ordered phases persist under
`runs/s8/unattended/20261211/state.json`; terminal hand-backs accompany `gates/s8_done_20261211` or
`runs/s8/FAILED_20261211` (including a log tail). Results are committed without new merge requests;
interpretation/integration waits for the integrator's wake message. Smoke markers stay in the smoke directory.
Explicitly requested three-vector keys also include S2's fitted `surface_q`/`surface_core` choices.
They retain their original names and are scored against the same GT centres. Default key discovery
remains `center*`; only explicitly requested extra point keys enter their own fusion histories.

`eval/track_maps.py` adapts S3 section-2a scene JSONs (the NPZ `track_ids` value is `track_index`,
not `mask_index`) and verifies camera timestamps and mask identity coverage. Its evaluation map uses fixed
same-class 2D IoU >=0.3, descending score, without reading 3D localization errors. S3 temporal results
explicitly disclose transfer of the oracle-mask traincal noise fit for the same key/model/scale.

`eval/head_oof.py` reads S10's `heads/<source>/<model>__<scale>/{cv.json,oof.npz,heads.pkl}` and writes
S8-owned `<run>+head` traincal inputs with `center_head` from scene-grouped out-of-fold predictions.
It checks official-train membership, deterministic scene folds, row identities, weight hash, shapes and
target-decoding positive control. The anchor's camera height is retained, matching S10 application.
In-sample head keys are removed before export. S10's full-precision OOF/CV artifacts and upstream revision
are hashed in `_oof_provenance.json`; val files must name the matching final head hash. No head training
is performed by S8. The noise fit uses OOF predictions for CV-selected settings; this is not nested CV.

`eval/s8_batches.py --project <P> --watch` processes S1, S2, S10 and S3 in that order as prerequisites
appear, with <=2 CPU subprocesses and >=600-second gate intervals. Every cohort uses new S8 namespaces,
the frozen S1 canonical lists, input-byte hashes, and a shared S8-owned GT cache. Finished results go to
`docs/results/s8/val/<batch-hash>/`, with full tables, summary JSON, error-versus-history figure and an
oracle BEV-track figure. `--smoke` is separate. The driver writes numbered hand-backs, commits only S8
results to `s/s8` on the NAS bare repo, and submits `MERGE_REQUEST`; it never pushes to GitHub.
Exact lifted input bytes are retained in `outputs/s8_inputs_<hash>/` before fitting or evaluation;
`_snapshot.json` records each file hash. Both fusion and single-frame scoring read that frozen copy.
S10 CV/OOF/head files and S3 scene-track files are also frozen in the S8 preparation record. An upstream
refresh during snapshotting aborts that cohort, rather than silently mixing measurements or head weights.

## 6. E4 input masking (S9)
Fine-tuned VGGT (`geometry/recon_vggt_ft.py`, stream S7) writes the same format to `recon/vggt_ft_metric/`
(depth in metres, so `native` applies) and `recon/vggt_ft_shape/` (VGGT units, needs a scale method).
The camera head's pose translations retain their own VGGT units: the metric depth multiplier is not applied
to poses. S7 monitors pose/depth scale consistency; metric-head localization is reported at native and LiDAR
scale, while pose error is reported through the existing scale-invariant pose protocol.

## 5. `s7_training/targets/<set>/<scene>.npz`: LiDAR targets for fine-tuning (training only)

Written by `training/make_targets.py`, one file per train scene; every keyframe with 7 earlier CAM_FRONT frames
is one clip. Points come from `nuscenes_io.lidar_in_camera` of the reference frame.

| key | shape | meaning |
|---|---|---|
| `clip_ids`, `ref_tokens` | (K,) str | `<scene>_CAM_FRONT_<keyframe index>`, reference camera sample_data token |
| `paths` | (K, 8) str | image files relative to the dataroot, oldest first, reference frame last |
| `offsets` | (K + 1,) int | points of clip i are `[offsets[i], offsets[i + 1])` |
| `uv`, `z`, `cls` | (N, 2), (N,), (N,) | original-resolution pixel, camera z-depth (m), 0 none / 1 car / 2 pedestrian / 3 other annotated box |
| `cam_to_global` | (K, 8, 4, 4) | camera-to-global pose of each frame at its own timestamp |

### S7 reproducibility records

Under `runs/s7/<variant>/`, `manifest.json` fixes the source revision and dirty state, command/configuration,
dependency versions, VGGT Python source hashes, numerical settings, official base-weight hash, per-scene target
hashes, scene/clip lists and exact image counts. `n_unique_images` counts distinct image paths;
`n_clip_frame_slots` counts repeated slots across overlapping clips. `updates.jsonl` has one record after each
completed optimizer update (attempt, step, epoch, batch size, frame count and timestamp), including replayed
updates. `exposure.json` counts only the retained checkpoint trajectory.
`metric_scale_calibration.json` separately records the train clips and image counts used for the initial metric
constant; exposure counts distinguish optimizer images from the union with those calibration contexts.
`attempts.jsonl` records process start,
exit code and measured elapsed seconds/GPU-hours. Unmatched start records are not estimated into exact totals.
`runs/s7/frozen/final.json` pins held-out-selected checkpoint hashes, the val list, centre parameters and scale
methods before any val metric is read. It also records the evaluation revision/dirty state, dependencies,
bootstrap seeds, original/resume training-manifest hashes and the shared zero-shot input gate.
The paper copy is `docs/results/s7/provenance.json`; `reporting_commands.json` contains completed stage
commands, filtered environment values and timings, plus the finalizer command whose outer CPU timing ends
after the report commit. `training_accounting.json` separates retained steps, replayed work, monotonic process
time and calendar duration; calendar duration is unavailable while the last recorded attempt lacks an end.
Val targets use the same NPZ schema in the separate `targets/val/`
directory and are never training inputs. These audit records do not alter the shared reconstruction/lifting
cache formats.

## S4. Published monocular detectors (`det3d`)

`lifted/det3d/<pgd|fcos3d>/native/<clip_id>.json` follows section 3. Both `center`
and `center_prior` are the predicted **box gravity centre**, with no class offset.
All ten nuScenes detection classes are retained after the model's own NMS and
default score threshold; no extra score cutoff is applied. `size` is
`[width,length,height]` in metres, and `yaw` is the heading about ego +z in radians.

Before S1's clip list is available, `s4_raw/<model>/<camera_sample_data_token>.json`
stores `camera` (CAM_FRONT for the project comparison), `boxes_camera_bottom`
(N x 9: x,y,z,length,height,width,yaw,vx,vz), `labels`
(integer indices into `classes`), `scores`, `K`, `T_ego_sensor`, camera timestamp,
image mapping, timing, memory and provenance. Camera coordinates are OpenCV
(x right, y down, z forward); the stored box origin is bottom centre. Conversion
subtracts half the height from camera y before applying `T_ego_sensor`. The raw
files are keyed by the camera's token, never the sample/LiDAR pose. Missing sensor
files produce no prediction file and must be retried, rather than scored empty.
