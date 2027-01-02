"""cutout.py wSCENE.blend out.png Bob|Luna frame [azimuth deg] : one person on a transparent background, for the drawn explainer. Names A_*.png / C_*.png in epNNN/cut are used by diagram.js instead of the shared walkers"""
import bpy,sys,math; from mathutils import Vector
b,o,who,f=sys.argv[1:5]; az=math.radians(float(sys.argv[5]) if len(sys.argv)>5 else -90); bpy.ops.wm.open_mainfile(filepath=b); s=bpy.context.scene; s.frame_set(int(f)); r=s.render; r.film_transparent=True; r.use_motion_blur=False
for q in bpy.data.objects:
    if q.type in('MESH','CURVES','CURVE') and (not q.name.startswith(who+'.') ): q.hide_render=True
dg=bpy.context.evaluated_depsgraph_get(); P=[]
for q in bpy.data.objects:
    if q.type=='MESH' and q.name.startswith(who+'.') and not q.hide_render: e=q.evaluated_get(dg); P+=[e.matrix_world@v.co for v in list(e.data.vertices)[::7]]
lo=Vector([min(p[i] for p in P) for i in range(3)]); hi=Vector([max(p[i] for p in P) for i in range(3)]); at=(lo+hi)/2; h=(hi-lo).length*1.02; c=s.camera; c.animation_data_clear(); c.data.animation_data_clear(); c.data.dof.use_dof=False; c.data.lens=85; d=h*85/36*1.0; c.rotation_mode='QUATERNION'
c.location=at+Vector((d*math.cos(az),d*math.sin(az),.25)); c.rotation_quaternion=(at-c.location).to_track_quat('-Z','Y'); r.resolution_x=r.resolution_y=900; r.resolution_percentage=100; s.cycles.samples=24; r.threads_mode='FIXED'; r.threads=2; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.filepath=o+'.t.png'; bpy.ops.render.render(write_still=True)
from PIL import Image; import os; i=Image.open(o+'.t.png'); i.crop(i.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox()).save(o); os.remove(o+'.t.png'); print('CUT',o,Image.open(o).size)
