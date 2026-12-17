#!/usr/bin/env bash
# CPU-only producer dependency watcher; stop after freezing a traincal decision. No figures or GPU work.
set -u
P=/mnt/workspace/users/tianjun/research/cs543
RUN="$P/runs/s13"
source "$P/envs/activate_ff3d.sh"
ff3d_set traincal
export PYTHONPATH="$P/envs/ff3d/lib/python3.11/site-packages${PYTHONPATH:+:$PYTHONPATH}"
export FF3D_SEED=543 PYTHONHASHSEED=543
cd "$P/wt/s13"
S13_CHOICE="$FF3D_ROOT/outputs/s13_visuals/traincal_choice"
mkdir -p "$RUN/traincal_choice"
exec 9> "$RUN/traincal_choice.lock"
flock -n 9 || exit 0
S13_STOP=$(date -d '2026-12-17 12:00:00 +0800' +%s)
S13_LAST=""
while [ "$(date +%s)" -lt "$S13_STOP" ]; do
  if "$P/envs/s13/bin/python" viz/traincal_choice.py --out "$S13_CHOICE"; then
    if [ -f "$S13_CHOICE/PIPELINE_CHOICE.json" ]; then
      cp "$S13_CHOICE/PIPELINE_CHOICE.json" "$RUN/PIPELINE_CHOICE.json.tmp"
      mv "$RUN/PIPELINE_CHOICE.json.tmp" "$RUN/PIPELINE_CHOICE.json"
      printf '%s\n' "$RUN/PIPELINE_CHOICE.json" > "$RUN/TRAINCAL_CHOICE_READY"
      printf '%s Traincal-only pipeline c decision frozen; see PIPELINE_CHOICE.json. No val rows read; final rendering still needs visual review.\n' "$(date -Iseconds)" >> "$RUN/STATUS.md"
      exit 0
    fi
    cp "$S13_CHOICE/pending.json" "$RUN/traincal_choice/pending.json.tmp"
    mv "$RUN/traincal_choice/pending.json.tmp" "$RUN/traincal_choice/pending.json"
    S13_NOW=$(sha256sum "$S13_CHOICE/pending.json" | cut -d' ' -f1)
    if [ "$S13_NOW" != "$S13_LAST" ]; then
      printf '%s CPU traincal-choice watcher pending producer gates/caches; see traincal_choice/pending.json. No GPU share held.\n' "$(date -Iseconds)" >> "$RUN/STATUS.md"
      S13_LAST="$S13_NOW"
    fi
  else
    printf '%s Traincal-choice attempt failed; retained log evidence, retrying in 600 s; no val method choice made.\n' "$(date -Iseconds)" >> "$RUN/STATUS.md"
  fi
  sleep 600
done
printf '%s Traincal-choice watcher stopped at project cutoff without a decision.\n' "$(date -Iseconds)" >> "$RUN/STATUS.md"
