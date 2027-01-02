"""Episode 010 — plumb line shows true vertical. A leaning wall vs a hanging line; the wall is corrected until it follows the line. Plane XZ, camera at -Y."""
from __future__ import annotations
import math, sys
from pathlib import Path
import bpy
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl, stage
from pipeline.blender.kit import yard, character, mood
from pipeline.animation import clips

WX, WH, WW = 0.9, 2.0, 0.3       # wall x, height, thickness
HX, HZ, LEN = WX - WW / 2, 2.4, 2.2   # line hook x (wall's left face at base), hook height, string length
TILT = 7.0                          # degrees the wall leans (top toward -x)


def build(coll, M, line=True):
    wall = bpy.data.objects.new("wall_root", None); coll.objects.link(wall); wall.location = (WX, 0, 0.0)
    bl.rbox("wall", coll, M["concrete"], (WW, 0.7, WH), (0, 0, WH / 2), bevel=0.02, seg=2).parent = wall
    for i in range(1, 8):
        bl.rbox(f"course{i}", coll, M["charcoal"], (WW + 0.01, 0.71, 0.015), (0, 0, i * WH / 8), bevel=0.003, seg=1).parent = wall
    bl.rbox("post", coll, M["timber"], (0.18, 0.18, HZ + 0.1), (2.3, -0.35, (HZ + 0.1) / 2), bevel=0.02, seg=2)
    bl.rbox("arm", coll, M["timber"], (2.3 - HX + 0.1, 0.1, 0.1), ((2.3 + HX) / 2, -0.35, HZ), bevel=0.015, seg=2)
    pl = None
    if line:
        pl = bpy.data.objects.new("plumb", None); coll.objects.link(pl); pl.location = (HX, -0.35, HZ - 0.05)
        bl.rbox("string", coll, M["orange"], (0.03, 0.03, LEN), (0, 0, -LEN / 2), bevel=0.003, seg=1).parent = pl
        bl.sphere("bob", coll, M["steel_dark"], (0.1, 0.1, 0.1), (0, 0, -LEN - 0.08), seg=20, rings=10).parent = pl
    return wall, pl


def tilt(wall, F, keys):
    for f, deg in keys:
        wall.rotation_euler = (0, math.radians(deg), 0); wall.keyframe_insert("rotation_euler", frame=F(f))


def swing(pl, F, f0, f1, amp=0.22, period=38, tau=60, step=2):
    for f in range(f0, f1 + 1, step):
        t = f - f0
        pl.rotation_euler = (0, amp * math.exp(-t / tau) * math.cos(2 * math.pi * t / period), 0); pl.keyframe_insert("rotation_euler", frame=F(f))
    pl.rotation_euler = (0, 0, 0); pl.keyframe_insert("rotation_euler", frame=F(f1 + 2))


def crew(F, golden=False):
    M, coll = yard(golden=golden)
    max_ = character("Max", -2.1, -1.0, face=(0, 0)); luna = character("Luna", 0.0, -1.3, rz=35); bob = character("Bob", -1.1, -1.0, face=(0, 0))
    for a in (max_, luna, bob):
        clips.set_pose(a, clips.IDLE_A, F(0))
    return M, coll, max_, luna, bob


def cam(F, a, b, f1, la=28, lb=30, kind="inout"):
    c, t = stage.camera("cam", lens=28, loc=a[0], target=a[1], fstop=6.0)
    stage.cam_move(c, t, F(0), F(f1), a[0], b[0], a[1], b[1], la, lb, kind=kind)


def scene_1(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, max_, luna, bob = crew(F)
    wall, _ = build(coll, M, line=False); tilt(wall, F, [(0, TILT), (149, TILT)])
    clips.play(max_, "think", F(10), 130, hold_end=True); clips.play(bob, "idle", F(0), 150, loops=2.5); clips.play(luna, "point", F(60), 80, hold_end=True)
    mood(max_, F, [(0, "neutral"), (60, "worried"), (149, "worried")], look=(0.6, 0)); mood(bob, F, [(0, "neutral"), (149, "surprised")], look=(0.6, 0)); mood(luna, F, [(0, "neutral"), (70, "talk"), (149, "talk")], look=(-0.6, 0))
    cam(F, ((0.2, -6.0, 1.3), (0.2, 0, 1.2)), ((0.3, -4.6, 1.3), (0.3, 0, 1.2)), 149, 26, 28)


def scene_2(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, max_, luna, bob = crew(F)
    wall, pl = build(coll, M); tilt(wall, F, [(0, TILT), (449, TILT)])
    swing(pl, F, 100, 330)
    clips.play(luna, "explain", F(20), 420, hold_end=True); clips.play(max_, "point", F(150), 280, hold_end=True); clips.play(bob, "think", F(260), 170, hold_end=True)
    mood(luna, F, [(0, "talk"), (449, "happy")], look=(-0.6, 0)); mood(max_, F, [(0, "worried"), (330, "surprised"), (449, "surprised")], look=(0.6, 0)); mood(bob, F, [(0, "neutral"), (330, "surprised"), (449, "worried")], look=(0.6, 0))
    cam(F, ((0.6, -5.0, 1.3), (0.5, 0, 1.3)), ((0.9, -4.0, 1.4), (0.7, 0, 1.4)), 449, 28, 30)


def scene_3(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, max_, luna, bob = crew(F)
    wall, pl = build(coll, M); tilt(wall, F, [(0, TILT), (60, TILT), (260, 0.0), (359, 0.0)])
    bob.location = (1.6, -0.6, 0); bob.rotation_euler = (0, 0, math.radians(-90)); bob.keyframe_insert("location", frame=F(0)); bob.keyframe_insert("rotation_euler", frame=F(0))
    clips.play(bob, "press", F(50), 220, hold_end=True); clips.play(luna, "point", F(30), 300, hold_end=True); clips.play(max_, "celebrate", F(270), 70)
    mood(bob, F, [(0, "neutral"), (60, "focus"), (260, "joy"), (359, "joy")], look=(0.6, 0)); mood(luna, F, [(0, "talk"), (359, "happy")], look=(-0.6, 0)); mood(max_, F, [(0, "worried"), (200, "surprised"), (270, "joy"), (359, "joy")], look=(0.6, 0))
    cam(F, ((0.0, -4.8, 1.3), (0.4, 0, 1.3)), ((0.9, -4.2, 1.3), (0.7, 0, 1.3)), 359, 28, 30)


def scene_4(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, max_, luna, bob = crew(F, golden=True)
    wall, pl = build(coll, M); tilt(wall, F, [(0, 0), (239, 0)])
    for a, f in ((max_, 20), (luna, 30), (bob, 40)):
        clips.play(a, "celebrate", F(f), 190); mood(a, F, [(0, "happy"), (60, "joy"), (239, "joy")], look=(0.6, 0))
    cam(F, ((-1.0, -5.0, 1.2), (0.4, 0, 1.3)), ((1.4, -4.4, 1.4), (0.8, 0, 1.3)), 239, 26, 30, "out")


def scene_5(ctx):
    F = lambda f: ctx["start"] + f
    M, coll = yard(golden=True)
    luna = character("Luna", 0.0, -2.2); max_ = character("Max", -1.15, -2.0, rz=-8); bob = character("Bob", 1.15, -2.0, rz=8)
    for a in (max_, luna, bob):
        clips.set_pose(a, clips.IDLE_A, F(0))
    clips.play(max_, "wave", F(0), 70); clips.play(bob, "celebrate", F(10), 80); clips.play(luna, "idle", F(0), 150, loops=2.5)
    for a in (max_, luna, bob):
        mood(a, F, [(0, "happy"), (60, "joy"), (149, "happy")], look=(0, 0.1))
    c, t = stage.camera("cam", lens=36, loc=(0.0, -7.0, 1.0), target=(0.0, -2.1, 1.0), fstop=5.6)
    stage.cam_move(c, t, F(0), F(149), (0.0, -7.2, 1.0), (0.0, -5.8, 0.95), (0.0, -2.1, 1.0), (0.0, -2.1, 1.0), 34, 34, kind="out")
