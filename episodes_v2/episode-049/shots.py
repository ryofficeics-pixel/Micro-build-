def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=dict(tweak=soft,blend='v4/ep049/wT.blend',N=210,lock_objs=('spring','ball','thread','jaw*'),lock=(1,210))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.25,-12.30,4.20),(0.10,0.00,3.75),29,(0,-.2,3.),2.8)),
 W=dict(k,cam=lambda f,u:((1.4,-12.4,3.0),(.35,0,2.55),30,(.2,-.3,2.),2.6)),
 X=dict(k,cam=lambda f,u:((-.2,-9.0,1.9),(.10,-.1,1.55),31,(.2,-.4,1.2),2.4)),
 C=dict(k,cam=lambda f,u:((-2.0,-10.2,6.6),(.05,0,4.9),31,(-.3,0,6.),2.6)))
