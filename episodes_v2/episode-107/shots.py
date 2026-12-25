def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep107/wT.blend',N=300,lock=(1,300))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-18.0,5.4),(.0,-.2,2.55),30,(0,-.8,2.3),2.8)),
 W=dict(k,cam=lambda f,u:((-1.0,-12.2,3.2),(-.75,-.1,1.95),33,(-1.0,-.7,1.9),2.6)),
 X=dict(k,cam=lambda f,u:((2.2,-7.6,2.9),(1.42,0,1.75),36,(1.42,-.8,1.6),2.4)),
 C=dict(k,cam=lambda f,u:((1.9,-15.4,3.0),(.10,-.2,2.35),32,(.1,-.8,2.2),2.4)))
