"""post.py scene : the flashlight at full power would bleach Bob when it stands next to him. A weaker copy lights only him, always equally bright (LIT x distance squared); the original lights everything else (he still casts its shadow)"""
import bpy,sys,os,math; LIT=81.; sc=sys.argv[-1]; bpy.ops.wm.open_mainfile(filepath=f"{os.environ['MB_V2_WORK']}/v4/ep043/w{sc}.blend"); s=bpy.context.scene
bob=[o for o in bpy.data.objects if o.name.startswith('Bob') and o.type in('MESH','CURVES','CURVE')]; assert bob
L=bpy.data.objects['torchspot']; M=L.copy(); M.data=L.data.copy(); M.name='torchspotBob'; L.users_collection[0].objects.link(M)
for o,mode in((L,'EXCLUDE'),(M,'INCLUDE')):
    c=bpy.data.collections.new('recv'+o.name)
    for b in bob: c.objects.link(b)
    o.light_linking.receiver_collection=c
    for q in c.collection_objects: q.light_linking.link_state=mode
d=M.data; a=d.animation_data.action; M.data.animation_data.action=a.copy(); a=M.data.animation_data.action
curves=lambda a:[f for l in a.layers for st in l.strips for b in st.channelbags for f in b.fcurves] if hasattr(a,'layers') else list(a.fcurves)
cv=curves(a); assert any(f.data_path=='energy' for f in cv); lc=sorted((f for f in curves(L.animation_data.action) if f.data_path=='location'),key=lambda f:f.array_index); assert len(lc)==3
for f in cv:
    if f.data_path=='energy':
        for k in f.keyframe_points: k.co.y=LIT*(math.dist([c.evaluate(k.co.x) for c in lc],(0,0,1.1)))**2
        f.update(); print('lamp for Bob',[round(f.evaluate(x)) for x in(1,46,80)])
bpy.ops.wm.save_mainfile(); print('PIN',sc,len(bob),'parts of Bob',sorted({o.name for o in bob})[:30])
