"""Episode 013 — connected water finds one level: a clear-hose water level marks equal heights on two far posts. Plane XZ, camera at -Y."""
from __future__ import annotations
import math, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl
from pipeline.blender.demo import crew, act, faces, cam, key_loc, drop, empty, end_card

PX = 1.5        # posts at ±PX
ZH = 0.15       # hose height
TR = 0.09       # tube radius


def column(coll, M, name, x, y=-0.25):
    """Clear vertical tube + water column (empty at the bottom; scale Z = water height)."""
    glass = bl.material("tube_glass", "#DDEFF7", rough=0.05, alpha=0.25)
    bl.cylinder(name + "_tube", coll, glass, TR + 0.012, 1.7, (x, y, ZH + 0.85), seg=20)
    root = empty(name + "_lvl", coll, (x, y, ZH))
    w = bl.cylinder(name + "_water", coll, M["water"], TR, 1.0, (0, 0, 0.5), seg=20); w.parent = root
    root.scale = (1, 1, 0.3)
    return root


def hose(coll, M, x0, x1, y=-0.25):
    glass = bl.material("tube_glass", "#DDEFF7", rough=0.05, alpha=0.25)
    bl.cylinder("hose", coll, glass, TR + 0.012, x1 - x0, ((x0 + x1) / 2, y, ZH), rot=(0, math.pi / 2, 0), seg=16)
    bl.cylinder("hose_water", coll, M["water"], TR, x1 - x0, ((x0 + x1) / 2, y, ZH), rot=(0, math.pi / 2, 0), seg=16)


def level(root, F, keys):
    for f, h in keys:
        root.scale = (1, 1, max(0.01, h)); root.keyframe_insert("scale", frame=F(f))


def posts(coll, M, mark_z=None):
    for sd in (-1, 1):
        bl.rbox(f"post{sd}", coll, M["timber"], (0.18, 0.18, 1.9), (sd * PX + sd * 0.17, -0.25, 0.95), bevel=0.02, seg=2)
    marks = []
    if mark_z is not None:
        for sd in (-1, 1):
            marks.append(bl.rbox(f"mark{sd}", coll, M["orange"], (0.22, 0.22, 0.035), (sd * PX + sd * 0.17, -0.25, mark_z), bevel=0.005, seg=1))
    return marks


def grow(o, F, f0, f1):
    o.scale = (0.01, 0.01, 0.01); o.keyframe_insert("scale", frame=F(0)); o.keyframe_insert("scale", frame=F(f0))
    o.scale = (1, 1, 1); o.keyframe_insert("scale", frame=F(f1))


POS = {"Max": (-2.3, -1.2), "Luna": (1.05, -1.3, 25), "Bob": (2.5, -1.2)}


def scene_1(ctx):   # two far posts with uneven chalk marks — are they level?
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos=POS)
    posts(coll, M)
    for sd, z in ((-1, 1.05), (1, 0.82)):
        bl.rbox(f"guess{sd}", coll, M["white"], (0.22, 0.22, 0.03), (sd * PX + sd * 0.17, -0.25, z), bevel=0.005, seg=1)
    act(F, c, {"Max": [("think", 10, 130, True)], "Luna": [("point", 50, 90, True)], "Bob": [("worried", 60, 89, True)]})
    faces(F, c, {"Max": [(0, "neutral"), (50, "worried"), (149, "worried")], "Luna": [(0, "neutral"), (60, "talk"), (149, "talk")], "Bob": [(0, "neutral"), (149, "worried")]})
    cam(F, 0, 149, ((0.0, -6.4, 1.2), (0.0, 0, 0.9)), ((0.0, -5.2, 1.1), (0.0, 0, 0.9)))


def scene_2(ctx):   # pour into the left tube; water flows across and both sides settle level
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos=POS)
    posts(coll, M)
    xl, xr = -0.5, 0.5
    L = column(coll, M, "L", xl); R = column(coll, M, "R", xr); hose(coll, M, xl, xr)
    level(L, F, [(0, 0.15), (120, 0.15), (230, 1.25), (330, 0.72), (380, 0.70), (449, 0.70)])
    level(R, F, [(0, 0.15), (130, 0.15), (230, 0.35), (330, 0.68), (380, 0.70), (449, 0.70)])
    jug = bl.rbox("jug", coll, M["blue"], (0.18, 0.16, 0.24), (xl - 0.12, -0.25, 1.95), bevel=0.04, rot=(0, -0.9, 0), seg=2)
    key_loc(jug, F, [(0, (0, 0, 2.0)), (100, (0, 0, 0)), (230, (0, 0, 0)), (270, (0, 0, 2.0))])
    act(F, c, {"Luna": [("explain", 20, 400, True)], "Max": [("point", 230, 200, True)], "Bob": [("think", 150, 280, True)]})
    faces(F, c, {"Luna": [(0, "talk"), (449, "happy")], "Max": [(0, "neutral"), (330, "surprised"), (449, "happy")], "Bob": [(0, "neutral"), (330, "surprised"), (449, "happy")]})
    cam(F, 0, 449, ((0.0, -4.8, 1.1), (0.0, 0, 0.9)), ((0.0, -3.6, 1.0), (0.0, 0, 0.85)), lens=(34, 38))


def scene_3(ctx):   # long hose between the posts: water marks equal heights on both
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos={"Max": (-2.4, -1.2), "Luna": (0.0, -1.4), "Bob": (2.6, -1.0)})
    hz = 0.95
    marks = posts(coll, M, mark_z=ZH + hz)
    L = column(coll, M, "L", -PX); R = column(coll, M, "R", PX); hose(coll, M, -PX, PX)
    level(L, F, [(0, 1.15), (80, 1.15), (200, hz), (359, hz)])
    level(R, F, [(0, 0.75), (80, 0.75), (200, hz), (359, hz)])
    for m in marks:
        grow(m, F, 230, 250)
    act(F, c, {"Bob": [("operate", 200, 100, True), ("celebrate", 300, 59)], "Luna": [("point", 30, 300, True)], "Max": [("celebrate", 270, 89)]})
    faces(F, c, {"Bob": [(0, "focus"), (250, "joy"), (359, "joy")], "Luna": [(0, "talk"), (359, "happy")], "Max": [(0, "neutral"), (200, "surprised"), (270, "joy"), (359, "joy")]})
    cam(F, 0, 359, ((0.0, -6.0, 1.2), (0.0, 0, 1.0)), ((0.0, -5.4, 1.2), (0.0, 0, 1.0)))


def scene_4(ctx):   # a beam rests on the matching marks — level
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, golden=True, pos=POS)
    hz = 0.95
    posts(coll, M, mark_z=ZH + hz)
    beam = bl.rbox("beam", coll, M["yellow"], (2 * PX + 0.7, 0.24, 0.16), (0, -0.25, ZH + hz + 0.1), bevel=0.02, seg=2)
    drop(beam, F, 40)
    act(F, c, {n: [("celebrate", 50 + 10 * i, 180)] for i, n in enumerate(("Max", "Luna", "Bob"))})
    faces(F, c, {n: [(0, "happy"), (60, "joy"), (239, "joy")] for n in ("Max", "Luna", "Bob")})
    cam(F, 0, 239, ((-1.0, -6.4, 1.0), (0.0, 0, 1.0)), ((1.0, -5.6, 1.3), (0.0, 0, 1.0)), kind="out")


def scene_5(ctx):
    def back(coll, M):
        for sd in (-1, 1):
            bl.rbox(f"post{sd}", coll, M["timber"], (0.18, 0.18, 1.9), (sd * PX, 2.5, 0.95), bevel=0.02, seg=2)
        bl.rbox("beam", coll, M["yellow"], (2 * PX + 0.5, 0.24, 0.16), (0, 2.5, 1.2), bevel=0.02, seg=2)
    end_card(ctx, back)
