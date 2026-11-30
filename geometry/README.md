# geometry/

Owner: Jun. Reconstruction (VGGT, MASt3R, CUT3R, MonST3R), coordinate alignment to the
reference ego frame, scale recovery (LiDAR fit, ground plane, metric mono depth), lifting masks
to 3D centers, and the masking / track-fusion / fine-tuning experiments.

Reads `clips.json` and `masks/`, writes `lifted/` (see `docs/interfaces.md`).
