"""Episode 016 — a wedge turns a downward push into a sideways push and splits a block. Plane XZ, camera at -Y."""
from __future__ import annotations
import math, sys
from pathlib import Path
import bmesh
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl
from pipeline.blender.demo import crew, act, faces, cam, key_loc, key_rot, empty, end_card

BW, BH, BD = 0.9, 0.7, 0.5       # block width (X), height, depth
WT, WH = 0.36, 0.55              # wedge top width, height


def wedge(coll, M):
    """Triangular prism, tip at local origin pointing down. Returns root empty (animate z)."""
    bm = bmesh.new()
    v = [bm.verts.new(p) for p in ((0, -BD / 2 - 0.02, 0), (-WT / 2, -BD / 2 - 0.02, WH), (WT / 2, -BD / 2 - 0.02, WH),
                                   (0, BD / 2 + 0.02, 0), (-WT / 2, BD / 2 + 0.02, WH), (WT / 2, BD / 2 + 0.02, WH))]
    for f in ((0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)):
        bm.faces.new([v[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    w = bl.mesh_obj("wedge", bm, coll, M["steel"], smooth=False)
    root = empty("wedge_root", coll, (0, 0, BH + 0.02)); w.parent = root
    return root


def block(coll, M):
    """Two halves hinged at the bottom-centre so they can tip apart."""
    halves = []
    for sd, nm in ((-1, "l"), (1, "r")):
        r = empty(f"half_{nm}", coll, (0, 0, 0.05))
        bl.rbox(f"blk_{nm}", coll, M["timber"], (BW / 2 - 0.003, BD, BH), (sd * BW / 4, 0, BH / 2), bevel=0.02, seg=2).parent = r
        halves.append(r)
    bl.rbox("block_base", coll, M["concrete"], (1.6, 0.8, 0.05), (0, 0, 0.025), bevel=0.01, seg=1)
    return halves


def split(halves, wroot, F, steps, f0, per=24, open_deg=14):
    """Tap the wedge down `steps` times; halves open progressively (left tips -X, right +X)."""
    hl, hr = halves
    key_rot(hl, F, [(f0, 0)]); key_rot(hr, F, [(f0, 0)])
    key_loc(wroot, F, [(f0, (0, 0, BH + 0.02))])
    for i in range(1, steps + 1):
        f = f0 + i * per
        depth = 0.55 * i / steps
        ang = open_deg * (i / steps) ** 1.6
        key_loc(wroot, F, [(f - 6, (0, 0, BH + 0.02 - 0.55 * (i - 1) / steps)), (f, (0, 0, BH + 0.02 - depth))])
        key_rot(hl, F, [(f - 4, -open_deg * ((i - 1) / steps) ** 1.6), (f, -ang)])
        key_rot(hr, F, [(f - 4, open_deg * ((i - 1) / steps) ** 1.6), (f, ang)])


def mallet(coll, M, F, f0, steps, per=24):
    m = empty("mallet", coll, (0.0, -0.05, BH + WH + 0.35))
    bl.rbox("mallet_head", coll, M["rubber"], (0.3, 0.2, 0.18), (0, 0, 0), bevel=0.04, seg=2).parent = m
    bl.rbox("mallet_handle", coll, M["timber"], (0.05, 0.05, 0.5), (0.0, 0, 0.32), bevel=0.01, seg=1).parent = m
    key_loc(m, F, [(0, (0, -0.05, 8.0)), (max(0, f0 + per - 15), (0, -0.05, 8.0))])   # offscreen until the first tap
    for i in range(1, steps + 1):
        f = f0 + i * per
        if f - 14 < 0:
            continue
        drop_to = BH + WH + 0.02 - 0.55 * i / steps + 0.09
        key_loc(m, F, [(f - 14, (0, -0.05, drop_to + 0.45)), (f, (0, -0.05, drop_to)), (f + 6, (0, -0.05, drop_to + 0.2))])
    return m


POS = {"Max": (-1.9, -1.0), "Luna": (1.8, -1.0), "Bob": (-1.1, -0.9)}


def scene_1(ctx):   # Max pushes down on the block: nothing
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos={"Max": (-0.95, -0.25, 70), "Luna": (1.8, -1.0), "Bob": (2.5, -1.3)})
    block(coll, M)
    act(F, c, {"Max": [("press", 15, 100, True), ("worried", 120, 29, True)], "Luna": [("think", 60, 89, True)], "Bob": [("idle", 0, 150)]})
    faces(F, c, {"Max": [(0, "focus"), (60, "worried"), (149, "worried")], "Luna": [(0, "neutral"), (149, "think")], "Bob": [(0, "neutral"), (149, "surprised")]})
    cam(F, 0, 149, ((0.0, -5.0, 1.1), (0.0, 0, 0.6)), ((0.0, -3.9, 1.0), (0.0, 0, 0.55)))


def scene_2(ctx):   # Luna shows the wedge: thin tip, thick top; first taps begin
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos=POS)
    hv = block(coll, M); w = wedge(coll, M)
    key_loc(w, F, [(0, (0, 0, 4.0)), (40, (0, 0, 4.0)), (90, (0, 0, BH + 0.02))])
    split(hv, w, F, 3, 300, open_deg=14 * 3 / 8)
    mallet(coll, M, F, 300, 3)
    act(F, c, {"Luna": [("explain", 20, 260, True), ("point", 290, 150, True)], "Max": [("think", 60, 300, True)], "Bob": [("operate", 280, 160, True)]})
    faces(F, c, {"Luna": [(0, "talk"), (449, "happy")], "Max": [(0, "neutral"), (200, "think"), (449, "surprised")], "Bob": [(0, "neutral"), (290, "focus"), (449, "focus")]})
    cam(F, 0, 449, ((0.0, -4.6, 1.4), (0.0, 0, 0.9)), ((0.0, -3.4, 1.2), (0.0, 0, 0.8)), lens=(34, 38))


def scene_3(ctx):   # taps continue; the block splits apart
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos=POS)
    hv = block(coll, M); w = wedge(coll, M)
    # continue from 3/8 open: run 8 steps from the start, first 3 instantaneous at frame 0
    split(hv, w, F, 8, -48, per=24)
    mallet(coll, M, F, -48, 8)
    act(F, c, {"Bob": [("operate", 0, 160, True), ("celebrate", 200, 150)], "Luna": [("point", 20, 160, True), ("celebrate", 210, 140)], "Max": [("celebrate", 205, 145)]})
    faces(F, c, {"Bob": [(0, "focus"), (150, "joy"), (359, "joy")], "Luna": [(0, "talk"), (150, "joy"), (359, "happy")], "Max": [(0, "surprised"), (150, "joy"), (359, "joy")]})
    cam(F, 0, 359, ((0.0, -3.6, 1.2), (0.0, 0, 0.7)), ((0.6, -4.2, 1.2), (0.0, 0, 0.6)), lens=(38, 34))


def scene_4(ctx):   # everyday wedges: split block + doorstop-sized wedge + chisel-like bar
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, golden=True, pos={"Max": (-2.0, -1.2), "Luna": (0.0, -1.5), "Bob": (2.0, -1.2)})
    hv = block(coll, M); w = wedge(coll, M)
    hv[0].rotation_euler = (0, math.radians(-14), 0); hv[1].rotation_euler = (0, math.radians(14), 0)
    w.location = (0, 0, BH + 0.02 - 0.55)
    act(F, c, {n: [("celebrate", 20 + 10 * i, 190)] for i, n in enumerate(("Max", "Luna", "Bob"))})
    faces(F, c, {n: [(0, "happy"), (60, "joy"), (239, "joy")] for n in ("Max", "Luna", "Bob")})
    cam(F, 0, 239, ((-1.0, -5.0, 1.0), (0.0, 0, 0.6)), ((1.0, -4.4, 1.3), (0.0, 0, 0.6)), kind="out")


def scene_5(ctx):
    def back(coll, M):
        hv = block(coll, M); w = wedge(coll, M)
        hv[0].rotation_euler = (0, math.radians(-14), 0); hv[1].rotation_euler = (0, math.radians(14), 0)
        w.location = (0, 0, BH + 0.02 - 0.55)
        for o in list(hv) + [w] + [coll.objects["block_base"]]:
            o.location.y += 2.5
    end_card(ctx, back)
