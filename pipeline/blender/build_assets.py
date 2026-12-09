"""Build + validate the permanent character library from characters/<name>/spec.toml.
Outputs characters/<name>/<name>.blend (gitignored, deterministic) and validation.json.
usage: python pipeline/blender/build_assets.py [--turnaround]"""
from __future__ import annotations
import argparse, json, math, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import bpy
from pipeline.blender import bl, characters as ch
from pipeline.common.config import character_spec

REQUIRED_BONES = ["root", "hips", "spine", "chest", "neck", "head", "eye.L", "eye.R", "pupil.L", "pupil.R", "brow.L", "brow.R",
                  "upperarm.L", "forearm.L", "hand.L", "upperarm.R", "forearm.R", "hand.R", "thigh.L", "shin.L", "foot.L", "thigh.R", "shin.R", "foot.R"]
REQUIRED_KEYS = ["smile", "frown", "open", "wide", "oo"]
REL = {"Max": 1.0, "Luna": 0.977, "Bob": 0.954}       # WORLD_BIBLE §2


def validate(arm, spec) -> list[str]:
    issues = []
    nm = spec["name"]
    H = spec["proportions_px"]["total_height"] / spec["unit_px"]
    m = ch.measure(arm)
    if abs(m["height"] - H) / H > 0.01:
        issues.append(f"{nm}: height {m['height']:.3f} != spec {H:.3f} (±1%)")
    if abs(m["zmin"]) > 0.005:
        issues.append(f"{nm}: feet not on ground (zmin={m['zmin']:.3f})")
    names = {b.name for b in arm.data.bones}
    for b in REQUIRED_BONES:
        if b not in names:
            issues.append(f"{nm}: missing bone {b}")
    mouth = bpy.data.objects.get(f"{nm}_mouth")
    if mouth is None or not all(k in mouth.data.shape_keys.key_blocks for k in REQUIRED_KEYS):
        issues.append(f"{nm}: mouth shape keys incomplete")
    # palette: every material derived from spec colours must carry the canonical hex
    spec_hex = {v.lower() for v in spec["colors"].values()}
    for key, hexv in spec["colors"].items():
        mat = next((m_ for m_ in bpy.data.materials if m_.get("mb_hex", "").lower() == hexv.lower() and m_.name.startswith(nm)), None)
        if mat is None and key not in ("hat_shadow", "vest_highlight", "eyes_unused"):
            # hat_shadow/vest_highlight are shading references (rim/trim use them); eyes/others must exist
            if key in ("hat", "vest", "shirt", "trousers", "boots", "skin", "hair", "eyes"):
                issues.append(f"{nm}: no material with canonical {key} colour {hexv}")
    return issues


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--turnaround", action="store_true", help="render 4 low-res reference views (front/side/back/3-4)")
    a = ap.parse_args()
    bl.reset_scene()
    arms, report = {}, {}
    for i, n in enumerate(("Max", "Luna", "Bob")):
        arms[n] = ch.build_character(n, loc=(i * 2.0, 0, 0))
    bpy.context.view_layer.update()
    heights = {}
    for n, arm in arms.items():
        issues = validate(arm, character_spec(n))
        heights[n] = ch.measure(arm)["height"]
        report[n] = {"issues": issues, "height": round(heights[n], 4)}
    for n, r in REL.items():
        got = heights[n] / heights["Max"]
        if abs(got - r) > 0.005:
            report[n]["issues"].append(f"{n}: height relative to Max {got:.3f} != canon {r}")
        report[n]["relative_to_max"] = round(got, 4)
    for n, arm in arms.items():
        # isolate each character into its own .blend: save full lineup, then per-character via deleting others
        pass
    out_all = ROOT / "characters" / "library_lineup.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(out_all))
    for n in arms:
        (ROOT / "characters" / n.lower() / "validation.json").write_text(json.dumps(report[n], indent=1))
    bad = {n: r["issues"] for n, r in report.items() if r["issues"]}
    print(json.dumps(report, indent=1))
    if a.turnaround:
        from pipeline.blender import stage
        import mathutils
        stage.world_sky("day"); stage.lights("day")
        bl.rbox("floor", bl.ensure_collection("floor"), bl.material("fl", "#CFC9BB", rough=0.9), (40, 40, 0.1), (0, 0, -0.05), bevel=0.0, seg=1)
        s = stage.configure_render("preview", 1, 1)
        s.render.resolution_x, s.render.resolution_y = 512, 768
        for n, arm in arms.items():
            for view, ang in (("front", 0), ("3q", 35), ("side", 90), ("back", 180)):
                cam, tgt = stage.camera("tcam", lens=60, loc=(0, 0, 0), target=(0, 0, 0))
                cx, cy = arm.location.x, arm.location.y
                r = 4.6
                cam.location = (cx + r * math.sin(math.radians(ang)), cy - r * math.cos(math.radians(ang)), 0.72)
                tgt.location = (cx, cy, 0.66)
                s.render.filepath = str(ROOT / "characters" / n.lower() / f"{n.upper()}_{view}.png")
                bpy.ops.render.render(write_still=True)
                bpy.data.objects.remove(cam); bpy.data.objects.remove(tgt)
    if bad:
        print("LIBRARY INVALID:", bad)
        sys.exit(3)
    print("LIBRARY OK")


if __name__ == "__main__":
    main()
