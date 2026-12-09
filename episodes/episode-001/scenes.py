"""Episode 001 scene content. Infrastructure lives in pipeline/; this file only composes it.
All frame numbers are GLOBAL (scene start offset added via F())."""
from __future__ import annotations
import math, sys
from pathlib import Path
import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl, characters as ch, props, stage
from pipeline.animation import clips

TRUSS_Y = 3.4          # truss half-length
SEAT_Z = 0.2           # bottom-chord centreline on abutment seats
CRANE_BASE = (4.4, -5.2, 0.0)
CRANE_L = 10.0
LAY = {"A": (-2.2, -9.4), "B": (-2.2, -11.0), "D": (0.2, -12.6)}   # laydown centre (x,y); members lie along X (rot 90 deg)
FINAL_X = {"A": 0.85, "B": -0.85}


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


def blinks(arm, f0, f1, seed):
    f = f0 + 20 + (seed * 13) % 30
    while f < f1 - 4:
        clips.blink(arm, int(f))
        f += 70 + (seed * 17 + int(f)) % 50


def hold_neutral(arm, f0, f1):
    """Idle breathing between f0..f1 (global)."""
    clips.play(arm, "idle", f0, f1 - f0, loops=max(1, (f1 - f0) / 60))


def base_scene(ctx, golden=False, truss=None, plank_on=True, laydown=True, trees=True, cones=True):
    """Common site. truss: None | 'built'. Returns dict of handles."""
    M = props.mats()
    scene = bpy.context.scene
    coll = bl.ensure_collection("SITE")
    h = {"M": M, "coll": coll}
    stage.world_sky("golden" if golden else "day")
    h["sun"] = stage.lights("golden" if golden else "day")
    s = props.site(coll, M)
    props.abutment(coll, M, -3.0, "near")
    props.abutment(coll, M, 3.0, "far")
    ground = bl.rbox("ground_far_plane", coll, M["grass"], (60, 60, 0.1), (0, 0, -2.45), bevel=0.01, seg=1)
    if trees:
        for i, (x, y, sc) in enumerate(((-6.5, 6.5, 1.4), (6.8, 8.0, 1.6), (-4.5, 11, 1.8), (3.0, 12, 1.5), (-9.0, -8.5, 1.3), (8.2, -2.0, 1.2), (8, -8, 1.5))):
            props.tree(coll, M, (x, y, 0), sc)
    if cones:
        for x, y in ((-1.9, -3.4), (1.9, -3.4), (-1.9, 3.4), (1.9, 3.4)):
            props.cone(coll, M, (x, y, 0.0))
    # base camp office (recurring set piece, left near bank)
    bl.rbox("office", coll, M["yellow"], (3.0, 2.2, 1.7), (-6.4, -10.5, 0.85), bevel=0.08)
    bl.rbox("office_roof", coll, M["charcoal"], (3.2, 2.4, 0.18), (-6.4, -10.5, 1.8), bevel=0.04)
    bl.rbox("office_door", coll, M["charcoal"], (0.7, 0.05, 1.2), (-6.4, -9.38, 0.6), bevel=0.02, seg=2)
    bl.rbox("office_window", coll, M["glass"], (0.9, 0.05, 0.6), (-7.3, -9.38, 1.0), bevel=0.02, seg=2)
    h["plank"] = None
    if plank_on:
        h["plank"], h["drop"] = props.plank(coll, M, "plank", -3.45, 3.45, w=1.5, z_top=0.0)
    if truss == "built":
        for nm, x in (("A", FINAL_X["A"]), ("B", FINAL_X["B"])):
            r, _ = props.truss_side(coll, M, f"truss{nm}", x, -TRUSS_Y, TRUSS_Y, z0=SEAT_Z)
        props.deck(coll, M, "deckD", -TRUSS_Y, TRUSS_Y, z=SEAT_Z + 0.02).location = (0, 0, 0)
        # cross bracing at ends
        for yy in (-TRUSS_Y, TRUSS_Y):
            bl.rbox(f"portal{yy}", coll, M["steel"], (1.8, 0.1, 0.1), (0, yy, SEAT_Z + 1.3), bevel=0.01, seg=1)
    if laydown:
        # prefab members stacked on the near bank (continuity: same objects the crane lifts in scene 3)
        h["lay"] = {}
        for nm in ("A", "B"):
            if truss == "built":
                break
            x, y = LAY[nm]
            r, mem = props.truss_side(coll, M, f"truss{nm}", x, -TRUSS_Y, TRUSS_Y, z0=0.2)
            r.location = (x, y, 0)
            r.rotation_euler = (0, 0, math.radians(90))
            h["lay"][nm] = r
        if truss != "built":
            d = props.deck(coll, M, "deckD", -TRUSS_Y, TRUSS_Y, z=0.2 + 0.02)
            d.location = (LAY["D"][0], LAY["D"][1], 0)
            d.rotation_euler = (0, 0, math.radians(90))
            h["lay"]["D"] = d
    return h


def character(name, x, y, face=None, rz=0.0):
    a = ch.build_character(name, bl.ensure_collection(f"CHAR_{name}"))
    place(a, x, y, face, rz)
    return a


# ======================================================================================================
def scene_1(ctx):
    F = lambda f: ctx["start"] + f
    h = base_scene(ctx, golden=False, truss=None, plank_on=True, laydown=True)
    M, coll = h["M"], h["coll"]
    root, wheels, _ = props.dump_truck(coll, M, "truck")
    max_ = character("Max", -2.0, -4.2, face=(0, 0))
    bob = character("Bob", -3.0, -4.7, face=(0, 0))
    # truck motion + plank sag (sag follows the truck's load position)
    A = 0.62

    def amount(y):
        u = max(0.0, 1 - abs(y) / 3.45)
        return A * (u ** 0.85) * 1.0

    f0, f1 = 8, 142
    y0, y1 = -5.4, 5.6
    n = (f1 - f0) // 3
    for i in range(n + 1):
        t = i / n
        ramp = 0.1
        e = (t * t / (2 * ramp * (1 - ramp)) if t < ramp else (t - ramp / 2) / (1 - ramp) if t < 1 - ramp
             else 1 - (1 - t) ** 2 / (2 * ramp * (1 - ramp)))
        y = y0 + (y1 - y0) * min(1, max(0, e))
        f = F(f0 + i * 3)
        a_ = amount(y) if abs(y) < 3.45 else 0.0
        z = h["drop"](y, a_) if abs(y) < 3.45 else 0.0
        eps = 0.05
        slope = (h["drop"](y + eps, amount(y + eps)) - h["drop"](y - eps, amount(y - eps))) / (2 * eps) if abs(y) < 3.4 else 0.0
        root.location = (0, y, z)
        root.keyframe_insert("location", frame=f)
        root.rotation_euler = (math.atan(slope), 0, 0)
        root.keyframe_insert("rotation_euler", frame=f)
        for w in wheels:
            w.rotation_euler = (-(y - y0) / 0.3, 0, 0)
            w.keyframe_insert("rotation_euler", frame=f)
        sk = h["plank"].data.shape_keys.key_blocks["sag"]
        sk.value = a_
        sk.keyframe_insert("value", frame=f)
    # camera: wide 3/4 -> push-in on the sagging span
    cam, tgt = stage.camera("cam", lens=30, loc=(-6.2, -7.2, 1.7), target=(0, -0.5, 0.2), fstop=8.0)
    stage.cam_move(cam, tgt, F(0), F(50), (-6.2, -7.2, 1.7), (-6.9, -3.8, 0.9), (0, -0.6, 0.3), (0, 0.0, -0.1), 30, 30)
    stage.cam_move(cam, tgt, F(50), F(149), (-5.6, -3.2, 0.7), (-4.8, -0.9, 0.15), (0, 0.0, -0.1), (0, 0.3, -0.2), 30, 30)
    # characters: watch the truck, then worried
    for a, seed in ((max_, 1), (bob, 2)):
        clips.set_pose(a, clips.IDLE_A, F(0))
        clips.face(a, "neutral", F(0), look=(0.4, 0))
        clips.face(a, "surprised", F(52), look=(0.5, -0.1))
        clips.face(a, "worried", F(78), look=(0.5, -0.2))
        clips.face(a, "worried", F(149), look=(0.4, -0.2))
        clips.play(a, "worried", F(46), 103, hold_end=True)
        blinks(a, F(0), F(149), seed)
    clips.look_at(max_, (0, 0, 0.3) if False else local(max_, (0, 0, 0.9)), F(10), 1.0)
    return h


# ======================================================================================================
def _table(coll, M, loc):
    x, y, z = loc
    bl.rbox("table_top", coll, M["timber"], (1.5, 0.8, 0.08), (x, y, 0.41), bevel=0.02, seg=2)
    for sx in (-0.68, 0.68):
        for sy in (-0.33, 0.33):
            bl.rbox(f"table_leg{sx}{sy}", coll, M["steel_dark"], (0.07, 0.07, 0.38), (x + sx, y + sy, 0.19), bevel=0.01, seg=1)
    bl.rbox("table_mat", coll, M["blue"], (1.3, 0.62, 0.005), (x, y, 0.4525), bevel=0.001, seg=1)
    return 0.455          # table surface z


def scene_2(ctx):
    F = lambda f: ctx["start"] + f
    h = base_scene(ctx, golden=False, truss=None, plank_on=True, laydown=True)
    M, coll = h["M"], h["coll"]
    TX, TY = 0.0, -5.6
    tz = _table(coll, M, (TX, TY, 0))
    S, bw = 0.30, 0.055                    # tabletop model side / bar width
    RX, RY = TX - 0.38, TY + 0.27          # rectangle model (hinged)
    TXc, TYc = TX + 0.38, TY + 0.27        # triangle model (rigid)
    LY = TY + 0.52                         # Luna stands just behind the table
    LX_R, LX_T = RX + 0.185, TXc - 0.205   # her x while pushing the rectangle / triangle
    luna = character("Luna", LX_R, LY, rz=0)
    max_ = character("Max", TX - 1.05, TY + 0.15, face=(TX - 0.3, TY))
    base_z = tz + bw / 2

    bl.rbox("rect_bottom", coll, M["steel_dark"], (S + bw, bw, bw), (RX, RY, base_z), bevel=0.01, seg=1)
    pL = bpy.data.objects.new("rect_pivL", None); pR = bpy.data.objects.new("rect_pivR", None)
    for piv, dx in ((pL, -S / 2), (pR, S / 2)):
        coll.objects.link(piv); piv.location = (RX + dx, RY, base_z)
    for nm, piv in (("L", pL), ("R", pR)):
        v = bl.rbox(f"rect_v{nm}", coll, M["yellow"], (bw, bw, S), (0, 0, S / 2), bevel=0.01, seg=1)
        v.parent = piv
    top = bl.rbox("rect_top", coll, M["steel"], (S + bw, bw, bw), (0, 0, 0), bevel=0.01, seg=1)
    jtl = bl.sphere("rect_joint_tl", coll, M["charcoal"], (0.04, 0.04, 0.04), (0, 0, 0), seg=12, rings=8)
    jtr = bl.sphere("rect_joint_tr", coll, M["charcoal"], (0.04, 0.04, 0.04), (0, 0, 0), seg=12, rings=8)
    for nm, dx in (("a", -S / 2), ("b", S / 2)):
        bl.sphere(f"rect_joint_{nm}", coll, M["charcoal"], (0.04, 0.04, 0.04), (RX + dx, RY, base_z), seg=12, rings=8)
    # triangle (equilateral, rigid)
    bl.rbox("tri_base", coll, M["steel_dark"], (S + bw, bw, bw), (TXc, TYc, base_z), bevel=0.01, seg=1)
    apex = (TXc, TYc, base_z + S * 0.866)
    props.bar("tri_sideL", coll, M["yellow"], (TXc - S / 2, TYc, base_z), apex, bw, bw)
    props.bar("tri_sideR", coll, M["yellow"], (TXc + S / 2, TYc, base_z), apex, bw, bw)
    for nm, p_ in (("a", (TXc - S / 2, TYc, base_z)), ("b", (TXc + S / 2, TYc, base_z)), ("c", apex)):
        bl.sphere(f"tri_joint_{nm}", coll, M["charcoal"], (0.04, 0.04, 0.04), p_, seg=12, rings=8)

    def rect_shear(theta_deg, frame):
        th = math.radians(theta_deg)
        for piv in (pL, pR):
            piv.rotation_euler = (0, th, 0)
            piv.keyframe_insert("rotation_euler", frame=frame)
        tcx, tcz = RX + S * math.sin(th), base_z + S * math.cos(th)
        for ob, off in ((top, 0), (jtl, -S / 2), (jtr, S / 2)):
            ob.location = (tcx + off, RY, tcz)
            ob.keyframe_insert("location", frame=frame)

    worst = [-9.0]

    def luna_to(side, world_pt, lx, frame):
        """Reach with `side` hand to world point, given Luna's x at that frame (she only translates along x)."""
        over = clips.reach(luna, side, Vector(world_pt) - Vector((lx, LY, 0)), F(frame), pole=(0.0 if side == "L" else 0.0, 0.5, -1.0))
        worst[0] = max(worst[0], over)

    def luna_x(lx, frame):
        luna.location = (lx, LY, 0)
        luna.keyframe_insert("location", frame=F(frame))

    # ---- timeline (local frames; scene = 450 f = 15 s; global 5.0-20.0 s) ----
    rect_shear(0, F(0))
    luna_x(LX_R, 0)
    for f in (0, 40):
        clips.set_pose(luna, clips.IDLE_A, F(f))
    # rectangle push by R hand: bar contact point behind the top bar, left part of the bar
    keys = [(50, 0), (62, 0), (80, 8), (110, 31), (150, 31), (175, 0), (190, 0)]
    for f, ang in keys:
        th = math.radians(ang)
        cx, cz = RX + S * math.sin(th), base_z + S * math.cos(th)
        rect_shear(ang, F(f))
        clips.set_pose(luna, {}, F(f))
        luna_to("R", (cx - 0.07, RY + 0.07, cz), LX_R, f)
    luna_x(LX_R, 190)
    # sidestep to the triangle (frames 190-225), arms relaxed
    luna_x(LX_T, 225)
    clips.set_pose(luna, {}, F(190)); clips.set_pose(luna, {}, F(225))
    clips.play(luna, "walk", F(190), 35)
    # triangle: L hand on apex, shoves left/right; model does not deform
    for f, dxp in ((235, -0.03), (255, 0.03), (275, -0.03), (295, 0.03), (315, 0.0)):
        clips.set_pose(luna, {}, F(f))
        luna_to("L", (apex[0] + dxp, apex[1] + 0.07, apex[2] - 0.02), LX_T, f)
    luna_x(LX_T, 335)
    clips.set_pose(luna, clips.IDLE_A, F(345))
    clips.play(luna, "point", F(350), 90)
    assert worst[0] <= 0.012, f"Luna's hand cannot reach the model (overreach {worst[0]:.3f}): move table/models closer"
    # Max reactions
    clips.play(max_, "explain", F(0), 90)
    clips.set_pose(max_, clips.IDLE_A, F(100))
    clips.play(max_, "worried", F(150), 70, hold_end=True)
    clips.set_pose(max_, clips.IDLE_A, F(230))
    clips.play(max_, "think", F(240), 70)
    clips.play(max_, "celebrate", F(330), 100)
    clips.face(luna, "talk", F(0), look=(0, -0.5)); clips.face(luna, "focus", F(48), look=(-0.2, -0.6))
    clips.face(luna, "focus", F(185), look=(0.2, -0.6)); clips.face(luna, "happy", F(325), look=(0.2, 0))
    clips.face(luna, "happy", F(449), look=(0.4, 0))
    clips.face(max_, "talk", F(0), look=(0.4, -0.4)); clips.face(max_, "neutral", F(95), look=(0.8, -0.5))
    clips.face(max_, "surprised", F(135), look=(0.8, -0.6)); clips.face(max_, "worried", F(160), look=(0.8, -0.6))
    clips.face(max_, "think", F(240), look=(0.8, -0.5)); clips.face(max_, "joy", F(325), look=(0.5, -0.3))
    clips.face(max_, "joy", F(449), look=(0.5, -0.2))
    clips.talk(luna, F(8), F(40), rate=4.0, amp=0.4)
    clips.talk(max_, F(2), F(40), rate=4.0, amp=0.4)
    blinks(luna, F(0), F(449), 3); blinks(max_, F(0), F(449), 5)
    cam, tgt = stage.camera("cam", lens=40, loc=(TX + 0.5, TY - 2.5, 1.2), target=(TX, TY + 0.3, 0.75), fstop=5.0)
    stage.cam_move(cam, tgt, F(0), F(200), (TX + 0.5, TY - 2.5, 1.2), (TX + 0.05, TY - 1.9, 0.98), (TX - 0.1, TY + 0.3, 0.78), (TX - 0.1, TY + 0.3, 0.74), 38, 42)
    stage.cam_move(cam, tgt, F(200), F(330), (TX + 0.05, TY - 1.9, 0.98), (TX + 0.4, TY - 1.8, 0.95), (TX - 0.1, TY + 0.3, 0.74), (TX + 0.3, TY + 0.3, 0.76), 42, 42)
    stage.cam_move(cam, tgt, F(330), F(449), (TX + 0.4, TY - 1.8, 0.95), (TX + 0.1, TY - 2.9, 1.15), (TX + 0.3, TY + 0.3, 0.76), (TX - 0.3, TY + 0.4, 0.85), 42, 34)
    return h


# ======================================================================================================
def scene_3(ctx):
    F = lambda f: ctx["start"] + f
    h = base_scene(ctx, golden=False, truss=None, plank_on=False, laydown=True)
    M, coll = h["M"], h["coll"]
    c = props.crane(coll, M, CRANE_BASE, boom_len=CRANE_L)
    bob = character("Bob", 3.0, -7.6, face=CRANE_BASE[:2])
    max_ = character("Max", -0.2, -4.1, face=(0.2, 0))
    luna = character("Luna", 1.9, -4.5, face=(0.2, 0))
    # hook + tip empties
    hook = bpy.data.objects.new("hook", None); coll.objects.link(hook)
    tip = bpy.data.objects.new("boom_tip", None); coll.objects.link(tip)
    tip.parent = c["boom"]; tip.location = (0, c["L"], 0)
    hook_geo = bl.rbox("hook_block", coll, M["charcoal"], (0.25, 0.2, 0.3), (0, 0, -0.15), bevel=0.04); hook_geo.parent = hook
    props.cable(coll, M, "main_cable", tip, hook, r=0.02)
    RIG = 2.2      # hook above load origin

    def lift(nm, f_start, f_end, dst, final_x=None):
        load = h["lay"][nm]
        lx, ly = LAY[nm]
        att = []
        for dy in (-1.4, 1.4):
            e = bpy.data.objects.new(f"att_{nm}_{dy}", None); coll.objects.link(e)
            e.parent = load; e.location = (0, dy, 1.6 if nm != "D" else 0.35)
            att.append(e)
            props.cable(coll, M, f"sling_{nm}_{dy}", hook, e, r=0.012)
        dx, dy_, dz = dst
        way = [  # (local frame frac, load origin xyz)
            (0.00, (lx, ly, 0.0)), (0.22, (lx, ly, 0.0)), (0.38, (lx, ly, 1.3)),
            (0.70, (dx, dy_, 1.3)), (0.93, (dx, dy_, dz)), (1.0, (dx, dy_, dz)),
        ]
        n = (f_end - f_start) // 3
        for i in range(n + 1):
            t = i / n
            for (t0, p0), (t1, p1) in zip(way, way[1:]):
                if t0 <= t <= t1:
                    u = stage.ease((t - t0) / (t1 - t0)) if t1 > t0 else 1
                    P = Vector(p0).lerp(Vector(p1), u)
                    break
            f = F(f_start + i * 3)
            load.location = P
            load.keyframe_insert("location", frame=f)
            rz = 90.0 * (1 - stage.ease((t - 0.38) / 0.42)) if t < 0.80 else 0.0
            load.rotation_euler = (0, 0, math.radians(rz))
            load.keyframe_insert("rotation_euler", frame=f)
            hk = Vector((P.x, P.y, P.z + RIG))
            hook.location = hk
            hook.keyframe_insert("location", frame=f)
            clips.set_pose  # (noop)
            props.crane_pose(c, (hk.x, hk.y), f)
        return load

    # crane idle before first lift
    la = lift("A", 0, 130, (FINAL_X["A"], 0.0, 0.0))
    lb = lift("B", 130, 250, (FINAL_X["B"], 0.0, 0.0))
    # deck: final lower into place between trusses
    ld = lift("D", 250, 345, (0.0, 0.0, 0.0))
    # after the last lift hold the crane still (keys at end)
    for a in (bob, max_, luna):
        clips.set_pose(a, clips.IDLE_A, F(0))
    clips.play(bob, "operate", F(0), 345, loops=3, hold_end=False)
    clips.play(max_, "point", F(10), 110)
    clips.play(max_, "explain", F(130), 100)
    clips.play(max_, "wave", F(250), 100)
    clips.set_pose(luna, dict(clips.IDLE_A, **{"forearm.L": (-55, 0, 0), "spine": (3, 0, 0), "head": (-12, 0, 0)}), F(0))
    clips.set_pose(luna, dict(clips.IDLE_A, **{"forearm.L": (-55, 0, 0), "spine": (3, 0, 0), "head": (-12, 0, 0)}), F(200))
    clips.play(luna, "think", F(210), 60)
    clips.play(luna, "celebrate", F(300), 45, hold_end=False)
    for a, ex in ((bob, "focus"), (max_, "talk"), (luna, "focus")):
        clips.face(a, ex, F(0), look=(0.2, 0.3))
    clips.face(bob, "focus", F(340), look=(-0.4, 0.4))
    clips.face(max_, "happy", F(240), look=(0.3, 0.4)); clips.face(max_, "joy", F(340), look=(0.3, 0.3))
    clips.face(luna, "happy", F(300), look=(0.3, 0.3)); clips.face(luna, "joy", F(344), look=(0.3, 0.3))
    clips.talk(max_, F(10), F(110), rate=4, amp=0.3)
    for a, s_ in ((bob, 1), (max_, 2), (luna, 3)):
        blinks(a, F(0), F(345), s_)
    cam, tgt = stage.camera("cam", lens=24, loc=(-5.2, -8.2, 1.9), target=(-0.5, -7.0, 1.0), fstop=8.0)
    stage.cam_move(cam, tgt, F(0), F(130), (-5.2, -8.2, 1.9), (-4.6, -5.8, 2.3), (-0.5, -7.0, 1.0), (0.6, -3.0, 1.9), 24, 22)
    stage.cam_move(cam, tgt, F(130), F(250), (-4.6, -5.8, 2.3), (-4.4, -3.4, 2.0), (0.6, -3.0, 1.9), (0.0, -0.5, 1.2), 22, 24)
    stage.cam_move(cam, tgt, F(250), F(359), (-4.4, -3.4, 2.0), (-6.0, -1.6, 2.4), (0.0, -0.5, 1.2), (0.2, 0.0, 0.8), 24, 26)
    return h


# ======================================================================================================
def scene_4(ctx):
    F = lambda f: ctx["start"] + f
    h = base_scene(ctx, golden=True, truss="built", plank_on=False, laydown=False)
    M, coll = h["M"], h["coll"]
    root, wheels, _ = props.dump_truck(coll, M, "truck")
    max_ = character("Max", -2.9, -4.6, face=(0, -0.0))
    luna = character("Luna", -3.7, -5.2, face=(0, 0))
    bob = character("Bob", -4.5, -4.4, face=(0, 0))
    def deck_z(y):
        t = max(0.0, min(1.0, (3.9 - abs(y)) / 0.8))
        return (SEAT_Z + 0.02) * t * t * (3 - 2 * t)
    props.roll_truck(root, wheels, F(14), F(190), -6.0, 8.0, x=0.0, z_fn=deck_z, step=3)
    for a, nm in ((max_, "celebrate"), (luna, "celebrate"), (bob, "celebrate")):
        clips.set_pose(a, clips.IDLE_A, F(0))
    for a in (max_, luna, bob):
        clips.face(a, "happy", F(0), look=(0.6, 0.1))
        clips.face(a, "joy", F(150), look=(0.6, 0.1))
        clips.face(a, "joy", F(239), look=(0.2, 0.1))
    clips.play(max_, "wave", F(30), 90)
    clips.play(luna, "idle", F(0), 100)
    clips.play(bob, "idle", F(0), 100)
    for a, st in ((max_, 130), (luna, 150), (bob, 140)):
        clips.play(a, "celebrate", F(st), 100)
    for a, s_ in ((max_, 1), (luna, 2), (bob, 3)):
        blinks(a, F(0), F(239), s_)
    cam, tgt = stage.camera("cam", lens=28, loc=(-3.2, -3.2, 0.6), target=(0.0, 0.0, 0.7), fstop=7.0)
    stage.cam_move(cam, tgt, F(0), F(110), (-3.4, -3.4, 0.55), (-3.2, -1.2, 0.8), (0.0, -0.5, 0.55), (0.0, 1.0, 0.6), 28, 30)
    stage.cam_move(cam, tgt, F(110), F(239), (-3.2, -1.2, 0.8), (-8.6, -7.6, 3.4), (0.0, 1.0, 0.6), (0.0, -1.0, 0.7), 30, 24)
    return h


def scene_5(ctx):
    F = lambda f: ctx["start"] + f
    h = base_scene(ctx, golden=True, truss="built", plank_on=False, laydown=False)
    luna = character("Luna", 0.0, -6.2)
    max_ = character("Max", -1.15, -6.0, rz=-8)
    bob = character("Bob", 1.15, -6.0, rz=8)
    for a in (max_, luna, bob):
        clips.set_pose(a, clips.IDLE_A, F(0))
    clips.play(max_, "wave", F(0), 70)
    clips.play(bob, "celebrate", F(10), 80)
    clips.play(luna, "idle", F(0), 150, loops=2.5)
    clips.play(max_, "idle", F(70), 80)
    clips.play(bob, "idle", F(90), 60)
    for a in (max_, luna, bob):
        clips.face(a, "happy", F(0), look=(0, 0.1))
        clips.face(a, "joy", F(60), look=(0, 0.1))
        clips.face(a, "happy", F(149), look=(0, 0.1))
        blinks(a, F(0), F(149), a.name.__hash__() % 7)
    cam, tgt = stage.camera("cam", lens=36, loc=(0.0, -10.5, 1.0), target=(0.0, -6.0, 1.1), fstop=5.6)
    stage.cam_move(cam, tgt, F(0), F(149), (0.0, -10.6, 1.0), (0.0, -9.3, 0.95), (0.0, -6.0, 1.15), (0.0, -6.0, 1.15), 34, 34, kind="out")
    return h
