def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep099/wT.blend',N=300,lock=(1,300))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-17.0,4.8),(.0,0,2.75),30,(0,-.8,2.8),2.8)),
 W=dict(k,cam=lambda f,u:((-2.2,-14.8,4.4),(-.10,0,2.70),31,(0,-.8,2.7),2.6)),
 X=dict(k,cam=lambda f,u:((2.6,-8.4,4.4),(1.30,0,3.00),36,(1.38,-.6,3.1),2.4)),
 C=dict(k,cam=lambda f,u:((.9,-12.6,2.9),(.20,-.1,2.75),32,(.2,-.8,2.8),2.4)))
