"""Fine-tune VGGT's depth on nuScenes train with LiDAR supervision of the reference frame (S7, experiment E7).

Variants (--variant):
  ft_metric  L1 on log depth: the depth head learns metres. Its output is multiplied by a constant fitted on
             train images before training (median LiDAR / VGGT depth), so the first steps need not learn it.
  ft_shape   the same after removing each image's median log-ratio: only the shape of the depth map is learnt,
             the scale still comes from a scale source at test time.
Trainable (--trainable): lora_head (LoRA on the aggregator's attention + the whole depth head), head (depth head
only; the aggregator runs without gradients), full (aggregator + depth head; low learning rate).

Each step: draw n in [--min-frames, --max-frames], a batch of --frames-per-batch // n clips of the last n
frames, loss on the reference frame's LiDAR pixels. Every --eval-every steps the held-out train scenes (never
val) are scored and the checkpoint with the lowest held-out error is kept: raw AbsRel for ft_metric,
AbsRel after per-image median alignment for ft_shape.

Writes into --run-dir: progress.txt (one screen: step, ETA, last held-out metrics), train_log.jsonl, eval.jsonl,
heldout_scenes.txt, args.json; and into --ckpt-dir: last.pt (resumable), best.pt, step_<k>.pt (weights only).
Re-running the same command resumes from last.pt.
Usage: python training/train.py --variant ft_metric --targets <dir> --dataroot <nuscenes> --run-dir <dir>
       --ckpt-dir <dir> --steps 20000 [--split train --heldout 30 ...]"""
import argparse
import json
import math
import os
import random
import sys
import time

import numpy as np
import torch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit import exposure_record, manifest  # noqa: E402
from common import add_lora, depth_summary, log_depth_loss, reference_depth  # noqa: E402
from data import Clips, collate, epoch_batches, scene_files  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--variant", choices=("ft_metric", "ft_shape"), required=True)
ap.add_argument("--metric-loss", choices=("l1", "split"), default="l1",
                help="ft_metric: plain L1 on log depth, or the scale-invariant term + --scale-weight * |mean log-ratio|")
ap.add_argument("--scale-weight", type=float, default=1.0)
ap.add_argument("--trainable", choices=("lora_head", "head", "full"), default="lora_head")
ap.add_argument("--weights", required=True, help="folder with the official facebook/VGGT-1B config.json + model.safetensors")
ap.add_argument("--targets", required=True, help="folder of per-scene .npz from training/make_targets.py")
ap.add_argument("--dataroot", required=True)
ap.add_argument("--split", default="train", help="official split the training scenes come from")
ap.add_argument("--heldout", type=int, default=30, help="train scenes held out for model selection")
ap.add_argument("--heldout-every", type=int, default=2, help="every k-th keyframe of a held-out scene is scored")
ap.add_argument("--overfit", type=int, default=0, help="smoke test: train and score on the first N training clips")
ap.add_argument("--run-dir", required=True)
ap.add_argument("--ckpt-dir", required=True)
ap.add_argument("--steps", type=int, required=True)
ap.add_argument("--warmup", type=int, default=500)
ap.add_argument("--lr-head", type=float, default=2e-5)
ap.add_argument("--lr-lora", type=float, default=1e-4)
ap.add_argument("--lr-backbone", type=float, default=5e-6, help="--trainable full only")
ap.add_argument("--weight-decay", type=float, default=0.01)
ap.add_argument("--rank", type=int, default=16)
ap.add_argument("--frames-per-batch", type=int, default=32)
ap.add_argument("--min-frames", type=int, default=2)
ap.add_argument("--max-frames", type=int, default=8)
ap.add_argument("--no-augment", action="store_true")
ap.add_argument("--scale-images", type=int, default=300, help="train images used to fit the ft_metric constant")
ap.add_argument("--eval-every", type=int, default=1000)
ap.add_argument("--ckpt-every", type=int, default=250)
ap.add_argument("--log-every", type=int, default=20)
ap.add_argument("--workers", type=int, default=8)
ap.add_argument("--vram-gb", type=float, default=0, help="hard cap on this process's GPU memory (0: none)")
ap.add_argument("--seed", type=int, default=0)
args = ap.parse_args()

os.makedirs(args.run_dir, exist_ok=True)
os.makedirs(args.ckpt_dir, exist_ok=True)
dev = "cuda"
if args.vram_gb:
    torch.cuda.set_per_process_memory_fraction(args.vram_gb * 2**30 / torch.cuda.get_device_properties(0).total_memory)
torch.manual_seed(args.seed)
random.seed(args.seed)
np.random.seed(args.seed)
torch.backends.cuda.matmul.allow_tf32 = True
torch.backends.cudnn.allow_tf32 = True


def log(path, rec):
    with open(f"{args.run_dir}/{path}", "a") as fh:
        fh.write(json.dumps(rec) + "\n")


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%S%z")


# ---- data ------------------------------------------------------------------------------------------------------
from nuscenes.utils.splits import create_splits_scenes  # noqa: E402

split = sorted(create_splits_scenes()[args.split])
heldout = sorted(np.random.default_rng(543).choice(split, args.heldout, replace=False).tolist()) if args.heldout else []
train_scenes = [s for s in split if s not in heldout]
with open(f"{args.run_dir}/heldout_scenes.txt", "w") as fh:
    fh.write("\n".join(heldout) + "\n")
train_set = Clips(scene_files(args.targets, train_scenes), args.dataroot, max_clips=args.overfit or None,
                  augment=not args.no_augment and not args.overfit)
if args.overfit:  # score on the very clips it trains on, all 8 frames
    held_set = Clips(scene_files(args.targets, train_scenes), args.dataroot, max_clips=args.overfit)
else:
    held_set = Clips(scene_files(args.targets, heldout), args.dataroot, every=args.heldout_every)
n_train_scenes = len(set(train_set.scenes))
if not args.overfit and args.split == "train":
    missing = set(split) - set(train_set.scenes) - set(held_set.scenes)
    assert not missing, f"incomplete train targets: {len(missing)} missing scenes"
audit_manifest = manifest(args, train_set, held_set)
print(f"train: {len(train_set)} clips from {n_train_scenes} scenes, {train_set.n_points} LiDAR points; "
      f"held out: {len(held_set)} clips from {len(set(held_set.scenes))} scenes", flush=True)
with open(f"{args.run_dir}/args.json", "w") as fh:
    json.dump(dict(vars(args), n_train_clips=len(train_set), n_train_scenes=n_train_scenes,
                   n_heldout_clips=len(held_set), heldout_scenes=heldout), fh, indent=1)

# ---- model -----------------------------------------------------------------------------------------------------
from vggt.models.vggt import VGGT  # noqa: E402
from vggt.utils.pose_enc import pose_encoding_to_extri_intri  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "geometry"))
from lift import ego_motion_scale  # noqa: E402

model = VGGT.from_pretrained(args.weights)
# training touches the depth head only; the frozen camera head stays for the ego-motion scale check
model.point_head = model.track_head = None
model.requires_grad_(False)
groups, lora = [], None
head_params = list(model.depth_head.parameters())
groups.append(dict(params=head_params, lr=args.lr_head, weight_decay=args.weight_decay, name="head"))
if args.trainable == "lora_head":
    lora = dict(rank=args.rank, alpha=args.rank, targets=["qkv", "proj"])
    groups.append(dict(params=add_lora(model, args.rank, args.rank), lr=args.lr_lora, weight_decay=0.0, name="lora"))
elif args.trainable == "full":
    groups.append(dict(params=[p for n, p in model.aggregator.named_parameters() if "patch_embed" not in n],
                       lr=args.lr_backbone, weight_decay=args.weight_decay, name="aggregator"))
for g in groups:
    for p in g["params"]:
        p.requires_grad_(True)
model.to(dev)
trainable_names = [n for n, p in model.named_parameters() if p.requires_grad]
backbone_frozen = args.trainable == "head"
print("trainable parameters:", {g["name"]: sum(p.numel() for p in g["params"]) for g in groups}, flush=True)


def set_mode(train):
    model.train(train)
    # the patch embedding (DINOv2) is frozen in every variant; keep it deterministic
    model.aggregator.patch_embed.eval()
    if backbone_frozen:  # no gradients through the aggregator: run it in eval mode (no checkpointing)
        model.aggregator.eval()


def predict(images, grad, with_pose=False):
    """Reference-frame depth in metres (ft_metric) or VGGT units (ft_shape), (B, h, w), float32; with_pose
    also the predicted camera-to-world poses (B, S, 4, 4) of all frames (model units, world = frame 0)."""
    with torch.autocast("cuda", dtype=torch.bfloat16):
        if backbone_frozen or not grad:
            with torch.no_grad():
                tokens, start = model.aggregator(images)
            pose = None
            with torch.autocast("cuda", enabled=False):
                if with_pose:
                    pose_enc = model.camera_head(tokens)[-1]
                    extr = pose_encoding_to_extri_intri(pose_enc.float(), images.shape[-2:])[0]
                    w2c = torch.eye(4, device=extr.device).repeat(*extr.shape[:2], 1, 1)
                    w2c[..., :3, :] = extr
                    pose = torch.linalg.inv(w2c.double())
                tokens = [t[:, :1] if t is not None else None for t in tokens]
                with torch.set_grad_enabled(grad):
                    depth = model.depth_head(tokens, images=images[:, :1], patch_start_idx=start)[0][:, 0, :, :, 0]
        else:
            depth = reference_depth(model, images)
    depth = depth.float() * depth_scale
    return (depth, pose) if with_pose else depth


def loader(dataset, batches, workers):
    return torch.utils.data.DataLoader(dataset, batch_sampler=batches, collate_fn=collate, num_workers=workers,
                                       pin_memory=True, persistent_workers=False, prefetch_factor=4 if workers else None)


@torch.no_grad()
def evaluate(dataset):
    set_mode(False)
    preds, gts, cls, ego = [], [], [], []
    for b in loader(dataset, [[i] for i in range(len(dataset))], args.workers):
        d, pose = predict(b["images"].to(dev, non_blocking=True), grad=False, with_pose=True)
        p = d[0].flatten()[b["idx"][0].to(dev)].cpu().numpy()
        preds.append(p)
        gts.append(b["z"][0].numpy())
        cls.append(b["cls"][0].numpy())
        # the ego-motion scale (geometry/lift.py) assumes depth and predicted poses share units; a fine-tuned
        # depth head may drift away from the frozen camera head. Compare it with the LiDAR scale of the clip,
        # both in the head's own units (before depth_scale), so 1 means the two agree.
        s, _ = ego_motion_scale(pose[0].cpu().numpy(), b["poses"][0].numpy(), 0)
        ego.append(np.nan if s is None else s / (float(np.median(gts[-1] / p)) * depth_scale))
    out = {f"raw/{k}": v for k, v in depth_summary(preds, gts, cls, align=False).items()}
    out.update({f"aligned/{k}": v for k, v in depth_summary(preds, gts, cls, align=True).items()})
    out["median_scale_to_lidar"] = float(np.median([np.median(g / p) for p, g in zip(preds, gts)]))
    ego = np.array(ego)
    ok = np.isfinite(ego)
    out.update(ego_over_lidar_median=float(np.median(ego[ok])) if ok.any() else float("nan"),
               ego_over_lidar_within10=float(np.mean(np.abs(ego[ok] - 1) < 0.1)) if ok.any() else float("nan"),
               ego_clips=int(ok.sum()))
    return out


# ---- the ft_metric constant ------------------------------------------------------------------------------------
depth_scale = 1.0
calibration_paths, calibration_record = set(), None
scale_file = f"{args.run_dir}/depth_scale.json"
if args.variant == "ft_metric":
    pick = np.random.default_rng(1).permutation(len(train_set))[:args.scale_images]
    calibration_paths = {p for i in pick for p in train_set.paths[i]}
    calibration_record = dict(seed=1, n_reference_images=len(pick), n_clip_frame_slots=8 * len(pick),
                              n_unique_images=len(calibration_paths), clip_ids=[train_set.clip_ids[i] for i in pick])
    with open(f"{args.run_dir}/metric_scale_calibration.json", "w") as fh:
        json.dump(calibration_record, fh, indent=1)
    if os.path.exists(scale_file):
        with open(scale_file) as fh:
            depth_scale = json.load(fh)["depth_scale"]
    else:
        # zero-shot VGGT on the first --scale-images clips of a fixed shuffle of the training clips, all 8 frames
        sub = torch.utils.data.Subset(Clips(scene_files(args.targets, train_scenes), args.dataroot,
                                            max_clips=args.overfit or None), pick.tolist())
        set_mode(False)
        ratios = []
        with torch.no_grad():
            for b in loader(sub, [[i] for i in range(len(sub))], args.workers):
                d = predict(b["images"].to(dev), grad=False)[0].flatten()[b["idx"][0].to(dev)].cpu().numpy()
                ratios.append(float(np.median(b["z"][0].numpy() / d)))
        depth_scale = float(np.median(ratios))
        with open(scale_file, "w") as fh:
            json.dump(dict(depth_scale=depth_scale, n_images=len(ratios),
                           per_image_iqr=[float(v) for v in np.percentile(ratios, [25, 75])]), fh)
    print(f"ft_metric depth constant: {depth_scale:.4f} m per VGGT unit", flush=True)

# ---- optimiser, schedule, resume -------------------------------------------------------------------------------
opt = torch.optim.AdamW([{k: v for k, v in g.items() if k != "name"} for g in groups], betas=(0.9, 0.999))


def lr_factor(step):
    if step < args.warmup:
        return (step + 1) / args.warmup
    t = (step - args.warmup) / max(1, args.steps - args.warmup)
    return 0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * min(t, 1.0)))  # cosine down to 10%


sched = torch.optim.lr_scheduler.LambdaLR(opt, lr_factor)
step, epoch, batch_in_epoch, best = 0, 0, 0, dict(value=float("inf"), step=None)
seen_max_frames = np.zeros(len(train_set), np.uint8)
clip_presentations, image_presentations = 0, 0
attempt = str(time.time_ns())
select_key = "raw/all/abs_rel" if args.variant == "ft_metric" else "aligned/all/abs_rel"
scale_invariant = args.variant == "ft_shape" or args.metric_loss == "split"
scale_weight = args.scale_weight if args.variant == "ft_metric" and args.metric_loss == "split" else 0.0


def weights_state():
    named = dict(model.named_parameters())
    return dict(trainable={n: named[n].detach().cpu() for n in trainable_names}, lora=lora, depth_scale=depth_scale,
                variant=args.variant, trainable_kind=args.trainable, step=step, base_weights=args.weights,
                args=vars(args))


def save(path, full):
    state = weights_state()
    if full:
        state.update(opt=opt.state_dict(), sched=sched.state_dict(), epoch=epoch, batch_in_epoch=batch_in_epoch,
                     best=best, torch_rng=torch.get_rng_state(), cuda_rng=torch.cuda.get_rng_state(),
                     np_rng=np.random.get_state(), py_rng=random.getstate(),
                     seen_max_frames=seen_max_frames, clip_presentations=clip_presentations,
                     image_presentations=image_presentations)
    torch.save(state, path + ".tmp")
    os.replace(path + ".tmp", path)


last = f"{args.ckpt_dir}/last.pt"
if os.path.exists(last):
    s = torch.load(last, map_location="cpu", weights_only=False)
    named = dict(model.named_parameters())
    with torch.no_grad():
        for n, v in s["trainable"].items():
            named[n].copy_(v)
    opt.load_state_dict(s["opt"])
    sched.load_state_dict(s["sched"])
    step, epoch, batch_in_epoch, best = s["step"], s["epoch"], s["batch_in_epoch"], s["best"]
    seen_max_frames = s.get("seen_max_frames", seen_max_frames)
    clip_presentations = s.get("clip_presentations", 0)
    image_presentations = s.get("image_presentations", 0)
    torch.set_rng_state(s["torch_rng"])
    torch.cuda.set_rng_state(s["cuda_rng"])
    np.random.set_state(s["np_rng"])
    random.setstate(s["py_rng"])
    print(f"resumed from {last} at step {step} (epoch {epoch}, batch {batch_in_epoch})", flush=True)
    log("train_log.jsonl", dict(event="resume", step=step, time=now()))


def write_progress(extra):
    last_eval = None
    if os.path.exists(f"{args.run_dir}/eval.jsonl"):
        with open(f"{args.run_dir}/eval.jsonl") as fh:
            lines = fh.read().strip().splitlines()
        last_eval = json.loads(lines[-1]) if lines else None
    txt = [f"updated {now()}  variant={args.variant} trainable={args.trainable}", extra,
           f"best held-out {select_key} = {best['value']:.4f} at step {best['step']}"]
    if last_eval:
        m = last_eval["metrics"]
        txt.append(f"last held-out eval (step {last_eval['step']}, {last_eval['n_clips']} clips):")
        for mode in ("raw", "aligned"):
            txt.append(f"  {mode:8s} AbsRel all {m[f'{mode}/all/abs_rel']:.4f}  car {m[f'{mode}/car/abs_rel']:.4f}  "
                       f"ped {m[f'{mode}/pedestrian/abs_rel']:.4f} | d<1.25 all {m[f'{mode}/all/delta1']:.3f}  "
                       f"car {m[f'{mode}/car/delta1']:.3f}  ped {m[f'{mode}/pedestrian/delta1']:.3f}")
            txt.append(f"  {mode:8s} pred/LiDAR by range " + "  ".join(
                f"{k.split('ratio_')[1]}:{v:.3f}" for k, v in m.items() if k.startswith(f"{mode}/all/ratio_")))
        txt.append(f"  ego-motion scale / LiDAR scale: median {m['ego_over_lidar_median']:.3f}, within 10% "
                   f"{m['ego_over_lidar_within10']:.2f} ({m['ego_clips']} clips); LiDAR / pred median "
                   f"{m['median_scale_to_lidar']:.3f}")
    with open(f"{args.run_dir}/progress.txt.tmp", "w") as fh:
        fh.write("\n".join(txt) + "\n")
    os.replace(f"{args.run_dir}/progress.txt.tmp", f"{args.run_dir}/progress.txt")


def run_eval():
    global best
    t0 = time.time()
    m = evaluate(held_set)
    rec = dict(step=step, time=now(), seconds=time.time() - t0, n_clips=len(held_set), metrics=m)
    log("eval.jsonl", rec)
    save(f"{args.ckpt_dir}/step_{step:06d}.pt", full=False)
    if m[select_key] < best["value"]:
        best = dict(value=m[select_key], step=step)
        save(f"{args.ckpt_dir}/best.pt", full=False)
    print(f"[eval step {step}] {select_key}={m[select_key]:.4f} raw={m['raw/all/abs_rel']:.4f} "
          f"aligned={m['aligned/all/abs_rel']:.4f} car={m['aligned/car/abs_rel']:.4f} "
          f"ped={m['aligned/pedestrian/abs_rel']:.4f} ({time.time() - t0:.0f} s)", flush=True)


# ---- training loop ---------------------------------------------------------------------------------------------
if step == 0 and not os.path.exists(f"{args.ckpt_dir}/step_000000.pt"):
    run_eval()  # zero-shot (ft_metric: with the constant) on the held-out scenes
    save(last, full=True)
    write_progress("step 0 (zero-shot)")

step_times, loss_ema, t_start = [], None, time.time()
while step < args.steps:
    batches = epoch_batches(len(train_set), epoch, args.seed, args.frames_per_batch, args.min_frames,
                            args.max_frames)[batch_in_epoch:]
    set_mode(True)
    for b in loader(train_set, batches, args.workers):
        t0 = time.time()
        depth = predict(b["images"].to(dev, non_blocking=True), grad=True).flatten(1)
        losses = [log_depth_loss(depth[i][b["idx"][i].to(dev)], b["z"][i].to(dev), scale_invariant,
                                 scale_weight)
                  for i in range(len(depth))]
        loss = torch.stack(losses).mean()
        opt.zero_grad(set_to_none=True)
        if not torch.isfinite(loss):
            raise FloatingPointError(f"nonfinite loss before optimizer update {step + 1}")
        loss.backward()
        gnorm = torch.nn.utils.clip_grad_norm_([p for g in groups for p in g["params"]], 1.0)
        if not torch.isfinite(gnorm):
            raise FloatingPointError(f"nonfinite gradient before optimizer update {step + 1}")
        opt.step()
        sched.step()
        step, batch_in_epoch = step + 1, batch_in_epoch + 1
        batch_size, n_frames = b["images"].shape[:2]
        clip_presentations += batch_size
        image_presentations += batch_size * n_frames
        seen_max_frames[b["item"]] = np.maximum(seen_max_frames[b["item"]], n_frames)
        log("updates.jsonl", dict(attempt=attempt, step=step, epoch=epoch, time=now(),
                                   batch=batch_size, n_frames=n_frames))
        loss_ema = loss.item() if loss_ema is None else 0.98 * loss_ema + 0.02 * loss.item()
        step_times.append(time.time() - t0)
        if step % args.log_every == 0:
            sec = float(np.mean(step_times[-100:]))
            wall = (time.time() - t_start) / len(step_times)
            log("train_log.jsonl", dict(step=step, epoch=epoch, loss=loss.item(), loss_ema=loss_ema,
                                        grad_norm=float(gnorm), lr=[g["lr"] for g in opt.param_groups],
                                        n_frames=b["images"].shape[1], batch=b["images"].shape[0],
                                        sec_per_step=sec, wall_per_step=wall, time=now(),
                                        max_mem_gb=torch.cuda.max_memory_allocated() / 2**30))
            eta_h = (args.steps - step) * wall / 3600
            write_progress(f"step {step}/{args.steps}  epoch {epoch} ({batch_in_epoch} batches in)  "
                           f"loss_ema {loss_ema:.4f}  {wall:.2f} s/step wall  ETA {eta_h:.1f} h  "
                           f"peak {torch.cuda.max_memory_allocated() / 2**30:.1f} GB")
        if step % args.ckpt_every == 0 or step == args.steps:
            save(last, full=True)
        if step % args.eval_every == 0 or step == args.steps:
            run_eval()
            # Preserve the new selection state too; otherwise a crash immediately after monitoring could
            # resume an older `best` value and replace the selected checkpoint with a worse later one.
            save(last, full=True)
            set_mode(True)
        if step >= args.steps:
            break
    else:
        epoch, batch_in_epoch = epoch + 1, 0
save(last, full=True)
with open(f"{args.run_dir}/exposure.json", "w") as fh:
    json.dump(dict(steps=step, best=best, train=audit_manifest["train"], heldout=audit_manifest["heldout"],
                   metric_scale_calibration=calibration_record,
                   **exposure_record(train_set, seen_max_frames, clip_presentations, image_presentations,
                                     calibration_paths)), fh, indent=1)
write_progress(f"DONE step {step}/{args.steps} at {now()}")
print("done", flush=True)
