# S13 qualitative tools

These tools consume standard masks, reconstruction caches, lifted JSON and localization CSVs. They do
not run inference, tune models, change source caches, or upload media. Start with the frozen environment:

```bash
source $ROOT/cs543/envs/activate_ff3d.sh
ff3d_set mini
# S13 adds only these two packages in its private NAS venv (never install in ff3d):
# imageio-ffmpeg==0.6.0, PyMuPDF==1.26.7; see requirements.txt.
export PYTHONPATH=$ROOT/cs543/envs/ff3d/lib/python3.11/site-packages${PYTHONPATH:+:$PYTHONPATH}
PY=$ROOT/cs543/envs/s13/bin/python
V=$FF3D_ROOT/outputs/s13_visuals
$PY viz/stages.py mini scene-0061_CAM_FRONT_004 --smoke --out "$V/stages/example" \
  --method 'lidar_oracle/native:center=LiDAR surface' \
  --method 'vggt/lidar:center=VGGT surface' --method 'vggt/lidar:center_prior=VGGT prior'
$PY viz/gallery.py mini --smoke --out "$V/gallery" \
  --rows "$FF3D_ROOT/outputs/eval/oracle_gt/rows/g0_regression/vggt_lidar__center_prior.csv" \
  --method 'vggt/lidar:center_prior=VGGT prior'
$PY viz/check_coordinates.py mini scene-0061_CAM_FRONT_004 --smoke --out "$V/coordinates"
$PY viz/video.py mini_tracks scene-0061 --smoke --require-complete --out "$V/scene-0061.mp4" \
  --method 'vggt/lidar:center_prior=Single frame' --method 'vggt/lidar+kf:center_prior=S8 causal KF'
$PY viz/test_geometry.py
```

Set `FF3D_CLIPS` to use a declared list other than the set's `clips.json`. `mini` means the legacy
`outputs/` cache root; every other set maps to `outputs/<set>`. Call `ff3d_set val` before rendering val
to choose trainval metadata and data. For custom mini sets keep `ff3d_set mini` and pass the custom set
as the positional argument. A method is `[set@]model/scale:key[=display label]`. This supports S2 fitted
keys, S8 fused runs, S10 `+head` runs, and comparisons across output sets. A missing file, null scale,
missing key or nonfinite centre is recorded and omitted; it is never replaced by another key. Maximum
five methods per figure, to keep the legend readable. `--depth-method` explicitly chooses the depth
panel's run; otherwise the first method with a reconstruction folder supplies it. Stored range correction
curves are applied after scaling with the same function as lifting. Resizing is nearest neighbour, matching
the standard lifting/evaluation pixel mapping. Depth is camera z, not range; video labels are ego BEV range.

Stage/gallery PDFs are exactly 6.5 inches wide. Fonts are at least 7 pt. Photo/depth/error image payloads
are embedded as JPEG quality 90; boxes, axes, labels and prediction connections remain vector primitives.
All depth panels share `--depth-range` (default 2–60 m); error panels share symmetric `--log-limit`
(default ln(2)). BEV horizontal coordinate is `-y`, vertical is `x`: forward is up and left is left.
LiDAR above ego z=0.3 m is drawn in light grey. GT car/pedestrian outlines use blue/orange. Method markers
and thin prediction-to-GT lines use the legend colours. Oracle masks associate through annotation tokens.
Detector masks associate by score-greedy class-compatible 2D mask-box IoU >=0.3, independent of 3D errors;
unassociated predictions have no connecting line. This association is for display, not a new evaluation.

`gallery.py` samples uniformly over clips within each exclusive day/night/rain condition with NumPy seed
543. It chooses worst objects in each declared category, including missed predictions, and the best finite
object over 30 m; ties use clip and annotation token. It explicitly records unavailable categories, repeats
and source row errors. Border contact is a projected-GT-box proxy for truncation, visibility 1/2 is the
panorama-level nuScenes occlusion proxy, motion is GT speed >0.5 m/s, and a pedestrian group means another
scored pedestrian within 3 m. Thresholds are declared for visualization and never fitted to val. Numerical
example selection on val is descriptive only, not grounds for changing methods or constants. The JSON
records source CSV SHA256, selection rules, seed, IDs, errors, software revision/dirty state, versions,
commands, input file hashes and rendering metrics. Sidecars are S13 figure manifests, not new interstage
pipeline formats. Figures should be captioned with the exact depth scale and mask source; LiDAR-fit depth
and oracle masks are diagnostic, not LiDAR-free deployment.

The video includes every scene keyframe. Initial frames absent from the standard causal clip list are shown
with an explicit unavailable message. `--require-complete` rejects missing inputs for every listed clip;
it also rejects unlisted interior keyframes when an eight-frame causal context exists, so the sparse val
list cannot silently pass as a dense video.
build genuinely missing reconstructions/masks into your own set with the standard scripts before final
rendering. Trails use stable S8 `track`/instance IDs or oracle instance tokens, never per-clip integer IDs.
Past points go through global coordinates into the current camera-timestamp ego frame. No future point
enters a trail. The preview PNGs are title, first, middle and last frames; JSON lists every keyframe and
availability status. H.264 yuv420p, 1280x720, no audio, two-second title, under 25 MB. Final three val scenes
and methods are supplied by the planner; a permissible scene rule is median per-scene object error within
each condition (ties by scene name), fixed before image inspection.

The coordinate audit is mandatory: it projects GT centres onto their own masks and counts projected LiDAR
points inside oriented GT BEV footprints. It also independently tests camera/ego pixel roundtrips and GT
centre transforms. SAM masks may exclude an occluded object's box centre, and some boxes have no visible
LiDAR returns. Record those failures without changing masks or selecting replacements by eye. A green
diagnostic point is inside its own mask/GT footprint; red is outside the mask. Tests in `test_geometry.py`
are synthetic positive controls and must not be reported as dataset accuracy results.

Outputs are skipped when their sidecar exists unless `--overwrite` is explicit. Use a new destination for
new configurations. The video is delivered for the user to upload later; these tools never upload it.

Planner answer 1 fixes the fitted key combination `car>center_extent,pedestrian>center_q`. Use it in
the method selector, for example `'s2_val@vggt/mono_depth_focal:car>center_extent,pedestrian>center_q=Training-free'`.
This resolves each object's own class and never substitutes a different key. Unavailable method slots
are numbered explicitly in the BEV and legend. Stage images also display projected-GT-centre mask
containment counts; occluded/truncated objects may have centres outside their visible SAM silhouette.
`--title-note` adds visible scale-tier/partial-coverage information to a preview.

`planner_preview.py val --out /own/preview` reads S2's traincal scale choice, and optionally
`--pipeline-choice /own/traincal_decision.json` (`selection_set="traincal"`, `selected={model,scale}`,
plus `traincal_evidence`). It refuses non-LiDAR-free choices and models outside the planner's fixed
candidate list. It renders slots a-d plus a separate LiDAR surface/depth diagnostic; missing fitted
methods remain visibly unavailable. The clip rule is the lexicographically first cache-ready clip
with at least one scored GT, without inspecting error ranks. This is an availability preview, not
the final median-selected gallery/video. Final method c is still chosen solely from traincal car R@2
once all candidate tables exist, and its decision evidence must be retained before any val ranking.
Use `verify_outputs.py /own/preview --figures-only` to check typography and PDF/PNG consistency while
keeping that validation separate from package-wide coordinate/video certification.

`traincal_choice.py --out "$FF3D_ROOT/outputs/s13_visuals/traincal_choice"` implements planner method c without inspecting val. It waits
for a complete S1 traincal gate and an S2 fitted gate naming all four fixed candidates, validates the
official-train 150-scene list, and compares complete fitted LiDAR-free runs using the existing
localization scorer. Scale tiers use S2's current producer helper (identity retained and rechecked),
with native metric scale restricted to UniDepth V2. Cars use `center_extent`; candidate ties use model then scale. It records car
R@2, n/clips/scenes and scene-bootstrap intervals, checks a GT positive control, and freezes
`PIPELINE_CHOICE.json`. Missing producers yield `pending.json`, never a partial final choice. The
chosen class-composite traincal CSV uses `center_extent` for cars and `center_q` for pedestrians.
The background `watch_traincal.sh` only runs this CPU selection stage, stops after the frozen decision
or project cutoff, and never starts inference or creates unreviewed figures. Its live state is in
`$P/runs/s13/traincal_choice/`; scientific row/control outputs stay under
`$FF3D_ROOT/outputs/s13_visuals/traincal_choice/`, and the final decision is copied to
`$P/runs/s13/PIPELINE_CHOICE.json`.
Use the private S13 environment for `test_traincal_choice.py`. Scientific execution remains pending
until complete traincal caches exist; synthetic/pending controls are separate from those results.

`S13_VIS_OUT=/new/own/destination bash viz/run_mini.sh` reproduces the handback from existing caches.
`$PY viz/verify_outputs.py /new/own/destination` checks every PDF's 6.5-inch width, minimum 7 pt type,
JPEG payloads and vector drawings, verifies missing-key/file handling and coordinate roundtrips, and
decodes every video frame. Inspect the PNGs, PDF review previews and encoded-video contact sheet before
handing them back. `check_coordinates.py --audit-all` records the entire declared list in JSON while
plotting only the requested diagnostic clips. Mask-containment and LiDAR-coverage counts are audits,
not localization performance estimates; confidence intervals do not apply to these deterministic checks.

`scene_plan.py` prepares the three condition videos without starting inference. Supply `--rows` to
select the lower-median-error scene in each exclusive condition, or `--scenes` for metadata-only input
preflight. Missed objects count as infinite error in each scene's median; scene-name ties are fixed.
Use `--scale-tier 'LiDAR'|'odometry upper bound'|'LiDAR-free'` explicitly. For val, coverage is checked
against the official 150-scene, every-second-keyframe list derived from metadata. Partial ranking rows
are rejected unless `--allow-partial` explicitly marks provisional selection. `--expected-clips` can
name a fixed traincal list. Mini selections are smoke only. The JSON records clip/scene/object counts,
the entire ranking, unavailable conditions and every keyframe's sensor/mask/reconstruction/key status.
Mask headers are checked without decompressing the full T×K×H×W tensor. Dense and missing-stage clip
lists use the standard clip interface; run the standard stages into a new S13-owned output set after
the final methods/scenes are fixed. It never copies source caches or submits GPU work.
Source clip lists and ranking CSVs are snapshotted before the audit, so concurrent S1 availability
updates cannot change the declared population halfway through. Pass `--scored-clips` with the exact
evaluation list to include zero-object clips in coverage. Any declared evaluated clip without CSV
rows is checked against scored GT and must have zero scored objects; otherwise the tool rejects it.

```bash
$PY viz/scene_plan.py mini_tracks --rows "$FF3D_ROOT/outputs/eval/oracle_gt/rows/g0_regression/vggt_lidar__center_prior.csv" \
  --scored-clips "$FF3D_ROOT/outputs/clips.json" \
  --allow-partial --smoke --scale-tier LiDAR --method 'vggt/lidar:center_prior=VGGT prior' \
  --method 'vggt/lidar+kf:center_prior=S8 causal KF' --out "$V/scene_plan_mini"
$PY viz/test_scene_plan.py
```
