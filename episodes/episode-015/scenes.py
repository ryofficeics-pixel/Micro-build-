"""Episode 015 — folding makes a thin sheet stiff: flat sheet sags under a block; a zigzag-folded sheet of the same material holds. Span along X; folds run along the span."""
from __future__ import annotations
import math, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl
from pipeline.blender.demo import crew, act, faces, cam, key_loc, key_rot, drop, empty, end_card

SPAN, W, T, ZT, NSEG = 1.6, 0.6, 0.02, 0.7, 12   # span, sheet width (Y), thickness, support top, flat-sheet segments


def supports(coll, M, x0=0.0):
    for sd in (-1, 1):
        bl.rbox(f"blk{sd}_{x0}", coll, M["timber"], (0.3, W + 0.2, ZT), (x0 + sd * (SPAN / 2 + 0.05), 0, ZT / 2), bevel=0.02, seg=2)


def flat_sheet(coll, M, x0=0.0):
    """Segments along X (each an empty at its centre) so the sheet can sag as a curve."""
    segs = []
    sl = (SPAN + 0.3) / NSEG
    for i in range(NSEG):
        x = x0 - (SPAN + 0.3) / 2 + (i + 0.5) * sl
        e = empty(f"fs{i}_{x0}", coll, (x, 0, ZT + T / 2))
        bl.rbox(f"fsm{i}_{x0}", coll, M["white"], (sl + 0.004, W, T), (0, 0, 0), bevel=0.003, seg=1).parent = e
        segs.append((e, x))
    return segs


def sag(segs, F, x0, keys):
    """keys [(frame, depth)]: parabola, ends on the supports stay put."""
    half = SPAN / 2
    for f, s in keys:
        for e, x in segs:
            u = max(-1.0, min(1.0, (x - x0) / half))
            z = ZT + T / 2 - s * (1 - u * u) if abs(x - x0) <= half else ZT + T / 2 + (0 if s == 0 else 0)
            slope = 2 * s * u / half if abs(x - x0) <= half else 0
            e.location = (x, 0, z); e.rotation_euler = (0, -math.atan(slope), 0)
            e.keyframe_insert("location", frame=F(f)); e.keyframe_insert("rotation_euler", frame=F(f))


def folded_sheet(coll, M, x0=0.0, n=6, ang=55):
    """Zigzag across Y: n strips, each the full span long, tilted ±ang about X. Same total sheet width W*1.6 of material."""
    root = empty(f"fold_{x0}", coll, (x0, 0, ZT))
    sw = W * 1.6 / n
    a = math.radians(ang)
    dy = sw * math.cos(a); dz = sw * math.sin(a)
    y0 = -n * dy / 2
    for i in range(n):
        sgn = 1 if i % 2 == 0 else -1
        yc = y0 + (i + 0.5) * dy
        bl.rbox(f"fold{i}_{x0}", coll, M["white"], (SPAN + 0.3, sw, T), (0, yc, dz / 2), bevel=0.003, rot=(sgn * a, 0, 0), seg=1).parent = root
    return root, dz


def block(coll, M, name, x0, z):
    return bl.rbox(name, coll, M["steel"], (0.26, 0.26, 0.2), (x0, 0, z + 0.1), bevel=0.02, seg=2)


POS = {"Max": (-2.1, -1.0), "Luna": (2.0, -1.0, -15), "Bob": (2.6, -1.3)}
CAM_A = ((-1.6, -4.2, 1.5), (0.0, 0, 0.6))


def scene_1(ctx):   # flat sheet sags under a small block
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos=POS)
    supports(coll, M); segs = flat_sheet(coll, M)
    b = block(coll, M, "blk", 0, ZT + T)
    key_loc(b, F, [(0, (0, 0, 5)), (40, (0, 0, 5)), (55, (0, 0, 0)), (100, (0, 0, -0.32))])
    sag(segs, F, 0.0, [(0, 0.0), (55, 0.0), (100, 0.32)])
    act(F, c, {"Max": [("worried", 90, 59, True)], "Luna": [("think", 60, 89, True)], "Bob": [("idle", 0, 150)]})
    faces(F, c, {"Max": [(0, "neutral"), (90, "surprised"), (149, "worried")], "Luna": [(0, "neutral"), (149, "think")], "Bob": [(0, "neutral"), (149, "surprised")]})
    cam(F, 0, 149, CAM_A, ((-1.2, -3.6, 1.3), (0.0, 0, 0.6)))


def scene_2(ctx):   # Luna folds a sheet into a zigzag (strips rise from flat)
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos=POS)
    supports(coll, M)
    root, dz = folded_sheet(coll, M)
    root.scale = (1, 1, 0.02); root.keyframe_insert("scale", frame=F(0)); root.keyframe_insert("scale", frame=F(150))
    root.scale = (1, 1, 1.0); root.keyframe_insert("scale", frame=F(330))
    act(F, c, {"Luna": [("explain", 20, 400, True)], "Max": [("think", 40, 300, True)], "Bob": [("point", 300, 140, True)]})
    faces(F, c, {"Luna": [(0, "talk"), (449, "happy")], "Max": [(0, "worried"), (330, "surprised"), (449, "happy")], "Bob": [(0, "neutral"), (330, "happy"), (449, "happy")]})
    cam(F, 0, 449, ((-2.2, -3.4, 1.6), (0.0, 0, 0.7)), ((-1.4, -2.6, 1.4), (0.0, 0, 0.75)), lens=(32, 36))


def scene_3(ctx):   # folded sheet holds the block, then a heavier one
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, pos=POS)
    supports(coll, M)
    root, dz = folded_sheet(coll, M)
    b = block(coll, M, "blk", 0, ZT + dz)
    key_loc(b, F, [(0, (0, 0, 5)), (60, (0, 0, 5)), (75, (0, 0, 0)), (80, (0, 0, -0.006)), (86, (0, 0, 0))])
    b2 = bl.rbox("blk2", coll, M["steel_dark"], (0.3, 0.3, 0.26), (0, 0, ZT + dz + 0.2 + 0.13), bevel=0.02, seg=2)
    key_loc(b2, F, [(0, (0, 0, 5)), (220, (0, 0, 5)), (235, (0, 0, 0)), (240, (0, 0, -0.006)), (246, (0, 0, 0))])
    act(F, c, {"Bob": [("point", 50, 120, True), ("celebrate", 250, 100)], "Luna": [("celebrate", 245, 110)], "Max": [("worried", 60, 30), ("celebrate", 250, 100)]})
    faces(F, c, {"Bob": [(0, "neutral"), (90, "joy"), (359, "joy")], "Luna": [(0, "talk"), (90, "joy"), (359, "happy")], "Max": [(0, "worried"), (90, "surprised"), (250, "joy"), (359, "joy")]})
    cam(F, 0, 359, ((-1.4, -3.8, 1.4), (0.0, 0, 0.7)), ((1.4, -3.8, 1.3), (0.0, 0, 0.75)))


def scene_4(ctx):   # side by side: sagging flat sheet vs folded sheet holding two blocks
    F = lambda f: ctx["start"] + f
    M, coll, c = crew(F, golden=True, pos={"Max": (-2.6, -1.4), "Luna": (0.0, -1.6), "Bob": (2.7, -1.4)})
    for x0 in (-1.2, 1.2):
        supports(coll, M, x0)
    segs = flat_sheet(coll, M, -1.2); sag(segs, F, -1.2, [(0, 0.32)])
    block(coll, M, "blkA", -1.2, ZT + T - 0.32)
    root, dz = folded_sheet(coll, M, 1.2)
    block(coll, M, "blkB", 1.2, ZT + dz)
    act(F, c, {n: [("celebrate", 20 + 10 * i, 190)] for i, n in enumerate(("Max", "Luna", "Bob"))})
    faces(F, c, {n: [(0, "happy"), (60, "joy"), (239, "joy")] for n in ("Max", "Luna", "Bob")})
    cam(F, 0, 239, ((-0.8, -5.6, 1.5), (0.0, 0, 0.6)), ((0.8, -4.8, 1.4), (0.0, 0, 0.6)), kind="out")


def scene_5(ctx):
    def back(coll, M):
        root, dz = folded_sheet(coll, M, 0.0)
        root.location.y = 2.5
        for sd in (-1, 1):
            bl.rbox(f"blk{sd}", coll, M["timber"], (0.3, W + 0.2, ZT), (sd * (SPAN / 2 + 0.05), 2.5, ZT / 2), bevel=0.02, seg=2)
    end_card(ctx, back)
