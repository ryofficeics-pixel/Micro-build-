"""Episode 006 — rollers vs sliding. Demo plane XZ, camera at -Y. Block moves d, rollers move d/2 and spin d/(2r)."""
from __future__ import annotations
import math, sys
from pathlib import Path
import bpy
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl, props, stage
from pipeline.blender.kit import yard, character, local, mood
from pipeline.animation import clips

R = 0.08


def rollers(coll, M, name, x0, rel, w=0.6):
    """Rollers at x0+rel[i]. update(d, f): block moved d => rollers at +d/2, spinning. Returns update fn."""
    rs = []
    for i, r in enumerate(rel):
        root = bpy.data.objects.new(f"{name}_r{i}", None); coll.objects.link(root); root.location = (x0 + r, 0, R)
        cy = bl.cylinder(f"{name}_cyl{i}", coll, M["timber"], R, w, (0, 0, 0), rot=(math.pi / 2, 0, 0), seg=20)
        cy.parent = root; cy.location = (0, 0, 0)
        for sd in (-1, 1):
            cap = bl.rbox(f"{name}_mark{i}{sd}", coll, M["charcoal"], (0.03, 0.012, R * 1.7), (0, sd * (w / 2 + 0.002), 0), bevel=0.003, seg=1)
            cap.parent = root
        rs.append((root, x0 + r))

    def update(d, f):
        for root, xr in rs:
            root.location = (xr + d / 2, 0, R)
            root.rotation_euler = (0, d / 2 / R, 0)
            root.keyframe_insert("location", frame=f); root.keyframe_insert("rotation_euler", frame=f)
    return update


def block(coll, M, name, L, H, D, mat):
    return bl.rbox(name, coll, mat, (L, D, H), (0, 0, H / 2), bevel=0.05, seg=3)


def push(arm, blk, upd, F, f0, f1, x0, d0, d1, L, H, zb, ytop=None, step=3, strain=0.0, sliding=False):
    """Push block from x0+d0 to x0+d1; pusher stays behind rear face; hands on top-rear edge. Returns max overreach."""
    worst = -9
    n = max(1, (f1 - f0) // step)
    for i in range(n + 1):
        t = i / n
        d = d0 + (d1 - d0) * t * t * (3 - 2 * t)
        f = F(f0 + i * step)
        sh = 0.012 if (strain and (i % 2)) else 0.0
        blk.location = (x0 + d + sh, 0, zb); blk.keyframe_insert("location", frame=f)
        if upd:
            upd(d, f)
        xp = x0 + d - L / 2 - 0.2
        arm.location = (xp, 0, 0); arm.rotation_euler = (0, 0, math.radians(90))
        arm.keyframe_insert("location", frame=f); arm.keyframe_insert("rotation_euler", frame=f)
        bpy.context.view_layer.update()
        for sd, y in (("L", 0.13), ("R", -0.13)):
            worst = max(worst, clips.reach(arm, sd, local(arm, (x0 + d + sh - L / 2, y, zb + H * 0.45)), f))
    return worst


def _sc(l, t, k=0.6):
    return tuple(t[i] + (l[i] - t[i]) * k for i in range(3))


def cam_to(cam, tgt, F, f0, f1, l0, l1, t0, t1, lens0=34, lens1=34, kind="inout"):
    stage.cam_move(cam, tgt, F(f0), F(f1), _sc(l0, t0), _sc(l1, t1), t0, t1, lens0, lens1, kind=kind)


def scene_1(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard()
    b = block(coll, M, "block", 1.0, 0.6, 0.6, M["steel"])
    max_ = character("Max", -1.0, 0.0, rz=90); bob = character("Bob", 1.5, 0.6, face=(0.2, 0))
    for a in (max_, bob):
        clips.set_pose(a, clips.IDLE_A, F(0))
    b.location = (0, 0, 0.3); b.keyframe_insert("location", frame=F(0))
    w = push(max_, b, None, F, 30, 130, 0.0, 0.0, 0.0, 1.0, 0.6, 0.3, strain=1.0)
    b.location = (0.0, 0, 0.3); b.keyframe_insert("location", frame=F(135))
    clips.play(max_, "worried", F(132), 17, hold_end=True); clips.play(bob, "worried", F(70), 79, hold_end=True)
    mood(max_, F, [(0, "neutral"), (30, "focus"), (100, "worried"), (149, "worried")], look=(0.6, 0.1))
    mood(bob, F, [(0, "neutral"), (60, "surprised"), (110, "worried"), (149, "worried")], look=(-0.6, 0.1))
    print("OVERREACH", w)
    cam, tgt = stage.camera("cam", lens=28, loc=(0, -6, 1.0), target=(0.2, 0, 0.5), fstop=6.0)
    cam_to(cam, tgt, F, 0, 149, (0.0, -6.5, 1.0), (0.5, -5.2, 0.9), (0.2, 0, 0.5), (0.4, 0, 0.5), 26, 28)


def scene_2(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard()
    L, H = 0.9, 0.5
    b1 = block(coll, M, "blk_slide", L, H, 0.5, M["steel"])
    b2 = block(coll, M, "blk_roll", L, H, 0.5, M["yellow"])
    u2 = rollers(coll, M, "rl", 1.0, (-0.3, 0.0, 0.3), w=0.55)
    x1, x2 = -1.6, 1.0
    luna = character("Luna", 0, 0); max_ = character("Max", 0.0, 1.0, face=(0, 0))
    for a in (luna, max_):
        clips.set_pose(a, clips.IDLE_A, F(0))
    b1.location = (x1, 0, H / 2); b1.keyframe_insert("location", frame=F(0))
    b2.location = (x2, 0, 2 * R + H / 2); b2.keyframe_insert("location", frame=F(0)); u2(0, F(0))
    max_.location = (-0.5, 1.0, 0); max_.keyframe_insert("location", frame=F(0))
    luna.location = (-0.5, 0.6, 0); luna.rotation_euler = (0, 0, 0); luna.keyframe_insert("location", frame=F(0)); luna.keyframe_insert("rotation_euler", frame=F(0))
    clips.play(luna, "point", F(10), 130)
    clips.play(max_, "idle", F(0), 150, loops=2.5)
    # 170-300: Max pushes the sliding block (stuck); 320-440: Luna pushes the roller block (glides)
    luna.keyframe_insert("location", frame=F(300)); luna.keyframe_insert("rotation_euler", frame=F(300))
    max_.keyframe_insert("location", frame=F(150))
    w = push(max_, b1, None, F, 170, 290, x1, 0.0, 0.0, L, H, H / 2, strain=1.0)
    max_.keyframe_insert("location", frame=F(300))
    w = max(w, push(luna, b2, u2, F, 330, 440, x2, 0.0, 0.8, L, H, 2 * R + H / 2))
    clips.play(luna, "celebrate", F(441), 8)
    clips.play(max_, "think", F(300), 30)
    mood(luna, F, [(0, "talk"), (170, "talk"), (330, "focus"), (440, "joy"), (449, "happy")], look=(0.6, 0))
    mood(max_, F, [(0, "neutral"), (170, "focus"), (290, "worried"), (330, "surprised"), (449, "happy")], look=(0.6, 0))
    print("OVERREACH", w)
    cam, tgt = stage.camera("cam", lens=28, loc=(-0.3, -6, 1.0), target=(-0.3, 0, 0.5), fstop=6.0)
    cam_to(cam, tgt, F, 0, 170, (-0.3, -6.8, 1.0), (-1.2, -5.6, 0.9), (-0.3, 0, 0.5), (-1.3, 0, 0.5), 26, 28)
    cam_to(cam, tgt, F, 170, 310, (-1.2, -5.6, 0.9), (-1.4, -5.0, 0.9), (-1.3, 0, 0.5), (-1.4, 0, 0.5), 28, 28)
    cam_to(cam, tgt, F, 310, 449, (0.2, -5.6, 0.9), (1.3, -5.2, 0.9), (0.2, 0, 0.5), (1.4, 0, 0.5), 28, 28)


def _setup(ctx, golden=False, who="Bob"):
    F = lambda f: ctx["start"] + f
    M, coll = yard(golden=golden)
    L, H = 1.2, 0.6
    b = block(coll, M, "block", L, H, 0.6, M["steel"])
    u = rollers(coll, M, "rl", -1.0, (-0.6, -0.3, 0.0, 0.3, 0.6), w=0.65)
    zb = 2 * R + H / 2
    pusher = character(who, 0, 0)
    others = [character(n, x, 1.0, face=(0.4, 0)) for n, x in (("Max", -0.2), ("Luna", 0.9), ("Bob", 1.9)) if n != who]
    for a in [pusher] + others:
        clips.set_pose(a, clips.IDLE_A, F(0))
    return M, coll, b, u, zb, pusher, others, L, H


def scene_3(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, b, u, zb, bob, others, L, H = _setup(ctx, who="Bob")
    b.location = (-1.0, 0, zb); b.keyframe_insert("location", frame=F(0)); u(0, F(0))
    bob.location = (-1.0 - L / 2 - 0.2, 0, 0); bob.rotation_euler = (0, 0, math.radians(90)); bob.keyframe_insert("location", frame=F(0)); bob.keyframe_insert("rotation_euler", frame=F(0))
    w = push(bob, b, u, F, 60, 300, -1.0, 0.0, 1.8, L, H, zb)
    b.location = (0.8, 0, zb); b.keyframe_insert("location", frame=F(359)); u(1.8, F(359))
    for a in others:
        clips.play(a, "point" if a["mb_character"] == "Luna" else "idle", F(40), 120)
    clips.play(others[0], "celebrate", F(300), 55); clips.play(others[1], "celebrate", F(310), 45)
    mood(bob, F, [(0, "neutral"), (60, "focus"), (300, "happy"), (359, "happy")], look=(0.5, 0))
    for a in others:
        mood(a, F, [(0, "happy"), (100, "surprised"), (300, "joy"), (359, "happy")], look=(0.5, 0))
    print("OVERREACH", w)
    cam, tgt = stage.camera("cam", lens=28, loc=(-1.0, -6, 1.0), target=(-0.8, 0, 0.5), fstop=7.0)
    cam_to(cam, tgt, F, 0, 60, (-1.4, -6.8, 1.1), (-1.5, -5.6, 1.0), (-0.9, 0, 0.5), (-1.3, 0, 0.5), 26, 28)
    cam_to(cam, tgt, F, 60, 300, (-1.5, -5.6, 1.0), (0.9, -5.6, 1.0), (-1.3, 0, 0.5), (1.0, 0, 0.5), 28, 28)
    cam_to(cam, tgt, F, 300, 359, (0.9, -5.6, 1.0), (0.8, -5.0, 0.9), (1.0, 0, 0.5), (0.9, 0, 0.5), 28, 30)


def scene_4(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, b, u, zb, max_, others, L, H = _setup(ctx, golden=True, who="Max")
    b.location = (-1.0, 0, zb); b.keyframe_insert("location", frame=F(0)); u(0, F(0))
    max_.location = (-1.0 - L / 2 - 0.2, 0, 0); max_.rotation_euler = (0, 0, math.radians(90)); max_.keyframe_insert("location", frame=F(0)); max_.keyframe_insert("rotation_euler", frame=F(0))
    w = push(max_, b, u, F, 10, 150, -1.0, 0.0, 1.8, L, H, zb)
    for a, f in zip(others, (110, 120)):
        clips.play(a, "celebrate", F(f), 100)
    clips.play(max_, "celebrate", F(155), 80)
    mood(max_, F, [(0, "focus"), (150, "happy"), (160, "joy"), (239, "joy")], look=(0.5, 0))
    for a in others:
        mood(a, F, [(0, "neutral"), (100, "joy"), (239, "joy")], look=(0.5, 0))
    print("OVERREACH", w)
    cam, tgt = stage.camera("cam", lens=28, loc=(-0.5, -6, 1.0), target=(-0.5, 0, 0.5), fstop=6.0)
    cam_to(cam, tgt, F, 0, 239, (-1.5, -6.0, 0.9), (0.8, -5.2, 1.0), (-1.4, 0, 0.5), (0.9, 0, 0.5), 26, 30, kind="out")


def scene_5(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard(golden=True)
    b = block(coll, M, "block", 1.0, 0.6, 0.6, M["steel"])
    b.location = (2.6, 1.5, 2 * R + 0.3)
    luna = character("Luna", 0.0, -2.2); max_ = character("Max", -1.15, -2.0, rz=-8); bob = character("Bob", 1.15, -2.0, rz=8)
    for a in (max_, luna, bob):
        clips.set_pose(a, clips.IDLE_A, F(0))
    clips.play(max_, "wave", F(0), 70); clips.play(bob, "celebrate", F(10), 80); clips.play(luna, "idle", F(0), 150, loops=2.5)
    for a in (max_, luna, bob):
        mood(a, F, [(0, "happy"), (60, "joy"), (149, "happy")], look=(0, 0.1))
    cam, tgt = stage.camera("cam", lens=36, loc=(0.0, -7.0, 1.0), target=(0.0, -2.1, 1.0), fstop=5.6)
    cam_to(cam, tgt, F, 0, 149, (0.0, -7.2, 1.0), (0.0, -5.8, 0.95), (0.0, -2.1, 1.0), (0.0, -2.1, 1.0), 34, 34, kind="out")
