"""Parametric A/B 'engineering demo' kits for episodes 021+.

Each kit builds one subject (side A = naive, side B = improved) in the XZ plane (camera at -Y) and exposes
pose(h, p, level): level 0 = at rest, 1 = fully loaded/tested. A scene keys `level` over time with `track`.
Physics is qualitative but directionally correct (see claim_check of each episode)."""
from __future__ import annotations
import math
import bpy
from mathutils import Vector
from pipeline.blender import bl, stage
from pipeline.blender.kit import yard, character, mood
from pipeline.blender.demo import crew, act, faces, cam, key_loc, key_rot, empty, end_card, glow
from pipeline.animation import clips

AX, BX = -0.95, 0.95            # subject centres (A naive, B improved)
DEG = math.radians


def _key(objs, F, f):
    for o in objs:
        o.keyframe_insert("location", frame=F(f))
        o.keyframe_insert("rotation_euler", frame=F(f))
        o.keyframe_insert("scale", frame=F(f))


def _rot2(x, z, th):
    """Rotate (x,z) by th about +Y (Blender convention: +th lowers +x)."""
    return x * math.cos(th) + z * math.sin(th), -x * math.sin(th) + z * math.cos(th)


def _mat(M, name, hexv, **kw):
    return bl.material(name, hexv, **kw)


# ------------------------------------------------------------------ BEAM (sag)
def beam_build(coll, M, x, p):
    L, t, N = p.get("L", 1.6), p.get("t", 0.12), 14
    zp = 0.45
    h = {"anim": [], "x": x, "p": p, "zp": zp, "N": N}
    for sx in (-L / 2, L / 2):
        bl.rbox("post", coll, M["steel_dark"], (0.16, 0.5, zp), (x + sx, 0, zp / 2), bevel=0.02, seg=2)
    if p.get("mid"):
        bl.rbox("midpost", coll, M["steel_dark"], (0.16, 0.5, zp), (x, 0, zp / 2), bevel=0.02, seg=2)
    seg = []
    for i in range(N):
        s = bl.rbox(f"beam{i}", coll, M[p.get("mat", "timber")], (L / N * 1.03, 0.5, t), (0, 0, 0), bevel=min(0.02, t / 4), seg=2)
        seg.append(s)
    h["seg"] = seg
    h["load"] = bl.rbox("load", coll, M["orange"], (0.34, 0.34, 0.34), (0, 0, 0), bevel=0.03, seg=2)
    h["anim"] = seg + [h["load"]]
    return h


def beam_pose(h, p, level):
    L, t, N, zp, x = p.get("L", 1.6), p.get("t", 0.12), h["N"], h["zp"], h["x"]
    lu0 = p.get("lu", 0.5)
    d0 = 0.30 * (L / 1.6) ** 3 / (t / 0.12) ** 3 / p.get("E", 1.0) * 16 * lu0 ** 2 * (1 - lu0) ** 2    # ~ L^3 / (E t^3); load position factor
    d = min(0.30, d0) * level
    if p.get("mid"):
        d *= 0.12
    cant = p.get("cant")
    def y(u):                                              # u in [0,1] along span
        if cant:
            return -d * (u ** 2)
        if p.get("mid"):
            return -d * abs(math.sin(2 * math.pi * u))
        if lu0 != 0.5:
            k = math.log(0.5) / math.log(lu0)
            return -d * math.sin(math.pi * u ** k)
        return -d * (1 - (2 * u - 1) ** 2)
    for i, s in enumerate(h["seg"]):
        u = (i + 0.5) / N
        eps = 1e-3
        slope = (y(min(1, u + eps)) - y(max(0, u - eps))) / ((min(1, u + eps) - max(0, u - eps)) * L)
        s.location = (x - L / 2 + u * L, 0, zp + t / 2 + y(u))
        s.rotation_euler = (0, -math.atan(slope), 0)
        s.scale = (1.1 / math.cos(math.atan(slope)), 1, 1)
    lu = 0.25 if p.get("mid") else (0.98 if cant else lu0)
    h["load"].location = (x - L / 2 + lu * L, 0, zp + t + 0.17 + y(lu))


# ------------------------------------------------------------------ TILT (stability)
def tilt_build(coll, M, x, p):
    bw, hh, comf = p.get("bw", 0.3), p.get("hh", 0.7), p.get("com", 0.5)
    h = {"x": x, "p": p}
    h["root"] = empty("tilt_root", coll, (x, 0, 0.3))
    pl = bl.rbox("plate", coll, M["steel_dark"], (1.5, 0.5, 0.08), (0, 0, -0.04), bevel=0.02, seg=2)
    pl.parent = h["root"]
    bl.rbox("tilt_base", coll, M["steel"], (0.3, 0.4, 0.3), (x, 0, 0.15), bevel=0.02, seg=2)
    o = bl.rbox("tall", coll, M[p.get("mat", "yellow")], (bw, 0.34, hh), (0, 0, hh / 2), bevel=0.03, seg=2)
    o.parent = h["root"]
    mk = bl.sphere("com", coll, bl.material("com_mk", "#E83A3A", rough=0.3, emit="#E83A3A", emit_strength=2.0), (0.07, 0.07, 0.07), (0, 0, 0), seg=12, rings=8)
    mk.parent = o
    mk.location = (0, -0.19, -hh / 2 + hh * comf)
    h["obj"] = o
    h["anim"] = [h["root"], o]
    return h


def tilt_pose(h, p, level):
    bw, hh, comf = p.get("bw", 0.3), p.get("hh", 0.7), p.get("com", 0.5)
    sg = -1.0 if h.get("side") == "A" else 1.0               # A tips away from B (toward the left edge)
    th = DEG(30) * level
    thc = math.atan((bw / 2) / (hh * comf))                 # tips when the centre of mass passes the edge
    phi = 0.0 if th <= thc else min(DEG(88), (th - thc) * 5.5)
    h["root"].rotation_euler = (0, sg * th, 0)
    px, pz = _rot2(-bw / 2, hh / 2, phi)
    h["obj"].location = (sg * (bw / 2 + px), 0, pz)
    h["obj"].rotation_euler = (0, sg * phi, 0)


# ------------------------------------------------------------------ SEESAW (lever balance)
def seesaw_build(coll, M, x, p):
    h = {"x": x, "p": p}
    bl.rbox("fulcrum", coll, M["steel_dark"], (0.22, 0.4, 0.34), (x, 0, 0.17), bevel=0.02, seg=2)
    h["root"] = empty("see_root", coll, (x, 0, 0.4))
    pl = bl.rbox("see_plank", coll, M["timber"], (1.7, 0.4, 0.07), (0, 0, 0), bevel=0.015, seg=2)
    pl.parent = h["root"]
    def wt(nm, w, d, col):
        s = 0.18 + 0.16 * (w ** (1 / 3) - 1) if w >= 1 else 0.18
        b = bl.rbox(nm, coll, M[col], (s, s, s), (0, 0, 0), bevel=0.02, seg=2)
        b.parent = h["root"]; b.location = (d, 0, 0.035 + s / 2)
        return b
    h["wl"] = wt("w_left", p["wl"], -p["dl"], "orange")
    h["wr"] = wt("w_right", p["wr"], p["dr"], "blue")
    h["anim"] = [h["root"]]
    return h


def seesaw_pose(h, p, level):
    tau = p["wl"] * p["dl"] - p["wr"] * p["dr"]          # + : left (A) side heavier -> left end down
    th = max(-DEG(15), min(DEG(15), -tau * 0.55)) * level      # rotation +th lowers +x (right)
    h["root"].rotation_euler = (0, th, 0)


# ------------------------------------------------------------------ STEP (wheel over a bump)
def step_build(coll, M, x, p):
    r, st = p.get("r", 0.2), p.get("step", 0.22)
    h = {"x": x, "p": p}
    bl.rbox("step", coll, M["concrete"], (0.5, 0.5, st), (x + 0.2, 0, st / 2), bevel=0.02, seg=2)
    bl.rbox("step_floor", coll, M["concrete"], (1.7, 0.5, 0.02), (x, 0, 0.0), bevel=0.005, seg=1)
    w = bl.cylinder("wheel", coll, M["rubber"], r, 0.2, (0, 0, 0), rot=(math.pi / 2, 0, 0))
    hub = bl.cylinder("hub", coll, M["orange"], r * 0.45, 0.24, (0, 0, 0), rot=(math.pi / 2, 0, 0)); hub.parent = w
    mk = bl.rbox("spoke", coll, M["white"], (r * 1.5, 0.26, r * 0.14), (0, 0, 0), bevel=0.005, seg=1); mk.parent = w
    h["wheel"] = w; h["anim"] = [w]
    return h


def step_pose(h, p, level):
    r, st, x = p.get("r", 0.2), p.get("step", 0.22), h["x"]
    sx = x + 0.2 - 0.25                                     # step's left (vertical) face
    x0, x1 = x - 0.75 + r, x + 0.75 - r
    xc = x0 + (x1 - x0) * level
    if r <= st:                                             # small wheel: stalls against the step face
        xc = min(xc, sx - r)
        z = r
    elif xc >= sx:
        z = st + r
    else:
        z = max(r, st + math.sqrt(max(0.0, r * r - (xc - sx) ** 2)))
    h["wheel"].location = (xc, 0, z)
    h["wheel"].rotation_euler = (0, -xc / r, 0)


# ------------------------------------------------------------------ DROP (shock absorb)
def drop_build(coll, M, x, p):
    h = {"x": x, "p": p, "rings": []}
    if p.get("spring"):
        for i in range(6):
            h["rings"].append(bl.cylinder(f"ring{i}", coll, M["steel"], 0.22, 0.03, (x, 0, 0.05), seg=24))
        h["plate"] = bl.cylinder("plate", coll, M["orange"], 0.27, 0.05, (x, 0, 0.3), seg=24)
        bl.cylinder("spring_base", coll, M["steel_dark"], 0.3, 0.05, (x, 0, 0.025), seg=24)
    else:
        bl.rbox("hard_pad", coll, M["concrete"], (0.7, 0.5, 0.2), (x, 0, 0.1), bevel=0.02, seg=2)
    h["ball"] = bl.sphere("egg", coll, bl.material("egg_m", "#F4EBD8", rough=0.4), (0.14, 0.14, 0.19), (x, 0, 1.6), seg=24, rings=14)
    h["anim"] = [h["ball"]] + h["rings"] + ([h["plate"]] if p.get("spring") else [])
    return h


def drop_pose(h, p, level):
    x, u = h["x"], level
    z0 = 1.65
    if not p.get("spring"):
        zc = 0.2 + 0.19
        if u < 0.4:
            h["ball"].location = (x, 0, z0 - (z0 - zc) * (u / 0.4) ** 2); h["ball"].scale = (1, 1, 1)
        else:
            k = min(1.0, (u - 0.4) / 0.08)
            sz = 1 - 0.65 * k
            h["ball"].scale = (1 + 0.55 * k, 1 + 0.55 * k, sz)
            h["ball"].location = (x, 0, 0.2 + 0.19 * sz)
        return
    c = 0.0
    if u < 0.4:
        z = z0 - (z0 - 0.49) * (u / 0.4) ** 2
    elif u < 0.5:
        c = 0.12 * math.sin((u - 0.4) / 0.1 * math.pi / 2); z = 0.49 - c
    elif u < 0.58:
        c = 0.12 * math.cos((u - 0.5) / 0.08 * math.pi / 2); z = 0.49 - c
    elif u < 0.82:
        z = 0.49 + 0.5 * math.sin((u - 0.58) / 0.24 * math.pi)
        if u > 0.7:                                          # lands again on the (now relaxed) spring
            z = 0.49 + 0.5 * math.sin((u - 0.58) / 0.24 * math.pi)
    else:
        z = 0.49
    top = 0.3 - c
    h["plate"].location = (x, 0, top)
    for i, rg in enumerate(h["rings"]):
        rg.location = (x, 0, 0.06 + (top - 0.06) * (i + 0.5) / 6)
    h["ball"].location = (x, 0, max(z, top + 0.19 if u < 0.58 else z)); h["ball"].scale = (1, 1, 1)


# ------------------------------------------------------------------ FLOAT
def float_build(coll, M, x, p):
    h = {"x": x, "p": p}
    wm = bl.material("tank_water", "#4E93B8", rough=0.05, alpha=0.28)
    bl.rbox("tank_water", coll, wm, (1.3, 0.6, 0.8), (x, 0, 0.45), bevel=0.01, seg=1, smooth=False)
    bl.rbox("tank_base", coll, M["steel_dark"], (1.4, 0.7, 0.05), (x, 0, 0.025), bevel=0.01, seg=1)
    if p.get("hull"):
        o = bl.rbox("hull", coll, M["orange"], (0.7, 0.34, 0.2), (x, 0, 0), bevel=0.05, seg=3)
        c = bl.rbox("cargo", coll, M["yellow"], (0.3, 0.26, 0.2), (0, 0, 0.19), bevel=0.03, seg=2); c.parent = o
    else:
        o = bl.rbox("block", coll, M["steel"], (0.3, 0.3, 0.3), (x, 0, 0), bevel=0.03, seg=2)
    h["obj"] = o; h["anim"] = [o]
    return h


def float_pose(h, p, level):
    x = h["x"]
    z_rest = 0.85 if p.get("hull") else 0.25
    e = level ** 1.2
    z = 1.7 + (z_rest - 1.7) * e
    if p.get("hull") and level > 0.8:
        z += 0.03 * math.sin((level - 0.8) * 60) * (1 - level) * 5
    h["obj"].location = (x, 0, z)


# ------------------------------------------------------------------ WALL (brick bond)
def wall_build(coll, M, x, p):
    bw, bh = 0.36, 0.2
    h = {"x": x, "p": p, "bricks": []}
    for r in range(5):
        if p.get("bond") and r % 2:
            cells = [(-0.63, bw / 2), (-0.36, bw), (0.0, bw), (0.36, bw), (0.63, bw / 2)]
        else:
            cells = [(-0.54, bw), (-0.18, bw), (0.18, bw), (0.54, bw)]
        for i, (bx, w) in enumerate(cells):
            b = bl.rbox(f"brick{r}_{i}", coll, M["orange"] if (r + i) % 2 else M["timber"], (w * 0.96, 0.34, bh * 0.94), (0, 0, 0), bevel=0.015, seg=2)
            h["bricks"].append((b, bx, r))
    h["arrow"] = bl.rbox("push_arrow", coll, M["blue"], (0.5, 0.1, 0.08), (0, 0, 0), bevel=0.01, seg=1)
    h["anim"] = [b for b, _, _ in h["bricks"]] + [h["arrow"]]
    return h


def wall_pose(h, p, level):
    x = h["x"]
    for b, bx, r in h["bricks"]:
        base = (x + bx, 0, 0.06 + 0.1 + r * 0.2)
        if not p.get("bond"):
            sl = level if bx < 0 else 0.0                    # aligned joints: the left half breaks away along the vertical seam (away from B)
            b.location = (base[0] - sl * (0.22 + 0.1 * r), 0, base[2] - sl * 0.03 * r)
            b.rotation_euler = (0, -sl * (0.3 + 0.08 * r), 0)
        else:
            w = 0.012 * math.sin(level * 9) * level
            b.location = (base[0] + w * (r + 1) * 0.3, 0, base[2]); b.rotation_euler = (0, 0, 0)
    h["arrow"].location = (x + 0.95 - 0.1 * math.sin(level * 20), -0.3, 0.7)


# ------------------------------------------------------------------ COLUMN (buckling)
def column_build(coll, M, x, p):
    N, Hc, w = 10, p.get("H", 1.0), p.get("w", 0.12)
    h = {"x": x, "p": p, "seg": []}
    bl.rbox("col_base", coll, M["concrete"], (0.5, 0.4, 0.06), (x, 0, 0.03), bevel=0.01, seg=1)
    for i in range(N):
        h["seg"].append(bl.rbox(f"col{i}", coll, M["steel"] if p.get("steel") else M["timber"], (w, 0.3, Hc / N * 1.04), (0, 0, 0), bevel=min(0.02, w / 4), seg=2))
    h["slab"] = bl.rbox("col_load", coll, M["orange"], (0.55, 0.4, 0.1), (0, 0, 0), bevel=0.02, seg=2)
    h["wt"] = bl.rbox("col_weight", coll, M["yellow"], (0.3, 0.3, 0.3), (0, 0, 0), bevel=0.03, seg=2)
    h["anim"] = h["seg"] + [h["slab"], h["wt"]]
    return h


def column_pose(h, p, level):
    N, Hc, w, x = 10, p.get("H", 1.0), p.get("w", 0.12), h["x"]
    bow = min(0.36, 0.22 * (Hc / 1.0) ** 2 / (w / 0.12) ** 2 / p.get("E", 1.0)) * level     # buckling: slender columns bow out
    off = lambda u: bow * math.sin(math.pi * u)
    z0, hc = 0.06, Hc * (1 - 0.05 * level)
    for i, s in enumerate(h["seg"]):
        u = (i + 0.5) / N
        s.location = (x + off(u), 0, z0 + u * hc)
        s.rotation_euler = (0, math.atan(bow * math.pi * math.cos(math.pi * u) / Hc), 0)
    top = z0 + hc
    h["slab"].location = (x + off(1.0), 0, top + 0.05)
    h["wt"].location = (x + off(1.0), 0, top + 0.25)


# ------------------------------------------------------------------ EXPAND (heat)
def expand_build(coll, M, x, p):
    h = {"x": x, "p": p}
    for i in range(6):
        bl.rbox(f"sleeper{i}", coll, M["timber"], (0.12, 0.6, 0.07), (x - 0.7 + i * 0.28, 0, 0.035), bevel=0.01, seg=1)
    h["hm"] = bl.material(f"hot{x:.2f}", "#5E676E", rough=0.4, metal=0.8, emit="#FF5A1E", emit_strength=0.0)
    h["r1"] = bl.rbox("rail1", coll, h["hm"], (0.72, 0.14, 0.12), (0, 0, 0.13), bevel=0.015, seg=2)
    h["r2"] = bl.rbox("rail2", coll, h["hm"], (0.72, 0.14, 0.12), (0, 0, 0.13), bevel=0.015, seg=2)
    h["anim"] = [h["r1"], h["r2"]]
    return h


def expand_pose(h, p, level):
    x, gap = h["x"], p.get("gap", 0.0)
    grow = 0.10 * level                                      # each rail lengthens when hot
    over = max(0.0, 2 * grow * 0.5 - gap / 2)               # growth that finds no room
    for r, sgn in ((h["r1"], -1), (h["r2"], 1)):
        r.scale = (1 + grow / 0.72, 1, 1)
        r.location = (x + sgn * (0.36 + gap / 2 + grow * 0.0) - sgn * 0.0, 0, 0.13 + over * 1.6)
        r.rotation_euler = (0, -sgn * over * 3.0, 0)
    bsdf = next(n for n in h["hm"].node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Emission Strength"].default_value = 1.6 * level


# ------------------------------------------------------------------ DAM (leaning wall)
def dam_build(coll, M, x, p):
    h = {"x": x, "p": p}
    wm = bl.material("dam_water", "#4E93B8", rough=0.05, alpha=0.5)
    h["water"] = bl.rbox("dam_water", coll, wm, (0.9, 0.5, 0.8), (x - 0.5, 0, 0.0), bevel=0.01, seg=1, smooth=False)
    h["root"] = empty("dam_root", coll, (x + 0.15, 0, 0.0))
    if p.get("wide"):
        for i in range(4):
            wdt = 0.5 - i * 0.1
            b = bl.rbox(f"dam{i}", coll, M["concrete"], (wdt, 0.5, 0.2), (0, 0, 0.1 + i * 0.2), bevel=0.015, seg=2); b.parent = h["root"]
    else:
        b = bl.rbox("dam_thin", coll, M["concrete"], (0.16, 0.5, 0.8), (0, 0, 0.4), bevel=0.015, seg=2); b.parent = h["root"]
    h["anim"] = [h["root"], h["water"]]
    return h


def dam_pose(h, p, level):
    x = h["x"]
    lv = 0.25 + 0.55 * level
    h["water"].scale = (1, 1, lv / 0.8); h["water"].location = (x - 0.5, 0, lv / 2 + 0.0)
    lean = 0.0 if p.get("wide") else max(0.0, level - 0.35) * 0.55
    h["root"].rotation_euler = (0, lean, 0)


# ------------------------------------------------------------------ TRUSS (triangle bracing vs racking)
def truss_build(coll, M, x, p):
    W, H, t = p.get("W", 0.8), p.get("H", 0.7), 0.07
    h = {"x": x, "p": p}
    bl.rbox("truss_base", coll, M["concrete"], (W + 0.35, 0.4, 0.06), (x, 0, 0.03), bevel=0.01, seg=1)
    h["bot"] = bl.rbox("t_bot", coll, M["timber"], (W + t, 0.3, t), (0, 0, 0), bevel=0.01, seg=2)
    h["top"] = bl.rbox("t_top", coll, M["timber"], (W + t, 0.3, t), (0, 0, 0), bevel=0.01, seg=2)
    h["l"] = bl.rbox("t_l", coll, M["timber"], (t, 0.3, H + t), (0, 0, 0), bevel=0.01, seg=2)
    h["r"] = bl.rbox("t_r", coll, M["timber"], (t, 0.3, H + t), (0, 0, 0), bevel=0.01, seg=2)
    h["pins"] = [bl.rbox(f"t_pin{i}", coll, M["yellow"], (0.09, 0.34, 0.09), (0, 0, 0), bevel=0.01, seg=1) for i in range(4)]
    h["anim"] = [h["bot"], h["top"], h["l"], h["r"]] + h["pins"]
    if p.get("brace"):
        ln = math.hypot(W, H)
        h["brace"] = bl.rbox("t_brace", coll, M["steel"], (0.06, 0.34, ln), (x, 0, 0.12 + H / 2), bevel=0.01, rot=(0, math.atan2(W, H), 0), seg=1)
        h["anim"].append(h["brace"])
    h["arrow"] = bl.rbox("push_arrow", coll, M["blue"], (0.5, 0.1, 0.08), (0, 0, 0), bevel=0.01, seg=1)
    h["anim"].append(h["arrow"])
    return h


def truss_pose(h, p, level):
    W, H, x, z0 = p.get("W", 0.8), p.get("H", 0.7), h["x"], 0.12
    if p.get("brace"):
        th = 0.012 * math.sin(level * 18) * level
    else:
        th = 0.65 * level * (1 - p.get("stiff", 0.0))
    s_, hh = H * math.sin(th), H * math.cos(th)
    h["bot"].location = (x, 0, z0)
    h["top"].location = (x + s_, 0, z0 + hh)
    for b, sx in ((h["l"], -1), (h["r"], 1)):
        b.location = (x + sx * W / 2 + s_ / 2, 0, z0 + hh / 2)
        b.rotation_euler = (0, th, 0)
    for pn, (px, pz) in zip(h["pins"], ((-W / 2, 0), (W / 2, 0), (-W / 2 + s_, hh), (W / 2 + s_, hh))):
        pn.location = (x + px, 0, z0 + pz)
    h["arrow"].location = (x - W / 2 - 0.45 + s_ + 0.06 * math.sin(level * 20), -0.3, z0 + hh)


# ------------------------------------------------------------------ ARCH (flat span vs arch)
def arch_build(coll, M, x, p):
    h = {"x": x, "p": p, "blocks": []}
    arch = p.get("arch")
    px = 0.5 if arch else 0.7
    for sx in (-1, 1):
        bl.rbox("a_post", coll, M["concrete"], (0.32, 0.5, 0.3), (x + sx * px, 0, 0.15), bevel=0.02, seg=1)
    if arch:
        N, R = 7, 0.5
        for i in range(N):
            al = math.pi - (i + 0.5) * math.pi / N
            b = bl.rbox(f"a_blk{i}", coll, M["timber"] if i % 2 else M["orange"], (0.2, 0.5, R * math.pi / N * 1.04), (0, 0, 0), bevel=0.012, seg=2)
            h["blocks"].append((b, al))
    else:
        for i in range(5):
            h["blocks"].append((bl.rbox(f"a_blk{i}", coll, M["timber"] if i % 2 else M["orange"], (0.25, 0.5, 0.2), (0, 0, 0), bevel=0.012, seg=2), i))
    h["load"] = bl.rbox("a_load", coll, M["yellow"], (0.34, 0.34, 0.34), (0, 0, 0), bevel=0.03, seg=2)
    h["anim"] = [b for b, _ in h["blocks"]] + [h["load"]]
    return h


def arch_pose(h, p, level):
    x = h["x"]
    if p.get("arch"):
        R, zc = 0.5, 0.3
        d = 0.006 * level
        for b, al in h["blocks"]:
            b.location = (x + R * math.cos(al), 0, zc + R * math.sin(al) - d)
            b.rotation_euler = (0, -al, 0)
        h["load"].location = (x, 0, zc + R + 0.1 + 0.17 - d)
    else:
        d = 0.34 * level
        drop = {0: 0.1, 1: 0.55, 2: 1.0, 3: 0.55, 4: 0.1}
        tilt = {0: 0.0, 1: 0.2, 2: 0.0, 3: -0.2, 4: 0.0}
        for b, i in h["blocks"]:
            b.location = (x + (i - 2) * 0.25, 0, 0.3 + 0.1 - drop[i] * d)
            b.rotation_euler = (0, tilt[i] * level, 0)
        h["load"].location = (x, 0, 0.3 + 0.2 + 0.17 - d)


# ------------------------------------------------------------------ RAMP (slope vs lift effort)
def ramp_build(coll, M, x, p):
    hgt, ln = p.get("h", 0.4), p.get("len", 0.6)
    th = math.asin(hgt / ln)
    run = ln * math.cos(th)
    h = {"x": x, "p": p, "th": th, "run": run}
    bl.rbox("r_plank", coll, M["timber"], (ln, 0.5, 0.05), (x, 0, 0.06 + hgt / 2 - 0.0), bevel=0.01, rot=(0, -th, 0), seg=2)
    bl.rbox("r_post", coll, M["concrete"], (0.16, 0.5, hgt + 0.06), (x + run / 2, 0, (hgt + 0.06) / 2), bevel=0.01, seg=1)
    h["crate"] = bl.rbox("r_crate", coll, M["orange"], (0.26, 0.3, 0.26), (0, 0, 0), bevel=0.025, seg=2)
    h["arrow"] = bl.rbox("push_arrow", coll, M["blue"] if p.get("col") != "hot" else M["yellow"], (1.0, 0.1, 0.08), (0, 0, 0), bevel=0.01, seg=1)
    h["anim"] = [h["crate"], h["arrow"]]
    return h


def ramp_pose(h, p, level):
    hgt, th, run, x = p.get("h", 0.4), h["th"], h["run"], h["x"]
    u = level
    px, pz = x - run / 2 + u * run, 0.06 + u * hgt
    n = (-math.sin(th), math.cos(th))
    c = (px + n[0] * 0.15, pz + n[1] * 0.15 + 0.01)
    h["crate"].location = (c[0], 0, c[1]); h["crate"].rotation_euler = (0, -th, 0)
    al = 0.35 * math.sin(th) / 0.3                                  # push needed ~ sin(slope)
    d = (math.cos(th), math.sin(th))
    h["arrow"].scale = (al, 1, 1)
    h["arrow"].location = (c[0] - d[0] * (0.2 + al * 0.5), -0.3, c[1] - d[1] * (0.2 + al * 0.5))
    h["arrow"].rotation_euler = (0, -th, 0)


KITS = {
    "beam": (beam_build, beam_pose), "tilt": (tilt_build, tilt_pose), "seesaw": (seesaw_build, seesaw_pose),
    "step": (step_build, step_pose), "drop": (drop_build, drop_pose), "float": (float_build, float_pose),
    "wall": (wall_build, wall_pose), "column": (column_build, column_pose), "expand": (expand_build, expand_pose),
    "dam": (dam_build, dam_pose), "truss": (truss_build, truss_pose), "arch": (arch_build, arch_pose),
    "ramp": (ramp_build, ramp_pose),
}


def build(spec, side, coll, M, x):
    b, _ = KITS[spec["kit"]]
    p = spec[side]
    h = b(coll, M, x, p)
    h["side"] = side
    return h


def track(spec, h, F, keys):
    """keys: [(local_frame, level)] -> keyframes the subject pose."""
    _, pose = KITS[spec["kit"]]
    p = spec[h["side"]]
    for f, lv in keys:
        bpy.context.scene.frame_set(F(f))
        pose(h, p, lv)
        _key(h["anim"], F, f)
        if spec["kit"] == "expand":
            bsdf = next(n for n in h["hm"].node_tree.nodes if n.type == "BSDF_PRINCIPLED")
            bsdf.inputs["Emission Strength"].keyframe_insert("default_value", frame=F(f))
    return h


# ------------------------------------------------------------------ scenes
CREW_POS = {"Max": (-1.45, 1.1, 0), "Luna": (0.1, 1.5), "Bob": (1.55, 1.1, 0)}   # behind the test bench


def scene(ctx, n, spec):
    F = lambda f: ctx["start"] + f
    if n == 5:                                                # end card builds its own yard + crew
        def back(coll_, M_):
            before = set(coll_.objects)
            hh = build(spec, "B", coll_, M_, 0.0)
            KITS[spec["kit"]][1](hh, spec["B"], 1.0)          # static final pose (no keys)
            for o in set(coll_.objects) - before:
                if o.parent is None:
                    o.location.y += 2.6
        end_card(ctx, back)
        return
    golden = n == 4
    M, coll, c = crew(F, golden=golden, pos=CREW_POS)
    if n == 1:
        a = build(spec, "A", coll, M, 0.0)
        track(spec, a, F, [(0, 0.0), (35, 0.0), (125, 1.0), (149, 1.0)])
        act(F, c, {"Max": [("worried", 60, 89, True)], "Luna": [("think", 40, 109, True)], "Bob": [("idle", 0, 150)]})
        faces(F, c, {"Max": [(0, "neutral"), (70, "worried"), (149, "worried")], "Luna": [(0, "neutral"), (149, "think")], "Bob": [(0, "neutral"), (149, "worried")]})
        cam(F, 0, 149, ((0.0, -3.4, 1.3), (0.0, 0, 0.45)), ((0.0, -2.8, 1.2), (0.0, 0, 0.45)), lens=(34, 34))
    elif n == 2:
        a = build(spec, "A", coll, M, AX); b = build(spec, "B", coll, M, BX)
        for hh in (a, b):
            track(spec, hh, F, [(0, 0.0), (260, 0.0), (400, 0.18), (449, 0.18)])
        act(F, c, {"Luna": [("explain", 20, 400, True)], "Max": [("think", 60, 300, True)], "Bob": [("operate", 250, 140, True)]})
        faces(F, c, {"Luna": [(0, "talk"), (449, "happy")], "Max": [(0, "worried"), (380, "surprised"), (449, "happy")], "Bob": [(0, "neutral"), (250, "focus"), (449, "happy")]})
        cam(F, 0, 449, ((0.0, -4.4, 1.5), (0.0, 0, 0.5)), ((0.3, -3.8, 1.4), (0.2, 0, 0.5)), lens=(34, 34))
    elif n == 3:
        a = build(spec, "A", coll, M, AX); b = build(spec, "B", coll, M, BX)
        for hh in (a, b):
            track(spec, hh, F, [(0, 0.0), (60, 0.0), (300, 1.0), (359, 1.0)])
        act(F, c, {"Bob": [("point", 120, 200, True)], "Luna": [("point", 30, 160, True), ("celebrate", 250, 100)], "Max": [("celebrate", 260, 99)]})
        faces(F, c, {"Bob": [(0, "neutral"), (120, "focus"), (250, "joy"), (359, "joy")], "Luna": [(0, "talk"), (250, "joy"), (359, "happy")], "Max": [(0, "neutral"), (180, "surprised"), (260, "joy"), (359, "joy")]})
        cam(F, 0, 359, ((0.0, -4.2, 1.5), (0.0, 0, 0.5)), ((0.0, -3.6, 1.4), (0.1, 0, 0.5)), lens=(34, 34))
    elif n == 4:
        a = build(spec, "A", coll, M, AX); b = build(spec, "B", coll, M, BX)
        for hh in (a, b):
            track(spec, hh, F, [(0, 1.0), (239, 1.0)])
        act(F, c, {nm: [("celebrate", 20 + 10 * i, 190)] for i, nm in enumerate(("Max", "Luna", "Bob"))})
        faces(F, c, {nm: [(0, "happy"), (60, "joy"), (239, "joy")] for nm in ("Max", "Luna", "Bob")})
        cam(F, 0, 239, ((-0.5, -4.6, 1.5), (0.0, 0, 0.5)), ((0.6, -4.0, 1.4), (0.3, 0, 0.5)), lens=(34, 34), kind="out")
    else:
        raise ValueError(n)
