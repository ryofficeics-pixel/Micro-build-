"""v3 base humans: ordinary adult proportions. h3.py Name outfit out.blend"""
import os,sys; W=os.environ['MB_V2_WORK']+'/'; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(os.path.dirname(H),'v2')]
import sys,bpy; 
A=sys.argv; name,fit,out=A[1:4]; sys.argv=[A[0],name]
import addon_utils; bpy.ops.wm.read_homefile(use_empty=True); addon_utils.enable('bl_ext.user_default.mpfb',default_set=True)
from human import SPEC,make
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
SPEC['Luna'].update(ph=dict(gender=0.0,age=float(__import__('os').environ.get('AGE','.55')),muscle=0.58,proportions=float(__import__('os').environ.get('PR','.62')),height=0.5,cupsize=float(__import__('os').environ.get('CUP','.66')),firmness=0.62,weight=float(__import__('os').environ.get('WT','.54')),race=dict(asian=0.12,caucasian=0.83,african=0.05)),
  targets=[('head-oval',.6),('l-eye-scale-incr',.45),('r-eye-scale-incr',.45),('nose-scale-horiz-decr',.3),('nose-scale-vert-decr',.2),('mouth-angles-up',.25)]+[(n,float(v)) for n,v in (q.split('=') for q in __import__('os').environ.get('TG','measure-underbust-circ-incr=.4,measure-waist-circ-incr=.15').split(',') if q)])
SPEC['Bob'].update(ph=dict(gender=1.0,age=0.6,muscle=0.68,weight=0.68,proportions=0.6,height=0.42,cupsize=0.5,firmness=0.5,race=dict(asian=0.05,caucasian=0.85,african=0.1)),
  targets=[('head-round',.55),('head-fat-incr',.25),('l-cheek-volume-incr',.3),('r-cheek-volume-incr',.3),('nose-scale-horiz-incr',.3),('mouth-angles-up',.2)])
SPEC['Bob']['brow']='eyebrow012.mhclo'
F=dict(a=['toigo_basic_tucked_t-shirt','cortu_cargo_pants','mindfront_shoes_biker_boots_'+('male' if name=='Bob' else 'female')],b=['namuhekam_male_polo_shirt','mindfront_male_trousers_2','madmanny_tight_leather_boots'],c=['elvs_male_logo_tshirt1','elvs_jeans_straight_leg','maciekg_leather_boots'],d=['male_worksuit01','maciekg_leather_boots'])
import os,glob; DD='/root/.config/blender/5.3/extensions/.user/user_default/mpfb/data/clothes/'
SPEC[name]['clothes']=[os.path.basename(glob.glob(DD+c+'/*.mhclo')[0]) for c in F[fit]]
b,new=make(name)
if fit in'ab':
    from bl_ext.user_default.mpfb.services.faceservice import FaceService as FS
    FS.load_targets(b,load_microsoft_visemes=False,load_arkit_faceunits=True); FS.interpolate_targets(b)
arm=bpy.data.objects[name]; J=lambda n:arm.matrix_world@arm.data.bones[n].head_local
import numpy as np; bpy.context.view_layer.update(); ev=b.evaluated_get(bpy.context.evaluated_depsgraph_get()); z=np.array([(ev.matrix_world@v.co)[:] for v in ev.data.vertices]); H=z[:,2].max()-z[:,2].min(); f=J('foot_l'); 
hd=z[(z[:,2]>J('head').z)]; chin=z[(z[:,1]<np.percentile(hd[:,1],20))&(z[:,2]>J('neck_01').z)][:,2].min(); print('PROP',name,'height %.2f heads %.2f leg/H %.3f shoulder/H %.3f'%(H,H/(z[:,2].max()-J('head').z+.02),(J('thigh_l').z-z[:,2].min())/H,2*abs(J('upperarm_l').x)/H))
for o in new:
    if o.type=='MESH': print('  ',o.name,len(o.data.vertices),[m.type for m in o.modifiers])
from gear import studio
s=bpy.context.scene
if not os.environ.get('NOPREV'): studio([((1.3,-3.3,1.25),(0,0,.86),50)],f't_{name}_{fit}',res=(400,760),spp=24)
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(out))
