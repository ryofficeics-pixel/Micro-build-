"""Shared bpy helpers (run inside Blender / the bpy wheel only)."""
from __future__ import annotations
import math
import bpy, bmesh
from mathutils import Vector, Matrix, Euler, Quaternion


def srgb_hex_to_linear(h: str) -> tuple[float, float, float]:
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)


_MATS: dict[str, bpy.types.Material] = {}


def material(name: str, hex_: str, rough=0.5, metal=0.0, coat=0.0, sss=0.0, emit=None, emit_strength=0.0, alpha=1.0):
    key = f"{name}|{hex_}|{rough}|{metal}|{coat}|{sss}|{emit}|{emit_strength}"
    if key in _MATS and _MATS[key].name in bpy.data.materials:
        return _MATS[key]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    col = srgb_hex_to_linear(hex_)
    b.inputs["Base Color"].default_value = (*col, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if coat:
        b.inputs["Coat Weight"].default_value = coat
        b.inputs["Coat Roughness"].default_value = 0.15
    if sss:
        b.inputs["Subsurface Weight"].default_value = sss
        b.inputs["Subsurface Radius"].default_value = (0.6, 0.25, 0.15)
        b.inputs["Subsurface Scale"].default_value = 0.02
    if emit:
        b.inputs["Emission Color"].default_value = (*srgb_hex_to_linear(emit), 1)
        b.inputs["Emission Strength"].default_value = emit_strength
    if alpha < 1:
        b.inputs["Alpha"].default_value = alpha
    m["mb_hex"] = hex_
    _MATS[key] = m
    return m


def _link(obj, coll):
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    coll.objects.link(obj)


def mesh_obj(name, bm: bmesh.types.BMesh, coll, mat=None, smooth=True):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    if mat:
        me.materials.append(mat)
    return ob


def sphere(name, coll, mat, r=(1, 1, 1), loc=(0, 0, 0), seg=32, rings=16, rot=(0, 0, 0)):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=rings, radius=1.0)
    bmesh.ops.scale(bm, vec=Vector(r), verts=bm.verts)
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Euler(rot).to_matrix())
    bmesh.ops.translate(bm, vec=Vector(loc), verts=bm.verts)
    return mesh_obj(name, bm, coll, mat)


def capsule(name, coll, mat, radius, length, a=(0, 0, 0), b=(0, 0, -1), seg=24, rings=12, taper=1.0):
    """Capsule between points a and b (length overrides distance if given as None)."""
    a, b = Vector(a), Vector(b)
    d = b - a
    L = d.length
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=rings, radius=radius)
    for v in bm.verts:
        v.co.z += (L / 2) * (1 if v.co.z >= 0 else -1)
        t = (v.co.z / (L / 2 + radius) + 1) / 2        # 0 at bottom end(b) .. 1 at top(a)
        s = 1 + (taper - 1) * (1 - t)
        v.co.x *= s
        v.co.y *= s
    # orient +Z to point from b to a
    up = (a - b).normalized()
    q = Vector((0, 0, 1)).rotation_difference(up)
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=q.to_matrix())
    bmesh.ops.translate(bm, vec=(a + b) / 2, verts=bm.verts)
    return mesh_obj(name, bm, coll, mat)


def rbox(name, coll, mat, size, loc=(0, 0, 0), bevel=0.02, rot=(0, 0, 0), seg=4, smooth=None):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=Vector(size), verts=bm.verts)
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Euler(rot).to_matrix())
    bmesh.ops.translate(bm, vec=Vector(loc), verts=bm.verts)
    if smooth is None:
        smooth = max(size) <= 2.5      # huge flat boxes shade badly when smoothed (black/speckled tops)
    ob = mesh_obj(name, bm, coll, mat, smooth=smooth)
    md = ob.modifiers.new("Bevel", 'BEVEL')
    md.width = bevel
    md.segments = seg
    md.limit_method = 'ANGLE'
    return ob


def cylinder(name, coll, mat, radius, depth, loc=(0, 0, 0), rot=(0, 0, 0), seg=32, scale=(1, 1, 1)):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=radius, radius2=radius, depth=depth)
    bmesh.ops.scale(bm, vec=Vector(scale), verts=bm.verts)
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Euler(rot).to_matrix())
    bmesh.ops.translate(bm, vec=Vector(loc), verts=bm.verts)
    return mesh_obj(name, bm, coll, mat)


def skin_to(ob, arm, bone_name):
    """Rigid-skin an object to one bone: vertex group + Armature modifier (first in stack)."""
    ob.parent = arm
    vg = ob.vertex_groups.new(name=bone_name)
    vg.add(list(range(len(ob.data.vertices))), 1.0, 'REPLACE')
    md = ob.modifiers.new("Armature", 'ARMATURE')
    md.object = arm
    # move armature modifier first
    idx = len(ob.modifiers) - 1
    for _ in range(idx):
        bpy.context.view_layer.objects.active = ob
        with bpy.context.temp_override(object=ob, active_object=ob):
            bpy.ops.object.modifier_move_up(modifier=md.name)


def world_bbox(ob, depsgraph=None):
    dg = depsgraph or bpy.context.evaluated_depsgraph_get()
    ev = ob.evaluated_get(dg)
    me = ev.to_mesh()
    pts = [ev.matrix_world @ v.co for v in me.vertices]
    ev.to_mesh_clear()
    if not pts:
        return None
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    return mn, mx


def ensure_collection(name, parent=None):
    c = bpy.data.collections.get(name) or bpy.data.collections.new(name)
    p = parent or bpy.context.scene.collection
    if c.name not in p.children:
        p.children.link(c)
    return c


def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _MATS.clear()
