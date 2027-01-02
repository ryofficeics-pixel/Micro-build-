"""Episode 018 — sloped roofs shed rain: water pools on a flat roof but runs off a tilted one into a gutter. Plane XZ, camera at -Y."""
from __future__ import annotations
import math, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl
from pipeline.blender.demo import crew, act, faces, cam, key_loc, key_rot, drop, empty, end_card

HW, HD, HH = 1.1, 0.8, 0.8     # house width, depth, wall height
RZ = HH + 0.03                 # roof slab centre height (flat)
SLOPE = 12.0                   # degrees, falls toward +X


def house(coll, M, name, x, sloped=False):
    bl.rbox(name + "_walls", coll, M["white"] if name == "slope" else M["yellow"], (HW, HD, HH), (x, 0, HH / 2), bevel=0.03, seg=2)
    bl.rbox(name + "_door", coll, M["charcoal"], (0.22, 0.02, 0.4), (x, -HD / 2 - 0.005, 0.2), bevel=0.01, seg=1)
    root = empty(name + "_roof", coll, (x, 0, RZ))
    bl.rbox(name + "_slab", coll, M["charcoal"], (HW + 0.2, HD + 0.2, 0.06), (0, 0, 0), bevel=0.01, seg=1).parent = root
    if sloped:
        root.rotation_euler = (0, math.radians(SLOPE), 0)
    return root


def gutter(coll, M, x):
    e = x + (HW + 0.2) / 2 * math.cos(math.radians(SLOPE)) + 0.06
    z = RZ - (HW + 0.2) / 2 * math.sin(math.radians(SLOPE)) - 0.06
    bl.rbox("gutter", coll, M["orange"], (0.12, HD + 0.3, 0.08), (e, 0, z), bevel=0.02, seg=2)
    bl.rbox("downpipe", coll, M["orange"], (0.06, 0.06, z), (e, HD / 2 + 0.1, z / 2), bevel=0.01, seg=1)
    return e, z


def rain(coll, F, f0, f1, x, sloped, n=9, puddle=None, period=36):
    """Drops fall onto a roof centred at x. Flat: drop vanishes into the puddle. Sloped: it runs down to the gutter edge."""
    m = bl.material("rain", "#9FD3F0", rough=0.1, emit="#7CC4F0", emit_strength=1.5)
    s, cz = math.sin(math.radians(SLOPE)), math.cos(math.radians(SLOPE))
    for i in range(n):
        d = bl.sphere(f"drop_{x}_{i}", coll, m, (0.055, 0.055, 0.085), (0, 0, 0), seg=10, rings=6)
        u = -0.45 + 0.9 * ((i * 0.37) % 1.0)          # landing position along the roof (-0.5..0.5 of width)
        y = -0.3 + 0.6 * ((i * 0.61) % 1.0)
        ph = (i * 11) % period
        f = f0 - ph
        while f < f1:
            lx = x + u * HW
            lz = RZ + 0.04 - (u * HW * s if sloped else 0)
            keys = [(f, (lx, y, 3.2)), (f + 16, (lx, y, lz))]
            if sloped:
                ex = x + (HW + 0.2) / 2 * cz; ez = RZ + 0.04 - (HW + 0.2) / 2 * s
                keys += [(f + 30, (ex, y, ez)), (f + 34, (ex + 0.06, y, ez - 0.1))]
            keys = [(max(f0, a), p) for a, p in keys if a <= f1 and a >= f0 - 40]
            keys = [k for k in keys if k[0] >= f0]
            if keys:
                key_loc(d, F, keys)
                d.scale = (1, 1, 1); d.keyframe_insert("scale", frame=F(keys[0][0]))
                end = keys[-1][0]
                d.scale = (0.01, 0.01, 0.01); d.keyframe_insert("scale", frame=F(min(f1, end + 1)))
                d.scale = (0.01, 0.01, 0.01); d.keyframe_insert("scale", frame=F(min(f1, f + period - 1)))
            f += period
    return m


def puddle(coll, M, x, F, keys):
    p = bl.rbox(f"puddle_{x}", coll, M["water"], (HW * 0.85, HD * 0.8, 0.02), (0, 0, 0), bevel=0.008, seg=1)
    root = empty(f"puddle_root_{x}", coll, (x, 0, RZ + 0.035)); p.parent = root
    for f, sc in keys:
        root.scale = (max(0.01, sc), max(0.01, sc), 1); root.keyframe_insert("scale", frame=F(f))
    return root


POS = {"Max": (-2.3, -1.1), "Luna": (2.2, -1.1), "Bob": (2.9, -1.5)}


def scene_1(ctx):   # rain on Max's flat roof: water sits and spreads
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos={"Max": (-1.3, -1.2, 20), "Luna": (1.6, -1.1), "Bob": (2.3, -1.3)})
    house(coll, M, "flat", 0.0)
    rain(coll, F, 0, 149, 0.0, False)
    puddle(coll, M, 0.0, F, [(0, 0.15), (149, 0.6)])
    act(F, c, {"Max": [("worried", 60, 89, True)], "Luna": [("think", 40, 109, True)], "Bob": [("idle", 0, 150)]})
    faces(F, c, {"Max": [(0, "neutral"), (60, "worried"), (149, "worried")], "Luna": [(0, "neutral"), (149, "think")], "Bob": [(0, "neutral"), (149, "worried")]})
    cam(F, 0, 149, ((0.0, -4.6, 2.2), (0.0, 0, 0.8)), ((0.0, -3.6, 2.0), (0.0, 0, 0.85)))


def scene_2(ctx):   # Luna explains; a second house gets a tilted roof
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos=POS)
    house(coll, M, "flat", -1.0)
    puddle(coll, M, -1.0, F, [(0, 0.6), (449, 0.85)])
    rain(coll, F, 0, 449, -1.0, False, n=6)
    r = house(coll, M, "slope", 1.0)
    key_rot(r, F, [(0, 0), (260, 0), (380, SLOPE)])
    g = gutter(coll, M, 1.0)
    act(F, c, {"Luna": [("explain", 20, 400, True)], "Max": [("think", 60, 300, True)], "Bob": [("operate", 250, 140, True)]})
    faces(F, c, {"Luna": [(0, "talk"), (449, "happy")], "Max": [(0, "worried"), (380, "surprised"), (449, "happy")], "Bob": [(0, "neutral"), (250, "focus"), (449, "happy")]})
    cam(F, 0, 449, ((0.0, -5.6, 2.2), (0.0, 0, 0.8)), ((0.4, -4.6, 2.0), (0.4, 0, 0.8)))


def scene_3(ctx):   # rain on both: flat pools, sloped sheds into the gutter
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos=POS)
    house(coll, M, "flat", -1.0)
    puddle(coll, M, -1.0, F, [(0, 0.85), (359, 0.95)])
    rain(coll, F, 0, 359, -1.0, False, n=6)
    house(coll, M, "slope", 1.0, sloped=True); gutter(coll, M, 1.0)
    rain(coll, F, 0, 359, 1.0, True, n=8)
    act(F, c, {"Bob": [("point", 120, 200, True)], "Luna": [("point", 30, 160, True), ("celebrate", 250, 100)], "Max": [("celebrate", 260, 99)]})
    faces(F, c, {"Bob": [(0, "neutral"), (120, "focus"), (250, "joy"), (359, "joy")], "Luna": [(0, "talk"), (250, "joy"), (359, "happy")], "Max": [(0, "neutral"), (180, "surprised"), (260, "joy"), (359, "joy")]})
    cam(F, 0, 359, ((1.0, -3.8, 2.0), (1.0, 0, 0.8)), ((0.0, -5.2, 2.2), (0.0, 0, 0.8)), lens=(36, 32))


def scene_4(ctx):   # rain stops: one puddle, one dry top
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, golden=True, pos=POS)
    house(coll, M, "flat", -1.0)
    puddle(coll, M, -1.0, F, [(0, 0.95), (239, 0.95)])
    house(coll, M, "slope", 1.0, sloped=True); gutter(coll, M, 1.0)
    act(F, c, {n: [("celebrate", 20 + 10 * i, 190)] for i, n in enumerate(("Max", "Luna", "Bob"))})
    faces(F, c, {n: [(0, "happy"), (60, "joy"), (239, "joy")] for n in ("Max", "Luna", "Bob")})
    cam(F, 0, 239, ((-1.0, -5.4, 2.0), (0.0, 0, 0.8)), ((1.0, -4.8, 2.2), (0.0, 0, 0.8)), kind="out")


def scene_5(ctx):
    def back(coll, M):
        r = house(coll, M, "slope", 0.0, sloped=True)
        for o in list(coll.objects):
            if o.name.startswith("slope"):
                o.location.y += 2.6
    end_card(ctx, back)
