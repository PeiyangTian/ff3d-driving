"""Load each model and run it on a few frames. Usage: python smoke_test.py <model> <img_dir> [n_frames]"""
import glob, os, sys, time
import torch

ROOT = os.environ.get("FF3D_ROOT", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W = f"{ROOT}/weights"
model_name, img_dir = sys.argv[1], sys.argv[2]
n = int(sys.argv[3]) if len(sys.argv) > 3 else 4
imgs = sorted(glob.glob(f"{img_dir}/*.jpg") + glob.glob(f"{img_dir}/*.png"))[:n]
dev = os.environ.get("DEVICE") or ("mps" if torch.backends.mps.is_available() else "cpu")
t0 = time.time()


def report(**shapes):
    print(f"[{model_name}] {len(imgs)} frames on {dev}, {time.time() - t0:.1f}s:",
          {k: tuple(v.shape) for k, v in shapes.items()})


if model_name == "vggt":
    from vggt.models.vggt import VGGT
    from vggt.utils.load_fn import load_and_preprocess_images
    m = VGGT.from_pretrained("facebook/VGGT-1B").to(dev).eval()
    with torch.no_grad():
        p = m(load_and_preprocess_images(imgs).to(dev))
    report(world_points=p["world_points"], depth=p["depth"], pose_enc=p["pose_enc"])

elif model_name in ("mast3r", "monst3r"):
    sys.path.insert(0, f"{ROOT}/repos/{model_name}")
    if model_name == "mast3r":
        sys.path.insert(0, f"{ROOT}/repos/mast3r/dust3r")
    from dust3r.inference import inference
    from dust3r.utils.image import load_images
    from dust3r.image_pairs import make_pairs
    if model_name == "mast3r":
        from mast3r.model import AsymmetricMASt3R as M
        ckpt = "naver/MASt3R_ViTLarge_BaseDecoder_512_catmlpdpt_metric"
    else:
        from dust3r.model import AsymmetricCroCo3DStereo as M
        ckpt = "Junyi42/MonST3R_PO-TA-S-W_ViTLarge_BaseDecoder_512_dpt"
    m = M.from_pretrained(ckpt).to(dev).eval()
    pairs = make_pairs(load_images(imgs, size=512), scene_graph="swin-1", symmetrize=True)
    out = inference(pairs, m, dev, batch_size=1)
    report(pts3d_view1=out["pred1"]["pts3d"], pts3d_view2=out["pred2"]["pts3d_in_other_view"])

elif model_name == "cut3r":
    sys.path.insert(0, f"{ROOT}/repos/CUT3R/src")
    sys.path.insert(0, f"{ROOT}/repos/CUT3R")
    from demo import prepare_input
    from dust3r.inference import inference
    from dust3r.model import ARCroco3DStereo
    import collections, typing
    from omegaconf import DictConfig, base, nodes
    torch.serialization.add_safe_globals([typing.Any, collections.defaultdict, dict, DictConfig,
                                          base.Metadata, base.ContainerMetadata, nodes.AnyNode])
    views = prepare_input(imgs, [True] * len(imgs), size=512)
    m = ARCroco3DStereo.from_pretrained(f"{W}/cut3r_512_dpt_4_64.pth").to(dev).eval()
    out, _ = inference(views, m, dev)
    report(pts3d_frame0=out["pred"][0]["pts3d_in_other_view"], conf_frame0=out["pred"][0]["conf"])

elif model_name == "gdino_sam2":
    from PIL import Image
    from transformers import AutoProcessor, AutoModelForZeroShotObjectDetection
    from sam2.build_sam import build_sam2
    from sam2.sam2_image_predictor import SAM2ImagePredictor
    import numpy as np
    img = Image.open(imgs[0]).convert("RGB")
    proc = AutoProcessor.from_pretrained("IDEA-Research/grounding-dino-base")
    det = AutoModelForZeroShotObjectDetection.from_pretrained("IDEA-Research/grounding-dino-base").to(dev)
    inputs = proc(images=img, text=os.environ.get("PROMPT", "car. pedestrian."), return_tensors="pt").to(dev)
    with torch.no_grad():
        r = proc.post_process_grounded_object_detection(
            det(**inputs), inputs.input_ids, threshold=0.35, text_threshold=0.25,
            target_sizes=[img.size[::-1]])[0]
    sam = SAM2ImagePredictor(build_sam2("configs/sam2.1/sam2.1_hiera_l.yaml", f"{W}/sam2.1_hiera_large.pt", device=dev))
    sam.set_image(np.array(img))
    masks = sam.predict(box=r["boxes"].cpu().numpy(), multimask_output=False)[0] if len(r["boxes"]) else np.zeros((0,))
    print("labels:", r["text_labels"] if "text_labels" in r else r["labels"])
    report(boxes=r["boxes"], masks=torch.as_tensor(masks))

elif model_name == "depth":
    from PIL import Image
    from transformers import pipeline
    pipe = pipeline("depth-estimation", model="depth-anything/Depth-Anything-V2-Metric-Outdoor-Large-hf", device=dev)
    d = pipe(Image.open(imgs[0]))["predicted_depth"]
    print(f"metric depth range: {d.min():.1f} - {d.max():.1f} m")
    report(depth=d)
