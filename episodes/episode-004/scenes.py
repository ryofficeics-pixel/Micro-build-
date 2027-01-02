"""Episode 004 — ramps. Demo plane XZ, camera at -Y. Pushers stand on the ramp surface and hold the crate's top-rear edge."""
from __future__ import annotations
import math, sys
from pathlib import Path
import bpy
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl, props, stage
from pipeline.blender.kit import yard, character, local, mood
from pipeline.animation import clips


def ramp(coll, M, name, x0, x1, rise, width=0.8, plat=1.0):
    """Board from (x0,0) to (x1,rise) + platform block after x1. Returns surface height fn h(x) and slope angle (rad)."""
    props.bar(f"{name}_board", coll, M["timber"], (x0, 0, 0.0), (x1, 0, rise - 0.04), w=width, h=0.08)
    # fill under the board with a wedge-like stack of support posts
    for t in (0.35, 0.7):
        xx = x0 + (x1 - x0) * t
        hh = rise * t
        bl.rbox(f"{name}_post{t}", coll, M["steel_dark"], (0.08, width * 0.8, max(0.02, hh - 0.04)), (xx, 0, (hh - 0.04) / 2), bevel=0.01, seg=1)
    bl.rbox(f"{name}_platform", coll, M["concrete"], (plat, width + 0.1, rise), (x1 + plat / 2, 0, rise / 2), bevel=0.02, seg=1)
    th = math.atan2(rise, x1 - x0)

    def h(x):
        if x <= x0:
            return 0.0
        if x >= x1:
            return rise
        return (x - x0) / (x1 - x0) * rise
    return h, th


def crate(coll, M, name, s=0.55, mat=None):
    c = bl.rbox(name, coll, mat or M["orange"], (s, s, s), (0, 0, s / 2), bevel=0.05, seg=3)
    bl.rbox(f"{name}_band", coll, M["charcoal"], (s * 1.02, s * 0.12, s * 1.02), (0, 0, 0), bevel=0.01, seg=1).parent = c
    return c


def place_crate(c, x, h, th, s, f, x0, x1):
    """Keyframe crate resting on the surface at x (tilt follows the slope on the ramp)."""
    k = 0.0 if x <= x0 - 0.15 or x >= x1 + 0.15 else 1.0
    ang = -th * k
    c.location = (x, 0, h(x) + s / 2 * (1.0 if k == 0 else 1.0) + (s / 2) * (1 / math.cos(th) - 1) * k)
    c.rotation_euler = (0, ang, 0)
    c.keyframe_insert("location", frame=f); c.keyframe_insert("rotation_euler", frame=f)


def push_path(arm, c, h, th, s, F, f0, f1, xa, xb, x0, x1, step=3, hands="LR", ease=True):
    """Move crate from xa to xb; pusher follows on the surface, hands on the crate's top-rear edge. Returns max overreach."""
    worst = -9
    n = max(1, (f1 - f0) // step)
    for i in range(n + 1):
        t = i / n
        e = t * t * (3 - 2 * t) if ease else t
        x = xa + (xb - xa) * e
        f = F(f0 + i * step)
        place_crate(c, x, h, th, s, f, x0, x1)
        xp = x - s / 2 - 0.2
        arm.location = (xp, 0, h(xp)); arm.rotation_euler = (0, 0, math.radians(90))
        arm.keyframe_insert("location", frame=f); arm.keyframe_insert("rotation_euler", frame=f)
        bpy.context.view_layer.update()
        for sd, y in (("L", 0.13), ("R", -0.13)):
            if sd in hands:
                tgt = (x - s / 2 + 0.0, y, h(x) + s * 0.92 + (s / 2) * (1 / math.cos(th) - 1))
                worst = max(worst, clips.reach(arm, sd, local(arm, tgt), f))
    return worst


def _sc(l, t, k=0.6):
    return tuple(t[i] + (l[i] - t[i]) * k for i in range(3))


def cam_to(cam, tgt, F, f0, f1, l0, l1, t0, t1, lens0=34, lens1=34, kind="inout"):
    stage.cam_move(cam, tgt, F(f0), F(f1), _sc(l0, t0), _sc(l1, t1), t0, t1, lens0, lens1, kind=kind)


def scene_1(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard()
    bl.rbox("platform", coll, M["concrete"], (1.2, 0.9, 0.6), (1.3, 0, 0.3), bevel=0.02, seg=1)
    c = crate(coll, M, "crate")
    c.location = (0.0, 0, 0.275); c.keyframe_insert("location", frame=F(0))
    max_ = character("Max", -0.45, 0.0, rz=90); bob = character("Bob", -1.6, 0.5, face=(0, 0))
    for a in (max_, bob):
        clips.set_pose(a, clips.IDLE_A, F(0))
    worst = -9
    for i in range(0, 100, 6):
        f = F(30 + i)
        up = 0.03 if (i // 6) % 2 else 0.0
        c.location = (0, 0, 0.275 + up); c.keyframe_insert("location", frame=f)
        for sd, y in (("L", 0.13), ("R", -0.13)):
            worst = max(worst, clips.reach(max_, sd, local(max_, (-0.2, y, 0.5 + up)), f))
    c.location = (0, 0, 0.275); c.keyframe_insert("location", frame=F(135))
    clips.play(max_, "worried", F(130), 19, hold_end=True)
    clips.play(bob, "worried", F(70), 79, hold_end=True)
    mood(max_, F, [(0, "neutral"), (30, "focus"), (100, "worried"), (149, "worried")], look=(0.6, 0.1))
    mood(bob, F, [(0, "neutral"), (60, "surprised"), (110, "worried"), (149, "worried")], look=(0.6, 0.2))
    print("OVERREACH", worst)
    cam, tgt = stage.camera("cam", lens=30, loc=(0.2, -6.0, 1.1), target=(0.3, 0, 0.6), fstop=6.0)
    cam_to(cam, tgt, F, 0, 149, (0.0, -6.5, 1.0), (0.4, -5.2, 0.9), (0.3, 0, 0.6), (0.5, 0, 0.5), 28, 30)


def scene_2(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard()
    hS, thS = ramp(coll, M, "steep", -2.3, -1.95, 0.3, plat=0.5)
    hG, thG = ramp(coll, M, "gentle", 0.0, 1.2, 0.3, plat=0.6)
    s = 0.25
    b1 = crate(coll, M, "blk1", s, M["yellow"]); b2 = crate(coll, M, "blk2", s, M["yellow"])
    luna = character("Luna", 0, 0); max_ = character("Max", -0.9, 1.0, face=(-1.3, 0))
    clips.set_pose(luna, clips.IDLE_A, F(0)); clips.set_pose(max_, clips.IDLE_A, F(0))
    place_crate(b1, -2.5, hS, thS, s, F(0), -2.3, -1.95); place_crate(b2, -0.45, hG, thG, s, F(0), 0.0, 1.2)
    luna.location = (-2.95, 0, 0); luna.rotation_euler = (0, 0, math.radians(90)); luna.keyframe_insert("location", frame=F(0)); luna.keyframe_insert("rotation_euler", frame=F(0))
    clips.play(luna, "point", F(10), 130)
    clips.play(max_, "idle", F(0), 150, loops=2.5)
    # steep ramp (150-280): she pushes but the block only creeps; then walks to the gentle ramp (280-320); pushes it up (330-440)
    w = push_path(luna, b1, hS, thS, s, F, 150, 190, -2.5, -2.38, -2.3, -1.95)
    w = max(w, push_path(luna, b1, hS, thS, s, F, 190, 270, -2.38, -2.34, -2.3, -1.95))
    luna.location = (-2.8, 0, 0); luna.keyframe_insert("location", frame=F(272))
    luna.location = (-0.7, 0, 0); luna.keyframe_insert("location", frame=F(325))
    w = max(w, push_path(luna, b2, hG, thG, s, F, 330, 440, -0.45, 1.5, 0.0, 1.2))
    clips.play(max_, "celebrate", F(405), 40)
    mood(luna, F, [(0, "talk"), (150, "focus"), (280, "worried"), (330, "think"), (440, "joy"), (449, "happy")], look=(0.6, 0))
    mood(max_, F, [(0, "neutral"), (150, "think"), (330, "surprised"), (400, "joy"), (449, "happy")], look=(-0.3, 0))
    print("OVERREACH", w)
    cam, tgt = stage.camera("cam", lens=30, loc=(-1.5, -6, 1.2), target=(-1.8, 0, 0.5), fstop=6.0)
    cam_to(cam, tgt, F, 0, 150, (-1.6, -6.5, 1.2), (-2.1, -5.2, 0.9), (-1.6, 0, 0.5), (-2.2, 0, 0.45), 28, 30)
    cam_to(cam, tgt, F, 150, 330, (-2.1, -5.2, 0.9), (-1.5, -5.2, 0.9), (-2.2, 0, 0.45), (-1.4, 0, 0.45), 30, 30)
    cam_to(cam, tgt, F, 330, 449, (-0.9, -5.4, 0.9), (0.4, -5.2, 0.9), (-0.9, 0, 0.5), (0.5, 0, 0.5), 30, 30)


def long_ramp(coll, M):
    return ramp(coll, M, "long", -1.2, 1.2, 0.6, width=0.9, plat=1.1)


def scene_3(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard()
    h, th = long_ramp(coll, M)
    c = crate(coll, M, "crate"); s = 0.55
    bob = character("Bob", 0, 0); max_ = character("Max", -0.2, 1.1, face=(0.4, 0)); luna = character("Luna", 0.9, 1.1, face=(0.4, 0))
    for a in (bob, max_, luna):
        clips.set_pose(a, clips.IDLE_A, F(0))
    place_crate(c, -1.7, h, th, s, F(0), -1.2, 1.2)
    bob.location = (-2.2, 0, 0); bob.rotation_euler = (0, 0, math.radians(90)); bob.keyframe_insert("location", frame=F(0)); bob.keyframe_insert("rotation_euler", frame=F(0))
    w = push_path(bob, c, h, th, s, F, 60, 300, -1.7, 1.75, -1.2, 1.2)
    place_crate(c, 1.75, h, th, s, F(359), -1.2, 1.2)
    clips.play(max_, "idle", F(0), 200, loops=3.5); clips.play(luna, "point", F(40), 110)
    clips.play(max_, "celebrate", F(300), 55); clips.play(luna, "celebrate", F(310), 45)
    mood(bob, F, [(0, "neutral"), (60, "focus"), (300, "happy"), (359, "happy")], look=(0.5, 0))
    mood(max_, F, [(0, "neutral"), (100, "surprised"), (300, "joy"), (359, "happy")], look=(0.5, 0))
    mood(luna, F, [(0, "happy"), (150, "talk"), (359, "happy")], look=(0.5, 0))
    print("OVERREACH", w)
    cam, tgt = stage.camera("cam", lens=30, loc=(-1.0, -6, 1.2), target=(-0.8, 0, 0.5), fstop=7.0)
    cam_to(cam, tgt, F, 0, 60, (-1.2, -6.8, 1.2), (-1.4, -5.4, 1.0), (-0.8, 0, 0.5), (-1.4, 0, 0.5), 28, 30)
    cam_to(cam, tgt, F, 60, 300, (-1.4, -5.4, 1.0), (1.2, -5.4, 1.0), (-1.4, 0, 0.5), (1.2, 0, 0.7), 30, 30)
    cam_to(cam, tgt, F, 300, 359, (1.2, -5.4, 1.0), (0.9, -4.8, 0.9), (1.2, 0, 0.7), (1.0, 0, 0.8), 30, 32)


def scene_4(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard(golden=True)
    h, th = long_ramp(coll, M)
    s = 0.55
    c1 = crate(coll, M, "crate"); c2 = crate(coll, M, "crate2", 0.4, M["blue"])
    place_crate(c1, 1.75, h, th, s, F(0), -1.2, 1.2)
    max_ = character("Max", 0, 0); bob = character("Bob", 1.75, 1.0, face=(1.75, 0)); luna = character("Luna", 0.6, 1.1, face=(0.2, 0))
    for a in (bob, max_, luna):
        clips.set_pose(a, clips.IDLE_A, F(0))
    place_crate(c2, -1.6, h, th, 0.4, F(0), -1.2, 1.2)
    max_.location = (-2.0, 0, 0); max_.rotation_euler = (0, 0, math.radians(90)); max_.keyframe_insert("location", frame=F(0)); max_.keyframe_insert("rotation_euler", frame=F(0))
    w = push_path(max_, c2, h, th, 0.4, F, 20, 150, -1.6, 0.0 + 1.1, -1.2, 1.2)
    w = max(w, push_path(max_, c2, h, th, 0.4, F, 150, 160, 1.1, 1.12, -1.2, 1.2))
    for a, f in ((bob, 100), (luna, 120)):
        clips.play(a, "celebrate", F(f), 100)
    clips.play(max_, "celebrate", F(165), 70)
    mood(max_, F, [(0, "focus"), (150, "happy"), (170, "joy"), (239, "joy")], look=(0.5, 0))
    mood(bob, F, [(0, "neutral"), (90, "joy"), (239, "joy")], look=(-0.5, 0))
    mood(luna, F, [(0, "neutral"), (110, "joy"), (239, "joy")], look=(0.4, 0))
    print("OVERREACH", w)
    cam, tgt = stage.camera("cam", lens=30, loc=(-0.2, -6, 1.1), target=(-0.2, 0, 0.5), fstop=6.0)
    cam_to(cam, tgt, F, 0, 239, (-1.2, -6.0, 1.0), (1.0, -5.2, 1.0), (-1.2, 0, 0.5), (1.0, 0, 0.6), 28, 32, kind="out")


def scene_5(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard(golden=True)
    h, th = long_ramp(coll, M)
    place_crate(crate(coll, M, "crate"), 1.75, h, th, 0.55, F(0), -1.2, 1.2)
    luna = character("Luna", 0.0, -2.2); max_ = character("Max", -1.15, -2.0, rz=-8); bob = character("Bob", 1.15, -2.0, rz=8)
    for a in (max_, luna, bob):
        clips.set_pose(a, clips.IDLE_A, F(0))
    clips.play(max_, "wave", F(0), 70); clips.play(bob, "celebrate", F(10), 80); clips.play(luna, "idle", F(0), 150, loops=2.5)
    for a in (max_, luna, bob):
        mood(a, F, [(0, "happy"), (60, "joy"), (149, "happy")], look=(0, 0.1))
    cam, tgt = stage.camera("cam", lens=36, loc=(0.0, -7.0, 1.0), target=(0.0, -2.1, 1.0), fstop=5.6)
    cam_to(cam, tgt, F, 0, 149, (0.0, -7.2, 1.0), (0.0, -5.8, 0.95), (0.0, -2.1, 1.0), (0.0, -2.1, 1.0), 34, 34, kind="out")
