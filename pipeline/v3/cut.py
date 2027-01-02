import os,sys; W=os.environ['MB_V2_WORK']+'/'; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(os.path.dirname(H),'v2')]
# transparent side-view cut-outs of the real characters for the explainer
import bpy,sys,math; from mathutils import Vector
S=W+'v3/'; shot,a,b,st=sys.argv[-4],*map(int,sys.argv[-3:])
bpy.ops.wm.open_mainfile(filepath=S+f'shot{shot}.blend'); s=bpy.context.scene; who=['Bob'] if shot=='A' else ['Bob','Luna']
for o in bpy.data.objects:
    if o.type in('MESH','CURVES') and o.name.split('.')[0] not in who: o.hide_render=True
s.render.film_transparent=True; s.render.use_motion_blur=False; c=s.camera; c.animation_data_clear(); c.data.animation_data_clear(); c.data.type='ORTHO'; c.data.dof.use_dof=False; w,h=(520,600) if shot=='A' else (700,600); c.data.ortho_scale=2.35*max(w,h)/600; s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage=w,h,100; s.render.threads_mode='FIXED'; s.render.threads=1; s.cycles.samples=16; c.rotation_mode='XYZ'; c.rotation_euler=(math.radians(90),0,0)
for f in range(a,b,st):
    s.frame_set(f); P=[bpy.data.objects[n] for n in who]; x=sum((o.matrix_world@o.pose.bones['pelvis'].head).x for o in P)/len(P)
    z=min((o.matrix_world@o.pose.bones[k].head).z for o in P for k in('ball_l','ball_r')) if shot=='A' else .06
    c.location=(x,-12,z-.06+1.05); s.render.filepath=S+f'cut/{shot}_{f:03d}.png'; bpy.ops.render.render(write_still=True)
