"""Episode 007 — arches carry load by compression. Plane XZ, camera at -Y. Wedge voussoirs on a timber form; remove the form, arch stands."""
from __future__ import annotations
import math, sys
from pathlib import Path
import bmesh, bpy
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl, stage
from pipeline.blender.kit import yard, character, mood
from pipeline.animation import clips

ZC, R0, R1, D, N = 0.8, 0.70, 1.0, 0.5, 9      # arch centre height, inner/outer radius, depth, voussoir count


def wedge(name, coll, mat, r0, r1, a0, a1, d=D, zc=ZC):
    bm = bmesh.new()
    pts = lambda r, a, y: bm.verts.new((r * math.cos(a), y, zc + r * math.sin(a)))
    v = [pts(r0, a0, -d / 2), pts(r1, a0, -d / 2), pts(r1, a1, -d / 2), pts(r0, a1, -d / 2),
         pts(r0, a0, d / 2), pts(r1, a0, d / 2), pts(r1, a1, d / 2), pts(r0, a1, d / 2)]
    for f in ((0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)):
        bm.faces.new([v[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bl.mesh_obj(name, bm, coll, mat, smooth=False)


def site(coll, M, key=True, form=True, load=False):
    yardM, _ = None, None
    for sd in (-1, 1):
        bl.rbox(f"pier{sd}", coll, M["concrete"], (0.9, D + 0.1, ZC), (sd * 1.05, 0, ZC / 2), bevel=0.02, seg=2)
    step = math.pi / N
    vs = []
    for k in range(N):
        if k == N // 2 and not key:
            vs.append(None); continue
        vs.append(wedge(f"v{k}", coll, M["yellow"] if k == N // 2 else M["timber"] if k % 2 else M["steel"], R0, R1, k * step + 0.004, (k + 1) * step - 0.004))
    fm = []
    if form:
        for k in range(12):
            a0, a1 = k * math.pi / 12, (k + 1) * math.pi / 12
            fm.append(wedge(f"form{k}", coll, M["timber"], 0.0, R0 - 0.012, a0, a1, d=D - 0.1))
    return vs, fm


def drop(o, F, f, z=6.0, dur=14):
    o.location = (0, 0, z); o.keyframe_insert("location", frame=F(0))
    o.location = (0, 0, z); o.keyframe_insert("location", frame=F(f - dur))
    o.location = (0, 0, 0); o.keyframe_insert("location", frame=F(f))


def crew(F, golden=False):
    M, coll = yard(golden=golden)
    max_ = character("Max", -2.0, -1.3, face=(-0.6, 0)); luna = character("Luna", 1.9, -1.3, face=(0.6, 0)); bob = character("Bob", 2.5, -1.0, face=(0.6, 0))
    for a in (max_, luna, bob):
        clips.set_pose(a, clips.IDLE_A, F(0))
    return M, coll, max_, luna, bob


def scene_1(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, max_, luna, bob = crew(F)
    site(coll, M, key=False, form=False)
    for v in coll.objects:
        pass
    # nothing spans the gap: only piers (voussoirs removed)
    for o in [o for o in coll.objects if o.name.startswith("v")]:
        bpy.data.objects.remove(o)
    clips.play(max_, "think", F(10), 120, hold_end=True); clips.play(luna, "point", F(40), 90, hold_end=True); clips.play(bob, "idle", F(0), 150, loops=2.5)
    mood(max_, F, [(0, "neutral"), (50, "worried"), (149, "worried")], look=(0.6, 0)); mood(luna, F, [(0, "neutral"), (60, "talk"), (149, "talk")], look=(-0.6, 0)); mood(bob, F, [(0, "neutral"), (149, "surprised")], look=(-0.6, 0))
    cam, tgt = stage.camera("cam", lens=28, loc=(0, -6.5, 1.0), target=(0, 0, 0.6), fstop=6.0)
    stage.cam_move(cam, tgt, F(0), F(149), (0, -5.2, 1.0), (0.2, -4.2, 0.9), (0, 0, 0.6), (0.1, 0, 0.6), 26, 28)


def scene_2(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, max_, luna, bob = crew(F)
    vs, fm = site(coll, M, key=False, form=True)
    for o in fm:                                    # form slides in from camera side
        o.location = (0, 3.5, 0); o.keyframe_insert("location", frame=F(0)); o.location = (0, 3.5, 0); o.keyframe_insert("location", frame=F(20))
        o.location = (0, 0, 0); o.keyframe_insert("location", frame=F(100))
    order = [0, 8, 1, 7, 2, 6, 3, 5]                # springing stones first, working up both sides
    for i, k in enumerate(order):
        drop(vs[k], F, 150 + i * 32)
    clips.play(luna, "explain", F(20), 400, hold_end=True); clips.play(max_, "point", F(120), 300, hold_end=True); clips.play(bob, "celebrate", F(400), 45)
    mood(luna, F, [(0, "talk"), (449, "happy")], look=(-0.6, 0)); mood(max_, F, [(0, "neutral"), (120, "focus"), (449, "happy")], look=(0.6, 0)); mood(bob, F, [(0, "neutral"), (300, "surprised"), (449, "happy")], look=(-0.6, 0))
    cam, tgt = stage.camera("cam", lens=28, loc=(0, -6.0, 1.0), target=(0, 0, 0.8), fstop=6.0)
    stage.cam_move(cam, tgt, F(0), F(449), (0.0, -5.0, 1.0), (0.0, -4.2, 1.0), (0, 0, 0.8), (0, 0, 0.95), 26, 30)


def scene_3(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, max_, luna, bob = crew(F)
    vs, fm = site(coll, M, key=True, form=True)
    drop(vs[N // 2], F, 80)                         # keystone locks in
    for o in fm:                                    # then the form is slid out toward the camera
        o.location = (0, 0, 0); o.keyframe_insert("location", frame=F(0)); o.keyframe_insert("location", frame=F(150))
        o.location = (0, 3.5, 0); o.keyframe_insert("location", frame=F(260))
    clips.play(luna, "point", F(20), 100, hold_end=True); clips.play(max_, "think", F(150), 100, hold_end=True)
    clips.play(bob, "worried", F(150), 60); clips.play(bob, "celebrate", F(280), 70)
    mood(luna, F, [(0, "talk"), (120, "focus"), (359, "happy")], look=(-0.6, 0)); mood(max_, F, [(0, "neutral"), (150, "worried"), (290, "surprised"), (359, "joy")], look=(0.6, 0)); mood(bob, F, [(0, "neutral"), (150, "worried"), (280, "joy"), (359, "joy")], look=(-0.6, 0))
    cam, tgt = stage.camera("cam", lens=28, loc=(0, -6.0, 1.0), target=(0, 0, 1.0), fstop=6.0)
    stage.cam_move(cam, tgt, F(0), F(150), (0.0, -4.4, 1.2), (0.0, -3.9, 1.2), (0, 0, 1.0), (0, 0, 1.2), 30, 32)
    stage.cam_move(cam, tgt, F(150), F(359), (0.0, -3.9, 1.2), (0.0, -4.6, 1.0), (0, 0, 1.2), (0, 0, 1.0), 32, 28)


def scene_4(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, max_, luna, bob = crew(F, golden=True)
    site(coll, M, key=True, form=False)
    load = bl.rbox("load", coll, M["steel"], (0.5, 0.45, 0.3), (0, 0, ZC + R1 + 0.15), bevel=0.03, seg=2)    # sits on the crown
    load.location = (0, 0, 5.0); load.keyframe_insert("location", frame=F(0)); load.keyframe_insert("location", frame=F(40))
    load.location = (0, 0, 0); load.keyframe_insert("location", frame=F(70))
    clips.play(max_, "celebrate", F(70), 150); clips.play(luna, "celebrate", F(80), 140); clips.play(bob, "celebrate", F(90), 130)
    for a in (max_, luna, bob):
        mood(a, F, [(0, "focus"), (70, "surprised"), (110, "joy"), (239, "joy")], look=(0.6, 0))
    cam, tgt = stage.camera("cam", lens=28, loc=(0, -6.0, 1.0), target=(0, 0, 1.0), fstop=6.0)
    stage.cam_move(cam, tgt, F(0), F(239), (-1.0, -4.8, 0.8), (1.0, -4.2, 1.1), (-0.2, 0, 1.0), (0.2, 0, 1.2), 26, 30, kind="out")


def scene_5(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard(golden=True)
    site(coll, M, key=True, form=False)
    for o in [o for o in coll.objects if o.name.startswith(("pier", "v"))]:
        o.location = (0, 3.0, 0)
    luna = character("Luna", 0.0, -2.2); max_ = character("Max", -1.15, -2.0, rz=-8); bob = character("Bob", 1.15, -2.0, rz=8)
    for a in (max_, luna, bob):
        clips.set_pose(a, clips.IDLE_A, F(0))
    clips.play(max_, "wave", F(0), 70); clips.play(bob, "celebrate", F(10), 80); clips.play(luna, "idle", F(0), 150, loops=2.5)
    for a in (max_, luna, bob):
        mood(a, F, [(0, "happy"), (60, "joy"), (149, "happy")], look=(0, 0.1))
    cam, tgt = stage.camera("cam", lens=36, loc=(0.0, -7.0, 1.0), target=(0.0, -2.1, 1.0), fstop=5.6)
    stage.cam_move(cam, tgt, F(0), F(149), (0.0, -7.2, 1.0), (0.0, -5.8, 0.95), (0.0, -2.1, 1.0), (0.0, -2.1, 1.0), 34, 34, kind="out")
