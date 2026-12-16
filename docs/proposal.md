Q5. Project title
Can Feed-Forward 3D Reconstruction Replace LiDAR for Locating Objects in Driving Scenes?

Q6. What the group wants to do
We will test whether feed-forward reconstruction models (VGGT, MASt3R, CUT3R, MonST3R) are accurate enough to locate cars and pedestrians in 3D without LiDAR, by lifting 2D detections into 3D and scoring them against nuScenes ground truth. Our minimum goal is a working pipeline and an analysis of how localization error changes with distance, occlusion, object motion, and weather. Our maximum goal is to fix the failures we find (masking moving objects, recovering scale without LiDAR, fusing estimates over tracks) and close part of the gap to a monocular 3D detector.

Q7. How you will do it
We take public code for each model, connect it to a 2D detector, and measure 3D object localization on driving sequences.
1.  Detect. Grounding DINO finds cars and pedestrians from text prompts in short clips of 2-16 frames. SAM 2 turns its boxes into instance masks and tracks each object through the clip.
2.  Reconstruct. Feed the same clip to each reconstruction model to get a point map and camera poses.
3.  Lift. For each detected object, take the points inside its mask, compute a robust 3D center (median after outlier rejection), and move it into the ego frame.
4.  Fix the scale. Most of these models are accurate only up to scale. We compare three ways to recover it: a scale fitted to LiDAR (an upper bound), a scale from the known camera height and a fitted ground plane, and a scale from a metric monocular depth model.
5.  Score. Match lifted centers to ground-truth 3D boxes. Report bird's-eye-view center error and recall at 0.5, 1, 2, and 4 m, the thresholds nuScenes uses for detection. These thresholds are our test of whether the output is usable. We also report depth error against LiDAR and pose error against the dataset's ego poses.

**Finding failures.** We break every error down by distance, occlusion, static versus moving objects, share of dynamic pixels, ego speed, and number of input frames. nuScenes marks night and rain scenes, so we compare those against clear daytime scenes. SemanticKITTI labels every LiDAR point as moving or static, so we can measure depth error on moving and static regions separately. We also collect the clips where the models disagree most and inspect them by hand.

**Fixing failures.** We mask moving objects with SAM 2 masks before reconstruction and measure how pose and static-scene accuracy change. We fuse per-object estimates over tracks. If time allows, we fine-tune one model on driving data with LoRA.

**Baselines.** Per-frame lifting with a metric monocular depth model, and a published monocular 3D detector.

**Related work.** E3D-Bench scores these models on reconstruction quality. DriveVGGT and ReconDrive propose new driving-specific models. We do neither: we ask whether existing models are good enough for a downstream driving task, and where they fall short.


Q8. What you will do
Jun's form. I own the geometry side: running the reconstruction models, scale recovery, lifting detections into 3D, the masking and track-fusion experiments, and the optional fine-tuning. My teammate owns perception and evaluation: Grounding DINO detection, SAM 2 segmentation and tracking, data loading, ground-truth matching, metrics, and baselines. We do the failure analysis and the report together.

Teammate's form. I own perception and evaluation: Grounding DINO detection, SAM 2 segmentation and tracking, data loading for nuScenes and SemanticKITTI, ground-truth matching, metrics, and the monocular baselines. My teammate owns the geometry side: the reconstruction models, scale recovery, lifting detections into 3D, and the masking, fusion, and fine-tuning experiments. We do the failure analysis and the report together.


Q9. What resources you will need
- Data: nuScenes as the main dataset (six cameras, LiDAR, 3D boxes with velocity, ego poses), and SemanticKITTI for dense geometry analysis (per-point moving and static labels). We start with nuScenes-mini and add more scenes as needed. We budget up to 400 GB of disk.
- Code and weights: public releases of VGGT, MASt3R, CUT3R, MonST3R, Grounding DINO, SAM 2, and a metric depth model.
- Compute: inference on short clips fits on one 24 GB GPU. Long clips and fine-tuning need 80 GB GPUs.

Q10. How you intend to get the resources
We already have everything. For compute we have one RTX 4090 and one RTX 5080 for development, plus a server with at least 8 H800 GPUs for large inference runs and fine-tuning. All datasets and model weights are free to download for academic use, and the server has enough disk for them. We do not need to collect or annotate any data.

Q11. What might go wrong
Scale recovery is the hardest part, and the minimum goal does not depend on it.
- Scale without LiDAR may be too noisy for meter-level localization. The LiDAR-fitted scale always works, so we can still separate shape error from scale error and report how far each LiDAR-free method falls short.
- Moving objects break the static-scene assumption, so moving cars may land at the wrong depth. We want to measure this, and masking gives us a direct test.
- LiDAR is sparse at long range, which makes ground truth unreliable beyond roughly 50 m. We will limit the evaluation range and rely on the 3D box annotations.
- Four codebases use different conventions for coordinates, intrinsics, and image resolution. If integration runs late, we drop to two models: VGGT and one that handles dynamic scenes.
- Fine-tuning may not help or may not finish. It belongs to the maximum goal only.
Minimum goal. It needs inference only: the lifting pipeline with LiDAR-fitted and ground-plane scale on nuScenes, at least two models, and the error breakdown. We plan to have it running by the Nov 30 progress report.
