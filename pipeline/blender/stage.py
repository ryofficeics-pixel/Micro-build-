"""Lighting, world, camera & render setup (bpy). Presets are reusable across episodes."""
from __future__ import annotations
import math, sys
from pathlib import Path
import bpy
from mathutils import Vector, Euler

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from pipeline.blender import bl
from pipeline.common.config import pipeline_config, mode_config


def world_sky(kind="day"):
    w = bpy.data.worlds.new("sky")
    bpy.context.scene.world = w
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    sky = nt.nodes.new("ShaderNodeTexSky")
    sky.sky_type = 'MULTIPLE_SCATTERING'
    if kind == "golden":
        sky.sun_elevation = math.radians(4); sky.sun_rotation = math.radians(20); bg.inputs[1].default_value = 0.55
    else:
        sky.sun_elevation = math.radians(48); sky.sun_rotation = math.radians(210); bg.inputs[1].default_value = 0.45
    sky.air_density = 1.0
    sky.sun_disc = False                 # key light comes from the explicit sun lamp (no double sun)
    nt.links.new(sky.outputs[0], bg.inputs[0])
    nt.links.new(bg.outputs[0], out.inputs[0])
    return sky


def lights(kind="day"):
    """Key (sun) + soft fill, warm key / cool fill. Returns sun object."""
    col, en, el = ((1.0, 0.66, 0.36), 6.5, 12) if kind == "golden" else ((1.0, 0.95, 0.85), 3.2, 48)
    bpy.ops.object.light_add(type='SUN')
    sun = bpy.context.object
    sun.name = f"key_sun_{kind}"
    sun.data.energy = en
    sun.data.color = col
    sun.data.angle = math.radians(3.5)           # soft shadows
    az = 200 if kind == "golden" else 205
    # light direction opposite to the sky sun azimuth convention is not critical; chosen for readable faces
    sun.rotation_euler = (math.radians(90 - el), 0, math.radians(az - 180 + 40))
    return sun


def camera(name="cam", lens=32.0, loc=(0, -8, 2), target=(0, 0, 1), fstop=None, focus=None):
    cam = bpy.data.cameras.new(name)
    cam.lens = lens
    cam.sensor_fit = 'HORIZONTAL'
    cam.sensor_width = 36
    ob = bpy.data.objects.new(name, cam)
    bpy.context.scene.collection.objects.link(ob)
    ob.location = loc
    tgt = bpy.data.objects.new(f"{name}_target", None)
    tgt.empty_display_type = 'PLAIN_AXES'
    tgt.empty_display_size = 0.1
    bpy.context.scene.collection.objects.link(tgt)
    tgt.location = target
    c = ob.constraints.new('TRACK_TO')
    c.target = tgt
    c.track_axis = 'TRACK_NEGATIVE_Z'
    c.up_axis = 'UP_Y'
    if fstop:
        cam.dof.use_dof = True
        cam.dof.focus_object = tgt
        cam.dof.aperture_fstop = fstop
    bpy.context.scene.camera = ob
    return ob, tgt


def ease(t, kind="inout"):
    t = max(0.0, min(1.0, t))
    if kind == "in":
        return t * t
    if kind == "out":
        return 1 - (1 - t) ** 2
    if kind == "linear":
        return t
    return t * t * (3 - 2 * t)


def cam_move(cam, tgt, f0, f1, loc0, loc1, tgt0, tgt1, lens0=None, lens1=None, kind="inout", step=5):
    """Smooth motivated camera move (keys every `step` frames with eased parameter). Keeps screen direction."""
    n = max(1, (f1 - f0) // step)
    for i in range(n + 1):
        f = f0 + round(i * (f1 - f0) / n)
        e = ease(i / n, kind)
        cam.location = Vector(loc0).lerp(Vector(loc1), e)
        cam.keyframe_insert("location", frame=f)
        tgt.location = Vector(tgt0).lerp(Vector(tgt1), e)
        tgt.keyframe_insert("location", frame=f)
        if lens0 is not None:
            cam.data.lens = lens0 + (lens1 - lens0) * e
            cam.data.keyframe_insert("lens", frame=f)


def orbit(cam, tgt, f0, f1, center, radius, a0, a1, z0, z1, look_z=1.0, kind="inout", step=5):
    n = max(1, (f1 - f0) // step)
    for i in range(n + 1):
        f = f0 + round(i * (f1 - f0) / n)
        e = ease(i / n, kind)
        a = math.radians(a0 + (a1 - a0) * e)
        cam.location = (center[0] + radius * math.cos(a), center[1] + radius * math.sin(a), z0 + (z1 - z0) * e)
        cam.keyframe_insert("location", frame=f)
        tgt.location = (center[0], center[1], look_z)
        tgt.keyframe_insert("location", frame=f)


def configure_render(mode: str, frame_start: int, frame_end: int):
    out = pipeline_config()["output"]
    m = mode_config(mode)
    s = bpy.context.scene
    s.render.resolution_x = int(out["width"] * m["render_scale"])
    s.render.resolution_y = int(out["height"] * m["render_scale"])
    s.render.resolution_percentage = 100
    s.render.fps = out["fps"]
    s.frame_start, s.frame_end = frame_start, frame_end
    s.render.engine = m["engine"]
    if m["engine"] == "CYCLES":
        c = s.cycles
        c.samples = m["samples"]
        c.use_denoising = m["denoise"]
        c.device = 'CPU'
        c.max_bounces = m["light_bounces"]
        c.diffuse_bounces = min(2, m["light_bounces"])
        c.glossy_bounces = min(2, m["light_bounces"])
        c.transmission_bounces = 2
        c.transparent_max_bounces = 2
        c.sample_clamp_indirect = 3.0
        c.use_adaptive_sampling = True
        c.adaptive_threshold = 0.03
        s.render.threads_mode = 'AUTO'
    s.view_settings.view_transform = 'AgX'
    s.view_settings.look = 'AgX - Medium High Contrast'
    s.view_settings.exposure = -0.3
    s.render.film_transparent = False
    s.render.image_settings.file_format = 'PNG'
    s.render.image_settings.color_mode = 'RGB'
    s.render.image_settings.compression = 15
    s.render.use_motion_blur = False
    return s
