def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep126/wT.blend',N=310,lock=(1,310))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.3,-11.2,6.6),(.05,-.5,1.20),31,(0,-.9,1.3),2.8)),
 W=dict(k,cam=lambda f,u:((1.9,-11.0,6.2),(.05,-.5,1.20),32,(0,-.9,1.3),2.6)),
 X=dict(k,cam=lambda f,u:((-.4,-9.0,5.4),(.05,0,1.25),33,(0,-.4,1.3),2.4)),
 C=dict(k,cam=lambda f,u:((1.9,-6.9,4.7),(1.05,0,.65),34,(1.2,-.4,.7),2.4)))
