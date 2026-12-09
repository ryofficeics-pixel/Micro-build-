"""Reusable, character-agnostic animation clips + face controls (bpy).

Poses are rotation deltas in *world-aligned rest axes*, degrees, for the .L bone (character's left = +X);
the .R side is mirrored automatically. +X rot swings a hanging limb backward(+Y); -X forward (-Y).
Clip = list of (t in 0..1, pose). Poses are keyed on the shared rig, so every character moves identically
(proportions differ, motion language does not).
"""
from __future__ import annotations
import math
import bpy
from mathutils import Euler, Quaternion, Vector

BONES = ["hips", "spine", "chest", "neck", "head",
         "upperarm.L", "forearm.L", "hand.L", "upperarm.R", "forearm.R", "hand.R",
         "thigh.L", "shin.L", "thigh.R", "shin.R", "foot.L", "foot.R"]


def _mirror(pose: dict) -> dict:
    out = {}
    for k, v in pose.items():
        if k.endswith(".L"):
            out[k] = v
            out[k[:-2] + ".R"] = (v[0], -v[1], -v[2]) if len(v) == 3 else v
        elif k.endswith(".R"):
            out[k] = v
        else:
            out[k] = v
    return out


def _rest_q(arm, bone):
    return arm.data.bones[bone].matrix_local.to_quaternion()


def set_pose(arm, pose: dict, frame: float, root_loc=None, root_rot_z=None, interp=None):
    """Key a full pose (missing bones -> rest). pose values: bone -> (rx,ry,rz) deg, 'hips_loc' -> (x,y,z)."""
    pose = _mirror(pose)
    for b in BONES:
        pb = arm.pose.bones[b]
        pb.rotation_mode = 'QUATERNION'
        rx, ry, rz = pose.get(b, (0, 0, 0))
        Q = Euler((math.radians(rx), math.radians(ry), math.radians(rz)), 'XYZ').to_quaternion()
        R = _rest_q(arm, b)
        pb.rotation_quaternion = R.inverted() @ Q @ R
        pb.keyframe_insert("rotation_quaternion", frame=frame)
    hl = pose.get("hips_loc", (0, 0, 0))
    pb = arm.pose.bones["hips"]
    pb.location = _rest_q(arm, "hips").inverted() @ Vector(hl)
    pb.keyframe_insert("location", frame=frame)
    if root_loc is not None or root_rot_z is not None:
        set_root(arm, frame, root_loc, root_rot_z)


def set_root(arm, frame, loc=None, rot_z_deg=None):
    pb = arm.pose.bones["root"]
    pb.rotation_mode = 'QUATERNION'
    R = _rest_q(arm, "root")
    if loc is not None:
        pb.location = R.inverted() @ Vector(loc)
        pb.keyframe_insert("location", frame=frame)
    if rot_z_deg is not None:
        Q = Euler((0, 0, math.radians(rot_z_deg)), 'XYZ').to_quaternion()
        pb.rotation_quaternion = R.inverted() @ Q @ R
        pb.keyframe_insert("rotation_quaternion", frame=frame)


# -------------------------------------------------------------------- clips
IDLE_A = {"upperarm.L": (4, 0, 0), "forearm.L": (-14, 0, 0), "upperarm.R": (4, 0, 0), "forearm.R": (-14, 0, 0),
          "spine": (0, 0, 0), "head": (0, 0, 0)}
IDLE_B = dict(IDLE_A, hips_loc=(0, 0, -0.008), spine=(1.5, 0, 0), head=(-1.5, 0, 1.0),
              **{"thigh.L": (-1, 0, 0), "shin.L": (1, 0, 0), "thigh.R": (-1, 0, 0), "shin.R": (1, 0, 0)})

CLIPS = {
    "idle": [(0, IDLE_A), (0.5, IDLE_B), (1, IDLE_A)],
    "walk": [
        (0.0, {"thigh.L": (-26, 0, 0), "shin.L": (4, 0, 0), "thigh.R": (24, 0, 0), "shin.R": (28, 0, 0),
               "upperarm.L": (22, 0, 0), "upperarm.R": (-22, 0, 0), "forearm.L": (-10, 0, 0), "forearm.R": (-25, 0, 0),
               "hips_loc": (0, 0, -0.012), "spine": (3, 0, 0), "head": (-2, 0, 0)}),
        (0.25, {"thigh.L": (0, 0, 0), "shin.L": (18, 0, 0), "thigh.R": (0, 0, 0), "shin.R": (2, 0, 0),
                "upperarm.L": (0, 0, 0), "upperarm.R": (0, 0, 0), "forearm.L": (-18, 0, 0), "forearm.R": (-18, 0, 0),
                "hips_loc": (0, 0, 0.012), "spine": (3, 0, 0)}),
        (0.5, {"thigh.L": (24, 0, 0), "shin.L": (28, 0, 0), "thigh.R": (-26, 0, 0), "shin.R": (4, 0, 0),
               "upperarm.L": (-22, 0, 0), "upperarm.R": (22, 0, 0), "forearm.L": (-25, 0, 0), "forearm.R": (-10, 0, 0),
               "hips_loc": (0, 0, -0.012), "spine": (3, 0, 0), "head": (-2, 0, 0)}),
        (0.75, {"thigh.L": (0, 0, 0), "shin.L": (2, 0, 0), "thigh.R": (0, 0, 0), "shin.R": (18, 0, 0),
                "upperarm.L": (0, 0, 0), "upperarm.R": (0, 0, 0), "forearm.L": (-18, 0, 0), "forearm.R": (-18, 0, 0),
                "hips_loc": (0, 0, 0.012), "spine": (3, 0, 0)}),
        (1.0, {"thigh.L": (-26, 0, 0), "shin.L": (4, 0, 0), "thigh.R": (24, 0, 0), "shin.R": (28, 0, 0),
               "upperarm.L": (22, 0, 0), "upperarm.R": (-22, 0, 0), "forearm.L": (-10, 0, 0), "forearm.R": (-25, 0, 0),
               "hips_loc": (0, 0, -0.012), "spine": (3, 0, 0), "head": (-2, 0, 0)}),
    ],
    # arm out toward the project, other hand at waist (Max "explaining")
    "explain": [
        (0, IDLE_A),
        (0.25, {"upperarm.L": (-55, -35, 0), "forearm.L": (-30, 0, 0), "upperarm.R": (6, 0, 0), "forearm.R": (-50, 0, 0),
                "spine": (2, 0, 8), "head": (0, 0, 10)}),
        (0.6, {"upperarm.L": (-70, -45, 0), "forearm.L": (-20, 0, 0), "upperarm.R": (6, 0, 0), "forearm.R": (-50, 0, 0),
               "spine": (2, 0, 8), "head": (-4, 0, 10), "hips_loc": (0, 0, -0.01)}),
        (1, IDLE_A),
    ],
    "point": [
        (0, IDLE_A),
        (0.3, {"upperarm.L": (-85, -10, 0), "forearm.L": (-5, 0, 0), "upperarm.R": (6, 0, 0), "forearm.R": (-30, 0, 0),
               "spine": (2, 0, 10), "head": (0, 0, 14)}),
        (0.8, {"upperarm.L": (-85, -10, 0), "forearm.L": (-5, 0, 0), "upperarm.R": (6, 0, 0), "forearm.R": (-30, 0, 0),
               "spine": (2, 0, 10), "head": (0, 0, 14)}),
        (1, IDLE_A),
    ],
    "think": [
        (0, IDLE_A),
        (0.35, {"upperarm.L": (-35, -20, 0), "forearm.L": (-115, 0, 0), "hand.L": (0, 0, 0), "upperarm.R": (4, 0, 0),
                "forearm.R": (-40, 0, 0), "head": (-6, 0, -10), "spine": (2, 0, 0)}),
        (0.85, {"upperarm.L": (-35, -20, 0), "forearm.L": (-115, 0, 0), "upperarm.R": (4, 0, 0),
                "forearm.R": (-40, 0, 0), "head": (-6, 0, -10), "spine": (2, 0, 0)}),
        (1, IDLE_A),
    ],
    "celebrate": [
        (0, IDLE_A),
        (0.2, {"upperarm.L": (-20, -150, 0), "forearm.L": (-15, 0, 0), "thigh.L": (-8, 0, 0), "thigh.R": (-8, 0, 0),
               "shin.L": (14, 0, 0), "shin.R": (14, 0, 0), "hips_loc": (0, 0, -0.04), "spine": (-3, 0, 0), "head": (-8, 0, 0)}),
        (0.4, {"upperarm.L": (-20, -165, 0), "forearm.L": (-5, 0, 0), "hips_loc": (0, 0, 0.07), "head": (-10, 0, 0), "spine": (-4, 0, 0)}),
        (0.6, {"upperarm.L": (-20, -150, 0), "forearm.L": (-15, 0, 0), "thigh.L": (-8, 0, 0), "thigh.R": (-8, 0, 0),
               "shin.L": (14, 0, 0), "shin.R": (14, 0, 0), "hips_loc": (0, 0, -0.03), "head": (-8, 0, 0)}),
        (0.8, {"upperarm.L": (-20, -165, 0), "forearm.L": (-5, 0, 0), "hips_loc": (0, 0, 0.06), "head": (-10, 0, 0)}),
        (1, IDLE_A),
    ],
    "operate": [   # both hands forward on controls
        (0, IDLE_A),
        (0.3, {"upperarm.L": (-50, -8, 0), "forearm.L": (-45, 0, 0), "upperarm.R": (-50, -8, 0), "forearm.R": (-45, 0, 0),
               "spine": (6, 0, 0), "head": (-4, 0, 0)}),
        (0.65, {"upperarm.L": (-52, -8, 0), "forearm.L": (-48, 0, 0), "upperarm.R": (-48, -8, 0), "forearm.R": (-42, 0, 0),
                "spine": (6, 0, 0), "head": (-4, 0, 0)}),
        (1, IDLE_A),
    ],
    "wave": [
        (0, IDLE_A),
        (0.2, {"upperarm.L": (-10, -130, 0), "forearm.L": (-35, 0, 0), "head": (0, 0, 6)}),
        (0.4, {"upperarm.L": (-10, -130, 0), "forearm.L": (-60, 0, 0), "head": (0, 0, 6)}),
        (0.6, {"upperarm.L": (-10, -130, 0), "forearm.L": (-20, 0, 0), "head": (0, 0, 6)}),
        (0.8, {"upperarm.L": (-10, -130, 0), "forearm.L": (-60, 0, 0), "head": (0, 0, 6)}),
        (1, IDLE_A),
    ],
    "worried": [
        (0, IDLE_A),
        (0.3, {"upperarm.L": (-25, -10, 0), "forearm.L": (-70, 0, 0), "upperarm.R": (-25, -10, 0), "forearm.R": (-70, 0, 0),
               "spine": (-3, 0, 0), "head": (2, 0, 0), "hips_loc": (0, 0.01, 0)}),
        (1, {"upperarm.L": (-25, -10, 0), "forearm.L": (-70, 0, 0), "upperarm.R": (-25, -10, 0), "forearm.R": (-70, 0, 0),
             "spine": (-3, 0, 0), "head": (2, 0, 0)}),
    ],
    # push down with a hand (demonstrating on a model)
    "press": [
        (0, IDLE_A),
        (0.3, {"upperarm.L": (-80, -10, 0), "forearm.L": (-30, 0, 0), "upperarm.R": (4, 0, 0), "forearm.R": (-40, 0, 0),
               "spine": (8, 0, 0), "head": (-6, 0, 0)}),
        (0.55, {"upperarm.L": (-70, -10, 0), "forearm.L": (-20, 0, 0), "upperarm.R": (4, 0, 0), "forearm.R": (-40, 0, 0),
                "spine": (12, 0, 0), "head": (-8, 0, 0)}),
        (1, {"upperarm.L": (-80, -10, 0), "forearm.L": (-30, 0, 0), "upperarm.R": (4, 0, 0), "forearm.R": (-40, 0, 0),
             "spine": (8, 0, 0), "head": (-6, 0, 0)}),
    ],
}


def _lerp_pose(a: dict, b: dict, t: float) -> dict:
    out = {}
    for k in set(a) | set(b):
        va, vb = a.get(k, (0, 0, 0)), b.get(k, (0, 0, 0))
        out[k] = tuple(x + (y - x) * t for x, y in zip(va, vb))
    return out


def play(arm, clip: str, start: int, frames: int, loops: float = 1.0, hold_end: bool = False, blend_in: int = 6):
    """Key `clip` onto `arm` from `start` for `frames` frames (loops times). Keys at each clip key time."""
    keys = CLIPS[clip]
    for li in range(math.ceil(loops)):
        span = frames / loops
        for (t, pose) in keys:
            f = start + (li + t) * span if loops >= 1 else start + t * frames
            if f > start + frames + 1e-6:
                continue
            set_pose(arm, pose, round(f, 3))
    if hold_end:
        set_pose(arm, keys[-1][1], start + frames)


def move_root(arm, frame_a: int, frame_b: int, a, b, face_deg=None, face_a=None):
    set_root(arm, frame_a, a, face_a if face_a is not None else face_deg)
    set_root(arm, frame_b, b, face_deg)


# -------------------------------------------------------------------- face
EXPR = {  # mouth shape keys, brow (tilt deg, lift), eyes (open 0..1)
    "neutral": dict(smile=0.35, brow=(0, 0.0), eyes=1.0),
    "happy": dict(smile=1.0, brow=(6, 0.01), eyes=1.0),
    "joy": dict(smile=1.0, open=0.55, brow=(10, 0.025), eyes=0.9),
    "worried": dict(frown=0.7, open=0.2, brow=(-22, 0.02), eyes=1.05),
    "surprised": dict(oo=0.8, brow=(0, 0.04), eyes=1.12),
    "think": dict(smile=0.1, brow=(10, 0.012), eyes=0.9),
    "talk": dict(smile=0.5, open=0.45, brow=(4, 0.008), eyes=1.0),
    "focus": dict(smile=0.15, brow=(-12, -0.005), eyes=0.92),
}


def face(arm, expr: str, frame: int, look=(0.0, 0.0)):
    """Key an expression + gaze. look=(x,z) in -1..1."""
    nm = arm["mb_character"]
    e = EXPR[expr]
    mouth = bpy.data.objects[f"{nm}_mouth"]
    for kn in ("smile", "frown", "open", "wide", "oo"):
        kb = mouth.data.shape_keys.key_blocks[kn]
        kb.value = e.get(kn, 0.0)
        kb.keyframe_insert("value", frame=frame)
    tilt, lift = e["brow"]
    for s, sx in (("L", 1), ("R", -1)):
        b = arm.pose.bones[f"brow.{s}"]
        b.rotation_mode = 'QUATERNION'
        R = _rest_q(arm, f"brow.{s}")
        Q = Euler((0, math.radians(sx * -tilt), 0), 'XYZ').to_quaternion()
        b.rotation_quaternion = R.inverted() @ Q @ R
        b.keyframe_insert("rotation_quaternion", frame=frame)
        b.location = R.inverted() @ Vector((0, 0, lift))
        b.keyframe_insert("location", frame=frame)
        eye = arm.pose.bones[f"eye.{s}"]
        eye.scale = (1, 1, max(0.05, e["eyes"]))
        eye.keyframe_insert("scale", frame=frame)
        pu = arm.pose.bones[f"pupil.{s}"]
        pu.rotation_mode = 'QUATERNION'
        Rp = _rest_q(arm, f"pupil.{s}")
        Qp = Euler((math.radians(-look[1] * 18), 0, math.radians(look[0] * 18)), 'XYZ').to_quaternion()
        pu.rotation_quaternion = Rp.inverted() @ Qp @ Rp
        pu.keyframe_insert("rotation_quaternion", frame=frame)


def blink(arm, frame: int, base_open=1.0):
    for s in ("L", "R"):
        eye = arm.pose.bones[f"eye.{s}"]
        for f, v in ((frame - 2, base_open), (frame, 0.08), (frame + 2, base_open)):
            eye.scale = (1, 1, v)
            eye.keyframe_insert("scale", frame=f)


def talk(arm, start: int, end: int, rate: float = 5.0, amp: float = 0.55):
    """Narration-agnostic speech flap (open/close) between frames; NOT phoneme lip-sync."""
    nm = arm["mb_character"]
    kb = bpy.data.objects[f"{nm}_mouth"].data.shape_keys.key_blocks["open"]
    f = start
    i = 0
    while f < end:
        kb.value = amp * (0.35 + 0.65 * (((i * 7) % 5) / 4))
        kb.keyframe_insert("value", frame=f)
        f += 30 / rate / 2
        kb.value = 0.05
        kb.keyframe_insert("value", frame=round(f))
        f += 30 / rate / 2
        i += 1
    kb.value = 0.0
    kb.keyframe_insert("value", frame=end)


# -------------------------------------------------------------------- reach (analytic 2-bone IK)
def _arm_geom(arm, s):
    b = arm.data.bones
    sh = b[f"upperarm.{s}"].head_local.copy()
    el = b[f"forearm.{s}"].head_local.copy()
    wr = b[f"hand.{s}"].head_local.copy()
    return sh, (sh - el).length, (el - wr).length


def reach(arm, side: str, target, frame: float, pole=(0.0, 0.3, -1.0), hand_off=0.0):
    """Key upperarm+forearm of `side` ('L'/'R') so the wrist reaches `target` (character-local coords,
    i.e. relative to the armature origin, torso un-posed). Clamps to arm length.
    Returns overreach (units beyond full arm extension; <=0 means the hand really arrives at `target`)."""
    sh, l1, l2 = _arm_geom(arm, side)
    t = Vector(target) - sh
    raw = t.length
    d = min(max(raw, abs(l1 - l2) + 1e-3), l1 + l2 - 1e-3)
    tdir = t.normalized()
    # angle at shoulder between upper arm and target dir
    a = math.acos(max(-1, min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d))))
    pole_v = Vector(pole)
    pole_v = (pole_v - tdir * pole_v.dot(tdir)).normalized()
    d1 = (tdir * math.cos(a) + pole_v * math.sin(a)).normalized()
    elbow = d1 * l1
    wrist = tdir * d
    d2 = (wrist - elbow).normalized()
    down = Vector((0, 0, -1))
    Q1 = down.rotation_difference(d1)
    e = Q1.inverted() @ d2
    Q2 = down.rotation_difference(e)
    for b, Q in ((f"upperarm.{side}", Q1), (f"forearm.{side}", Q2)):
        pb = arm.pose.bones[b]
        pb.rotation_mode = 'QUATERNION'
        R = _rest_q(arm, b)
        pb.rotation_quaternion = R.inverted() @ Q @ R
        pb.keyframe_insert("rotation_quaternion", frame=frame)
    return raw - (l1 + l2)      # >0 => target is out of reach by that many units (hand stops short)


def look_at(arm, target, frame, amount=1.0):
    """Turn head toward a point (character-local) — yaw/pitch only."""
    hd = arm.data.bones["head"].head_local
    v = Vector(target) - hd
    yaw = math.degrees(math.atan2(-v.x, -v.y))          # facing -Y
    pitch = math.degrees(math.atan2(v.z, math.hypot(v.x, v.y)))
    pb = arm.pose.bones["head"]
    pb.rotation_mode = 'QUATERNION'
    R = _rest_q(arm, "head")
    Q = Euler((math.radians(-pitch * 0.6 * amount), 0, math.radians(max(-55, min(55, yaw)) * amount)), 'XYZ').to_quaternion()
    pb.rotation_quaternion = R.inverted() @ Q @ R
    pb.keyframe_insert("rotation_quaternion", frame=frame)
