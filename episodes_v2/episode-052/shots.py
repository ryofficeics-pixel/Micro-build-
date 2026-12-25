def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=dict(tweak=soft,blend='v4/ep052/wT.blend',N=300,lock_objs=('strip','dryerlamp'),lock=(1,300))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((4.2,-14.4,5.6),(-.25,0,2.95),30,(.4,-.4,2.9),2.8)),
 W=dict(k,cam=lambda f,u:((5.6,-7.0,5.6),(.55,-.1,2.75),32,(.6,-.2,2.9),2.6)),
 X=dict(k,cam=lambda f,u:((1.5,-8.8,4.5),(.85,0,3.2),31,(.5,-.5,3.2),2.6)),
 C=dict(k,cam=lambda f,u:((-1.6,-7.4,1.6),(1.25,0,2.05),34,(1.3,-1.,1.9),2.6)))
