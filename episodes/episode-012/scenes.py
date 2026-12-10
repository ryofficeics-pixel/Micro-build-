"""Episode 012 — steel bars (rebar) let a concrete beam carry bending. Plain beam cracks at the bottom; reinforced beam holds. Plane XZ, camera at -Y."""
from __future__ import annotations
import math, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl
from pipeline.blender.demo import crew, act, faces, cam, key_loc, key_rot, drop, empty, end_card

L, H, D, ZS = 2.0, 0.22, 0.4, 0.6   # beam length, depth, width; support top height
POS = {"Max": (-2.0, -1.0), "Luna": (1.9, -1.0), "Bob": (2.6, -1.3)}


def supports(coll, M, x0=0.0):
    for sd in (-1, 1):
        bl.rbox(f"sup{sd}_{x0}", coll, M["concrete"], (0.3, D + 0.1, ZS), (x0 + sd * (L / 2 - 0.1), 0, ZS / 2), bevel=0.02, seg=2)


def plain_beam(coll, M, x0=0.0):
    """Two halves hinged at the top-middle; returns (hl, hr) roots at the hinge."""
    halves = []
    for sd, nm in ((-1, "l"), (1, "r")):
        r = empty(f"half_{nm}_{x0}", coll, (x0, 0, ZS + H))
        bl.rbox(f"beam_{nm}_{x0}", coll, M["concrete"], (L / 2 - 0.004, D, H), (sd * L / 4, 0, -H / 2), bevel=0.01, seg=1).parent = r
        halves.append(r)
    return halves


def crack(halves, F, x0, f0, f1, deg=9.0):
    """Hinge at top-middle drops so the outer ends stay on the supports; crack opens at the bottom."""
    a = math.radians(deg); d = (L / 2) * math.sin(a)
    hl, hr = halves
    key_rot(hl, F, [(f0, 0), (f1, deg)]); key_rot(hr, F, [(f0, 0), (f1, -deg)])
    for h in halves:
        key_loc(h, F, [(f0, (x0, 0, ZS + H)), (f1, (x0, 0, ZS + H - d))])
    return d


def rebar_beam(coll, M, x0=0.0, bars=True, concrete=True):
    out = {"bars": [], "beam": None}
    if bars:
        for k, y in enumerate((-0.12, 0.0, 0.12)):
            out["bars"].append(bl.cylinder(f"bar{k}_{x0}", coll, M["orange"], 0.018, L + 0.3, (x0, y, ZS + 0.045), rot=(0, math.pi / 2, 0), seg=10))
    if concrete:
        out["beam"] = bl.rbox(f"rbeam_{x0}", coll, M["concrete"], (L, D, H), (x0, 0, ZS + H / 2), bevel=0.01, seg=1)
    return out


def load(coll, M, name, x0, z_top):
    return bl.rbox(name, coll, M["steel"], (0.35, 0.3, 0.3), (x0, 0, z_top + 0.15), bevel=0.03, seg=2)


def scene_1(ctx):   # plain beam: load lands, bottom cracks open
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos=POS)
    supports(coll, M); hv = plain_beam(coll, M)
    ld = load(coll, M, "load", 0, ZS + H)            # mesh baked on the beam top; location = offset
    d = crack(hv, F, 0.0, 64, 84)
    key_loc(ld, F, [(0, (0, 0, 6.0)), (46, (0, 0, 6.0)), (64, (0, 0, 0)), (84, (0, 0, -d))])
    act(F, c, {"Max": [("worried", 70, 79, True)], "Luna": [("point", 90, 59, True)], "Bob": [("worried", 75, 74, True)]})
    faces(F, c, {"Max": [(0, "neutral"), (70, "surprised"), (149, "worried")], "Luna": [(0, "neutral"), (90, "talk"), (149, "talk")], "Bob": [(0, "neutral"), (75, "surprised"), (149, "worried")]})
    cam(F, 0, 149, ((0.0, -5.6, 1.1), (0.0, 0, 0.8)), ((0.0, -4.4, 0.9), (0.0, 0, 0.75)), lens=(36, 44))


def scene_2(ctx):   # explain; bars laid, then concrete poured around them
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos=POS)
    supports(coll, M)
    rb = rebar_beam(coll, M)
    for i, b in enumerate(rb["bars"]):
        x, y, z = b.location
        key_loc(b, F, [(0, (x, y + 5.0, z)), (250 + i * 20, (x, y + 5.0, z)), (290 + i * 20, (x, y, z))])
    bm = rb["beam"]
    bm.scale = (1, 1, 0.01); bm.keyframe_insert("scale", frame=F(0)); bm.keyframe_insert("scale", frame=F(360))
    bm.scale = (1, 1, 1.0); bm.keyframe_insert("scale", frame=F(440))
    key_loc(bm, F, [(0, (0, 0, ZS * 0.99)), (360, (0, 0, ZS * 0.99)), (440, (0, 0, 0))])   # grows up from the support line
    act(F, c, {"Luna": [("explain", 10, 240, True), ("point", 260, 180, True)], "Max": [("think", 40, 200, True)], "Bob": [("operate", 245, 120, True)]})
    faces(F, c, {"Luna": [(0, "talk"), (449, "happy")], "Max": [(0, "neutral"), (100, "think"), (449, "happy")], "Bob": [(0, "neutral"), (245, "focus"), (449, "happy")]})
    cam(F, 0, 449, ((0.0, -5.2, 1.4), (0.0, 0, 0.8)), ((0.2, -3.8, 1.3), (0.0, 0, 0.7)), lens=(34, 40))


def scene_3(ctx):   # reinforced beam takes the same load and holds
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos=POS)
    supports(coll, M); rebar_beam(coll, M)
    ld = load(coll, M, "load", 0, ZS + H)
    key_loc(ld, F, [(0, (0, 0, 6.0)), (150, (0, 0, 6.0)), (175, (0, 0, 0)), (182, (0, 0, 0.012)), (190, (0, 0, 0))])
    act(F, c, {"Bob": [("point", 120, 120, True), ("celebrate", 250, 100)], "Luna": [("celebrate", 240, 110)], "Max": [("worried", 140, 40), ("celebrate", 245, 110)]})
    faces(F, c, {"Bob": [(0, "neutral"), (150, "focus"), (200, "joy"), (359, "joy")], "Luna": [(0, "talk"), (200, "joy"), (359, "happy")], "Max": [(0, "worried"), (200, "surprised"), (250, "joy"), (359, "joy")]})
    cam(F, 0, 359, ((0.6, -4.6, 1.2), (0.0, 0, 0.8)), ((-0.4, -4.0, 1.0), (0.0, 0, 0.8)), lens=(40, 40))


def scene_4(ctx):   # side by side: cracked plain beam vs intact reinforced beam
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, golden=True, pos={"Max": (-2.6, -1.4), "Luna": (0.0, -1.5), "Bob": (2.7, -1.4)})
    for x0 in (-1.4, 1.4):
        for sd in (-1, 1):
            bl.rbox(f"sup{sd}_{x0}", coll, M["concrete"], (0.3, D + 0.1, ZS), (x0 + sd * (L / 2 - 0.1), 1.0, ZS / 2), bevel=0.02, seg=2)
    hv = plain_beam(coll, M, -1.4)
    for h in hv:
        h.location.y = 1.0
    a = math.radians(9); d = (L / 2) * math.sin(a)
    hv[0].rotation_euler = (0, a, 0); hv[1].rotation_euler = (0, -a, 0)
    for h in hv:
        h.location.z -= d
    bl.rbox("load_a", coll, M["steel"], (0.35, 0.3, 0.3), (-1.4, 1.0, ZS + H - d + 0.15), bevel=0.03, seg=2)
    rb = rebar_beam(coll, M, 1.4)
    for o in rb["bars"] + [rb["beam"]]:
        o.location.y += 1.0
    bl.rbox("load_b", coll, M["steel"], (0.35, 0.3, 0.3), (1.4, 1.0, ZS + H + 0.15), bevel=0.03, seg=2)
    act(F, c, {n: [("celebrate", 20 + 10 * i, 190)] for i, n in enumerate(("Max", "Luna", "Bob"))})
    faces(F, c, {n: [(0, "happy"), (60, "joy"), (239, "joy")] for n in ("Max", "Luna", "Bob")})
    cam(F, 0, 239, ((-0.6, -6.4, 1.3), (0.0, 1.0, 0.7)), ((0.6, -5.6, 1.2), (0.0, 1.0, 0.7)), kind="out")


def scene_5(ctx):
    def back(coll, M):
        rb = rebar_beam(coll, M, 0.0)
        for o in rb["bars"] + [rb["beam"]]:
            o.location.y += 2.5
    end_card(ctx, back)
