def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=dict(tweak=soft,blend='v4/ep054/wT.blend',N=250,lock_objs=('open*','shut*'),lock=(1,250))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.6,-15.6,3.6),(0,0,3.45),30,(0,-.3,3.),2.8)),
 W=dict(k,cam=lambda f,u:((-1.2,-6.6,.9),(.75,.3,3.9),34,(.9,.2,3.6),2.6)),
 X=dict(k,cam=lambda f,u:((3.2,-8.6,3.4),(1.1,.1,1.9),32,(1.3,-.2,1.7),2.6)),
 C=dict(k,cam=lambda f,u:((-3.6,-8.0,3.2),(-1.45,.1,1.85),32,(-1.7,-.3,1.7),2.6)))
