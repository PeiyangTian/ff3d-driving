#!/usr/bin/env bash
# FF3D_SERVER=1: pinned archives including submodules; no CUDA compilation.
# The laptop git path is retained but was not revalidated during the server port.
set -euo pipefail
CODE="$(cd "$(dirname "$0")/.." && pwd)"
ROOT="${FF3D_ROOT:-$CODE}"
mkdir -p "$ROOT/repos"
if [[ ${FF3D_SERVER:-0} == 1 ]]; then
  source /mnt/workspace/users/tianjun/research/repro/env.sh
  if [[ -f "$RESEARCH/cs543/gates/s1_env_ready" && ${FF3D_FETCH_ONLY:-0} != 1 ]]; then
    echo 'The shared environment is frozen after G0; do not reinstall packages.' >&2
    exit 1
  fi
fi

fetch() { # owner/repo commit destination
  local repo=$1 sha=$2 dest=$3
  if [[ ${FF3D_SERVER:-0} != 1 ]]; then
    [[ -d "$dest" ]] || git clone --recursive "https://github.com/$repo.git" "$dest"
    git -C "$dest" checkout -q "$sha"
    git -C "$dest" submodule update -q --init --recursive
    return
  fi
  if [[ ! -f "$dest/.ff3d-revision" ]]; then
    gh_archive "$repo" "$sha" "$dest"
    printf '%s %s\n' "$repo" "$sha" > "$dest/.ff3d-revision"
  fi
  [[ $(cat "$dest/.ff3d-revision") == "$repo $sha" ]] || { echo "Source mismatch: $dest" >&2; return 1; }
  if [[ -f "$dest/.gitmodules" ]]; then
    local subpath subrepo subsha
    while read -r subpath subrepo subsha; do
      fetch "$subrepo" "$subsha" "$dest/$subpath"
    done < <(python - "$repo" "$sha" "$dest" <<'PY'
import configparser
import json
import sys
import urllib.request
repo, sha, dest = sys.argv[1:]
with urllib.request.urlopen(f"https://api.github.com/repos/{repo}/git/trees/{sha}?recursive=1", timeout=60) as r:
    links = {v['path']: v['sha'] for v in json.load(r)['tree'] if v['type'] == 'commit'}
cfg = configparser.ConfigParser()
cfg.read(f"{dest}/.gitmodules")
for section in cfg.sections():
    path, url = cfg[section]['path'], cfg[section]['url']
    subrepo = url.removeprefix('https://github.com/').removeprefix('git' + '@github.com:').removesuffix('.git')
    if subrepo.startswith('../'):
        subrepo = repo.rsplit('/', 1)[0] + '/' + subrepo[3:]
    if subrepo.count('/') != 1 or path not in links:
        raise ValueError((path, url, links))
    print(path, subrepo, links[path])
PY
    )
  fi
}

fetch facebookresearch/vggt a288dd0f14786c93483e45524328726ab7b1b4ce "$ROOT/repos/vggt" & p1=$!
fetch naver/mast3r f5209afc300cec36239a7ac992263f36847bbba0 "$ROOT/repos/mast3r" & p2=$!
fetch CUT3R/CUT3R 8bc15dc92a6d7fd92920b4ec81540d3dec7d3ecf "$ROOT/repos/CUT3R" & p3=$!
fetch Junyi42/monst3r 574cc77ad278bad582f470e5382624e01f8769a7 "$ROOT/repos/monst3r" & p4=$!
fetch facebookresearch/sam2 2b90b9f5ceec907a1c18123530e92e794ad901a4 "$ROOT/repos/sam2" & p5=$!
for pid in "$p1" "$p2" "$p3" "$p4" "$p5"; do wait "$pid"; done

if ! find "$ROOT/repos/CUT3R/src/croco/models/curope" -name '*.so' -print -quit | grep -q .; then
  if git -C "$ROOT/repos/CUT3R" apply --check "$CODE/setup/patches/cut3r_rope_negative_positions.patch" 2>/dev/null; then
    git -C "$ROOT/repos/CUT3R" apply "$CODE/setup/patches/cut3r_rope_negative_positions.patch"
  else
    git -C "$ROOT/repos/CUT3R" apply --reverse --check "$CODE/setup/patches/cut3r_rope_negative_positions.patch"
  fi
fi
# Run only before G0; no dependency resolution can replace the selected CUDA build.
[[ ${FF3D_FETCH_ONLY:-0} == 1 ]] && exit 0
SAM2_BUILD_CUDA=0 python -m pip install -e "$ROOT/repos/sam2" --no-deps --no-build-isolation
python -m pip install -e "$ROOT/repos/vggt" --no-deps --no-build-isolation
