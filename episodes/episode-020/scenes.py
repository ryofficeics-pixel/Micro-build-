"""Episode 020 — season finale: a mini city gateway built from earlier lessons (footings, piers, arch + keystone, crane with counterweight,
heavy-low stacking, plumb line). Plane XZ, camera at -Y."""
from __future__ import annotations
import math, sys
from pathlib import Path
import bmesh
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl, stage
from pipeline.blender.demo import crew, act, faces, cam, key_loc, key_rot, drop, empty, end_card

ZC, R0, R1, D, N = 0.9, 0.62, 0.92, 0.5, 9
PIER_X = 0.95
TOP = ZC + R1                                    # arch crown top
TB = [(0.62, 0.34, "steel_dark"), (0.56, 0.32, "timber"), (0.5, 0.3, "yellow")]   # tower blocks: width, height, material (heavy low)
JIB_Z, CRANE_X = 3.5, 2.7


def wedge(name, coll, mat, r0, r1, a0, a1, d=D, zc=ZC):
    bm = bmesh.new()
    p = lambda r, a, y: bm.verts.new((r * math.cos(a), y, zc + r * math.sin(a)))
    v = [p(r0, a0, -d / 2), p(r1, a0, -d / 2), p(r1, a1, -d / 2), p(r0, a1, -d / 2), p(r0, a0, d / 2), p(r1, a0, d / 2), p(r1, a1, d / 2), p(r0, a1, d / 2)]
    for f in ((0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)):
        bm.faces.new([v[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bl.mesh_obj(name, bm, coll, mat, smooth=False)


def footings(coll, M):
    return [bl.rbox(f"foot{sd}", coll, M["concrete"], (1.1, 0.9, 0.08), (sd * PIER_X, 0, 0.04), bevel=0.01, seg=1) for sd in (-1, 1)]


def piers(coll, M):
    return [bl.rbox(f"pier{sd}", coll, M["concrete"], (0.7, D + 0.1, ZC - 0.08), (sd * PIER_X, 0, 0.08 + (ZC - 0.08) / 2), bevel=0.02, seg=2) for sd in (-1, 1)]


def arch(coll, M, key=True):
    step = math.pi / N
    out = []
    for k in range(N):
        if k == N // 2 and not key:
            out.append(None); continue
        m = M["yellow"] if k == N // 2 else (M["timber"] if k % 2 else M["steel"])
        out.append(wedge(f"v{k}", coll, m, R0, R1, k * step + 0.004, (k + 1) * step - 0.004))
    return out


def form(coll, M):
    return [wedge(f"form{k}", coll, M["timber"], 0.0, R0 - 0.012, k * math.pi / 12, (k + 1) * math.pi / 12, d=D - 0.1) for k in range(12)]


def tower(coll, M, n=3):
    z = TOP
    out = []
    for i, (w, h, m) in enumerate(TB[:n]):
        out.append((bl.rbox(f"tw{i}", coll, M[m], (w, 0.45, h - 0.005), (0, 0, z + h / 2), bevel=0.02, seg=2), z + h))
        z += h
    return out


def flag(coll, M, z):
    root = empty("flag", coll, (0, 0, z))
    bl.cylinder("flag_pole", coll, M["charcoal"], 0.015, 0.6, (0, 0, 0.3), seg=8).parent = root
    bl.rbox("flag_cloth", coll, M["orange"], (0.3, 0.01, 0.18), (0.16, 0, 0.5), bevel=0.003, seg=1).parent = root
    return root


def crane(coll, M):
    bl.rbox("cr_base", coll, M["concrete"], (0.8, 0.7, 0.2), (CRANE_X, 0.9, 0.1), bevel=0.02, seg=2)
    bl.rbox("cr_mast", coll, M["yellow"], (0.2, 0.2, JIB_Z - 0.2), (CRANE_X, 0.9, (JIB_Z - 0.2) / 2 + 0.2), bevel=0.02, seg=2)
    bl.rbox("cr_jib", coll, M["yellow"], (CRANE_X + 1.1, 0.14, 0.12), ((CRANE_X - 0.2) / 2 + 0.25, 0.9, JIB_Z), bevel=0.02, seg=2)
    bl.rbox("cr_cw", coll, M["concrete"], (0.45, 0.4, 0.45), (CRANE_X + 0.75, 0.9, JIB_Z - 0.2), bevel=0.03, seg=2)


def lower(coll, M, blk, z_rest, F, f0, f1, name):
    """Crane lowers blk (mesh baked at its rest position) from high above onto z_rest top; a cable follows from the jib (y offset to the front)."""
    lift = JIB_Z - 0.35 - z_rest
    key_loc(blk, F, [(0, (0, 0, 9.0)), (max(0, f0 - 1), (0, 0, 9.0)), (f0, (0, 0, lift)), (f1, (0, 0, 0))])
    cab = bl.rbox(name + "_cable", coll, M["charcoal"], (0.02, 0.02, 1.0), (0, 0, -0.5), bevel=0.003, seg=1)
    cab.location = (0, 0, JIB_Z)
    for f, top in ((0, None), (f0, z_rest + lift), (f1, z_rest), (f1 + 12, None)):
        cab.scale = (1, 1, 0.001 if top is None else max(0.001, JIB_Z - top))
        cab.keyframe_insert("scale", frame=F(f))
    return cab


def plumb(coll, M, F, f0, f1):
    bl.rbox("pl_post", coll, M["timber"], (0.12, 0.12, 3.2), (-1.9, -0.4, 1.6), bevel=0.02, seg=2)
    bl.rbox("pl_arm", coll, M["timber"], (1.62, 0.08, 0.08), (-1.15, -0.4, 3.15), bevel=0.01, seg=1)
    pl = empty("plumb", coll, (-0.36, -0.4, 3.1))
    bl.rbox("pl_string", coll, M["orange"], (0.02, 0.02, 2.0), (0, 0, -1.0), bevel=0.003, seg=1).parent = pl
    bl.sphere("pl_bob", coll, M["steel_dark"], (0.07, 0.07, 0.07), (0, 0, -2.06), seg=16, rings=8).parent = pl
    for f in range(f0, f1 + 1, 2):
        t = f - f0
        pl.rotation_euler = (0, 0.18 * math.exp(-t / 50) * math.cos(2 * math.pi * t / 34), 0); pl.keyframe_insert("rotation_euler", frame=F(f))
    return pl


POS = {"Max": (-2.6, -1.3), "Luna": (-1.4, -1.6, 15), "Bob": (1.9, -1.5, -15)}


def full(coll, M, with_flag=True):
    footings(coll, M); piers(coll, M); arch(coll, M)
    t = tower(coll, M)
    if with_flag:
        flag(coll, M, t[-1][1])
    crane(coll, M)


def scene_1(ctx):   # empty site: footings set out; crew arrives
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos=POS)
    for i, ft in enumerate(footings(coll, M)):
        drop(ft, F, 50 + i * 20)
    crane(coll, M)
    act(F, c, {"Max": [("celebrate", 10, 90), ("point", 100, 49, True)], "Luna": [("explain", 20, 129, True)], "Bob": [("wave", 30, 70)]})
    faces(F, c, {n: [(0, "happy"), (40, "joy"), (149, "happy")] for n in ("Max", "Luna", "Bob")})
    cam(F, 0, 149, ((0.0, -7.6, 3.0), (0.0, 0, 1.2)), ((0.0, -6.2, 2.2), (0.0, 0, 1.3)), lens=(30, 32))


def scene_2(ctx):   # footings → piers → arch on a form, keystone last; form slides out
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos=POS)
    footings(coll, M); crane(coll, M)
    for i, p in enumerate(piers(coll, M)):
        drop(p, F, 40 + i * 25)
    fm = form(coll, M)
    for o in fm:
        key_loc(o, F, [(0, (0, 3.5, 0)), (90, (0, 3.5, 0)), (150, (0, 0, 0)), (390, (0, 0, 0)), (440, (0, 3.5, 0))])
    vs = arch(coll, M)
    for i, k in enumerate([0, 8, 1, 7, 2, 6, 3, 5, 4]):
        drop(vs[k], F, 170 + i * 24)
    act(F, c, {"Luna": [("explain", 20, 410, True)], "Max": [("point", 160, 260, True)], "Bob": [("operate", 30, 380, True)]})
    faces(F, c, {"Luna": [(0, "talk"), (449, "happy")], "Max": [(0, "happy"), (380, "surprised"), (449, "joy")], "Bob": [(0, "focus"), (449, "happy")]})
    cam(F, 0, 449, ((0.0, -6.4, 1.6), (0.0, 0, 1.0)), ((0.0, -5.0, 1.6), (0.0, 0, 1.2)))


def scene_3(ctx):   # crane lowers tower blocks, heavy first; plumb line checks it straight
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos=POS)
    footings(coll, M); piers(coll, M); arch(coll, M); crane(coll, M)
    tw = tower(coll, M)
    z = TOP
    for i, (b, ztop) in enumerate(tw):
        lower(coll, M, b, z, F, 10 + i * 70, 70 + i * 70, f"tw{i}")
        z = ztop
    plumb(coll, M, F, 230, 359)
    act(F, c, {"Bob": [("operate", 0, 220, True), ("point", 230, 129, True)], "Luna": [("point", 20, 200, True), ("explain", 230, 129, True)], "Max": [("think", 230, 129, True)]})
    faces(F, c, {"Bob": [(0, "focus"), (359, "happy")], "Luna": [(0, "talk"), (359, "happy")], "Max": [(0, "happy"), (230, "focus"), (359, "happy")]})
    cam(F, 0, 359, ((0.6, -6.2, 2.6), (0.3, 0, 2.2)), ((-0.4, -5.6, 2.4), (-0.2, 0, 2.0)), lens=(30, 32))


def scene_4(ctx):   # golden reveal: flag up, orbit, cheers
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, golden=True, pos={"Max": (-1.2, -1.5, 10), "Luna": (0.0, -1.8), "Bob": (1.2, -1.5, -10)})
    footings(coll, M); piers(coll, M); arch(coll, M); crane(coll, M)
    t = tower(coll, M)
    fl = flag(coll, M, t[-1][1])
    fl.scale = (1, 1, 0.01); fl.keyframe_insert("scale", frame=F(0)); fl.keyframe_insert("scale", frame=F(20))
    fl.scale = (1, 1, 1); fl.keyframe_insert("scale", frame=F(60))
    act(F, c, {n: [("celebrate", 40 + 10 * i, 180)] for i, n in enumerate(("Max", "Luna", "Bob"))})
    faces(F, c, {n: [(0, "happy"), (60, "joy"), (239, "joy")] for n in ("Max", "Luna", "Bob")})
    cam(F, 0, 239, ((-2.2, -6.0, 1.2), (0.0, 0, 1.6)), ((2.0, -5.6, 2.4), (0.0, 0, 1.8)), lens=(30, 30), kind="out")


def scene_5(ctx):
    def back(coll, M):
        full(coll, M)
        for o in coll.objects:
            if o.name.startswith(("foot", "pier", "v", "tw", "flag", "cr_")) and o.parent is None:
                o.location.y += 3.0
    end_card(ctx, back)
