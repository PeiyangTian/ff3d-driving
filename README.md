# Evaluating Feed-Forward 3D Reconstruction as a LiDAR Replacement for Locating Objects in Driving Scenes

CS543 final project, Group 35  
Authors: Jun Tian (junt2) and Peiyang Tian (tian32)

We study whether image-based feed-forward 3D reconstruction is accurate enough to replace LiDAR
for a basic driving task: locating cars and pedestrians on the ground plane. On nuScenes we
compare released multi-frame reconstruction models, single-image metric depth models and trained
camera 3D detectors under one localization protocol. The multi-frame models fail on this task.
Frozen single-image metric depth from Metric3D v2, followed by a small learned lifting head and
a confidence head, does much better: on the front camera the complete pipeline is level with the
monocular detector PGD for cars and ahead of it for pedestrians. On all six cameras under the
official nuScenes protocol it falls behind PGD for cars, and it does not replace LiDAR. All
fitted parameters and selection decisions come from training scenes; validation scenes are used
for reporting only.

## Pipeline

Images → Grounding DINO boxes and SAM 2 masks → cached depth → metric scale →
3D lifting → learned center correction → confidence ranking → matching and scoring.
Oracle masks isolate localization accuracy; detector masks measure the complete pipeline.

## Headline results

Front camera of the nuScenes validation set: 2,887 frames from 150 scenes with 5,767 cars
(up to 50 m) and 2,143 pedestrians (up to 40 m). An object counts as located when the estimated
centre lies within 2 m of the annotated box centre in bird's-eye view. Brackets are 95%
intervals from 1,000 bootstrap draws over scenes.

**With oracle masks** (at most one estimate per object; objects located within 2 m, %):

| Method | Cars | Pedestrians |
|---|---|---|
| Metric3D v2 + lifting head | 81.1 [79.0, 83.1] | 80.0 [76.9, 83.4] |
| UniDepth V2 + lifting head | 76.0 [73.6, 78.3] | 74.8 [71.2, 78.5] |
| PGD, one output per object | 70.8 [67.8, 73.8] | 68.5 [64.5, 72.2] |
| Pi3, best released multi-frame model (scale fitted to LiDAR) | 65.1 [62.2, 67.9] | 64.5 [60.0, 68.8] |

**End to end, without oracle masks** (average precision at 2 m, %):

| Method | Cars | Pedestrians |
|---|---|---|
| Ours, Metric3D v2, heads fitted on 150 scenes | 71.3 [68.2, 74.2] | 63.2 [57.0, 68.6] |
| Ours, Metric3D v2, heads fitted on 700 scenes | 72.9 [69.7, 75.9] | 63.5 [57.7, 69.4] |
| PGD | 72.7 [69.5, 75.6] | 57.7 [51.9, 62.6] |
| FCOS3D | 68.2 [64.6, 71.3] | 54.2 [47.6, 60.1] |

PGD and FCOS3D are scored with the duplicate suppression of their standard nuScenes evaluation
applied to the front-camera outputs. The box threshold 0.15 of the 2D detector was selected on
training scenes.

**All six cameras, official nuScenes detection protocol** (6,019 validation samples; average
precision at 2 m, %):

| Method | Cars | Pedestrians |
|---|---|---|
| Ours, heads fitted on the front camera (150 scenes), no cross-camera merging | 55.8 | 56.4 |
| Ours, heads fitted on all six cameras (150 scenes), duplicates merged across cameras | 62.1 | 58.5 |
| FCOS3D | 65.1 | 54.4 |
| PGD | 70.3 | 56.9 |
| Sparse4Dv3 | 79.0 | 71.0 |

The protocol and the supporting comparisons are described in the report (`report/report.pdf`)
and in [docs](docs/PROTOCOL.md).

## Reproduce the headline numbers

Datasets, weights and caches are not bundled. Use the frozen cache layout in [the reproduction guide](docs/REPRODUCTION.md).

1. Install the environment:
   ```bash
   conda env create -f environment.yml
   conda activate ff3d
   ```
   This is enough for the unit tests (`python scripts/run_tests.py`). The cached replay below also needs the data locations:
   ```bash
   export ROOT=/path/to/experiment-assets
   export FF3D_PROJECT_ROOT="$ROOT"
   export FF3D_CODE_ROOT="$PWD"
   export FF3D_ROOT="$ROOT/root"
   export FF3D_DATAROOT="$ROOT/data/nuscenes"
   export FF3D_CAN_ROOT="$FF3D_DATAROOT"
   export FF3D_NUSC_VERSION=v1.0-trainval
   export FF3D_CLIPS="$ROOT/lists/val.json"
   export FF3D_SEED=543
   ```
2. Place the frozen detector-mask caches under the output directories described in the guide. For a basic mask-generation example (different settings from the headline experiment):
   ```bash
   python perception/export_masks.py gdino_sam2 "$FF3D_CLIPS"
   ```
3. Place the Metric3D v2 reference-depth caches under the corresponding `recon/metric3d_v2/` directories. Rebuild validation lifting/features from these caches:
   ```bash
   python scripts/reproduce_cached.py features
   ```
4. Apply the frozen joint lifting and confidence models, fitted only on training scenes:
   ```bash
   python scripts/reproduce_cached.py heads
   ```
5. Regenerate the current headline tables from the frozen aggregate records:
   ```bash
   python scripts/reproduce_cached.py tables
   ```

To fit models again, use the training drivers with the declared training scene lists;
do not select thresholds, checkpoints or parameters on validation scenes. The basic
`lift_head_train.py` / `lift_head_apply.py` CLI is documented in their usage strings.
Many scripts, mainly in `analysis/`, `viz/`, `setup/` and `training/`, were written for the directory
layout of our GPU server. Their default paths start with `/mnt/workspace/...`; set `FF3D_PROJECT_ROOT`
where a script reads it, and edit the path at the top of the script otherwise.

`setup/download_weights.sh` downloads and hash-checks the checkpoints of the first seven models
(VGGT, MASt3R, MonST3R, CUT3R, SAM 2.1, Grounding DINO and Depth Anything V2) from Hugging Face into
`$FF3D_ROOT/weights`. The unit tests do not need them.
The other models come from the sources listed in the next section.

## External models and data

| Asset | URL | License / terms |
|---|---|---|
| nuScenes data | https://www.nuscenes.org/nuscenes | Dataset agreement (linked) |
| KITTI object / raw / odometry | https://www.cvlibs.net/datasets/kitti/ | CC BY-NC-SA 3.0 |
| Grounding DINO code / adapter | https://github.com/IDEA-Research/GroundingDINO | Apache 2.0 |
| SAM 2.1 code / weights | https://github.com/facebookresearch/sam2 | Apache 2.0 core / checkpoints |
| Metric3D v2 code | https://github.com/YvanYin/Metric3D | BSD-2-Clause (code); release terms (weights) |
| UniDepth V2 code | https://github.com/lpiccinelli-eth/UniDepth | CC BY-NC 4.0 |
| Pi3 code | https://github.com/yyfz/Pi3 | Repository: BSD-style three-condition text |
| VGGT code | https://github.com/facebookresearch/vggt | VGGT License |
| CUT3R code / weights | https://github.com/CUT3R/CUT3R | CC BY-NC-SA 4.0 |
| MMDetection3D code / PGD / FCOS3D | https://github.com/open-mmlab/mmdetection3d | Apache 2.0 code |
| Sparse4D v3 | https://github.com/HorizonRobotics/Sparse4D/tree/v3.0 | unknown |

The complete version and license inventory is in [docs/EXTERNAL_ASSETS.md](docs/EXTERNAL_ASSETS.md).
Code licenses and checkpoint/data terms can differ. Missing license information is
reported as unknown rather than inferred.

## Repository layout and checks

| Directory | Contents |
|---|---|
| `datasets/` | Dataset readers, clip construction and timestamp/frame alignment. |
| `perception/` | Detection, segmentation and mask export. |
| `geometry/` | Depth adapters, scale recovery, lifting and fusion. |
| `training/` | Lifting/confidence heads and training/evaluation recipes. |
| `eval/`, `analysis/` | Matching, metrics, scene intervals and controlled comparisons. |
| `viz/` | Figures and video-rendering code. |
| `setup/` | External code/checkpoint setup and compatibility helpers. |
| `scripts/`, `tests/` | Reproduction helpers, source packaging and synthetic tests. |
| `docs/` | Interfaces, protocol, reproduction instructions and compact result records. `proposal.md`, `baseline_results.md` and `results/2026-11-30/` hold the proposal and the results of the progress report on nuScenes-mini; the numbers in the final report replace them. |
| `variants/` | Separate experiment implementations; see the table in variants/README.md. |
| `report/` | LaTeX source, bibliography, figures, tables and the accepted built report. |

```bash
python scripts/run_tests.py
python tests/test_lift.py  # small synthetic geometry smoke check; no data or GPU
bash scripts/make_submission_zip.sh
```

The optional Depth Anything 3 preprocessing check needs its external source package;
set `FF3D_DA3_SRC` to its `src` directory to include it. It is explicitly skipped when
that dependency is absent. No model weights or dataset are needed by the synthetic suite.
Run the code and the tests on Linux or macOS, or on Windows inside WSL: several drivers use `fcntl`
file locks, which Python does not provide on Windows. `nuscenes-devkit` must be installed.
The suite gives 48 passed and 1 skipped, both on Linux and on macOS arm64.

Report: report/report.pdf

Video: https://youtu.be/3jYsxEvauGY
