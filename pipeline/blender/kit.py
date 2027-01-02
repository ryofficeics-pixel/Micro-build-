"""Shared scene-building helpers for episodes (flat 'yard' set, character placement, acting shortcuts).
Demos live in the XZ plane; camera looks along +Y from y<0; characters default to facing the camera (-Y)."""
from __future__ import annotations
import math
import bpy
from mathutils import Vector
from pipeline.blender import bl, characters as ch, props, stage
from pipeline.animation import clips


def face_rz(dx, dy):
    return math.degrees(math.atan2(dx, -dy))


def place(arm, x, y, face=None, rz=0.0, z=0.0):
    arm.location = (x, y, z)
    if face is not None:
        rz = face_rz(face[0] - x, face[1] - y)
    arm.rotation_euler = (0, 0, math.radians(rz))
    bpy.context.view_layer.update()


def local(arm, world):
    return arm.matrix_world.inverted() @ Vector(world)


def character(name, x, y, face=None, rz=0.0):
    a = ch.build_character(name, bl.ensure_collection(f"CHAR_{name}"))
    place(a, x, y, face, rz)
    return a


def blinks(arm, f0, f1, seed):
    f = f0 + 20 + (seed * 13) % 30
    while f < f1 - 4:
        clips.blink(arm, int(f))
        f += 70 + (seed * 17 + int(f)) % 50


def mood(arm, F, keys, look=(0.3, 0.0)):
    """keys: [(local_frame, expr)]; also blinks."""
    for f, e in keys:
        clips.face(arm, e, F(f), look=look)
    blinks(arm, F(keys[0][0]), F(keys[-1][0]), abs(hash(arm["mb_character"])) % 7)


def yard(golden=False, trees=True, cones=True, office=True, size=60):
    """Flat build yard, top surface z=0. Returns (M, coll)."""
    M = props.mats()
    coll = bl.ensure_collection("SITE")
    stage.world_sky("golden" if golden else "day")
    stage.lights("golden" if golden else "day")
    bl.rbox("ground", coll, M["grass"], (size, size, 0.4), (0, 0, -0.2), bevel=0.01, seg=1)
    bl.rbox("pad", coll, M["concrete"], (7.0, 4.0, 0.04), (0, 0.2, 0.02), bevel=0.01, seg=1)
    if trees:
        for x, y, s in ((-6.5, 7.0, 1.5), (6.8, 8.0, 1.6), (-3.5, 11, 1.8), (3.5, 12, 1.5), (-9, 4, 1.3), (9, 3, 1.4), (-8, 9, 1.4)):
            props.tree(coll, M, (x, y, 0), s)
    if cones:
        for x, y in ((-3.3, -1.7), (3.3, -1.7)):
            props.cone(coll, M, (x, y, 0.0))
    if office:
        bl.rbox("office", coll, M["yellow"], (3.0, 2.2, 1.7), (-7.2, 5.5, 0.85), bevel=0.08)
        bl.rbox("office_roof", coll, M["charcoal"], (3.2, 2.4, 0.18), (-7.2, 5.5, 1.8), bevel=0.04)
    return M, coll


def hold(arm, f0, f1):
    clips.play(arm, "idle", f0, f1 - f0, loops=max(1, (f1 - f0) / 60))


def table(coll, M, loc, w=1.5, d=0.8, top_z=0.41):
    """Small work table; returns surface z."""
    x, y, _ = loc
    bl.rbox("table_top", coll, M["timber"], (w, d, 0.08), (x, y, top_z), bevel=0.02, seg=2)
    for sx in (-(w / 2 - 0.07), w / 2 - 0.07):
        for sy in (-(d / 2 - 0.07), d / 2 - 0.07):
            bl.rbox(f"table_leg{sx:.2f}{sy:.2f}", coll, M["steel_dark"], (0.07, 0.07, top_z - 0.04), (x + sx, y + sy, (top_z - 0.04) / 2), bevel=0.01, seg=1)
    return top_z + 0.04


def shoulder_z(arm):
    return arm.location.z + clips._arm_geom(arm, "L")[0].z
