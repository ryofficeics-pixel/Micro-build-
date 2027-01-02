"""Episode 019 — center of gravity: a stack with the heavy block on top topples from a small bump; heavy at the bottom just wobbles back. Plane XZ."""
from __future__ import annotations
import math, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl
from pipeline.blender.demo import crew, act, faces, cam, key_loc, key_rot, drop, empty, end_card

BW = 0.36                       # block width (X) and depth
HS = (0.5, 0.5, 0.5)            # block heights, bottom→top


def stack(coll, M, name, x, heavy_top, pivot_side=1):
    """Three blocks; heavy (dark steel) on top or bottom. Root empty at the bottom edge on +X side (tipping pivot)."""
    root = empty(name, coll, (x + pivot_side * BW / 2, 0, 0.0))
    mats = [M["timber"], M["timber"], M["steel_dark"]] if heavy_top else [M["steel_dark"], M["timber"], M["timber"]]
    z = 0.0
    blocks = []
    for i, (h, m) in enumerate(zip(HS, mats)):
        b = bl.rbox(f"{name}_b{i}", coll, m, (BW, BW, h - 0.006), (-pivot_side * BW / 2, 0, z + h / 2), bevel=0.02, seg=2)
        b.parent = root; blocks.append(b)
        z += h
    return root, blocks


def cog(coll, M, root, heavy_top):
    """Small orange marker sphere at the stack's centre of gravity (child of the root, so it tips with it)."""
    z = 1.05 if heavy_top else 0.45
    s = bl.sphere(root.name + "_cog", coll, bl.material("cog_mark", "#F07832", emit="#F07832", emit_strength=2.0), (0.06, 0.06, 0.06),
                  (-BW / 2, -BW / 2 - 0.05, z), seg=16, rings=8)
    s.parent = root
    return s


def topple(root, F, f0):
    """Small bump to ~8°, then it passes the tipping point and falls (rotation about the +X bottom edge)."""
    key_rot(root, F, [(f0, 0), (f0 + 8, 8), (f0 + 20, 22), (f0 + 34, 60), (f0 + 44, 90), (f0 + 50, 86), (f0 + 54, 90)])


def wobble(root, F, f0):
    key_rot(root, F, [(f0, 0), (f0 + 8, 8), (f0 + 18, -3), (f0 + 26, 2), (f0 + 34, -1), (f0 + 42, 0)])


def nudge(F, c, who, f0):
    act(F, c, {who: [("press", f0 - 12, 30)]})


POS = {"Max": (-1.9, -1.0), "Luna": (1.9, -1.0), "Bob": (2.6, -1.3)}


def scene_1(ctx):   # heavy on top: tiny bump → topples
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos={"Max": (-0.85, -0.2, 80), "Luna": (1.9, -1.0), "Bob": (2.6, -1.3)})
    r, _ = stack(coll, M, "stackA", 0.0, heavy_top=True)
    topple(r, F, 60); nudge(F, c, "Max", 60)
    act(F, c, {"Max": [("worried", 105, 44, True)], "Luna": [("worried", 100, 49, True)], "Bob": [("worried", 100, 49, True)]})
    faces(F, c, {"Max": [(0, "focus"), (100, "surprised"), (149, "worried")], "Luna": [(0, "neutral"), (100, "surprised"), (149, "worried")], "Bob": [(0, "neutral"), (100, "surprised"), (149, "worried")]})
    cam(F, 0, 149, ((0.3, -4.6, 1.2), (0.3, 0, 0.8)), ((0.5, -3.8, 1.1), (0.5, 0, 0.7)))


def scene_2(ctx):   # Luna shows the balance point: high vs low (markers), stacks rebuilt side by side
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos=POS)
    ra, _ = stack(coll, M, "stackA", -0.7, heavy_top=True); ma = cog(coll, M, ra, True)
    rb, bb = stack(coll, M, "stackB", 0.7, heavy_top=False); mb = cog(coll, M, rb, False)
    for i, b in enumerate(bb):
        drop(b, F, 280 + i * 25, base=(0, 0, 0))
    for m, f in ((ma, 120), (mb, 380)):
        m.scale = (0.01, 0.01, 0.01); m.keyframe_insert("scale", frame=F(0)); m.keyframe_insert("scale", frame=F(f))
        m.scale = (1, 1, 1); m.keyframe_insert("scale", frame=F(f + 12))
    key_rot(ra, F, [(180, 0), (200, 9), (225, 0)])        # tilt demo: high balance point leans past the edge quickly
    act(F, c, {"Luna": [("explain", 20, 400, True)], "Max": [("think", 60, 300, True)], "Bob": [("operate", 270, 100, True)]})
    faces(F, c, {"Luna": [(0, "talk"), (449, "happy")], "Max": [(0, "worried"), (200, "think"), (449, "happy")], "Bob": [(0, "neutral"), (270, "focus"), (449, "happy")]})
    cam(F, 0, 449, ((0.0, -4.6, 1.4), (0.0, 0, 0.8)), ((0.0, -3.8, 1.3), (0.0, 0, 0.8)))


def scene_3(ctx):   # bump the heavy-bottom stack: wobble and settle
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos={"Max": (-1.9, -1.0), "Luna": (1.9, -1.0), "Bob": (-0.85, -0.2, 80)})
    rb, _ = stack(coll, M, "stackB", 0.0, heavy_top=False); cog(coll, M, rb, False)
    wobble(rb, F, 80); nudge(F, c, "Bob", 80)
    wobble(rb, F, 200); nudge(F, c, "Bob", 200)
    act(F, c, {"Luna": [("point", 30, 200, True), ("celebrate", 260, 99)], "Max": [("celebrate", 265, 94)], "Bob": [("celebrate", 270, 89)]})
    faces(F, c, {"Bob": [(0, "focus"), (130, "joy"), (359, "joy")], "Luna": [(0, "talk"), (260, "joy"), (359, "happy")], "Max": [(0, "neutral"), (130, "surprised"), (265, "joy"), (359, "joy")]})
    cam(F, 0, 359, ((0.3, -4.2, 1.2), (0.2, 0, 0.8)), ((-0.3, -4.0, 1.1), (0.0, 0, 0.75)))


def scene_4(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, golden=True, pos={"Max": (-2.0, -1.1), "Luna": (0.0, -1.5), "Bob": (2.0, -1.1)})
    ra, _ = stack(coll, M, "stackA", -0.8, heavy_top=True); ra.rotation_euler = (0, math.radians(90), 0)
    rb, _ = stack(coll, M, "stackB", 0.9, heavy_top=False); cog(coll, M, rb, False)
    act(F, c, {n: [("celebrate", 20 + 10 * i, 190)] for i, n in enumerate(("Max", "Luna", "Bob"))})
    faces(F, c, {n: [(0, "happy"), (60, "joy"), (239, "joy")] for n in ("Max", "Luna", "Bob")})
    cam(F, 0, 239, ((-1.0, -5.0, 1.0), (0.0, 0, 0.7)), ((1.0, -4.4, 1.3), (0.0, 0, 0.7)), kind="out")


def scene_5(ctx):
    def back(coll, M):
        r, _ = stack(coll, M, "stackB", 0.0, heavy_top=False)
        r.location.y = 2.5
    end_card(ctx, back)
