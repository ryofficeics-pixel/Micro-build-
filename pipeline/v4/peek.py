"""peek.py episode_dir TAKE frames out.png [az] : quick clay strip of a take (dressed in rest-shape clothes, no simulation) to judge a pose before cloth and scenes"""
import os,sys,runpy; W=os.environ['MB_V2_WORK']+'/'; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(os.path.dirname(H),d) for d in('v3','v2')]
from mv import *; from motion import apply; import subprocess
epd,take,frames,out=sys.argv[1:5]; az=math.radians(float(sys.argv[5]) if len(sys.argv)>5 else -90); D=np.load(W+f'v4/ep{epd.rstrip("/")[-3:]}/perf_{take}.npz',allow_pickle=True); PRE=int(D['PRE']); ST=runpy.run_path(epd+'/stage.py'); bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
take=take.split('.')[0]      # 'Q.oldneck' shows a saved copy
for nm in ST['TAKES'][take]['cast']:
    with bpy.data.libraries.load(V+f'{nm}.d.blend') as (a,b): b.objects=[n for n in a.objects if n==nm or n.startswith(nm+'.')]
    for o in b.objects:
        s.collection.objects.link(o)
        for m in o.modifiers:
            if m.type in('PARTICLE_SYSTEM','CLOTH','COLLISION'): m.show_render=False
    apply(bpy.data.objects[nm],[{n:M for n,M in zip(D[nm+'_names'],F)} for F in D[nm+'_pose'].astype(float)],1-PRE)
if 'peek' in ST: ST['peek'](bpy,D,take)
bpy.ops.mesh.primitive_plane_add(size=40); w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1)
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); s.collection.objects.link(co); s.camera=co; at=Vector(ST.get('PEEK',(0,0,1.1))) if 'PEEKAT' not in os.environ else Vector(eval(os.environ['PEEKAT'])[:3]); d=float(ST.get('PEEKD',7)) if 'PEEKAT' not in os.environ else eval(os.environ['PEEKAT'])[3]; co.location=at+Vector((d*math.cos(az),d*math.sin(az),1.2 if 'PEEKAT' not in os.environ else .05)); co.rotation_euler=(at-co.location).to_track_quat('-Z','Y').to_euler(); c.lens=50
s.render.engine='CYCLES'; s.cycles.samples=6; s.cycles.max_bounces=2; s.render.resolution_x,s.render.resolution_y=520,420; s.render.threads_mode='FIXED'; s.render.threads=1; fs=[]
for f in eval(frames): s.frame_set(f); p=out[:-4]+f'_{f}.png'; s.render.filepath=p; bpy.ops.render.render(write_still=True); fs.append(p)
if len(fs)==1: os.replace(fs[0],out); sys.exit()
subprocess.run(['ffmpeg','-v','error','-y',*sum([['-i',p] for p in fs],[]),'-filter_complex',f'xstack=inputs={len(fs)}:layout='+'|'.join(f'{(i%3)*520}_{i//3*420}' for i in range(len(fs)))+':fill=white',out]); [os.remove(p) for p in fs]
