"""Episode 003 — wide bases. Demo plane XZ, camera at -Y. Chibi characters: pushers stand at the tower and use both hands."""
from __future__ import annotations
import math, sys
from pathlib import Path
import bpy
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl, props, stage
from pipeline.blender.kit import yard, character, local, mood
from pipeline.animation import clips

BH = 0.3     # block height


def tower(coll, M, name, x, widths, mats, legs=None):
    """Stack of blocks (bottom first) with pivot at the bottom +x corner. Returns (set_angle, face_x(a, z), corner_x, ext)."""
    wb = widths[0] if legs is None else legs["base"]
    px = x + wb / 2
    piv = bpy.data.objects.new(f"{name}_pivot", None); coll.objects.link(piv); piv.location = (px, 0, 0)
    for i, (w, m) in enumerate(zip(widths, mats)):
        b = bl.rbox(f"{name}_b{i}", coll, m, (w, 0.3, BH), (0, 0, 0), bevel=0.03, seg=2)
        b.parent = piv; b.location = (-wb / 2 + 0.0, 0, BH / 2 + i * BH)
    ext_objs = []
    if legs:
        for sd in (-1, 1):
            lg = bl.rbox(f"{name}_leg{sd}", coll, M["orange"], (0.5, 0.34, 0.14), (0, 0, 0), bevel=0.02, seg=2)
            lg.parent = piv; lg.location = (-wb / 2, 0, 0.07)
            ext_objs.append((sd, lg))
    corner = [px]

    def set_angle(deg, f):
        piv.rotation_euler = (0, math.radians(deg), 0); piv.keyframe_insert("rotation_euler", frame=f)

    def set_pivot_x(xx, f):
        piv.location = (xx, 0, 0); piv.keyframe_insert("location", frame=f)

    def face_x(deg, z, side=-1):
        """world x of the tower's -x face at height z (side=-1) for tilt deg, given current pivot x."""
        a = math.radians(deg)
        rx = -wb * 0.5 - (wb * 0.5 if False else 0)
        lx = side * widths[min(len(widths) - 1, int(z // BH))] / 2 - wb / 2 + 0.0
        return piv.location.x + lx * math.cos(a) + z * math.sin(a)

    def extend(t, f, reach=0.55):
        """outriggers: legs slide outward (t 0..1); pivot moves to the extended +x leg end."""
        for sd, lg in ext_objs:
            lg.location = (-wb / 2 + sd * (0.1 + reach * t), 0, 0.07)
            lg.keyframe_insert("location", frame=f)
    return set_angle, face_x, px, extend, piv, set_pivot_x


def topple(set_angle, f0, n=26):
    for i in range(n + 1):
        t = i / n
        set_angle(88.5 * t * t, f0 + i)
    for k, (dt, a) in enumerate(((3, 85.5), (6, 88.5), (9, 87.5), (12, 88.5))):
        set_angle(a, f0 + n + dt)


def wobble(set_angle, f0, amp=3.0, n=48):
    for i in range(0, n + 1, 2):
        set_angle(amp * math.exp(-i / 18) * math.sin(i * 0.5), f0 + i)


def lean_to(set_angle, f0, f1, a0, a1):
    for i in range(0, f1 - f0 + 1, 2):
        t = i / max(1, f1 - f0)
        set_angle(a0 + (a1 - a0) * t * t * (3 - 2 * t), f0 + i)


def pusher(arm, face, tower_face_x, F, f0, f1, z=0.55, a_fn=None, lean=None):
    """Both hands on the tower's -x face. Hands follow the face for angles in `lean(f)` (default static)."""
    worst = -9
    for f in range(f0, f1 + 1, 3):
        xx = tower_face_x(lean(f) if lean else 0.0, z)
        for s, y in (("L", 0.13), ("R", -0.13)):
            worst = max(worst, clips.reach(arm, s, local(arm, (xx, y, z)), F(f)))
    return worst


def stand_left_of(arm, face_x0, F, f, off=0.2):
    arm.location = (face_x0 - off, 0, 0); arm.rotation_euler = (0, 0, math.radians(90))
    arm.keyframe_insert("location", frame=F(f)); arm.keyframe_insert("rotation_euler", frame=F(f))
    bpy.context.view_layer.update()


def _sc(l, t, k=0.6):
    return tuple(t[i] + (l[i] - t[i]) * k for i in range(3))


def cam_to(cam, tgt, F, f0, f1, l0, l1, t0, t1, lens0=34, lens1=34, kind="inout"):
    stage.cam_move(cam, tgt, F(f0), F(f1), _sc(l0, t0), _sc(l1, t1), t0, t1, lens0, lens1, kind=kind)


def mats(M, n=5):
    seq = [M["yellow"], M["steel"], M["blue"], M["orange"], M["white"]]
    return [seq[i % 5] for i in range(n)]


def scene_1(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard()
    st, fx, px, ext, piv, spx = tower(coll, M, "tall", 0.4, [0.3] * 5, mats(M))
    max_ = character("Max", 0.0, 0.0); bob = character("Bob", 1.5, 0.5, face=(0.4, 0))
    for a in (max_, bob):
        clips.set_pose(a, clips.IDLE_A, F(0))
    stand_left_of(max_, 0.4 - 0.15, F, 0)
    st(0, F(0))
    w = pusher(max_, None, fx, F, 30, 66)
    # push 66..72 then tower topples
    topple(st, F(68))
    clips.play(bob, "worried", F(70), 79, hold_end=True)
    clips.play(max_, "worried", F(78), 40, hold_end=True)
    mood(max_, F, [(0, "neutral"), (30, "focus"), (70, "surprised"), (110, "worried"), (149, "worried")], look=(0.6, 0.2))
    mood(bob, F, [(0, "neutral"), (60, "neutral"), (95, "surprised"), (149, "worried")], look=(-0.5, 0.2))
    print("OVERREACH", w)
    cam, tgt = stage.camera("cam", lens=30, loc=(0.4, -6.0, 1.1), target=(0.5, 0, 0.75), fstop=6.0)
    cam_to(cam, tgt, F, 0, 149, (0.2, -6.4, 1.1), (0.9, -5.2, 0.9), (0.4, 0, 0.75), (0.8, 0, 0.5), 28, 30)


def two_towers(coll, M):
    nar = tower(coll, M, "nar", -0.9, [0.3] * 5, mats(M))
    wide = tower(coll, M, "wide", 0.9, [0.9, 0.75, 0.6, 0.45, 0.3], mats(M))
    return nar, wide


def scene_2(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard()
    nar, wide = two_towers(coll, M)
    luna = character("Luna", 0.0, 0.9, rz=0); max_ = character("Max", 0.0, 0.0)
    for a in (luna, max_):
        clips.set_pose(a, clips.IDLE_A, F(0))
    nar[0](0, F(0)); wide[0](0, F(0))
    clips.play(luna, "point", F(160), 140)
    clips.play(luna, "idle", F(0), 150, loops=2.5)
    # Max pushes the wide tower's -x face (x=0.9-0.45 .. top-block narrower; push at z=0.55 on 2nd block)
    wface = 0.9 - 0.75 / 2
    max_.location = (-0.1, 0, 0); max_.rotation_euler = (0, 0, 0)
    for f in (0, 290):
        max_.keyframe_insert("location", frame=F(f)); max_.keyframe_insert("rotation_euler", frame=F(f))
    max_.location = (wface - 0.2, 0, 0); max_.rotation_euler = (0, 0, math.radians(90))
    max_.keyframe_insert("location", frame=F(315)); max_.keyframe_insert("rotation_euler", frame=F(315))
    bpy.context.view_layer.update()
    wobble(wide[0], F(345), 3.5)
    w = pusher(max_, None, lambda a, z: wface, F, 318, 350)
    clips.play(max_, "think", F(400), 40)
    mood(luna, F, [(0, "talk"), (160, "talk"), (300, "happy"), (449, "happy")], look=(0.3, 0))
    mood(max_, F, [(0, "worried"), (160, "think"), (320, "focus"), (360, "happy"), (449, "joy")], look=(0.6, 0))
    print("OVERREACH", w)
    cam, tgt = stage.camera("cam", lens=30, loc=(0, -6, 1.2), target=(0, 0, 0.7), fstop=6.0)
    cam_to(cam, tgt, F, 0, 300, (0, -6.5, 1.1), (0.1, -5.8, 1.0), (0, 0, 0.7), (0.1, 0, 0.7), 26, 28)
    cam_to(cam, tgt, F, 300, 449, (0.1, -5.8, 1.0), (0.6, -4.8, 0.9), (0.1, 0, 0.7), (0.5, 0, 0.6), 28, 32)


def scene_3(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard()
    st, fx, px, ext, piv, spx = tower(coll, M, "mast", 0.0, [0.3] * 5, mats(M), legs=dict(base=0.3))
    bob = character("Bob", 0.0, 0.0); max_ = character("Max", -1.9, 0.8, face=(-0.2, 0)); luna = character("Luna", 1.4, 0.9, rz=0)
    for a in (bob, max_, luna):
        clips.set_pose(a, clips.IDLE_A, F(0))
    st(0, F(0)); ext(0, F(0))
    bob.location = (-0.6, 0.45, 0); bob.rotation_euler = (0, 0, math.radians(60)); bob.keyframe_insert("location", frame=F(0)); bob.keyframe_insert("rotation_euler", frame=F(0))
    clips.play(bob, "operate", F(60), 200)
    clips.play(luna, "point", F(40), 110)
    clips.play(max_, "idle", F(0), 200, loops=3.5)
    for i in range(0, 121, 4):
        t = i / 120
        e = t * t * (3 - 2 * t)
        ext(e, F(120 + i))
    ext(1, F(359)); ext(1, F(240))
    clips.play(max_, "celebrate", F(260), 60)
    mood(bob, F, [(0, "neutral"), (60, "focus"), (250, "happy"), (359, "happy")], look=(0.4, 0))
    mood(max_, F, [(0, "neutral"), (130, "surprised"), (260, "joy"), (359, "happy")], look=(0.6, 0))
    mood(luna, F, [(0, "happy"), (150, "talk"), (359, "happy")], look=(-0.3, 0))
    cam, tgt = stage.camera("cam", lens=30, loc=(0.2, -6.5, 1.3), target=(0.0, 0, 0.7), fstop=7.0)
    cam_to(cam, tgt, F, 0, 359, (0.8, -7.2, 1.6), (-0.2, -5.0, 0.9), (0.0, 0, 0.7), (0.0, 0, 0.55), 30, 34)


def scene_4(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard(golden=True)
    st, fx, px, ext, piv, spx = tower(coll, M, "mast", 0.0, [0.3] * 5, mats(M), legs=dict(base=0.3))
    ext(1, F(0))
    max_ = character("Max", -0.5, 0.0, rz=90); bob = character("Bob", 1.5, 0.6, face=(0.2, 0)); luna = character("Luna", -1.5, 0.8, face=(-0.2, 0))
    for a in (bob, max_, luna):
        clips.set_pose(a, clips.IDLE_A, F(0))
    stand_left_of(max_, -0.15, F, 0)
    lean = lambda f: 0.0
    w = pusher(max_, None, fx, F, 20, 60)
    wobble(st, F(40), 4.0, 56)
    clips.play(bob, "celebrate", F(110), 100); clips.play(luna, "celebrate", F(120), 100)
    clips.play(max_, "celebrate", F(100), 120)
    mood(max_, F, [(0, "focus"), (60, "surprised"), (100, "joy"), (239, "joy")], look=(0.5, 0.1))
    mood(bob, F, [(0, "neutral"), (90, "joy"), (239, "joy")], look=(-0.4, 0))
    mood(luna, F, [(0, "neutral"), (90, "joy"), (239, "joy")], look=(0.4, 0))
    print("OVERREACH", w)
    cam, tgt = stage.camera("cam", lens=30, loc=(0.3, -6.0, 1.0), target=(0.2, 0, 0.7), fstop=6.0)
    cam_to(cam, tgt, F, 0, 239, (0.0, -6.0, 0.8), (0.6, -5.0, 1.0), (0.1, 0, 0.7), (0.3, 0, 0.7), 28, 32, kind="out")


def scene_5(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard(golden=True)
    st, fx, px, ext, piv, spx = tower(coll, M, "mast", 0.6, [0.3] * 5, mats(M), legs=dict(base=0.3))
    ext(1, F(0))
    luna = character("Luna", -0.6, -2.6); max_ = character("Max", -1.75, -2.4, rz=-8); bob = character("Bob", 0.55, -2.4, rz=8)
    for a in (max_, luna, bob):
        clips.set_pose(a, clips.IDLE_A, F(0))
    clips.play(max_, "wave", F(0), 70); clips.play(bob, "celebrate", F(10), 80); clips.play(luna, "idle", F(0), 150, loops=2.5)
    for a in (max_, luna, bob):
        mood(a, F, [(0, "happy"), (60, "joy"), (149, "happy")], look=(0, 0.1))
    cam, tgt = stage.camera("cam", lens=36, loc=(-0.6, -7.4, 1.0), target=(-0.6, -2.5, 1.0), fstop=5.6)
    cam_to(cam, tgt, F, 0, 149, (-0.6, -7.6, 1.0), (-0.6, -6.2, 0.95), (-0.6, -2.5, 1.0), (-0.6, -2.5, 1.0), 34, 34, kind="out")
