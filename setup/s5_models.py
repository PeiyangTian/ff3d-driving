"""Frozen S5 model identities; all checkpoint hashes match official HF LFS metadata."""

ORDER = ("unidepth_v2", "pi3", "vggt_omega", "mapanything", "da3_metric", "mapanything_k", "mapanything_kp")
CORE = ORDER[:2]


def spec(model, project):
    p = project
    configs = {
        "pi3": (".venv", "pi3", "yyfz/Pi3", "a65e87ee9fb84ee4fd7a15ff8d8a26d16119da99",
                "/mnt/workspace/shared/pretrained_models/Pi3/model.safetensors",
                "33580e4702ac671558aedeab1148fd08118f7ce45bdbeb99f3e3cf340062875d"),
        "vggt_omega": (".venv", "vggt_omega", "facebookresearch/vggt-omega", "48b23c8ce72c9a8fcf987f0d7f43d8e4870759f6",
                       str(p / "root/weights/s5_omega_reproduce/vggt_omega_1b_416_reproduce.pt"),
                       "e900833330eb0e570e10543e6108d0dd704fa7c8dbc32738a645987875298896"),
        "mapanything": (".venv-mapanything", "mapanything", "facebookresearch/map-anything",
                        "3d10cf7a3016fc0f9bb13a071ee66c47b10be0d9", str(p / "root/weights/s5_mapanything_apache"),
                        "fa06c0fdccefc5048e072c85935d5789b1e36b307f3859033c17f9dcb9fd5201"),
        "unidepth_v2": (".venv-unidepth", "unidepth", "lpiccinelli-eth/UniDepth",
                        "8d8cfe4c7ee15297099983607febf0d4f32eb3d6", str(p / "root/weights/s5_unidepth_v2"),
                        "ba73d3de735302ccc64a50f1e557122050c4b1893e6060b28dba05d6af3e67c6"),
        "da3_metric": (".venv", "da3", "ByteDance-Seed/Depth-Anything-3",
                       "3d835ec1a5802d64a8b8b15f817a1ab54809bfe4", str(p / "root/weights/s5_da3_metric"),
                       "bbea5b0b3ee389849cffa7ddae89de064a90abd2b055fc5aa99aac68db324776"),
    }
    base = "mapanything" if model.startswith("mapanything") else model
    env, repo, upstream, sha, weights, digest = configs[base]
    script = "unidepth_v2" if base == "unidepth_v2" else base
    extra = ["--regime", {"mapanything": "images", "mapanything_k": "k", "mapanything_kp": "kp"}[model]] \
        if base == "mapanything" else []
    return {"python": str(p / "wt/s5" / env / "bin/python"), "script": f"geometry/recon_{script}.py",
                "repo": str(p / "root/repos" / f"s5_{repo}"), "source_repo": upstream, "source_sha": sha,
                "weights": weights, "expected_sha256": digest, "extra": extra}
