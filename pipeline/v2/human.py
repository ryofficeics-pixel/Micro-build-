import bpy,sys,math,json
from mathutils import Vector
bpy.ops.wm.read_homefile(use_empty=True)
import addon_utils
try: bpy.ops.extensions.repo_refresh_all()
except Exception as e: print('refresh',e)
m=addon_utils.enable('bl_ext.user_default.mpfb')
if not m:
    bpy.ops.extensions.package_install_files(filepath=__import__('os').environ['MB_V2_WORK']+'/dl/mpfb.zip',repo='user_default',enable_on_install=True)
from bl_ext.user_default.mpfb.services.humanservice import HumanService as H
from bl_ext.user_default.mpfb.services.targetservice import TargetService as T
S=__import__('os').environ['MB_V2_WORK']+'/'
SPEC={
 'Luna':dict(ph=dict(gender=0.0,age=0.5,muscle=0.5,weight=0.48,proportions=0.75,height=0.5,cupsize=0.4,firmness=0.6,race=dict(asian=0.12,caucasian=0.83,african=0.05)),
   targets=[('head-oval',.6),('l-eye-scale-incr',.45),('r-eye-scale-incr',.45),('nose-scale-horiz-decr',.3),('nose-scale-vert-decr',.2),('mouth-angles-up',.25)],
   skin='young_caucasian_female.mhmat',eyes='brown',hair='ponytail01.mhclo',brow='eyebrow010.mhclo',lash='eyelashes01.mhclo',
   clothes=['elvs_crude_t-shirt_male.mhclo','mindfront_male_trousers_1.mhclo','maciekg_leather_boots.mhclo']),
 'Bob':dict(ph=dict(gender=1.0,age=0.55,muscle=0.55,weight=0.78,proportions=0.55,height=0.4,cupsize=0.5,firmness=0.5,race=dict(asian=0.05,caucasian=0.85,african=0.1)),
   targets=[('head-round',.7),('head-fat-incr',.4),('l-cheek-volume-incr',.5),('r-cheek-volume-incr',.5),('l-eye-scale-incr',.3),('r-eye-scale-incr',.3),('nose-scale-horiz-incr',.3),('mouth-angles-up',.3)],
   skin='young_caucasian_male.mhmat',eyes='green',hair='short02.mhclo',brow='eyebrow006.mhclo',lash='eyelashes02.mhclo',
   clothes=['elvs_crude_t-shirt_male.mhclo','mindfront_male_trousers_1.mhclo','maciekg_leather_boots.mhclo']),
}
def make(name):
    s=SPEC[name]; hi=H._create_default_human_info_dict()
    hi.update(name=name,phenotype=s['ph'],rig='game_engine',eyes='high-poly.mhclo',eyebrows=s['brow'],eyelashes=s['lash'],teeth='teeth_base.mhclo',tongue='tongue01.mhclo',hair=s['hair'],
      targets=[dict(target=t,value=v) for t,v in s['targets']],clothes=s['clothes'],skin_mhmat=s['skin'],skin_material_type='ENHANCED_SSS',alternative_materials={},color_adjustments={})
    ds=H.get_default_deserialization_settings()
    before=set(bpy.data.objects)
    b=H.deserialize_from_dict(hi,ds)
    new=[o for o in bpy.data.objects if o not in before]
    for o in new: o['mb_status']='PROTOTYPE-NOT-APPROVED'
    return b,new
if __name__=='__main__':
    n=sys.argv[-1]
    for o in list(bpy.data.objects): bpy.data.objects.remove(o) 
    b,new=make(n)
    from bl_ext.user_default.mpfb.services.faceservice import FaceService as F
    F.load_targets(b,load_microsoft_visemes=False,load_arkit_faceunits=True); F.interpolate_targets(b)
    for o in new: print(o.name,o.type,len(o.data.vertices) if o.type=='MESH' else '',[round(x,2) for x in o.dimensions],[m.type for m in o.modifiers],[m.name for m in o.data.materials] if o.type=='MESH' else '')
    print([k.name for k in b.data.shape_keys.key_blocks][-12:])
    bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=S+f'v2/{n}_raw.blend')
