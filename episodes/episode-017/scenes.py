"""Episode 017 — a screw is a ramp wrapped around a rod: many turns, small advance, strong grip. Boards in XZ, screw vertical, camera at -Y."""
from __future__ import annotations
import math, sys
from pathlib import Path
import bmesh
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl
from pipeline.blender.demo import crew, act, faces, cam, key_loc, key_rot, empty, end_card

PITCH, TURNS_IN, R = 0.06, 7, 0.05     # thread pitch, turns to drive home, shaft radius
ZB = 0.5                               # top of the lower board
GAP = 0.12                             # initial gap between boards (closes as the screw pulls)


def screw(coll, M, L=0.7):
    """Shaft + helical thread (small boxes along a helix) + head with slot. Root at the head's underside; children below."""
    root = empty("screw", coll, (0, 0, 0))
    bl.cylinder("shaft", coll, M["steel"], R, L, (0, 0, -L / 2), seg=20).parent = root
    n = int(L / PITCH * 12)
    for i in range(n):
        a = 2 * math.pi * i / 12
        z = -0.04 - i * PITCH / 12
        t = bl.rbox(f"thr{i}", coll, M["yellow"], (0.035, 0.03, 0.012), ((R + 0.012) * math.cos(a), (R + 0.012) * math.sin(a), z), bevel=0.003,
                    rot=(0.0, 0.25, a), seg=1)
        t.parent = root
    head = bl.cylinder("head", coll, M["steel"], 0.11, 0.05, (0, 0, 0.025), seg=24); head.parent = root
    bl.rbox("slot", coll, M["charcoal"], (0.17, 0.025, 0.02), (0, 0, 0.045), bevel=0.003, seg=1).parent = root
    return root


def ramp(coll, M, x, y=0.0):
    """Paper ramp: the thread 'unrolled' (right triangle prism)."""
    bm = bmesh.new()
    run, rise, d = 0.9, 0.3, 0.05
    v = [bm.verts.new(p) for p in ((0, -d, 0), (run, -d, 0), (run, -d, rise), (0, d, 0), (run, d, 0), (run, d, rise))]
    for f in ((0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)):
        bm.faces.new([v[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = bl.mesh_obj("ramp", bm, coll, M["yellow"], smooth=False)
    ob.location = (x, y, 0.05)
    return ob


def boards(coll, M):
    bl.rbox("board_low", coll, M["timber"], (1.4, 0.5, 0.18), (0, 0, ZB - 0.09), bevel=0.015, seg=2)
    bl.rbox("legs", coll, M["concrete"], (1.2, 0.4, ZB - 0.18), (0, 0, (ZB - 0.18) / 2), bevel=0.01, seg=1)
    top = bl.rbox("board_top", coll, M["timber"], (1.0, 0.45, 0.1), (0, 0, ZB + 0.05), bevel=0.015, seg=2)
    return top


def drive(sc, top, F, f0, f1, t0, t1, step=3):
    """Screw turns from t0 to t1 turns; descends PITCH per turn. Top board is pulled down as the gap closes."""
    n = max(1, (f1 - f0) // step)
    for i in range(n + 1):
        t = t0 + (t1 - t0) * i / n
        f = F(f0 + i * step)
        z_head = ZB + 0.1 + GAP + (TURNS_IN - t) * PITCH
        sc.location = (0, 0, z_head); sc.rotation_euler = (0, 0, -2 * math.pi * t)
        sc.keyframe_insert("location", frame=f); sc.keyframe_insert("rotation_euler", frame=f)
        bite = max(0.0, t - (TURNS_IN - GAP / PITCH - 0.0))
        gap = max(0.0, GAP - max(0.0, t - (TURNS_IN - GAP / PITCH)) * PITCH)
        top.location = (0, 0, gap); top.keyframe_insert("location", frame=f)


POS = {"Max": (-1.9, -1.0), "Luna": (1.8, -1.0), "Bob": (-1.0, -0.8, 20)}


def scene_1(ctx):   # loose board wobbles on the gap
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos=POS)
    top = boards(coll, M)
    key_loc(top, F, [(0, (0, 0, GAP)), (40, (0.02, 0, GAP + 0.03)), (60, (-0.02, 0, GAP)), (80, (0.02, 0, GAP + 0.03)), (100, (0, 0, GAP)), (149, (0, 0, GAP))])
    act(F, c, {"Bob": [("press", 30, 80, True), ("worried", 115, 34, True)], "Max": [("think", 50, 99, True)], "Luna": [("point", 90, 59, True)]})
    faces(F, c, {"Bob": [(0, "focus"), (110, "worried"), (149, "worried")], "Max": [(0, "neutral"), (149, "think")], "Luna": [(0, "neutral"), (90, "talk"), (149, "talk")]})
    cam(F, 0, 149, ((0.0, -4.4, 1.2), (0.0, 0, 0.6)), ((0.0, -3.4, 1.1), (0.0, 0, 0.6)))


def scene_2(ctx):   # Luna: thread = ramp wrapped around a rod; screw appears beside the ramp
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos=POS)
    boards(coll, M).location = (0, 0, GAP)
    r = ramp(coll, M, 0.95, 0.0)
    key_loc(r, F, [(0, (0.95, 0, 4.0)), (30, (0.95, 0, 4.0)), (60, (0.95, 0, 0.05))])
    sc = screw(coll, M)
    key_loc(sc, F, [(0, (0.0, 0, 5.0)), (200, (0.0, 0, 5.0)), (240, (0.0, 0, ZB + 0.1 + GAP + TURNS_IN * PITCH))])
    key_rot(sc, F, [(240, 0), (449, -540)], axis=2)
    act(F, c, {"Luna": [("explain", 20, 400, True)], "Max": [("point", 220, 220, True)], "Bob": [("think", 100, 300, True)]})
    faces(F, c, {"Luna": [(0, "talk"), (449, "happy")], "Max": [(0, "neutral"), (240, "surprised"), (449, "happy")], "Bob": [(0, "neutral"), (240, "focus"), (449, "happy")]})
    cam(F, 0, 449, ((0.4, -4.0, 1.3), (0.4, 0, 0.8)), ((0.2, -2.8, 1.3), (0.1, 0, 1.0)), lens=(34, 40))


def scene_3(ctx):   # Bob drives the screw: many turns, small steps; the boards pull tight
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos=POS)
    top = boards(coll, M)
    sc = screw(coll, M)
    drive(sc, top, F, 0, 300, 0.0, TURNS_IN)
    act(F, c, {"Bob": [("operate", 0, 300, True), ("celebrate", 300, 59)], "Luna": [("point", 30, 260, True)], "Max": [("celebrate", 290, 69)]})
    faces(F, c, {"Bob": [(0, "focus"), (300, "joy"), (359, "joy")], "Luna": [(0, "talk"), (359, "happy")], "Max": [(0, "neutral"), (200, "surprised"), (290, "joy"), (359, "joy")]})
    cam(F, 0, 359, ((0.0, -2.8, 1.3), (0.0, 0, 0.9)), ((0.5, -3.4, 1.2), (0.0, 0, 0.7)), lens=(40, 36))


def scene_4(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, golden=True, pos={"Max": (-1.9, -1.0), "Luna": (0.0, -1.4), "Bob": (1.9, -1.0)})
    top = boards(coll, M)
    sc = screw(coll, M); sc.location = (0, 0, ZB + 0.1)
    ramp(coll, M, 0.95, 0.0)
    act(F, c, {n: [("celebrate", 20 + 10 * i, 190)] for i, n in enumerate(("Max", "Luna", "Bob"))})
    faces(F, c, {n: [(0, "happy"), (60, "joy"), (239, "joy")] for n in ("Max", "Luna", "Bob")})
    cam(F, 0, 239, ((-1.0, -4.8, 1.0), (0.0, 0, 0.6)), ((1.0, -4.2, 1.3), (0.0, 0, 0.6)), kind="out")


def scene_5(ctx):
    def back(coll, M):
        r = ramp(coll, M, -0.45, 2.5)
    end_card(ctx, back)
