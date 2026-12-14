# Report

Build the included LaTeX source from this directory with `latexmk -pdf main.tex`. The supplied report.pdf is the accepted 20-page v6.7b version; generated numeric macros, tables, figures and bibliography are included. The front-camera detector comparison uses standard duplicate suppression (nms_front); the official six-camera comparison is separate.

Large per-frame outputs and dense prediction/PR arrays are external experiment caches. Compact aggregate records preserve all published metrics and intervals; original source identities remain recorded in data/manifest.json.
