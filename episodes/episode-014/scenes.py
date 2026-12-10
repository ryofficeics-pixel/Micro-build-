"""Episode 014 — footings spread weight: a bare post sinks into soft ground; the same load on a wide pad stays up. Plane XZ, camera at -Y."""
from __future__ import annotations
import math, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl
from pipeline.blender.demo import crew, act, faces, cam, key_loc, drop, end_card

SZ = 0.05     # soft soil top


def soil(coll, M):
    bl.rbox("soft_soil", coll, M["soil"], (4.2, 1.6, 0.5), (0, 0, SZ - 0.25), bevel=0.02, seg=2)


def post(coll, M, name, x, pad=False):
    """Post (+ optional wide footing). Mesh baked standing on the soil; animate location z for sinking."""
    parts = [bl.rbox(name, coll, M["timber"], (0.16, 0.16, 1.0), (x, 0, SZ + (0.08 if pad else 0) + 0.5), bevel=0.02, seg=2)]
    if pad:
        parts.append(bl.rbox(name + "_pad", coll, M["concrete"], (0.8, 0.8, 0.08), (x, 0, SZ + 0.04), bevel=0.015, seg=2))
    top = SZ + (0.08 if pad else 0) + 1.0
    parts.append(bl.rbox(name + "_load", coll, M["steel"], (0.4, 0.4, 0.3), (x, 0, top + 0.15), bevel=0.03, seg=2))
    return parts


def move(parts, F, keys):
    for p in parts:
        key_loc(p, F, keys)


POS = {"Max": (-2.5, -1.2), "Luna": (2.5, -1.2), "Bob": (0.0, -1.5, 15)}


def scene_1(ctx):   # bare post + load sinks
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos={"Max": (-2.3, -1.2), "Luna": (2.3, -1.2), "Bob": (-1.5, -0.8)})
    soil(coll, M)
    p = post(coll, M, "postA", 0.0)
    key_loc(p[1], F, [(0, (0, 0, 5)), (30, (0, 0, 5)), (45, (0, 0, 0))])
    move(p[:1], F, [(45, (0, 0, 0))])
    for o in p:
        key_loc(o, F, [(46, (0, 0, 0)), (130, (0, 0, -0.38))])
    act(F, c, {"Bob": [("operate", 10, 40, True), ("worried", 80, 69, True)], "Max": [("worried", 90, 59, True)], "Luna": [("point", 100, 49, True)]})
    faces(F, c, {"Bob": [(0, "focus"), (80, "surprised"), (149, "worried")], "Max": [(0, "neutral"), (90, "worried"), (149, "worried")], "Luna": [(0, "neutral"), (100, "talk"), (149, "talk")]})
    cam(F, 0, 149, ((0.0, -5.6, 1.1), (0.0, 0, 0.8)), ((0.0, -4.4, 1.0), (0.0, 0, 0.7)))


def scene_2(ctx):   # explain: small spot vs wide area (top view feel); pad arrives
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos={"Max": (-2.3, -1.2), "Luna": (2.2, -1.2), "Bob": (-1.2, -1.3)})
    soil(coll, M)
    a = post(coll, M, "postA", -0.9)
    for o in a:
        o.location = (0, 0, -0.38)
    pad = bl.rbox("padB", coll, M["concrete"], (0.8, 0.8, 0.08), (0.9, 0, SZ + 0.04), bevel=0.015, seg=2)
    drop(pad, F, 330)
    act(F, c, {"Luna": [("explain", 10, 420, True)], "Max": [("think", 60, 300, True)], "Bob": [("operate", 300, 60, True)]})
    faces(F, c, {"Luna": [(0, "talk"), (449, "happy")], "Max": [(0, "worried"), (200, "think"), (449, "happy")], "Bob": [(0, "neutral"), (300, "focus"), (449, "happy")]})
    cam(F, 0, 449, ((0.0, -5.4, 1.8), (0.0, 0, 0.5)), ((0.4, -4.2, 2.2), (0.5, 0, 0.3)))


def scene_3(ctx):   # same load on the footed post: stays up
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos={"Max": (-2.3, -1.2), "Luna": (2.2, -1.2), "Bob": (-1.8, -0.9)})
    soil(coll, M)
    a = post(coll, M, "postA", -0.9)
    for o in a:
        o.location = (0, 0, -0.38)
    b = post(coll, M, "postB", 0.9, pad=True)
    key_loc(b[0], F, [(0, (0, 0, 4)), (40, (0, 0, 4)), (60, (0, 0, 0))])
    key_loc(b[2], F, [(0, (0, 0, 5)), (130, (0, 0, 5)), (150, (0, 0, 0)), (156, (0, 0, -0.01)), (164, (0, 0, 0))])
    act(F, c, {"Bob": [("operate", 30, 40, True), ("point", 160, 120, True)], "Luna": [("celebrate", 200, 150)], "Max": [("worried", 120, 40), ("celebrate", 210, 140)]})
    faces(F, c, {"Bob": [(0, "focus"), (170, "joy"), (359, "joy")], "Luna": [(0, "talk"), (170, "joy"), (359, "happy")], "Max": [(0, "worried"), (170, "surprised"), (210, "joy"), (359, "joy")]})
    cam(F, 0, 359, ((0.6, -4.8, 1.2), (0.6, 0, 0.8)), ((-0.2, -5.0, 1.1), (0.0, 0, 0.7)))


def scene_4(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, golden=True, pos={"Max": (-2.3, -1.2), "Luna": (0.0, -1.5), "Bob": (2.3, -1.2)})
    soil(coll, M)
    a = post(coll, M, "postA", -0.9)
    for o in a:
        o.location = (0, 0, -0.38)
    post(coll, M, "postB", 0.9, pad=True)
    act(F, c, {n: [("celebrate", 20 + 10 * i, 190)] for i, n in enumerate(("Max", "Luna", "Bob"))})
    faces(F, c, {n: [(0, "happy"), (60, "joy"), (239, "joy")] for n in ("Max", "Luna", "Bob")})
    cam(F, 0, 239, ((-1.0, -5.8, 1.0), (0.0, 0, 0.8)), ((1.0, -5.2, 1.3), (0.0, 0, 0.8)), kind="out")


def scene_5(ctx):
    def back(coll, M):
        for o in post(coll, M, "postB", 0.0, pad=True):
            o.location.y = 2.5
    end_card(ctx, back)
