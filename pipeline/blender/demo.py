"""Compact helpers for 'demo-bench' episodes (011+): crew placement, camera moves, keyed drops/tilts, shared end card.
Demos live in the XZ plane at y≈0; camera at -Y; characters stand in front (y≈-1)."""
from __future__ import annotations
import math
import bpy
from pipeline.blender import bl, stage
from pipeline.blender.kit import yard, character, mood
from pipeline.animation import clips

POS = {"Max": (-2.0, -1.0), "Luna": (1.9, -1.0), "Bob": (2.6, -1.2)}


def crew(F, golden=False, pos=None, **yard_kw):
    """Build the yard + the three characters (idle). pos overrides {name: (x, y[, rz])}. Returns M, coll, {name: arm}."""
    M, coll = yard(golden=golden, **yard_kw)
    p = dict(POS, **(pos or {}))
    c = {}
    for n in ("Max", "Luna", "Bob"):
        x, y, *rz = p[n]
        c[n] = character(n, x, y, rz=rz[0] if rz else 0.0)
        clips.set_pose(c[n], clips.IDLE_A, F(0))
    return M, coll, c


def act(F, c, plan):
    """plan: {name: [(clip, start, frames[, hold_end])], ...}"""
    for n, items in plan.items():
        for it in items:
            clip, s, fr, *h = it
            clips.play(c[n], clip, F(s), fr, hold_end=bool(h and h[0]))


def faces(F, c, plan, look=None):
    """plan: {name: [(frame, expr), ...]}; look defaults toward the demo (x=0)."""
    for n, keys in plan.items():
        lk = look or ((0.6 if c[n].location.x < 0 else -0.6), 0)
        mood(c[n], F, keys, look=lk)


def cam(F, f0, f1, a, b, lens=(32, 34), kind="inout", fstop=6.0):
    """a, b = ((loc), (target)). Creates the camera on first call per scene, moves it f0→f1."""
    c = bpy.data.objects.get("cam")
    if c is None:
        c, t = stage.camera("cam", lens=lens[0], loc=a[0], target=a[1], fstop=fstop)
    t = bpy.data.objects["cam_target"]
    stage.cam_move(c, t, F(f0), F(f1), a[0], b[0], a[1], b[1], lens[0], lens[1], kind=kind)


def key_loc(o, F, keys):
    for f, loc in keys:
        o.location = loc; o.keyframe_insert("location", frame=F(f))


def key_rot(o, F, keys, axis=1):
    """keys: [(frame, degrees)] about one axis (0=X, 1=Y, 2=Z)."""
    for f, deg in keys:
        r = [0.0, 0.0, 0.0]; r[axis] = math.radians(deg)
        o.rotation_euler = r; o.keyframe_insert("rotation_euler", frame=F(f))


def drop(o, F, f, z=6.0, dur=14, base=(0.0, 0.0, 0.0)):
    """Object arrives from above (offscreen) and lands at `base` at local frame f."""
    x, y, z0 = base
    key_loc(o, F, [(0, (x, y, z0 + z)), (max(0, f - dur), (x, y, z0 + z)), (f, (x, y, z0))])


def glow(mat, F, keys):
    """Keyframe a material's emission strength: keys [(frame, strength)]."""
    bsdf = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    inp = bsdf.inputs["Emission Strength"]
    for f, s in keys:
        inp.default_value = s; inp.keyframe_insert("default_value", frame=F(f))


def empty(name, coll, loc=(0, 0, 0)):
    e = bpy.data.objects.new(name, None); coll.objects.link(e); e.location = loc
    return e


def end_card(ctx, backdrop=None):
    """Shared brand end card (scene 5): crew waves on golden yard. backdrop(coll, M) may add the episode's build behind them."""
    F = lambda f: ctx["start"] + f
    M, coll = yard(golden=True)
    if backdrop:
        backdrop(coll, M)
    luna = character("Luna", 0.0, -2.2); max_ = character("Max", -1.15, -2.0, rz=-8); bob = character("Bob", 1.15, -2.0, rz=8)
    for a in (max_, luna, bob):
        clips.set_pose(a, clips.IDLE_A, F(0))
    clips.play(max_, "wave", F(0), 70); clips.play(bob, "celebrate", F(10), 80); clips.play(luna, "idle", F(0), 150, loops=2.5)
    for a in (max_, luna, bob):
        mood(a, F, [(0, "happy"), (60, "joy"), (149, "happy")], look=(0, 0.1))
    c, t = stage.camera("cam", lens=36, loc=(0.0, -7.0, 1.0), target=(0.0, -2.1, 1.0), fstop=5.6)
    stage.cam_move(c, t, F(0), F(149), (0.0, -7.2, 1.0), (0.0, -5.8, 0.95), (0.0, -2.1, 1.0), (0.0, -2.1, 1.0), 34, 34, kind="out")
