"""post.py scene : photographs what the pinhole sees, one picture per frame, and puts the pictures on the screen"""
import bpy,sys,os,math; from mathutils import Vector; sys.path[:0]=['episodes_v2/episode-042','pipeline/v4']; import stage as T
sc=sys.argv[-1]; W=os.environ['MB_V2_WORK']+'/v4/ep042/'; b=f'{W}w{sc}.blend'; bpy.ops.wm.open_mainfile(filepath=b); s=bpy.context.scene; r=s.render; keep=(s.camera,r.resolution_x,r.resolution_y,r.resolution_percentage,s.cycles.samples,r.image_settings.file_format,r.filepath)
c=bpy.data.cameras.new('pin'); co=bpy.data.objects.new('pin',c); s.collection.objects.link(co); co.location=Vector(T.HO+T.A*.03); co.rotation_mode='QUATERNION'; co.rotation_quaternion=Vector(T.A).to_track_quat('-Z','Y'); c.sensor_width=2*T.FOV*50; c.lens=50; c.clip_start=.01; c.dof.use_dof=False
hid=[o for o in bpy.data.objects if o.name.startswith(('foil','front','ray','paper','fr','rod')) and not o.hide_render]
for o in hid: o.hide_render=True
s.camera=co; r.resolution_x=r.resolution_y=300; r.resolution_percentage=100; s.cycles.samples=6; r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_mode='RGB'; r.threads_mode='FIXED'; r.threads=2; d=f'{W}pin_{sc}/'; os.makedirs(d,exist_ok=True); n=T.SHOTS[sc]['N']
for f in range(1,n+1):
    p=f'{d}{f:04d}.exr'
    if not os.path.exists(p) or os.path.getsize(p)<2000: s.frame_set(f); r.filepath=p; bpy.ops.render.render(write_still=True)
for o in hid: o.hide_render=False
s.camera,r.resolution_x,r.resolution_y,r.resolution_percentage,s.cycles.samples,r.image_settings.file_format,r.filepath=keep; bpy.data.objects.remove(co)
im=bpy.data.images.load(f'{d}0001.exr'); im.source='SEQUENCE'; t=bpy.data.materials['screen'].node_tree.nodes['pin']; t.image=im; u=t.image_user; u.frame_duration=n; u.frame_start=1; u.frame_offset=0; u.use_auto_refresh=True; bpy.ops.wm.save_mainfile(); print('PIN',sc,n)
