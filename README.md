# Can Feed-Forward 3D Reconstruction Replace LiDAR for Locating Objects in Driving Scenes?

We lift 2D detections (Grounding DINO + SAM 2) into 3D with feed-forward reconstruction models
(VGGT, MASt3R, CUT3R, MonST3R) and score the 3D centers against nuScenes ground truth.
See [docs/proposal.md](docs/proposal.md).

## Layout

| folder | owner | contents |
|---|---|---|
| `datasets/` | teammate | nuScenes / SemanticKITTI loading, clip lists |
| `perception/` | teammate | Grounding DINO detection, SAM 2 masks and tracks |
| `geometry/` | Jun | reconstruction, scale recovery, lifting to 3D |
| `eval/` | teammate | GT matching, metrics, baselines |
| `setup/` | both | third-party repos, weights, patches |
| `tests/` | both | smoke tests |
| `docs/` | both | proposal, [interfaces](docs/interfaces.md) between the parts |

Not tracked (each machine has its own copy under the repo root, or under `$FF3D_ROOT`):
`data/`, `weights/`, `repos/`, `outputs/`.

## Setup

```bash
conda env create -f environment.yml && conda activate ff3d
zsh setup/clone_repos.sh        # model code at pinned commits
zsh setup/download_weights.sh   # ~18 GB
```

CUT3R's checkpoint is on Google Drive and is often over quota for scripted downloads. If
`download_weights.sh` fails on it, download
`https://drive.google.com/file/d/1Asz-ZB3FfpzZYwunhQvNPZEUA8XUNAYD/view` in a signed-in browser
and save it as `weights/cut3r_512_dpt_4_64.pth`.

Data: register at nuscenes.org and put `v1.0-mini` (3.9 GB) in `data/nuscenes/`. On the shared
server, keep one copy of the full datasets and point `FF3D_ROOT` at it.

## Check that everything runs

```bash
zsh tests/run_smoke_nuscenes.sh             # all six models on 8 CAM_FRONT frames
python perception/vis_detections.py data/clips/scene-0061_front
```

On an Apple M4 Max (MPS) each model takes 3-12 s for 8 frames. Run Python from outside `repos/`,
or the `sam2` repo folder shadows the `sam2` package.

## Notes

- `setup/patches/cut3r_rope_negative_positions.patch`: without CUDA, CUT3R uses a PyTorch RoPE
  that indexes a table and fails on its -1 pose-token positions. The patch offsets the table; the
  CUDA kernel computes the same values directly, so CUDA machines skip it.
- CUT3R's checkpoint stores omegaconf objects. `tests/smoke_test.py` allowlists those classes
  instead of loading with `weights_only=False`.
