"""Procedural, spec-driven builder for Max / Luna / Bob.

Everything is derived from characters/<name>/spec.toml (which mirrors the locked bible), so identity
is reproducible. Rig = rigid-skinned armature (one bone per segment) + face bones + mouth shape keys.
STATUS: prototype geometry (see DECISIONS.md D-006) — proportions & palette are bible-exact,
sculpted detail is not. Not an approved final model.
"""
from __future__ import annotations
import math, sys
from pathlib import Path
import bpy
from mathutils import Vector, Matrix, Euler, Quaternion

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from pipeline.blender import bl
from pipeline.common.config import character_spec

BODY_PARTS = {"body"}          # objects tagged mb_part == 'body' define the height measurement


def _tag(ob, part):
    ob["mb_part"] = part
    return ob


def build_character(name: str, coll=None, loc=(0, 0, 0)):
    """Returns the armature object. Character stands on z=0, faces -Y."""
    sp = character_spec(name)
    u = sp["unit_px"]
    P = {k: v / u for k, v in sp["proportions_px"].items()}
    C = sp["colors"]
    st = sp["style"]
    nm = sp["name"]
    coll = coll or bl.ensure_collection(f"CHAR_{nm}")

    H, hh, hw = P["total_height"], P["head_height"], P["head_width"]
    th, lh = P["torso_height"], P["leg_height"]
    sw, tw, hipw = P["shoulder_width"], P["torso_width"], P["hip_width"]
    hip_z = lh
    chest_top = hip_z + th
    head_cz = chest_top + hh / 2 - 0.03
    head_top = head_cz + hh / 2
    hd = hw * 0.86                         # head depth
    rx, ry, rz = hw / 2, hd / 2, hh / 2
    td = tw * 0.62                         # torso depth
    shoulder_z = chest_top - 0.06

    def M(label, hex_, **kw):
        return bl.material(f"{nm}_{label}", hex_, **kw)

    m_skin = M("skin", C["skin"], rough=0.55, sss=0.2)
    m_hair = M("hair", C["hair"], rough=0.5)
    m_hat = M("hat", C["hat"], rough=0.28, coat=0.6)
    m_hat_sh = M("hat_shadow", C["hat_shadow"], rough=0.35)
    m_vest = M("vest", C["vest"], rough=0.7)
    m_trim = M("vest_trim", C["vest_trim"], rough=0.7)
    m_strip = M("reflective", "#E6E6D8", rough=0.35, emit="#E6E6D8", emit_strength=0.05)
    m_shirt = M("shirt", C["shirt"], rough=0.8)
    m_trou = M("trousers", C["trousers"], rough=0.8)
    m_boot = M("boots", C["boots"], rough=0.55)
    m_dev = M("device", C["device"], rough=0.4)
    m_eyew = M("sclera", "#FAF8F2", rough=0.2)
    m_iris = M("iris", C["eyes"], rough=0.2)
    m_pup = M("pupil", "#0B0807", rough=0.1)
    m_catch = M("catch", "#FFFFFF", rough=0.0, emit="#FFFFFF", emit_strength=4.0)
    m_mouth = M("mouth_in", "#5A1F22", rough=0.4)
    m_brow = M("brow", C["hair"], rough=0.6)

    # ---------- armature ----------
    arm_data = bpy.data.armatures.new(f"{nm}_rig")
    arm = bpy.data.objects.new(f"{nm}_rig", arm_data)
    coll.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    arm.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    eb = arm_data.edit_bones

    def bone(n, head, tail, parent=None):
        b = eb.new(n)
        b.head, b.tail = Vector(head), Vector(tail)
        if parent:
            b.parent = eb[parent]
        return b

    bone("root", (0, 0, 0), (0, 0, 0.1))
    bone("hips", (0, 0, hip_z), (0, 0, hip_z + 0.08), "root")
    bone("spine", (0, 0, hip_z + 0.08), (0, 0, hip_z + th * 0.55), "hips")
    bone("chest", (0, 0, hip_z + th * 0.55), (0, 0, chest_top), "spine")
    bone("neck", (0, 0, chest_top), (0, 0, chest_top + 0.05), "chest")
    bone("head", (0, 0, chest_top + 0.05), (0, 0, head_top), "neck")
    ex = P["eye_spacing"] / 2
    ez = head_cz + rz * 0.06
    ey = -ry * math.sqrt(max(0.0, 1 - (ex / rx) ** 2 - ((ez - head_cz) / rz) ** 2))
    for s, sx in (("L", 1), ("R", -1)):
        bone(f"eye.{s}", (sx * ex, ey + 0.03, ez), (sx * ex, ey - 0.01, ez), "head")
        bone(f"pupil.{s}", (sx * ex, ey + 0.03, ez), (sx * ex, ey - 0.01, ez), "head")
        bone(f"brow.{s}", (sx * ex, ey + 0.02, ez + 0.05), (sx * ex, ey - 0.01, ez + 0.05), "head")
        sx_ = sx * (sw / 2)
        ua = th * 0.43
        bone(f"upperarm.{s}", (sx_, 0, shoulder_z), (sx_, 0, shoulder_z - ua), "chest")
        bone(f"forearm.{s}", (sx_, 0, shoulder_z - ua), (sx_, 0, shoulder_z - ua - th * 0.36), "upperarm." + s)
        bone(f"hand.{s}", (sx_, 0, shoulder_z - ua - th * 0.36), (sx_, 0, shoulder_z - ua - th * 0.36 - P["hand_length"] * 0.8), "forearm." + s)
        hx = sx * hipw * 0.25
        kn = hip_z - lh * 0.46
        an = 0.085
        bone(f"thigh.{s}", (hx, 0, hip_z), (hx, 0, kn), "hips")
        bone(f"shin.{s}", (hx, 0, kn), (hx, 0, an), "thigh." + s)
        bone(f"foot.{s}", (hx, 0, an), (hx, -P["boot_length"] * 0.55, 0.02), "shin." + s)
    bpy.ops.object.mode_set(mode='OBJECT')

    def sk(ob, bone_name, part="body"):
        _tag(ob, part)
        coll_ = coll
        bl.skin_to(ob, arm, bone_name)
        return ob

    # ---------- torso ----------
    trunk_h = th * 0.98
    sk(bl.rbox(f"{nm}_shirt", coll, m_shirt, (tw * 0.98, td * 0.96, trunk_h), (0, 0, hip_z + trunk_h / 2 - 0.01), bevel=0.06), "chest")
    sk(bl.rbox(f"{nm}_hips", coll, m_trou, (hipw * 1.02, td * 0.9, 0.12), (0, 0, hip_z + 0.0), bevel=0.04), "hips")
    vh = th * 0.88
    vz = hip_z + th * 0.5 + 0.0
    sk(bl.rbox(f"{nm}_vest", coll, m_vest, (tw * 1.04, td * 1.05, vh), (0, 0, vz), bevel=0.055), "chest")
    # trim edging + collar
    sk(bl.rbox(f"{nm}_vest_hem", coll, m_trim, (tw * 1.06, td * 1.07, 0.018), (0, 0, vz - vh / 2 + 0.01), bevel=0.008), "chest")
    sk(bl.rbox(f"{nm}_collar", coll, m_shirt, (0.16, 0.12, 0.05), (0, 0, chest_top - 0.01), bevel=0.02), "neck")
    # reflective strips (2 vertical + 1 horizontal), front and back
    for side, yy in (("f", -td * 1.05 / 2 - 0.002), ("b", td * 1.05 / 2 + 0.002)):
        for sx in (-0.26, 0.26):
            sk(bl.rbox(f"{nm}_strip_v{side}{sx}", coll, m_strip, (0.03, 0.006, vh * 0.86), (sx * tw, yy, vz), bevel=0.002, seg=1), "chest")
        sk(bl.rbox(f"{nm}_strip_h{side}", coll, m_strip, (tw * 1.0, 0.006, 0.03), (0, yy, vz - vh * 0.12), bevel=0.002, seg=1), "chest")

    # ---------- limbs ----------
    for s, sx in (("L", 1), ("R", -1)):
        sx_ = sx * sw / 2
        ua = th * 0.43
        fa = th * 0.36
        z0 = shoulder_z
        sk(bl.capsule(f"{nm}_sleeve.{s}", coll, m_shirt, 0.05, ua, (sx_, 0, z0 + 0.01), (sx_, 0, z0 - ua)), f"upperarm.{s}")
        sk(bl.capsule(f"{nm}_forearm.{s}", coll, m_skin, 0.043, fa, (sx_, 0, z0 - ua), (sx_, 0, z0 - ua - fa), taper=0.9), f"forearm.{s}")
        hz = z0 - ua - fa - P["hand_length"] * 0.4
        hand = bl.sphere(f"{nm}_hand.{s}", coll, m_skin, (0.05, 0.052, P["hand_length"] * 0.5), (sx_, 0, hz))
        sk(hand, f"hand.{s}")
        thumb = bl.sphere(f"{nm}_thumb.{s}", coll, m_skin, (0.02, 0.022, 0.032), (sx_ - sx * 0.003, -0.04, hz + 0.02), rot=(0.5, 0, 0))
        sk(thumb, f"hand.{s}")
        hx = sx * hipw * 0.25
        kn = hip_z - lh * 0.46
        sk(bl.capsule(f"{nm}_thigh.{s}", coll, m_trou, 0.062, hip_z - kn, (hx, 0, hip_z), (hx, 0, kn), taper=0.92), f"thigh.{s}")
        sk(bl.capsule(f"{nm}_shin.{s}", coll, m_trou, 0.056, kn - 0.085, (hx, 0, kn), (hx, 0, 0.085), taper=0.95), f"shin.{s}")
        bl_ = P["boot_length"]
        sk(bl.rbox(f"{nm}_boot.{s}", coll, m_boot, (0.1, bl_, 0.095), (hx, -bl_ * 0.5 + 0.06, 0.0475), bevel=0.035), f"foot.{s}")
        # sole
        sk(bl.rbox(f"{nm}_sole.{s}", coll, m_hat_sh if False else m_dev, (0.104, bl_ * 1.01, 0.018), (hx, -bl_ * 0.5 + 0.06, 0.009), bevel=0.006), f"foot.{s}")

    # ---------- head ----------
    sk(bl.sphere(f"{nm}_neck", coll, m_skin, (0.05, 0.05, 0.05), (0, 0, chest_top + 0.01)), "neck")
    head = bl.sphere(f"{nm}_head", coll, m_skin, (rx, ry, rz), (0, 0, head_cz), seg=48, rings=24)
    if st["face"] == "rounded-square":
        _squarify(head, 0.22, (rx, rz), head_cz)
    elif st["face"] == "soft-oval":
        _squarify(head, 0.05, (rx, rz), head_cz)
    sk(head, "head")

    def surf_y(x, z):
        t = 1 - (x / rx) ** 2 - ((z - head_cz) / rz) ** 2
        return -ry * math.sqrt(max(t, 0.02))

    for s, sx in (("L", 1), ("R", -1)):
        er = P["eye_diameter"] / 2
        cx, cy, cz = sx * ex, ey, ez
        sk(bl.sphere(f"{nm}_sclera.{s}", coll, m_eyew, (er, er * 0.45, er * 1.08), (cx, cy + 0.012, cz)), f"eye.{s}")
        sk(bl.sphere(f"{nm}_iris.{s}", coll, m_iris, (er * 0.74, er * 0.2, er * 0.80), (cx, cy - 0.020, cz - 0.004)), f"pupil.{s}")
        sk(bl.sphere(f"{nm}_pupil.{s}", coll, m_pup, (er * 0.36, er * 0.12, er * 0.42), (cx, cy - 0.032, cz - 0.004)), f"pupil.{s}")
        sk(bl.sphere(f"{nm}_catch1.{s}", coll, m_catch, (er * 0.15, er * 0.05, er * 0.15), (cx + sx * 0.012, cy - 0.04, cz + er * 0.32), seg=12, rings=8), f"pupil.{s}")
        sk(bl.sphere(f"{nm}_catch2.{s}", coll, m_catch, (er * 0.08, er * 0.03, er * 0.08), (cx - sx * 0.014, cy - 0.04, cz - er * 0.28), seg=12, rings=8), f"pupil.{s}")
        thick = 0.026 if nm in ("Max", "Bob") else 0.018
        bw = 0.085 if nm != "Luna" else 0.075
        b = bl.capsule(f"{nm}_brow.{s}", coll, m_brow, thick, bw, (cx + bw / 2, 0, 0), (cx - bw / 2, 0, 0), seg=12, rings=6)
        b.location = (0, 0, 0)
        by = surf_y(cx, ez + 0.05) - 0.003
        for v in b.data.vertices:
            v.co.y += by
            v.co.z += ez + 0.05
        sk(b, f"brow.{s}")
        # ear
        sk(bl.sphere(f"{nm}_ear.{s}", coll, m_skin, (0.02, 0.04, 0.055), (sx * (rx - 0.004), 0.0, head_cz - 0.01)), "head")

    nw = P["nose_width"]
    nz = ez - rz * 0.20
    sk(bl.sphere(f"{nm}_nose", coll, m_skin, (nw / 2, nw * 0.45, nw * 0.38), (0, surf_y(0, nz) - 0.006, nz)), "head")

    mw = P["mouth_width"] / 2
    mz = ez - rz * 0.50
    mouth = _mouth(f"{nm}_mouth", coll, m_mouth, mw)
    mouth.location = (0, surf_y(0, mz) + 0.004, mz)
    sk(mouth, "head")
    bpy.context.view_layer.update()

    # ---------- hair ----------
    hair_style = st["hair"]
    hcap = bl.sphere(f"{nm}_hair", coll, m_hair, (rx * 1.035, ry * 1.04, rz * 1.02), (0, 0.025, head_cz + 0.015), seg=40, rings=20)
    _cut_front(hcap, head_cz + rz * 0.28)
    sk(hcap, "head")
    # fringe visible under hat
    sk(bl.sphere(f"{nm}_fringe", coll, m_hair, (rx * 0.80, 0.045, 0.058), (0.0, surf_y(0, head_cz + rz * 0.42) + 0.01, head_cz + rz * 0.42), rot=(0.25, 0, 0)), "head")
    for sx in (-1, 1):
        sk(bl.sphere(f"{nm}_sideburn{sx}", coll, m_hair, (0.026, 0.05, 0.07), (sx * (rx - 0.03), -0.06, head_cz + rz * 0.28)), "head")
    if hair_style == "shoulder-ponytail":
        for sx in (-1, 1):
            sk(bl.capsule(f"{nm}_sidehair{sx}", coll, m_hair, 0.052, 0.20, (sx * (rx - 0.03), 0.04, head_cz + 0.05), (sx * (rx - 0.01), 0.05, head_cz - 0.20), taper=0.7), "head")
        sk(bl.capsule(f"{nm}_ponytail", coll, m_hair, 0.055, 0.20, (0, ry * 0.95, head_cz - 0.03), (0, ry * 1.15, head_cz - 0.24), taper=0.55), "head")
        sk(bl.sphere(f"{nm}_tie", coll, m_trim, (0.035, 0.035, 0.03), (0, ry * 0.97, head_cz - 0.04)), "head")
    elif hair_style == "short-wavy":
        for i, sx in enumerate((-0.6, 0.0, 0.6)):
            sk(bl.sphere(f"{nm}_wave{i}", coll, m_hair, (0.07, 0.04, 0.045), (sx * rx * 0.7, surf_y(sx * rx * 0.7, head_cz + rz * 0.55) + 0.005, head_cz + rz * 0.52)), "head")

    # ---------- hard hat ----------
    hat_cz = head_cz + rz * 0.40
    hat_rz = H - hat_cz
    hat = bl.sphere(f"{nm}_hat", coll, m_hat, (rx * 1.07, ry * 1.10, hat_rz), (0, 0.01, hat_cz), seg=48, rings=24)
    _keep_above(hat, hat_cz)
    sd = hat.modifiers.new("Solidify", 'SOLIDIFY'); sd.thickness = 0.012; sd.offset = -1
    sk(hat, "head")
    sk(bl.cylinder(f"{nm}_hat_rim", coll, m_hat_sh, 1.0, 0.014, (0, 0.01, hat_cz + 0.004), scale=(rx * 1.08, ry * 1.11, 1)), "head")
    # short front brim
    brim = bl.sphere(f"{nm}_hat_brim", coll, m_hat, (rx * 0.95, 0.10, 0.016), (0, -ry * 1.12, hat_cz + 0.006), seg=32, rings=8)
    sk(brim, "head")
    sk(bl.rbox(f"{nm}_hat_ridge", coll, m_hat_sh, (0.07, hd * 0.9, 0.04), (0, 0.01, H - 0.018), bevel=0.018), "head")

    # ---------- signature props ----------
    _props(nm, st["prop"], coll, arm, sk, C, P, vz, vh, tw, td, hip_z, sw, th, shoulder_z, M)

    arm.location = loc
    arm["mb_character"] = nm
    arm["mb_spec_id"] = sp["id"]
    arm["mb_bible_version"] = sp["bible_version"]
    arm["mb_status"] = "PROTOTYPE-NOT-APPROVED"
    arm.rotation_mode = 'XYZ'
    return arm


def _squarify(ob, k, rxz, cz):
    """Blend sphere toward a superellipse (rounded-square) in XZ for the face silhouette."""
    rx, rz = rxz
    for v in ob.data.vertices:
        x, z = v.co.x / rx, (v.co.z - cz) / rz
        r = math.hypot(x, z)
        if r < 1e-6:
            continue
        # push diagonal directions outward
        ang = math.atan2(z, x)
        f = 1 + k * (math.sin(2 * ang) ** 2) * 0.25
        v.co.x *= f
        v.co.z = cz + (v.co.z - cz) * f


def _cut_front(ob, z_cut):
    """Keep hair as a back/top cap: drop vertices in front-lower region (visible face)."""
    import bmesh
    bm = bmesh.new(); bm.from_mesh(ob.data)
    kill = [v for v in bm.verts if v.co.y < -0.03 and v.co.z < z_cut + 0.15]
    bmesh.ops.delete(bm, geom=kill, context='VERTS')
    bm.to_mesh(ob.data); bm.free()
    sd = ob.modifiers.new("Solidify", 'SOLIDIFY'); sd.thickness = 0.01


def _keep_above(ob, z):
    import bmesh
    bm = bmesh.new(); bm.from_mesh(ob.data)
    kill = [v for v in bm.verts if v.co.z < z - 1e-5]
    bmesh.ops.delete(bm, geom=kill, context='VERTS')
    bm.to_mesh(ob.data); bm.free()
    for p in ob.data.polygons:
        p.use_smooth = True


def _mouth(name, coll, mat, half_w):
    """Mouth lens with shape keys: smile / open / wide / oo / frown."""
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=12, radius=1.0)
    for v in bm.verts:
        v.co.x *= half_w; v.co.y *= 0.012; v.co.z *= 0.014
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    me.materials.append(mat)
    for p in me.polygons:
        p.use_smooth = True
    base = [v.co.copy() for v in me.vertices]
    ob.shape_key_add(name="Basis")

    def key(kn, fn):
        k = ob.shape_key_add(name=kn, from_mix=False)
        k.value = 0.0
        for i, v in enumerate(base):
            k.data[i].co = fn(v.copy())

    key("smile", lambda v: Vector((v.x, v.y, v.z + 0.045 * (v.x / half_w) ** 2 * 1.0 - 0.006)))
    key("frown", lambda v: Vector((v.x, v.y, v.z - 0.04 * (v.x / half_w) ** 2 + 0.004)))
    key("open", lambda v: Vector((v.x * 0.88, v.y * 1.4, v.z * 7.5 + (0.0 if v.z >= 0 else -0.0) - 0.02 * (1 if v.z < 0 else 0))))
    key("wide", lambda v: Vector((v.x * 1.18, v.y, v.z * 1.8)))
    key("oo", lambda v: Vector((v.x * 0.38, v.y * 1.4, v.z * 6.0)))
    return ob


def _props(nm, prop, coll, arm, sk, C, P, vz, vh, tw, td, hip_z, sw, th, shoulder_z, M):
    m_dev = M("device", C["device"], rough=0.4)
    hand_z = shoulder_z - th * 0.43 - th * 0.36 - P["hand_length"] * 0.4
    if prop == "walkie_talkie":
        x, y, z = tw * 0.27, -td * 0.53 - 0.02, vz + vh * 0.12
        sk(bl.rbox("Max_walkie", coll, m_dev, (0.095, 0.04, 0.155), (x, y, z), bevel=0.014), "chest", "prop")
        sk(bl.cylinder("Max_walkie_ant", coll, m_dev, 0.008, 0.07, (x + 0.03, y, z + 0.11)), "chest", "prop")
        sk(bl.rbox("Max_walkie_grille", coll, M("grille", "#1B2226"), (0.06, 0.006, 0.05), (x, y - 0.02, z + 0.03), bevel=0.004, seg=2), "chest", "prop")
    elif prop == "blueprint_tablet":
        m_bp = M("blueprint", C["blueprint"], rough=0.8)
        # blueprint roll in right hand; tablet in left hand (bible: either or both)
        sx = -sw / 2
        roll = bl.cylinder("Luna_blueprint", coll, m_bp, 0.035, 0.21, (sx, -0.03, hand_z + 0.02), rot=(math.pi / 2 * 0, 0, 0))
        sk(roll, "hand.R", "prop")
        sk(bl.cylinder("Luna_blueprint_cap", coll, M("bp_band", "#F0F1ED"), 0.037, 0.02, (sx, -0.03, hand_z + 0.05)), "hand.R", "prop")
        tb = bl.rbox("Luna_tablet", coll, m_dev, (0.115, 0.014, 0.165), (sw / 2 + 0.0, -0.065, hand_z + 0.02), bevel=0.008)
        sk(tb, "hand.L", "prop")
        sk(bl.rbox("Luna_tablet_screen", coll, M("screen", "#4A83B8", rough=0.2, emit="#4A83B8", emit_strength=0.6),
                   (0.095, 0.004, 0.14), (sw / 2, -0.074, hand_z + 0.02), bevel=0.003, seg=2), "hand.L", "prop")
    elif prop == "toolbelt_remote":
        m_belt = M("tool_belt", C["tool_belt"], rough=0.6)
        sk(bl.rbox("Bob_belt", coll, m_belt, (P["hip_width"] * 1.1, td * 0.98, 0.05), (0, 0, hip_z + 0.07), bevel=0.02), "hips", "prop")
        sk(bl.rbox("Bob_buckle", coll, M("buckle", "#B8B8B0", rough=0.3, metal=0.9), (0.05, 0.012, 0.04), (0, -td * 0.5 - 0.005, hip_z + 0.07), bevel=0.005), "hips", "prop")
        for i, (x, w, h) in enumerate(((0.12, 0.05, 0.1), (-0.13, 0.045, 0.085))):
            sk(bl.rbox(f"Bob_pouch{i}", coll, m_belt, (w, 0.04, h), (x, -td * 0.48, hip_z + 0.02), bevel=0.012), "hips", "prop")
        sk(bl.cylinder("Bob_hammer_handle", coll, M("wood", "#8A5E3B"), 0.008, 0.11, (0.12, -td * 0.5 - 0.02, hip_z + 0.06)), "hips", "prop")
        sk(bl.rbox("Bob_hammer_head", coll, M("steel", "#6B7378", rough=0.35, metal=0.9), (0.04, 0.016, 0.02), (0.12, -td * 0.5 - 0.02, hip_z + 0.12), bevel=0.004), "hips", "prop")
        # controller in right hand
        x = -sw / 2
        sk(bl.rbox("Bob_remote", coll, m_dev, (0.08, 0.05, 0.1), (x, -0.045, hand_z + 0.02), bevel=0.012), "hand.R", "prop")
        sk(bl.cylinder("Bob_stick", coll, M("stick", "#E3A72F", rough=0.4), 0.009, 0.05, (x, -0.045, hand_z + 0.09)), "hand.R", "prop")


def measure(arm):
    """World-space height/width of body parts (excl. props) -> dict (units)."""
    dg = bpy.context.evaluated_depsgraph_get()
    zmin, zmax = 1e9, -1e9
    xmin, xmax = 1e9, -1e9
    for ob in bpy.data.objects:
        if ob.parent == arm and ob.get("mb_part") == "body":
            bb = bl.world_bbox(ob, dg)
            if bb:
                zmin, zmax = min(zmin, bb[0].z), max(zmax, bb[1].z)
                xmin, xmax = min(xmin, bb[0].x), max(xmax, bb[1].x)
    return {"height": zmax - zmin, "zmin": zmin, "width": xmax - xmin}
