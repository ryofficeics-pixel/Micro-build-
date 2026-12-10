"""Episode 008 — gears trade speed for force. 8-tooth drives 16-tooth: big gear turns at half speed. Plane XZ, camera at -Y."""
from __future__ import annotations
import math, sys
from pathlib import Path
import bpy
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl, stage
from pipeline.blender.kit import yard, character, mood
from pipeline.animation import clips

MOD, NA, NB, ZG = 0.1, 8, 16, 1.2
RA, RB = NA * MOD / 2, NB * MOD / 2
XA, XB = -0.6, -0.6 + RA + RB
T = 0.25


def gear(name, coll, M, n, r, x, mat, mark):
    root = bpy.data.objects.new(name, None); coll.objects.link(root); root.location = (x, 0, ZG)
    body = bl.cylinder(name + "_body", coll, mat, r - 0.03, T, (0, 0, 0), rot=(math.pi / 2, 0, 0), seg=40); body.parent = root
    hub = bl.cylinder(name + "_hub", coll, M["steel_dark"], 0.07, T + 0.08, (0, 0, 0), rot=(math.pi / 2, 0, 0), seg=16); hub.parent = root
    w = 0.42 * 2 * math.pi * r / n
    for k in range(n):
        a = 2 * math.pi * k / n
        t = bl.rbox(f"{name}_t{k}", coll, M["yellow"] if (k == 0) else mat, (0.12, T, w), (r * math.cos(a), 0, r * math.sin(a)), bevel=0.012, rot=(0, -a, 0), seg=1)
        t.parent = root
    return root


def rig(coll, M):
    bl.rbox("board", coll, M["timber"], (3.4, 0.1, 2.5), (0.3, 0.22, 1.25), bevel=0.03, seg=2)
    A = gear("gA", coll, M, NA, RA, XA, M["steel"], True)
    B = gear("gB", coll, M, NB, RB, XB, M["steel_dark"], True)
    crank = bl.cylinder("crank", coll, M["orange"], 0.03, 0.22, (0.26, -0.25, 0.0), rot=(math.pi / 2, 0, 0), seg=12); crank.parent = A
    bl.cylinder("crank_arm", coll, M["orange"], 0.02, 0.3, (0.13, -0.14, 0.0), rot=(0, math.pi / 2, 0), seg=10).parent = A
    return A, B


def turn(A, B, F, f0, f1, tA0, tA1, step=3):
    """Animate meshed gears: A angle tA (rot-Y), B follows at -NA/NB with tooth/gap phase offset."""
    aB0 = -(math.pi + math.pi / NB)
    n = max(1, (f1 - f0) // step)
    for i in range(n + 1):
        t = i / n; e = t * t * (3 - 2 * t) if i in (0, n) else t
        e = 0.5 - 0.5 * math.cos(math.pi * t)
        tA = tA0 + (tA1 - tA0) * e
        f = F(f0 + i * step)
        A.rotation_euler = (0, tA, 0); B.rotation_euler = (0, aB0 - tA * NA / NB, 0)
        A.keyframe_insert("rotation_euler", frame=f); B.keyframe_insert("rotation_euler", frame=f)
    return tA1


def crew(F, golden=False):
    M, coll = yard(golden=golden)
    max_ = character("Max", -2.1, -1.0, face=(0, 0)); luna = character("Luna", 1.9, -1.0, face=(0, 0)); bob = character("Bob", -1.5, -1.1, face=(-0.2, 0))
    for a in (max_, luna, bob):
        clips.set_pose(a, clips.IDLE_A, F(0))
    return M, coll, max_, luna, bob


def init(A, B, F):
    A.rotation_euler = (0, 0, 0); B.rotation_euler = (0, -(math.pi + math.pi / NB), 0)
    A.keyframe_insert("rotation_euler", frame=F(0)); B.keyframe_insert("rotation_euler", frame=F(0))


def scene_1(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, max_, luna, bob = crew(F)
    A, B = rig(coll, M); init(A, B, F)
    turn(A, B, F, 30, 140, 0.0, math.pi)
    clips.play(bob, "operate", F(25), 120, hold_end=True); clips.play(max_, "think", F(10), 130, hold_end=True); clips.play(luna, "point", F(40), 100, hold_end=True)
    mood(bob, F, [(0, "neutral"), (30, "focus"), (149, "happy")], look=(0.6, 0)); mood(max_, F, [(0, "neutral"), (60, "surprised"), (149, "happy")], look=(0.6, 0)); mood(luna, F, [(0, "neutral"), (50, "talk"), (149, "talk")], look=(-0.6, 0))
    cam, tgt = stage.camera("cam", lens=28, loc=(0, -5.2, 1.2), target=(0, 0, 1.2), fstop=6.0)
    stage.cam_move(cam, tgt, F(0), F(149), (0.0, -5.6, 1.2), (0.0, -4.8, 1.2), (0, 0, 1.2), (0, 0, 1.2), 26, 28)


def scene_2(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, max_, luna, bob = crew(F)
    A, B = rig(coll, M); init(A, B, F)
    turn(A, B, F, 100, 340, 0.0, 2 * math.pi)       # small gear: one full turn; big gear: half a turn
    clips.play(luna, "explain", F(10), 420, hold_end=True); clips.play(bob, "operate", F(95), 250, hold_end=True); clips.play(max_, "point", F(30), 380, hold_end=True)
    mood(luna, F, [(0, "talk"), (449, "happy")], look=(-0.6, 0)); mood(bob, F, [(0, "neutral"), (100, "focus"), (360, "happy"), (449, "happy")], look=(0.6, 0)); mood(max_, F, [(0, "neutral"), (200, "surprised"), (449, "happy")], look=(0.6, 0))
    cam, tgt = stage.camera("cam", lens=28, loc=(0, -5.0, 1.2), target=(0, 0, 1.2), fstop=6.0)
    stage.cam_move(cam, tgt, F(0), F(449), (-0.2, -5.0, 1.2), (0.2, -4.4, 1.2), (-0.1, 0, 1.2), (0.1, 0, 1.2), 28, 30)


def scene_3(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, max_, luna, bob = crew(F)
    A, B = rig(coll, M); init(A, B, F)
    turn(A, B, F, 40, 300, 0.0, 4 * math.pi)        # big gear driven one full turn; small gear twice
    bob.location = (1.7, -1.1, 0); bob.rotation_euler = (0, 0, 0); bob.keyframe_insert("location", frame=F(0)); bob.keyframe_insert("rotation_euler", frame=F(0))
    luna.location = (-1.7, -1.0, 0); luna.keyframe_insert("location", frame=F(0))
    clips.play(bob, "operate", F(35), 270, hold_end=True); clips.play(luna, "point", F(30), 280, hold_end=True); clips.play(max_, "celebrate", F(290), 60)
    mood(bob, F, [(0, "neutral"), (40, "focus"), (300, "joy"), (359, "joy")], look=(-0.6, 0)); mood(luna, F, [(0, "talk"), (359, "happy")], look=(0.6, 0)); mood(max_, F, [(0, "neutral"), (150, "surprised"), (300, "joy"), (359, "joy")], look=(0.6, 0))
    cam, tgt = stage.camera("cam", lens=28, loc=(0, -5.0, 1.2), target=(0.2, 0, 1.2), fstop=6.0)
    stage.cam_move(cam, tgt, F(0), F(359), (0.4, -5.0, 1.2), (-0.2, -4.4, 1.2), (0.2, 0, 1.2), (-0.1, 0, 1.2), 28, 30)


def scene_4(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, max_, luna, bob = crew(F, golden=True)
    A, B = rig(coll, M); init(A, B, F)
    turn(A, B, F, 0, 239, 0.0, 4 * math.pi)
    for a, f in ((max_, 20), (luna, 30), (bob, 40)):
        clips.play(a, "celebrate", F(f), 190)
        mood(a, F, [(0, "happy"), (60, "joy"), (239, "joy")], look=(0.6, 0))
    cam, tgt = stage.camera("cam", lens=28, loc=(0, -5.0, 1.2), target=(0, 0, 1.2), fstop=6.0)
    stage.cam_move(cam, tgt, F(0), F(239), (-1.2, -4.8, 1.0), (1.2, -4.4, 1.3), (-0.2, 0, 1.2), (0.2, 0, 1.2), 26, 30, kind="out")


def scene_5(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard(golden=True)
    A, B = rig(coll, M)
    for o in list(coll.objects):
        if o.name.startswith(("g", "board", "crank")) and o.parent is None:
            o.location.y += 3.0
    luna = character("Luna", 0.0, -2.2); max_ = character("Max", -1.15, -2.0, rz=-8); bob = character("Bob", 1.15, -2.0, rz=8)
    for a in (max_, luna, bob):
        clips.set_pose(a, clips.IDLE_A, F(0))
    clips.play(max_, "wave", F(0), 70); clips.play(bob, "celebrate", F(10), 80); clips.play(luna, "idle", F(0), 150, loops=2.5)
    for a in (max_, luna, bob):
        mood(a, F, [(0, "happy"), (60, "joy"), (149, "happy")], look=(0, 0.1))
    cam, tgt = stage.camera("cam", lens=36, loc=(0.0, -7.0, 1.0), target=(0.0, -2.1, 1.0), fstop=5.6)
    stage.cam_move(cam, tgt, F(0), F(149), (0.0, -7.2, 1.0), (0.0, -5.8, 0.95), (0.0, -2.1, 1.0), (0.0, -2.1, 1.0), 34, 34, kind="out")
