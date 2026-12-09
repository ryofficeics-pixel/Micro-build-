"""Episode 002 — levers. Demo plane XZ, camera at -Y. All frames GLOBAL (F adds scene start).
Characters are chibi (shoulder z=0.6, reach 0.27): handles/levers are sized to hand height, pushers stand at the handle."""
from __future__ import annotations
import math, sys
from pathlib import Path
import bpy
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl, props, stage
from pipeline.blender.kit import yard, character, local, mood, table
from pipeline.animation import clips

PT = 0.1   # plank thickness


def lever(coll, M, name, cx, pz, Ls, Ll, bh, base=0.0, support=0.3, flip=False):
    """Plank on fulcrum at x=cx (pivot z=base+pz). Short arm carries a rock resting on a support block, long arm has a
    cross-bar handle. flip mirrors it (long arm toward -x). Returns (set_angle, grip(deg, side), a0, sgn)."""
    sgn = -1 if flip else 1
    piv = bpy.data.objects.new(f"{name}_pivot", None)
    coll.objects.link(piv)
    piv.location = (cx, 0, base + pz)
    pl = bl.rbox(f"{name}_plank", coll, M["timber"], (Ls + Ll, 0.45, PT), (0, 0, 0), bevel=0.015, seg=2)
    pl.parent = piv; pl.location = ((Ll - Ls) / 2, 0, 0)
    rk = bl.rbox(f"{name}_rock", coll, M["rock"], (bh, bh, bh), (0, 0, 0), bevel=bh * 0.18, seg=3)
    rk.parent = piv; rk.location = (-Ls * 0.5, 0, PT / 2 + bh / 2)
    bar = bl.rbox(f"{name}_bar", coll, M["yellow"], (0.07, 0.56, 0.07), (0, 0, 0), bevel=0.02, seg=2)
    bar.parent = piv; bar.location = (Ll - 0.05, 0, PT / 2 + 0.05)
    fh = pz - PT / 2
    bl.rbox(f"{name}_fulcrum", coll, M["concrete"], (0.26, 0.5, fh + 0.02), (cx, 0, base + fh / 2 + 0.01), bevel=0.02, seg=2)
    sx = Ls - 0.12
    a0 = math.degrees(math.asin((support - pz + PT / 2) / sx))
    bl.rbox(f"{name}_support", coll, M["steel_dark"], (0.2, 0.4, base + support), (cx - sgn * sx, 0, (base + support) / 2), bevel=0.02, seg=1)

    def set_angle(deg, frame):
        piv.rotation_euler = (0, math.radians(deg), math.pi if flip else 0)
        piv.keyframe_insert("rotation_euler", frame=frame)

    def grip(deg, side=0):
        a = math.radians(deg)
        lx, lz = Ll - 0.05, PT / 2 + 0.05 + 0.03
        x = lx * math.cos(a) + lz * math.sin(a)
        z = -lx * math.sin(a) + lz * math.cos(a)
        return (cx + sgn * x, 0.2 * side, base + pz + z)
    return set_angle, grip, a0, sgn


def ease(t):
    return t * t * (3 - 2 * t)


def push(arm, lv, F, f0, f1, a0, a1, step=3, hands=(("L", 1), ("R", -1))):
    """Animate lever angle while hands follow the handle. Returns max overreach."""
    set_angle, grip = lv[0], lv[1]
    worst = -9
    n = max(1, (f1 - f0) // step)
    for i in range(n + 1):
        a = a0 + (a1 - a0) * ease(i / n)
        f = F(f0 + i * step)
        set_angle(a, f)
        for s, sd in hands:
            worst = max(worst, clips.reach(arm, s, local(arm, grip(a, -sd * lv[3])), f, pole=(0, 0.3, -1)))
    if __import__('os').environ.get('MB_DBG'):
        for sd in (1, -1):  # DBG
            print('DBG', arm['mb_character'], tuple(round(x,2) for x in arm.location), 'tgt', tuple(round(x,2) for x in grip(a1, -sd * lv[3])), 'loc', tuple(round(x,2) for x in local(arm, grip(a1, -sd * lv[3]))))
    return worst


def stand_at(arm, lv, F, f, off=0.17, y=0.0, a=None):
    gx = lv[1](lv[2] if a is None else a)[0]
    arm.location = (gx + lv[3] * off, y, 0)
    arm.rotation_euler = (0, 0, math.radians(-90 * lv[3]))
    arm.keyframe_insert("location", frame=F(f)); arm.keyframe_insert("rotation_euler", frame=F(f))
    bpy.context.view_layer.update()


def _sc(l, t, k=0.6):
    return tuple(t[i] + (l[i] - t[i]) * k for i in range(3))


def cam_to(cam, tgt, F, f0, f1, l0, l1, t0, t1, lens0=34, lens1=34, kind="inout"):
    """Camera move; offsets from target are tightened (vertical 9:16 frame needs close framing)."""
    stage.cam_move(cam, tgt, F(f0), F(f1), _sc(l0, t0), _sc(l1, t1), t0, t1, lens0, lens1, kind=kind)


BIG = dict(pz=0.42, Ls=0.4, Ll=1.2, bh=0.4, support=0.3)


def scene_1(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard()
    rock = bl.rbox("rock", coll, M["rock"], (0.5, 0.5, 0.5), (0, 0, 0.25), bevel=0.09, seg=3)
    max_ = character("Max", -0.45, 0.0, rz=-90 * -1)
    bob = character("Bob", 1.3, 0.4, face=(0.2, 0))
    for a in (max_, bob):
        clips.set_pose(a, clips.IDLE_A, F(0))
    worst = -9
    for i in range(0, 96, 6):
        f = F(30 + i)
        up = 0.01 if (i // 6) % 2 else 0.0
        rock.location = (0, 0, 0.25 + up); rock.keyframe_insert("location", frame=f)
        for s, y in (("L", 0.2), ("R", -0.2)):
            worst = max(worst, clips.reach(max_, s, local(max_, (-0.25, y, 0.4 + up)), f, pole=(0, 0.3, -1)))
    rock.location = (0, 0, 0.25); rock.keyframe_insert("location", frame=F(130))
    clips.play(max_, "worried", F(128), 20, hold_end=True)
    clips.play(bob, "worried", F(70), 79, hold_end=True)
    mood(max_, F, [(0, "neutral"), (30, "focus"), (100, "worried"), (149, "worried")], look=(0.6, -0.1))
    mood(bob, F, [(0, "neutral"), (60, "surprised"), (110, "worried"), (149, "worried")], look=(-0.5, -0.1))
    print("OVERREACH", worst)
    cam, tgt = stage.camera("cam", lens=34, loc=(-1.6, -6.0, 1.3), target=(0.2, 0, 0.5), fstop=6.0)
    cam_to(cam, tgt, F, 0, 149, (-1.6, -6.0, 1.3), (-0.8, -4.2, 1.0), (0.2, 0, 0.5), (0.2, 0, 0.45))


def scene_2(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard()
    tz = table(coll, M, (0, 0, 0), w=1.9, d=0.7, top_z=0.38)
    L = lever(coll, M, "L", -0.4, 0.14, 0.3, 0.7, 0.26, base=tz, support=0.06, flip=True)
    R = lever(coll, M, "R", 0.4, 0.14, 0.3, 0.7, 0.26, base=tz, support=0.06)
    luna = character("Luna", -1.0, 0.0)
    max_ = character("Max", 0.0, 1.1, rz=0)
    L[0](L[2], F(0)); R[0](R[2], F(0))
    clips.set_pose(luna, clips.IDLE_A, F(0)); clips.set_pose(max_, clips.IDLE_A, F(0))
    clips.play(max_, "idle", F(0), 150, loops=2.5)
    # 0-150: Luna explains (point); 150-290 left lever (pivot mid): she pushes, rock barely moves; 330-450 right lever lifts
    stand_at(luna, L, F, 0, y=0.0)
    clips.play(luna, "point", F(10), 130)
    stand_at(luna, L, F, 140)
    wL = push(luna, L, F, 150, 190, L[2], L[2] + 2.0)
    wL = max(wL, push(luna, L, F, 190, 280, L[2] + 2.0, L[2] + 1.5))
    luna.keyframe_insert("location", frame=F(285)); luna.keyframe_insert("rotation_euler", frame=F(285))
    luna.location = (0.0, 1.0, 0); luna.rotation_euler = (0, 0, 0)
    luna.keyframe_insert("location", frame=F(305)); luna.keyframe_insert("rotation_euler", frame=F(305))
    stand_at(luna, R, F, 325)
    wR = push(luna, R, F, 330, 410, R[2], 3.0)
    clips.play(max_, "celebrate", F(395), 50)
    mood(luna, F, [(0, "happy"), (150, "focus"), (280, "worried"), (330, "think"), (410, "joy"), (449, "happy")], look=(0.4, -0.1))
    mood(max_, F, [(0, "neutral"), (150, "think"), (330, "surprised"), (395, "joy"), (449, "happy")], look=(0.0, 0))
    print("OVERREACH", wL, wR)
    cam, tgt = stage.camera("cam", lens=34, loc=(0, -6.2, 1.2), target=(0, 0, 0.55), fstop=6.0)
    cam_to(cam, tgt, F, 0, 150, (0.0, -6.5, 1.2), (-0.8, -4.2, 0.9), (0, 0, 0.55), (-0.9, 0, 0.5))
    cam_to(cam, tgt, F, 150, 300, (-0.8, -4.2, 0.9), (-0.9, -3.4, 0.9), (-0.9, 0, 0.5), (-0.9, 0, 0.5))
    cam_to(cam, tgt, F, 300, 449, (0.0, -5.2, 1.0), (0.9, -3.6, 0.9), (0.0, 0, 0.5), (0.9, 0, 0.5))


def big(coll, M, golden=False):
    return lever(coll, M, "big", 0.0, **BIG)


def scene_3(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard()
    lv = big(coll, M)
    a0, a1 = lv[2], 3.0
    bob = character("Bob", 0, 0); max_ = character("Max", -1.7, 0.8, face=(-0.2, 0)); luna = character("Luna", 0.6, 1.0, rz=0)
    lv[0](a0, F(0))
    for a in (bob, max_, luna):
        clips.set_pose(a, clips.IDLE_A, F(0))
    stand_at(bob, lv, F, 0)
    clips.play(luna, "point", F(40), 100)
    clips.play(max_, "idle", F(0), 100, loops=2)
    w = push(bob, lv, F, 90, 250, a0, a1)
    lv[0](a1, F(359))
    clips.play(max_, "celebrate", F(250), 60)
    clips.play(luna, "idle", F(150), 100, loops=2)
    mood(bob, F, [(0, "neutral"), (90, "focus"), (250, "happy"), (359, "happy")], look=(-0.4, 0))
    mood(max_, F, [(0, "neutral"), (90, "surprised"), (250, "joy"), (359, "happy")], look=(0.8, 0))
    mood(luna, F, [(0, "happy"), (150, "talk"), (359, "happy")], look=(0.4, 0))
    print("OVERREACH", w)
    cam, tgt = stage.camera("cam", lens=30, loc=(0.2, -7.0, 1.6), target=(0.4, 0, 0.5), fstop=7.0)
    cam_to(cam, tgt, F, 0, 180, (-0.8, -7.2, 1.7), (0.7, -5.0, 1.1), (0.2, 0, 0.5), (0.6, 0, 0.5), 30, 32)
    cam_to(cam, tgt, F, 180, 359, (0.7, -5.0, 1.1), (0.2, -4.2, 0.8), (0.6, 0, 0.5), (0.3, 0, 0.5), 32, 34)


def scene_4(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard(golden=True)
    lv = big(coll, M)
    a0, a1 = lv[2], 3.0
    bob = character("Bob", 0, 0); max_ = character("Max", -1.5, 0.8, face=(-0.2, 0)); luna = character("Luna", 0.6, 1.0, rz=0)
    lv[0](a1, F(0))
    for a in (bob, max_, luna):
        clips.set_pose(a, clips.IDLE_A, F(0))
    stand_at(bob, lv, F, 0, a=a1)
    w = push(bob, lv, F, 0, 1, a1, a1)
    w = max(w, push(bob, lv, F, 10, 60, a1, a0))                         # release: rock returns
    w = max(w, push(bob, lv, F, 90, 170, a0, a1, hands=(("R", -1),)))   # one hand lifts
    clips.play(bob, "celebrate", F(180), 50)
    clips.play(max_, "celebrate", F(120), 90)
    clips.play(luna, "idle", F(0), 240, loops=4)
    mood(bob, F, [(0, "focus"), (90, "focus"), (170, "joy"), (239, "joy")], look=(-0.4, 0))
    mood(max_, F, [(0, "happy"), (120, "joy"), (239, "joy")], look=(0.8, 0))
    mood(luna, F, [(0, "happy"), (239, "joy")], look=(0.4, 0))
    print("OVERREACH", w)
    cam, tgt = stage.camera("cam", lens=34, loc=(0.4, -5.8, 0.9), target=(0.4, 0, 0.55), fstop=6.0)
    cam_to(cam, tgt, F, 0, 239, (0.0, -6.0, 0.8), (0.8, -4.4, 0.9), (0.4, 0, 0.55), (0.7, 0, 0.6), 32, 36, kind="out")


def scene_5(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard(golden=True)
    lv = big(coll, M)
    lv[0](3.0, F(0))
    luna = character("Luna", 0.6, -2.6); max_ = character("Max", -0.55, -2.4, rz=-8); bob = character("Bob", 1.75, -2.4, rz=8)
    for a in (max_, luna, bob):
        clips.set_pose(a, clips.IDLE_A, F(0))
    clips.play(max_, "wave", F(0), 70); clips.play(bob, "celebrate", F(10), 80); clips.play(luna, "idle", F(0), 150, loops=2.5)
    for a in (max_, luna, bob):
        mood(a, F, [(0, "happy"), (60, "joy"), (149, "happy")], look=(0, 0.1))
    cam, tgt = stage.camera("cam", lens=36, loc=(0.6, -7.4, 1.0), target=(0.6, -2.5, 1.0), fstop=5.6)
    cam_to(cam, tgt, F, 0, 149, (0.6, -7.6, 1.0), (0.6, -6.2, 0.95), (0.6, -2.5, 1.0), (0.6, -2.5, 1.0), 34, 34, kind="out")
