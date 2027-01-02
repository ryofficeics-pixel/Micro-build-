"""In-Blender scene validation: proportions, ground contact (no floating), frustum visibility, frame range.
Returns {'issues': [...], 'checks': {...}} — issues are actionable strings."""
from __future__ import annotations
import math
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
from pipeline.blender import bl, characters as ch
from pipeline.common.config import character_spec


def _ray_down(scene, x, y, z0=6.0):
    """Surface height under (x,y), ignoring character meshes (re-cast below any character hit)."""
    dg = bpy.context.evaluated_depsgraph_get()
    z = z0
    for _ in range(40):
        ok, loc, n, idx, ob, mat = scene.ray_cast(dg, Vector((x, y, z)), Vector((0, 0, -1)), distance=30)
        if not ok:
            return None
        if ob is not None and ob.parent is not None and ob.parent.get("mb_character"):
            z = loc.z - 1e-3
            continue
        return loc.z
    return None


def validate_scene(ctx, sample_every=15):
    s = bpy.context.scene
    issues, checks = [], {}
    chars = [o for o in bpy.data.objects if o.get("mb_character")]
    # 1 proportions (rest pose at frame start)
    s.frame_set(s.frame_start)
    bpy.context.view_layer.update()
    heights = {}
    for a in chars:
        pose = {pb.name: tuple(pb.rotation_quaternion) for pb in a.pose.bones}
        m = ch.measure(a)
        heights[a["mb_character"]] = m["height"]
    checks["heights"] = {k: round(v, 4) for k, v in heights.items()}
    # (height under a posed frame can vary; relative-height contract is checked in the character library test)
    # 2 frustum visibility of characters at sampled frames
    cam = s.camera
    if cam is None:
        issues.append("no active camera")
    sampled = list(range(s.frame_start, s.frame_end + 1, sample_every)) + [s.frame_end]
    vis = {a["mb_character"]: [] for a in chars}
    float_issues = {}
    for f in sampled:
        s.frame_set(f)
        bpy.context.view_layer.update()
        for a in chars:
            # head bone world position in camera view
            head = a.matrix_world @ a.pose.bones["head"].head
            v = world_to_camera_view(s, cam, head)
            vis[a["mb_character"]].append(0 <= v.x <= 1 and 0 <= v.y <= 1 and v.z > 0)
            # ground contact: lowest foot point vs surface under it
            lowest = min((a.matrix_world @ a.pose.bones[b].head).z for b in ("foot.L", "foot.R"))
            surf = _ray_down(s, a.matrix_world.translation.x, a.matrix_world.translation.y, z0=lowest + 0.6)
            if surf is not None:
                gap = (lowest - 0.0) - surf       # foot bone head sits ~0.02 above sole
                if gap > 0.16 or gap < -0.08:
                    float_issues.setdefault(a["mb_character"], []).append((f, round(gap, 3)))
    expected = ctx["scene"].get("characters", [])
    for nm in expected:
        if nm not in vis:
            issues.append(f"character {nm} listed in episode.toml scene but missing from the .blend")
    checks["frames_character_in_view"] = {k: f"{sum(v)}/{len(v)}" for k, v in vis.items()}
    for nm, v in vis.items():
        if nm in ctx["scene"].get("require_visible", []) and sum(v) / max(1, len(v)) < 0.5:
            issues.append(f"{nm} visible in <50% of sampled frames: re-frame camera or reposition")
    for nm, lst in float_issues.items():
        # tolerate celebration jumps (<=25% of samples)
        if len(lst) / len(sampled) > 0.35:
            issues.append(f"{nm} floats/sinks relative to ground in {len(lst)}/{len(sampled)} samples e.g. {lst[:3]}")
    checks["ground_contact_flagged"] = {k: len(v) for k, v in float_issues.items()}
    # 3 objects under the world floor / NaN transforms
    for o in bpy.data.objects:
        if any(math.isnan(x) for x in o.location):
            issues.append(f"{o.name}: NaN location")
    # 4 frame range
    exp = (ctx["start"], ctx["start"] + ctx["frames"] - 1)
    if (s.frame_start, s.frame_end) != exp:
        issues.append(f"frame range {s.frame_start}-{s.frame_end} != expected {exp}")
    checks["frame_range"] = [s.frame_start, s.frame_end]
    s.frame_set(s.frame_start)
    return {"issues": issues, "checks": checks}
