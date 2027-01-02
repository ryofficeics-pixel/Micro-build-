"""Episode 009 — crane counterweight. A jib balanced on a mast: load alone tips it; a counterweight levels it. Plane XZ, camera at -Y."""
from __future__ import annotations
import math, sys
from pathlib import Path
import bpy
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl, stage
from pipeline.blender.kit import yard, character, mood
from pipeline.animation import clips

PZ = 2.0          # pivot height
LL, LS = 1.9, 0.7  # load arm / counterweight arm lengths


def build(coll, M, cw=True):
    """Returns (jib, load, cwobj). Jib root rotates about Y at the pivot; load hangs at +x, counterweight at -x."""
    bl.rbox("base", coll, M["concrete"], (0.9, 0.7, 0.2), (0, 0, 0.1), bevel=0.02, seg=2)
    bl.rbox("mast", coll, M["yellow"], (0.22, 0.22, PZ), (0, 0.0, PZ / 2 + 0.1), bevel=0.02, seg=2)
    bl.rbox("pivot_cap", coll, M["charcoal"], (0.34, 0.3, 0.12), (0, 0, PZ + 0.12), bevel=0.02, seg=2)
    jib = bpy.data.objects.new("jib", None); coll.objects.link(jib); jib.location = (0, 0, PZ + 0.3)
    arm = bl.rbox("jib_beam", coll, M["yellow"], (LL + LS + 0.1, 0.16, 0.14), ((LL - LS) / 2, 0, 0), bevel=0.02, seg=2); arm.parent = jib
    lw = bpy.data.objects.new("load_grp", None); coll.objects.link(lw); lw.parent = jib; lw.location = (LL, 0, 0)
    bl.rbox("cable", coll, M["steel_dark"], (0.02, 0.02, 0.45), (0, 0, -0.25), bevel=0.003, seg=1).parent = lw
    bl.rbox("load", coll, M["steel"], (0.5, 0.4, 0.4), (0, 0, -0.67), bevel=0.03, seg=2).parent = lw
    cwg = bpy.data.objects.new("cw_grp", None); coll.objects.link(cwg); cwg.parent = jib; cwg.location = (-LS, 0, 0)
    cwb = bl.rbox("cweight", coll, M["concrete"], (0.55, 0.4, 0.5), (0, 0, -0.1), bevel=0.03, seg=2); cwb.parent = cwg
    return jib, lw, cwg


def jib_tilt(jib, F, keys):
    """keys: [(local_frame, deg)] positive = load end goes down (rotate about Y: +angle drops +x? we set sign explicitly)."""
    for f, deg in keys:
        jib.rotation_euler = (0, math.radians(deg), 0); jib.keyframe_insert("rotation_euler", frame=F(f))


def crew(F, golden=False):
    M, coll = yard(golden=golden)
    max_ = character("Max", -2.0, -1.0, face=(0, 0)); luna = character("Luna", 1.8, -1.0, face=(0, 0)); bob = character("Bob", 2.5, -1.2, face=(0, 0))
    for a in (max_, luna, bob):
        clips.set_pose(a, clips.IDLE_A, F(0))
    return M, coll, max_, luna, bob


def cam(F, a, b, f1, la=28, lb=30, kind="inout", f0=0, tz=1.9):
    c, t = stage.camera("cam", lens=28, loc=a[0], target=a[1], fstop=6.0)
    stage.cam_move(c, t, F(f0), F(f1), a[0], b[0], a[1], b[1], la, lb, kind=kind)


def scene_1(ctx):   # load added alone, no counterweight: jib tips (load end down)
    F = lambda f: ctx["start"] + f
    M, coll, max_, luna, bob = crew(F)
    jib, lw, cwg = build(coll, M)
    cwg.hide_render = True; cwg.hide_viewport = True
    for o in cwg.children:
        o.hide_render = True
    jib_tilt(jib, F, [(0, 0), (60, 0), (110, 16), (149, 14)])
    clips.play(max_, "worried", F(100), 49, hold_end=True); clips.play(luna, "point", F(40), 100, hold_end=True); clips.play(bob, "worried", F(90), 59, hold_end=True)
    mood(max_, F, [(0, "neutral"), (100, "surprised"), (149, "worried")], look=(0.6, 0)); mood(luna, F, [(0, "talk"), (149, "talk")], look=(-0.6, 0)); mood(bob, F, [(0, "neutral"), (149, "worried")], look=(-0.6, 0))
    cam(F, ((0.3, -6.2, 1.9), (0.3, 0, 2.0)), ((0.3, -4.9, 1.9), (0.3, 0, 2.0)), 149, 26, 28)


def scene_2(ctx):   # Luna explains balance; counterweight arrives and the jib comes level
    F = lambda f: ctx["start"] + f
    M, coll, max_, luna, bob = crew(F)
    jib, lw, cwg = build(coll, M)
    cwg.location = (-LS, 0, 4.0)
    jib_tilt(jib, F, [(0, 14), (200, 14), (300, 14), (390, 0), (449, 0)])
    cwg.location = (-LS, 0, 6.0); cwg.keyframe_insert("location", frame=F(0)); cwg.keyframe_insert("location", frame=F(200))
    cwg.location = (-LS, 0, 0.0); cwg.keyframe_insert("location", frame=F(300))
    clips.play(luna, "explain", F(20), 400, hold_end=True); clips.play(max_, "point", F(150), 280, hold_end=True); clips.play(bob, "think", F(200), 220, hold_end=True)
    mood(luna, F, [(0, "talk"), (449, "happy")], look=(-0.6, 0)); mood(max_, F, [(0, "worried"), (390, "surprised"), (449, "happy")], look=(0.6, 0)); mood(bob, F, [(0, "worried"), (390, "happy"), (449, "happy")], look=(-0.6, 0))
    cam(F, ((0.0, -5.2, 1.9), (-0.1, 0, 2.0)), ((0.0, -4.3, 1.9), (-0.1, 0, 2.1)), 449, 28, 30)


def scene_3(ctx):   # balanced: heavier load is lifted level and safe
    F = lambda f: ctx["start"] + f
    M, coll, max_, luna, bob = crew(F)
    jib, lw, cwg = build(coll, M)
    jib_tilt(jib, F, [(0, 0), (359, 0)])
    lw.location = (LL, 0, 0.55); lw.keyframe_insert("location", frame=F(0)); lw.keyframe_insert("location", frame=F(60))
    lw.location = (LL, 0, 0.0); lw.keyframe_insert("location", frame=F(240))
    clips.play(bob, "operate", F(50), 220, hold_end=True); clips.play(luna, "point", F(30), 300, hold_end=True); clips.play(max_, "celebrate", F(260), 80)
    mood(bob, F, [(0, "neutral"), (50, "focus"), (260, "joy"), (359, "joy")], look=(-0.6, 0)); mood(luna, F, [(0, "talk"), (359, "happy")], look=(-0.6, 0)); mood(max_, F, [(0, "neutral"), (150, "surprised"), (260, "joy"), (359, "joy")], look=(0.6, 0))
    cam(F, ((1.0, -4.8, 1.9), (0.5, 0, 2.0)), ((-0.3, -4.5, 1.8), (0.1, 0, 2.0)), 359, 28, 30)


def scene_4(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, max_, luna, bob = crew(F, golden=True)
    jib, lw, cwg = build(coll, M)
    jib_tilt(jib, F, [(0, 0), (239, 0)])
    for a, f in ((max_, 20), (luna, 30), (bob, 40)):
        clips.play(a, "celebrate", F(f), 190); mood(a, F, [(0, "happy"), (60, "joy"), (239, "joy")], look=(0.6, 0))
    cam(F, ((-1.2, -5.2, 1.5), (0, 0, 2.0)), ((1.2, -4.5, 2.0), (0, 0, 2.0)), 239, 26, 30, "out")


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
