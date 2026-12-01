# eval/

Owner: teammate. Ground-truth matching against nuScenes 3D boxes, BEV center error and recall at
0.5 / 1 / 2 / 4 m, depth error against LiDAR, pose error against ego poses, error breakdowns, the
monocular baselines, and the SemanticKITTI moving-vs-static depth analysis.

Reads `lifted/` and `recon/` (see `docs/interfaces.md`). First version written on the geometry side on
2026-11-30 so that the pipeline could be scored end to end; results in `docs/baseline_results.md`.

| file | what it does |
|---|---|
| `gt_filter.py` | which annotated objects are scored, and which only excuse a detection |
| `metrics.py` | matching, AP, radial / lateral split, cluster bootstrap, depth errors, pose errors, Umeyama. No dataset access, covered by `tests/test_eval.py` |
| `localization.py` | recall and BEV error per class with bootstrap intervals, paired differences between runs, precision and AP for detector masks, breakdowns by range, visibility, object motion, ego speed, moving-object share, time of day |
| `depth.py` | scaled depth against LiDAR by range, on background and on objects, and per scene |
| `pose.py` | relative rotation and translation direction, AUC, ATE, and the scale implied by the baselines |
| `summary_table.py` | model x scale table of recall at 2 m with intervals, as Markdown or LaTeX rows |
| `plot_summary.py` | recall, depth and scale-comparison figures from the outputs above |

```bash
python eval/localization.py oracle_gt lidar_oracle/native vggt/lidar cut3r/native   # also gdino_sam2
python eval/localization.py oracle_gt vggt/lidar vggt/ego_motion --common --pairs scale   # same clips, scale vs scale
python eval/depth.py oracle_gt vggt/lidar cut3r/native
python eval/pose.py vggt cut3r
python eval/plot_summary.py
python tests/test_eval.py
```

Outputs go to `outputs/eval/`. Scoring follows the nuScenes detection benchmark (center distance in
the ground plane, greedy matching by descending score, class range limits, ground truth without a LiDAR
or radar return dropped), with two additions that `localization.py` documents: only objects whose box
center is inside the image are scored, and a detection on an annotated but unscored object of a
compatible class is ignored instead of counted as a false positive.

Not done yet: the monocular 3D detector baseline (the metric depth baseline is scored like any other
model, as `dav2_metric`), SemanticKITTI,
bootstrap over scenes (the option exists, mini has too few scenes), night and rain on more than one scene.
