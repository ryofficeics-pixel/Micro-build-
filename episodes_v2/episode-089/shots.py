def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep089/wT.blend',N=300,lock=(1,300))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.3,-15.2,4.0),(.0,0,2.30),30,(0,-.6,2.4),2.8)),
 W=dict(k,cam=lambda f,u:((1.6,-11.6,3.9),(.65,0,2.40),32,(.6,-.5,2.5),2.6)),
 X=dict(k,cam=lambda f,u:((1.2,-6.6,3.6),(1.05,0,2.72),36,(1,-.2,2.7),2.4)),
 C=dict(k,cam=lambda f,u:((-1.9,-8.4,3.5),(-1.0,-.2,2.55),35,(-1,-.3,2.6),2.4)))
