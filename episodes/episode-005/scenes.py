"""Episode 005 — pulleys. Demo plane XZ, camera at -Y. Hand-over-hand pulling: rope slides through the hands (cycles)."""
from __future__ import annotations
import math, sys
from pathlib import Path
import bpy
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl, props, stage
from pipeline.blender.kit import yard, character, local, mood
from pipeline.animation import clips

PZ = 1.8      # pulley height
RX = 0.14     # rope half-spacing


def rig(coll, M, x=0.0, bucket_s=0.3):
    for sx in (-0.75, 0.75):
        bl.rbox(f"post{sx}", coll, M["steel_dark"], (0.12, 0.14, 1.95), (x + sx, 0, 0.975), bevel=0.02, seg=1)
    bl.rbox("beam", coll, M["yellow"], (1.7, 0.16, 0.14), (x, 0, 1.97), bevel=0.03, seg=2)
    bl.rbox("hanger", coll, M["steel_dark"], (0.1, 0.1, 0.2), (x, 0, 1.87), bevel=0.01, seg=1)
    bl.cylinder("pulley", coll, M["steel"], 0.15, 0.08, (x, 0, PZ), rot=(math.pi / 2, 0, 0), seg=28)
    bl.cylinder("pulley_hub", coll, M["charcoal"], 0.05, 0.1, (x, 0, PZ), rot=(math.pi / 2, 0, 0), seg=12)
    pl_l = bpy.data.objects.new("pl_l", None); pr = bpy.data.objects.new("pl_r", None); end = bpy.data.objects.new("rope_end", None)
    for o, loc in ((pl_l, (x - RX, 0, PZ)), (pr, (x + RX, 0, PZ)), (end, (x + RX, 0, 0.03))):
        coll.objects.link(o); o.location = loc
    bk = bl.rbox("bucket", coll, M["orange"], (bucket_s, bucket_s, 0.3), (0, 0, 0), bevel=0.04, seg=3)
    for i in range(3):
        br = bl.rbox(f"brick{i}", coll, M["rock"], (0.12, 0.08, 0.05), (-0.08 + i * 0.08, 0, 0.17 + 0.0), bevel=0.01, seg=1); br.parent = bk
    for sy in (-0.15, 0.15):
        pst = bl.rbox(f"bail_post{sy}", coll, M["steel"], (0.03, 0.03, 0.3), (0, sy, 0.3), bevel=0.005, seg=1); pst.parent = bk
    bail = bl.rbox("bail", coll, M["steel"], (0.04, 0.34, 0.04), (0, 0, 0.45), bevel=0.01, seg=1); bail.parent = bk
    hook = bpy.data.objects.new("hook", None); coll.objects.link(hook); hook.parent = bk; hook.location = (0, 0, 0.47)
    props.cable(coll, M, "rope_l", pl_l, hook, r=0.014)
    props.cable(coll, M, "rope_r", pr, end, r=0.014)

    def bucket_z(z, f):
        bk.location = (x - RX, 0, z + 0.15); bk.keyframe_insert("location", frame=f)   # z = bucket bottom
    return bucket_z, x


def pull(arm, bz, x, F, f0, n_cycles, z0=0.15, rise=0.33, cyc=36, zhi=0.78, zlo=0.45, pause=0):
    """Hand-over-hand pulls. Returns (end_frame, bucket_z_end, worst_overreach)."""
    worst = -9
    z = z0
    f = f0
    for k in range(n_cycles):
        for i in range(0, 25, 3):
            t = i / 24; e = t * t * (3 - 2 * t)
            hz = zhi + (zlo - zhi) * e
            bz(z + rise * e, F(f + i))
            for sd, y in (("L", -0.13), ("R", 0.13)):
                worst = max(worst, clips.reach(arm, sd, local(arm, (x + RX, y, hz)), F(f + i)))
        z += rise
        for i in range(27, cyc + 1, 3):
            t = (i - 24) / (cyc - 24)
            hz = zlo + (zhi - zlo) * t
            bz(z, F(f + i))
            for sd, y in (("L", -0.13), ("R", 0.13)):
                worst = max(worst, clips.reach(arm, sd, local(arm, (x + RX, y, hz)), F(f + i)))
        f += cyc
    return f, z, worst


def stand_pull(arm, x, F, f):
    arm.location = (x + RX + 0.2, 0, 0); arm.rotation_euler = (0, 0, math.radians(-90))
    arm.keyframe_insert("location", frame=F(f)); arm.keyframe_insert("rotation_euler", frame=F(f))
    bpy.context.view_layer.update()


def _sc(l, t, k=0.6):
    return tuple(t[i] + (l[i] - t[i]) * k for i in range(3))


def cam_to(cam, tgt, F, f0, f1, l0, l1, t0, t1, lens0=34, lens1=34, kind="inout"):
    stage.cam_move(cam, tgt, F(f0), F(f1), _sc(l0, t0), _sc(l1, t1), t0, t1, lens0, lens1, kind=kind)


def scene_1(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard()
    for i in range(7):   # tall brick wall
        bl.rbox(f"wall{i}", coll, M["rock"] if i % 2 else M["concrete"], (1.4, 0.4, 0.22), (1.6, 0, 0.11 + i * 0.22), bevel=0.02, seg=1)
    bz, x = rig(coll, M, x=-0.3)
    bz(0.0, F(0))
    max_ = character("Max", 0, 0); bob = character("Bob", -1.6, 0.5, face=(-0.3, 0))
    for a in (max_, bob):
        clips.set_pose(a, clips.IDLE_A, F(0))
    max_.location = (-0.3 - RX - 0.2, 0, 0); max_.rotation_euler = (0, 0, math.radians(90)); max_.keyframe_insert("location", frame=F(0)); max_.keyframe_insert("rotation_euler", frame=F(0))
    bpy.context.view_layer.update()
    worst = -9
    for i in range(0, 100, 6):
        f = F(30 + i); up = 0.03 if (i // 6) % 2 else 0.0
        bz(up, f)
        for sd, y in (("L", 0.13), ("R", -0.13)):
            worst = max(worst, clips.reach(max_, sd, local(max_, (-0.3 - RX + 0.0, y, 0.45 + up)), f))
    bz(0.0, F(135))
    clips.play(max_, "worried", F(130), 19, hold_end=True); clips.play(bob, "worried", F(70), 79, hold_end=True)
    mood(max_, F, [(0, "neutral"), (30, "focus"), (100, "worried"), (149, "worried")], look=(0.4, 0.4))
    mood(bob, F, [(0, "neutral"), (60, "surprised"), (110, "worried"), (149, "worried")], look=(0.6, 0.4))
    print("OVERREACH", worst)
    cam, tgt = stage.camera("cam", lens=28, loc=(0, -6, 1.0), target=(0.2, 0, 0.9), fstop=6.0)
    cam_to(cam, tgt, F, 0, 149, (0.0, -6.5, 0.8), (0.3, -5.6, 1.1), (0.2, 0, 0.8), (0.3, 0, 1.1), 26, 28)


def scene_2(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard()
    bz, x = rig(coll, M, x=0.0)
    bz(0.0, F(0))
    luna = character("Luna", 1.0, 0.0); max_ = character("Max", -1.6, 0.9, face=(-0.3, 0))
    for a in (luna, max_):
        clips.set_pose(a, clips.IDLE_A, F(0))
    luna.location = (1.5, 0.5, 0); luna.rotation_euler = (0, 0, 0); luna.keyframe_insert("location", frame=F(0)); luna.keyframe_insert("rotation_euler", frame=F(0))
    clips.play(luna, "point", F(10), 130)
    clips.play(max_, "idle", F(0), 150, loops=2.5)
    luna.keyframe_insert("location", frame=F(140)); luna.keyframe_insert("rotation_euler", frame=F(140))
    stand_pull(luna, 0.0, F, 160)
    end, z, w = pull(luna, bz, 0.0, F, 165, 3, rise=0.33)
    bz(z, F(449))
    clips.play(max_, "celebrate", F(400), 45)
    mood(luna, F, [(0, "talk"), (160, "focus"), (330, "happy"), (449, "joy")], look=(0.4, 0.3))
    mood(max_, F, [(0, "neutral"), (170, "think"), (330, "surprised"), (400, "joy"), (449, "happy")], look=(0.6, 0.5))
    print("OVERREACH", w)
    cam, tgt = stage.camera("cam", lens=28, loc=(0, -6, 1.0), target=(0.0, 0, 0.9), fstop=6.0)
    cam_to(cam, tgt, F, 0, 160, (0.3, -6.5, 1.0), (0.4, -5.8, 1.0), (0.0, 0, 0.9), (0.1, 0, 1.0), 26, 28)
    cam_to(cam, tgt, F, 160, 449, (0.4, -5.8, 1.0), (0.2, -5.4, 1.2), (0.1, 0, 1.0), (0.0, 0, 1.2), 28, 30)


def scene_3(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard()
    bz, x = rig(coll, M, x=0.0, bucket_s=0.34)
    bz(0.0, F(0))
    bob = character("Bob", 0, 0); max_ = character("Max", -1.7, 0.9, face=(-0.3, 0)); luna = character("Luna", 1.7, 0.9, face=(0.3, 0))
    for a in (bob, max_, luna):
        clips.set_pose(a, clips.IDLE_A, F(0))
    bob.location = (1.0, 0.6, 0); bob.rotation_euler = (0, 0, 0); bob.keyframe_insert("location", frame=F(0)); bob.keyframe_insert("rotation_euler", frame=F(0))
    bob.keyframe_insert("location", frame=F(40)); bob.keyframe_insert("rotation_euler", frame=F(40))
    stand_pull(bob, 0.0, F, 70)
    end, z, w = pull(bob, bz, 0.0, F, 75, 4, rise=0.3, cyc=40)
    bz(z, F(359))
    clips.play(luna, "point", F(40), 100); clips.play(max_, "idle", F(0), 100, loops=2)
    clips.play(max_, "celebrate", F(end - 75 + 80), 60) if end - 75 + 140 < 359 else None
    mood(bob, F, [(0, "neutral"), (70, "focus"), (240, "happy"), (359, "happy")], look=(0.4, 0.4))
    mood(max_, F, [(0, "neutral"), (120, "surprised"), (260, "joy"), (359, "happy")], look=(0.6, 0.5))
    mood(luna, F, [(0, "happy"), (150, "talk"), (359, "happy")], look=(-0.4, 0.4))
    print("OVERREACH", w)
    cam, tgt = stage.camera("cam", lens=28, loc=(0, -6, 1.0), target=(0.0, 0, 0.9), fstop=7.0)
    cam_to(cam, tgt, F, 0, 359, (0.8, -7.2, 1.0), (0.0, -5.4, 1.2), (0.2, 0, 0.9), (0.0, 0, 1.1), 26, 30)


def scene_4(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard(golden=True)
    bz, x = rig(coll, M, x=0.0)
    bz(0.0, F(0))
    max_ = character("Max", 0, 0); bob = character("Bob", -1.6, 0.9, face=(-0.3, 0)); luna = character("Luna", 1.7, 0.9, face=(0.3, 0))
    for a in (bob, max_, luna):
        clips.set_pose(a, clips.IDLE_A, F(0))
    stand_pull(max_, 0.0, F, 0)
    end, z, w = pull(max_, bz, 0.0, F, 5, 3, rise=0.33)
    bz(z, F(239))
    for a, f in ((bob, 100), (luna, 110)):
        clips.play(a, "celebrate", F(f), 100)
    clips.play(max_, "celebrate", F(125), 100)
    mood(max_, F, [(0, "focus"), (110, "happy"), (130, "joy"), (239, "joy")], look=(0.4, 0.4))
    mood(bob, F, [(0, "neutral"), (95, "joy"), (239, "joy")], look=(0.6, 0.4))
    mood(luna, F, [(0, "neutral"), (105, "joy"), (239, "joy")], look=(-0.6, 0.4))
    print("OVERREACH", w)
    cam, tgt = stage.camera("cam", lens=28, loc=(0, -6, 1.0), target=(0.0, 0, 0.9), fstop=6.0)
    cam_to(cam, tgt, F, 0, 239, (0.3, -6.0, 0.8), (0.0, -5.2, 1.0), (0.0, 0, 0.9), (0.0, 0, 1.1), 26, 30, kind="out")


def scene_5(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard(golden=True)
    bz, x = rig(coll, M, x=2.4)
    bz(1.0, F(0))
    luna = character("Luna", 0.0, -2.2); max_ = character("Max", -1.15, -2.0, rz=-8); bob = character("Bob", 1.15, -2.0, rz=8)
    for a in (max_, luna, bob):
        clips.set_pose(a, clips.IDLE_A, F(0))
    clips.play(max_, "wave", F(0), 70); clips.play(bob, "celebrate", F(10), 80); clips.play(luna, "idle", F(0), 150, loops=2.5)
    for a in (max_, luna, bob):
        mood(a, F, [(0, "happy"), (60, "joy"), (149, "happy")], look=(0, 0.1))
    cam, tgt = stage.camera("cam", lens=36, loc=(0.0, -7.0, 1.0), target=(0.0, -2.1, 1.0), fstop=5.6)
    cam_to(cam, tgt, F, 0, 149, (0.0, -7.2, 1.0), (0.0, -5.8, 0.95), (0.0, -2.1, 1.0), (0.0, -2.1, 1.0), 34, 34, kind="out")
