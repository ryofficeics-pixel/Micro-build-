"""Episode 011 — a small wind turbine turns moving air into electricity and lights a lamp. Rotor in XZ plane, camera at -Y."""
from __future__ import annotations
import math, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl
from pipeline.blender.demo import crew, act, faces, cam, key_loc, glow, empty, end_card

HUB = (0.4, -0.05, 2.5)


def turbine(coll, M):
    bl.cylinder("tower", coll, M["white"], 0.07, 2.4, (HUB[0], 0.15, 1.2), seg=20)
    bl.rbox("nacelle", coll, M["white"], (0.22, 0.42, 0.2), (HUB[0], 0.05, HUB[2]), bevel=0.06, seg=3)
    rotor = empty("rotor", coll, HUB)
    bl.sphere("hub", coll, M["yellow"], (0.09, 0.09, 0.09), (0, 0, 0), seg=20, rings=10).parent = rotor
    for k in range(3):
        a = math.radians(90 + 120 * k)
        b = bl.rbox(f"blade{k}", coll, M["white"], (0.85, 0.03, 0.12), (0.5 * math.cos(a), 0, 0.5 * math.sin(a)), bevel=0.012, rot=(0.35, -a, 0), seg=2)
        b.parent = rotor
    return rotor


def lamp(coll, M):
    bl.cylinder("lamp_post", coll, M["charcoal"], 0.035, 1.3, (-0.9, 0.0, 0.65), seg=12)
    bulb_m = bl.material("bulb_glow", "#FFE9A8", rough=0.3, emit="#FFD27A", emit_strength=0.0)
    bl.sphere("bulb", coll, bulb_m, (0.12, 0.12, 0.12), (-0.9, 0.0, 1.38), seg=20, rings=10)
    bl.rbox("cable", coll, M["charcoal"], (1.3, 0.03, 0.03), ((HUB[0] - 0.9) / 2, 0.15, 0.03), bevel=0.005, seg=1)
    return bulb_m


def spin(rotor, F, f0, f1, w0, w1, a0=0.0, step=3):
    """Angular speed ramps w0→w1 (deg/frame) over f0..f1. Returns final angle."""
    a = a0
    for f in range(f0, f1 + 1, step):
        t = (f - f0) / max(1, f1 - f0)
        rotor.rotation_euler = (0, math.radians(a), 0); rotor.keyframe_insert("rotation_euler", frame=F(f))
        a += (w0 + (w1 - w0) * t) * step
    return a


def wind(coll, M, F, f0, f1, n=7):
    """White streaks drift left→right across the rotor (looping)."""
    m = bl.material("wind_streak", "#FFFFFF", rough=0.5, emit="#FFFFFF", emit_strength=0.6)
    for i in range(n):
        s = bl.rbox(f"wind{i}", coll, m, (0.5, 0.01, 0.012), (0, 0, 0), bevel=0.004, seg=1)
        z = 1.7 + (i * 0.37) % 1.5; y = -0.6 - (i % 3) * 0.2; per = 55 + (i * 7) % 20; ph = (i * 19) % per
        f = f0 - ph
        while f < f1:
            key_loc(s, F, [(max(f0, f), (-3.2, y, z)), (min(f1, f + per - 1), (3.2, y, z))])
            f += per
    return m


def scene_1(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos={"Max": (-1.9, -1.0), "Luna": (1.7, -1.0), "Bob": (2.4, -1.3)})
    rotor = turbine(coll, M); bm = lamp(coll, M); glow(bm, F, [(0, 0.0)])
    spin(rotor, F, 0, 149, 0.0, 0.0)
    act(F, c, {"Max": [("think", 10, 130, True)], "Luna": [("point", 50, 90, True)], "Bob": [("idle", 0, 150)]})
    faces(F, c, {"Max": [(0, "neutral"), (40, "worried"), (149, "worried")], "Luna": [(0, "neutral"), (60, "talk"), (149, "talk")], "Bob": [(0, "neutral"), (149, "neutral")]})
    cam(F, 0, 149, ((0.0, -6.5, 1.5), (0.0, 0, 1.5)), ((0.0, -5.4, 1.6), (0.0, 0, 1.6)))


def scene_2(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos={"Max": (-1.9, -1.0), "Luna": (1.7, -1.0), "Bob": (2.4, -1.3)})
    rotor = turbine(coll, M); bm = lamp(coll, M); glow(bm, F, [(0, 0.0)])
    wind(coll, M, F, 60, 449)
    spin(rotor, F, 0, 449, 0.0, 6.0)
    act(F, c, {"Luna": [("explain", 20, 400, True)], "Max": [("point", 160, 260, True)], "Bob": [("think", 200, 230, True)]})
    faces(F, c, {"Luna": [(0, "talk"), (449, "happy")], "Max": [(0, "neutral"), (200, "surprised"), (449, "happy")], "Bob": [(0, "neutral"), (300, "surprised"), (449, "happy")]})
    cam(F, 0, 449, ((0.0, -5.6, 1.8), (0.3, 0, 2.0)), ((0.3, -4.4, 2.1), (0.4, 0, 2.3)))


def scene_3(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos={"Max": (-1.9, -1.0), "Luna": (1.7, -1.0), "Bob": (2.4, -1.3)})
    rotor = turbine(coll, M); bm = lamp(coll, M)
    wind(coll, M, F, 0, 359)
    spin(rotor, F, 0, 359, 6.0, 10.0)
    glow(bm, F, [(0, 0.0), (150, 0.0), (230, 6.0), (359, 9.0)])
    act(F, c, {"Bob": [("point", 150, 200, True)], "Luna": [("explain", 10, 200, True), ("celebrate", 240, 110)], "Max": [("celebrate", 235, 120)]})
    faces(F, c, {"Bob": [(0, "neutral"), (150, "focus"), (235, "joy"), (359, "joy")], "Luna": [(0, "talk"), (235, "joy"), (359, "happy")], "Max": [(0, "neutral"), (180, "surprised"), (235, "joy"), (359, "joy")]})
    cam(F, 0, 359, ((0.4, -5.0, 2.0), (0.4, 0, 2.2)), ((-0.6, -4.6, 1.3), (-0.6, 0, 1.2)))


def scene_4(ctx):
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, golden=True, pos={"Max": (-1.9, -1.0), "Luna": (1.7, -1.0), "Bob": (2.4, -1.3)})
    rotor = turbine(coll, M); bm = lamp(coll, M)
    wind(coll, M, F, 0, 239)
    spin(rotor, F, 0, 239, 10.0, 10.0)
    glow(bm, F, [(0, 9.0), (239, 9.0)])
    act(F, c, {n: [("celebrate", 20 + 10 * i, 190)] for i, n in enumerate(("Max", "Luna", "Bob"))})
    faces(F, c, {n: [(0, "happy"), (60, "joy"), (239, "joy")] for n in ("Max", "Luna", "Bob")})
    cam(F, 0, 239, ((-1.4, -5.6, 1.2), (0.0, 0, 1.6)), ((1.2, -5.0, 1.8), (0.2, 0, 1.8)), kind="out")


def scene_5(ctx):
    def back(coll, M):
        r = turbine(coll, M)
        for o in coll.objects:
            if o.name in ("tower", "nacelle", "rotor"):
                o.location.y += 3.0
    end_card(ctx, back)
