# Report

Build the included LaTeX source from this directory with `latexmk -pdf main.tex`. The supplied report.pdf is the 20-page final version (v6.8); generated numeric macros, tables, figures and bibliography are included. The front-camera detector comparison uses standard duplicate suppression (nms_front); the official six-camera comparison is separate.

Large per-frame outputs and dense prediction/PR arrays are external experiment caches. Compact aggregate records preserve all published metrics and intervals; original source identities remain recorded in data/manifest.json.
