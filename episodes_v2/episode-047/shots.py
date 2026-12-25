def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=dict(tweak=soft,blend='v4/ep047/wT.blend',N=240,lock_objs=('sand','plate'),lock=(1,240))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-9.4,6.6),(0,-.05,1.15),31,(0,-.3,1.3),2.8)),
 W=dict(k,cam=lambda f,u:((.6,-9.6,6.0),(0,-.05,1.15),31,(0,-.3,1.3),2.8)),
 X=dict(k,cam=lambda f,u:((0,-2.6,9.6),(0,-.05,1.3),40,(0,-.1,1.3),2.8)),
 C=dict(k,cam=lambda f,u:((-1.0,-4.6,2.7),(0,-.3,1.25),36,(-.1,-.7,1.3),2.0)))
