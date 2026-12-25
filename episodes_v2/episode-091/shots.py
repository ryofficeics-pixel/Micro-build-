def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep091/wT.blend',N=320,lock=(1,320))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-15.4,4.2),(.55,0,2.55),30,(0,-.6,2.6),2.8)),
 W=dict(k,cam=lambda f,u:((1.8,-13.4,3.8),(.70,0,2.50),31,(.4,-.6,2.5),2.6)),
 X=dict(k,cam=lambda f,u:((-1.6,-7.4,4.4),(-.20,0,3.55),36,(0,-.2,3.6),2.4)),
 C=dict(k,cam=lambda f,u:((2.4,-10.4,3.0),(1.25,-.2,2.35),33,(1.2,-.4,2.4),2.4)))
