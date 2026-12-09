"""Dev helper: render a few frames from a scene .blend at preview quality.
usage: python scripts/render_stills.py <scene.blend> <outdir> frame [frame ...]"""
import sys, bpy
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pipeline.blender import stage
blend, outdir, frames = sys.argv[1], Path(sys.argv[2]), [int(x) for x in sys.argv[3:]]
bpy.ops.wm.open_mainfile(filepath=blend)
s = stage.configure_render("preview", bpy.context.scene.frame_start, bpy.context.scene.frame_end)
s.render.resolution_x, s.render.resolution_y = 360, 640
outdir.mkdir(parents=True, exist_ok=True)
for f in frames:
    s.frame_set(f); s.render.filepath = str(outdir / f"f{f:04d}.png")
    bpy.ops.render.render(write_still=True)
