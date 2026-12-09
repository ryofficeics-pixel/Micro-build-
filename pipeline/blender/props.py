"""Reusable environment/prop library (bpy). Colors follow WORLD_BIBLE equipment + material canon."""
from __future__ import annotations
import math, sys
from pathlib import Path
import bpy, bmesh
from mathutils import Vector, Euler

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from pipeline.blender import bl

YEL, CHAR, GREY = "#F5B82E", "#303A40", "#8E959B"


def mats():
    return dict(
        yellow=bl.material("eq_yellow", YEL, rough=0.35, coat=0.4),
        charcoal=bl.material("eq_charcoal", CHAR, rough=0.5),
        grey=bl.material("eq_grey", GREY, rough=0.5),
        concrete=bl.material("concrete", "#A7ABAD", rough=0.85),
        soil=bl.material("soil", "#7A5A3E", rough=0.95),
        grass=bl.material("grass", "#6FA254", rough=0.9),
        steel=bl.material("steel", "#9AA5AD", rough=0.32, metal=0.85),
        steel_dark=bl.material("steel_dark", "#59636A", rough=0.4, metal=0.8),
        timber=bl.material("timber", "#B07B4A", rough=0.7),
        water=bl.material("water", "#4E93B8", rough=0.05, coat=0.0, alpha=1.0),
        rubber=bl.material("rubber", "#1E2326", rough=0.8),
        orange=bl.material("cone_orange", "#F07832", rough=0.5),
        white=bl.material("white", "#F0F1ED", rough=0.5),
        glass=bl.material("glass", "#8FB6C9", rough=0.05),
        blue=bl.material("light_blue", "#4A83B8", rough=0.4, emit="#4A83B8", emit_strength=1.0),
        leaf=bl.material("leaf", "#4F8A45", rough=0.8),
        trunk=bl.material("trunk", "#6B4A32", rough=0.9),
        rock=bl.material("rock", "#8A8176", rough=0.95),
    )


def bar(name, coll, mat, a, b, w=0.1, h=0.1, bevel=0.012):
    """Box member from point a to b (cross-section w x h)."""
    a, b = Vector(a), Vector(b)
    d = b - a
    L = d.length
    ob = bl.rbox(name, coll, mat, (w, L, h), (0, 0, 0), bevel=bevel, seg=2)
    # orient local +Y along d, keep local Z up where possible
    y = d.normalized()
    up = Vector((0, 0, 1)) if abs(y.z) < 0.95 else Vector((1, 0, 0))
    x = y.cross(up).normalized()
    z = x.cross(y)
    from mathutils import Matrix
    m = Matrix(((x.x, y.x, z.x, 0), (x.y, y.y, z.y, 0), (x.z, y.z, z.z, 0), (0, 0, 0, 1)))
    ob.matrix_world = Matrix.Translation((a + b) / 2) @ m
    return ob


def site(coll, M, ravine=3.0, half_x=9.0, bank=14.0, depth=2.2):
    """Two grassy banks along Y with a ravine + stream between. Bridge axis = Y. Top of banks z=0."""
    obs = {}
    for side, y0, y1 in (("near", -bank, -ravine), ("far", ravine, bank)):
        h = depth
        # soil top sits 0.08 below the grass cap top (coplanar faces cause shadow acne / black surfaces)
        ob = bl.rbox(f"bank_{side}", coll, M["soil"], (2 * half_x, y1 - y0, h - 0.08), (0, (y0 + y1) / 2, -0.08 - (h - 0.08) / 2), bevel=0.05, seg=2)
        cap = bl.rbox(f"bank_{side}_grass", coll, M["grass"], (2 * half_x + 0.04, y1 - y0 + 0.04, 0.1), (0, (y0 + y1) / 2, -0.05), bevel=0.03, seg=2)
        obs[side] = (ob, cap)
    # sloping ravine floor + stream
    floor = bl.rbox("ravine_floor", coll, M["soil"], (2 * half_x, 2 * ravine + 0.4, 0.2), (0, 0, -depth + 0.1), bevel=0.03, seg=2)
    water = bl.rbox("stream", coll, M["water"], (2 * half_x, 2 * ravine - 0.4, 0.05), (0, 0, -depth + 0.3), bevel=0.01, seg=1)
    for i, (x, y) in enumerate(((-2.2, 0.4), (1.9, -0.8), (-0.6, 1.4), (3.4, 1.0))):
        bl.sphere(f"rock{i}", coll, M["rock"], (0.35, 0.3, 0.22), (x, y, -depth + 0.4), seg=12, rings=8)
    obs["water"] = water
    return obs


def abutment(coll, M, y_edge, name, w=2.6):
    """Concrete bridge seat on the ravine lip (top at z=0.0)."""
    sgn = 1 if y_edge > 0 else -1
    ob = bl.rbox(f"abutment_{name}", coll, M["concrete"], (w, 1.2, 0.5), (0, y_edge + sgn * 0.45, -0.1), bevel=0.04, seg=2)
    return ob


def tree(coll, M, loc, s=1.0):
    x, y, z = loc
    bl.cylinder(f"trunk_{x:.0f}_{y:.0f}", coll, M["trunk"], 0.12 * s, 0.9 * s, (x, y, z + 0.45 * s), seg=10)
    for i, (dz, r) in enumerate(((1.1, 0.7), (1.6, 0.52), (2.0, 0.34))):
        bl.sphere(f"leaf_{x:.0f}_{y:.0f}_{i}", coll, M["leaf"], (r * s, r * s, r * s * 0.9), (x, y, z + dz * s), seg=14, rings=8)


def cone(coll, M, loc):
    x, y, z = loc
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=0.16, radius2=0.04, depth=0.42)
    bmesh.ops.translate(bm, vec=(x, y, z + 0.21), verts=bm.verts)
    ob = bl.mesh_obj(f"cone_{x:.1f}_{y:.1f}", bm, coll, M["orange"])
    bl.rbox(f"cone_base_{x:.1f}_{y:.1f}", coll, M["charcoal"], (0.36, 0.36, 0.03), (x, y, z + 0.015), bevel=0.01, seg=1)
    bl.cylinder(f"cone_band_{x:.1f}_{y:.1f}", coll, M["white"], 0.095, 0.07, (x, y, z + 0.22))
    return ob


# ----------------------------------------------------------------------- vehicles
def dump_truck(coll, M, name="truck"):
    """Yellow cab / charcoal chassis / grey bed. Origin: ground-center. Faces +Y (drives toward far bank).
    Returns (root_empty, wheels[list of objects], parts)."""
    root = bpy.data.objects.new(name, None)
    coll.objects.link(root)
    parts = []

    def add(ob, parent=root):
        ob.parent = parent
        parts.append(ob)
        return ob

    add(bl.rbox(f"{name}_chassis", coll, M["charcoal"], (0.95, 2.6, 0.18), (0, 0, 0.42), bevel=0.04))
    add(bl.rbox(f"{name}_cab", coll, M["yellow"], (0.95, 0.85, 0.85), (0, 0.9, 0.98), bevel=0.14))
    add(bl.rbox(f"{name}_hood", coll, M["yellow"], (0.9, 0.5, 0.45), (0, 1.38, 0.78), bevel=0.1))
    add(bl.rbox(f"{name}_windshield", coll, M["glass"], (0.8, 0.03, 0.4), (0, 0.5, 1.07), bevel=0.01, seg=1, rot=(0.2, 0, 0)))
    bed = add(bl.rbox(f"{name}_bed", coll, M["grey"], (1.0, 1.6, 0.6), (0, -0.55, 0.88), bevel=0.06))
    add(bl.rbox(f"{name}_bed_in", coll, M["steel_dark"], (0.82, 1.42, 0.05), (0, -0.55, 1.19), bevel=0.01, seg=1))
    add(bl.rbox(f"{name}_load", coll, M["soil"], (0.8, 1.35, 0.14), (0, -0.55, 1.2), bevel=0.05))
    wheels = []
    for i, (x, y) in enumerate(((0.5, 1.0), (-0.5, 1.0), (0.5, -0.95), (-0.5, -0.95), (0.5, -0.35), (-0.5, -0.35))):
        w = bl.cylinder(f"{name}_wheel{i}", coll, M["rubber"], 0.3, 0.22, (0, 0, 0), rot=(0, math.pi / 2, 0), seg=24)
        hub = bl.cylinder(f"{name}_hub{i}", coll, M["grey"], 0.14, 0.24, (0, 0, 0), rot=(0, math.pi / 2, 0), seg=16)
        piv = bpy.data.objects.new(f"{name}_wpiv{i}", None)
        coll.objects.link(piv)
        piv.parent = root
        piv.location = (x, y, 0.3)
        for o in (w, hub):
            o.parent = piv
        wheels.append(piv)
    return root, wheels, parts


def roll_truck(root, wheels, f0, f1, y0, y1, x=0.0, z_fn=None, step=3):
    """Key the truck driving along Y (ease in/out); wheels roll consistently with distance (r=0.3)."""
    n = max(1, (f1 - f0) // step)
    for i in range(n + 1):
        t = i / n
        e = t * t * (3 - 2 * t) * 0.0 + t  # constant speed after ramp:
        ramp = 0.08
        e = (t * t / (2 * ramp * (1 - ramp)) if t < ramp else
             ((1 - ramp) ** 0 * (t - ramp / 2) / (1 - ramp)) if t < 1 - ramp else
             1 - (1 - t) ** 2 / (2 * ramp * (1 - ramp)))
        e = min(1, max(0, e))
        f = f0 + i * (f1 - f0) / n
        y = y0 + (y1 - y0) * e
        z = z_fn(y) if z_fn else 0.0
        root.location = (x, y, z)
        root.keyframe_insert("location", frame=f)
        for w in wheels:
            w.rotation_euler = (-(y - y0) / 0.3, 0, 0)
            w.keyframe_insert("rotation_euler", frame=f)


def crane(coll, M, base=(3.4, -5.2, 0.0), boom_len=7.0, turret_z=1.25):
    """Mobile crane: charcoal chassis, yellow cab/boom. Returns dict(turret, boom, pivot=(x,y,z), L)."""
    root = bpy.data.objects.new("crane", None)
    coll.objects.link(root)

    def add(ob, parent=root):
        ob.parent = parent
        return ob

    add(bl.rbox("crane_chassis", coll, M["charcoal"], (1.5, 3.2, 0.45), (0, 0, 0.55), bevel=0.06))
    for i, (x, y) in enumerate(((0.8, 1.1), (-0.8, 1.1), (0.8, -1.1), (-0.8, -1.1))):
        wh = bl.cylinder(f"crane_wheel{i}", coll, M["rubber"], 0.38, 0.3, (x, y, 0.38), rot=(0, math.pi / 2, 0), seg=24)
        add(wh)
    for i, (x, y) in enumerate(((1.15, 1.7), (-1.15, 1.7), (1.15, -1.7), (-1.15, -1.7))):   # outriggers
        add(bl.rbox(f"crane_outrigger{i}", coll, M["yellow"], (0.3, 0.12, 0.12), (x * 0.85, y, 0.35), bevel=0.02, seg=2))
        add(bl.rbox(f"crane_pad{i}", coll, M["charcoal"], (0.4, 0.4, 0.05), (x, y, 0.025), bevel=0.01, seg=1))
    turret = bpy.data.objects.new("crane_turret", None)
    coll.objects.link(turret)
    turret.parent = root
    turret.location = (0, 0, turret_z)
    add(bl.cylinder("crane_slew", coll, M["charcoal"], 0.65, 0.12, (0, 0, 0)), turret)
    add(bl.rbox("crane_house", coll, M["yellow"], (1.2, 1.5, 0.9), (0, -0.1, 0.5), bevel=0.14), turret)
    add(bl.rbox("crane_cab", coll, M["yellow"], (0.7, 0.7, 0.7), (0.3, 0.55, 0.75), bevel=0.12), turret)
    add(bl.rbox("crane_cab_glass", coll, M["glass"], (0.5, 0.03, 0.4), (0.3, 0.9, 0.8), bevel=0.01, seg=1), turret)
    add(bl.rbox("crane_counterweight", coll, M["charcoal"], (1.1, 0.5, 0.7), (0, -0.95, 0.5), bevel=0.06), turret)
    boom = bpy.data.objects.new("crane_boom", None)
    coll.objects.link(boom)
    boom.parent = turret
    boom.location = (0, 0.2, 0.75)       # boom foot pivot (pitch about local X)
    boom_geo = bl.rbox("crane_boom_geo", coll, M["yellow"], (0.35, boom_len, 0.35), (0, boom_len / 2, 0), bevel=0.05)
    add(boom_geo, boom)
    add(bl.rbox("crane_boom_tip", coll, M["charcoal"], (0.4, 0.3, 0.4), (0, boom_len, 0), bevel=0.05, seg=2), boom)
    root.location = base
    return dict(root=root, turret=turret, boom=boom, L=boom_len, base=Vector(base), foot_local=Vector((0, 0.2, turret_z + 0.75)))


def crane_pose(c, hook_xy, frame):
    """Key turret yaw + boom pitch so the boom tip is directly above hook_xy. Returns tip world position.
    The boom foot is offset from the slew axis and rotates with the turret, so yaw is solved iteratively."""
    base, off, L = c["base"], c["foot_local"].y, c["L"]
    yaw = math.atan2(-(hook_xy[0] - base.x), hook_xy[1] - base.y)
    for _ in range(6):
        fx, fy = base.x - off * math.sin(yaw), base.y + off * math.cos(yaw)
        dx, dy = hook_xy[0] - fx, hook_xy[1] - fy
        yaw = math.atan2(-dx, dy)
    r = math.hypot(dx, dy)
    pitch = math.acos(min(0.97, r / L))
    c["turret"].rotation_euler = (0, 0, yaw)
    c["turret"].keyframe_insert("rotation_euler", frame=frame)
    c["boom"].rotation_euler = (pitch, 0, 0)
    c["boom"].keyframe_insert("rotation_euler", frame=frame)
    rr = L * math.cos(pitch)
    return Vector((fx - rr * math.sin(yaw), fy + rr * math.cos(yaw), base.z + c["foot_local"].z + L * math.sin(pitch)))


def cable(coll, M, name, a_obj, b_obj, r=0.012):
    """Thin cable between two empties/objects using Stretch-To (visually connects hook and load)."""
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=False, segments=6, radius1=r, radius2=r, depth=1.0)
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Euler((math.pi / 2, 0, 0)).to_matrix())
    bmesh.ops.translate(bm, vec=(0, 0.5, 0), verts=bm.verts)
    ob = bl.mesh_obj(name, bm, coll, M["steel_dark"])
    ob.parent = None
    ob.location = (0, 0, 0)
    c = ob.constraints.new('COPY_LOCATION'); c.target = a_obj
    s = ob.constraints.new('STRETCH_TO'); s.target = b_obj
    s.rest_length = 1.0
    s.volume = 'NO_VOLUME'
    return ob


# ----------------------------------------------------------------------- bridges
def truss_side(coll, M, name, x, y0, y1, panels=6, height=1.3, z0=0.05, w=0.1):
    """One Pratt-ish truss side along Y at lateral x. Returns list of member objects (all parented to an empty)."""
    root = bpy.data.objects.new(name, None)
    coll.objects.link(root)
    L = y1 - y0
    pw = L / panels
    members = []

    def add(ob):
        ob.parent = root
        members.append(ob)
        return ob

    x_final = x
    x = 0.0
    ys = [y0 + i * pw for i in range(panels + 1)]
    zt = z0 + height
    for i in range(panels):
        add(bar(f"{name}_bot{i}", coll, M["steel"], (x, ys[i], z0), (x, ys[i + 1], z0), w, w))
        add(bar(f"{name}_top{i}", coll, M["steel"], (x, ys[i], zt), (x, ys[i + 1], zt), w, w))
        mid = panels / 2
        a = (x, ys[i], z0) if i < mid else (x, ys[i], zt)
        b = (x, ys[i + 1], zt) if i < mid else (x, ys[i + 1], z0)
        add(bar(f"{name}_diag{i}", coll, M["yellow"], a, b, w * 0.8, w * 0.8))
    for i in range(panels + 1):
        add(bar(f"{name}_post{i}", coll, M["steel"], (x, ys[i], z0), (x, ys[i], zt), w, w))
        bl.sphere(f"{name}_gusset{i}a", coll, M["charcoal"], (0.075, 0.075, 0.075), (x, ys[i], z0), seg=12, rings=8).parent = root
        bl.sphere(f"{name}_gusset{i}b", coll, M["charcoal"], (0.075, 0.075, 0.075), (x, ys[i], zt), seg=12, rings=8).parent = root
    root.location = (x_final, 0, 0)
    return root, members


def deck(coll, M, name, y0, y1, x0=-0.95, x1=0.95, z=0.05):
    root = bpy.data.objects.new(name, None)
    coll.objects.link(root)
    n = int((y1 - y0) / 0.4)
    for i in range(n):
        y = y0 + (i + 0.5) * (y1 - y0) / n
        o = bl.rbox(f"{name}_slat{i}", coll, M["timber"], (x1 - x0 + 0.1, (y1 - y0) / n - 0.025, 0.1), (0, y, z - 0.05), bevel=0.01, seg=1)
        o.parent = root
    for xx in (x0 + 0.1, 0, x1 - 0.1):
        o = bl.rbox(f"{name}_stringer{xx}", coll, M["steel_dark"], (0.12, y1 - y0, 0.12), (xx, (y0 + y1) / 2, z - 0.16), bevel=0.01, seg=1)
        o.parent = root
    return root


def plank(coll, M, name, y0, y1, w=1.5, t=0.14, z_top=0.0):
    """Flat timber beam bridge with 'sag' shape key (ends fixed, middle drops). Returns (obj, sag_fn(y, amount))."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(w, y1 - y0, t), verts=bm.verts)
    bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=24, use_grid_fill=True)
    bmesh.ops.translate(bm, vec=(0, (y0 + y1) / 2, z_top - t / 2), verts=bm.verts)
    ob = bl.mesh_obj(name, bm, coll, M["timber"], smooth=False)
    md = ob.modifiers.new("Bevel", 'BEVEL'); md.width = 0.015; md.segments = 1
    ob.shape_key_add(name="Basis")
    k = ob.shape_key_add(name="sag", from_mix=False)
    k.value = 0.0
    yc, half = (y0 + y1) / 2, (y1 - y0) / 2
    for i, v in enumerate(ob.data.vertices):
        u = (v.co.y - yc) / half
        k.data[i].co = Vector((v.co.x, v.co.y, v.co.z - 1.0 * (1 - u * u)))   # unit sag; value scales it

    def drop(y, amount):
        u = (y - yc) / half
        return -amount * (1 - u * u)

    return ob, drop
