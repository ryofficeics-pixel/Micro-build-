def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep114/wT.blend',N=310)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.3,-13.2,4.6),(-.05,-.2,1.25),31,(0,-.7,1.2),2.8)),
 W=dict(k,cam=lambda f,u:((-2.0,-11.4,4.2),(-.75,-.1,1.25),33,(-.9,-.6,1.2),2.6)),
 X=dict(k,cam=lambda f,u:((1.6,-6.2,2.7),(.70,0,1.05),35,(.7,-.3,1.0),2.4)),
 C=dict(k,cam=lambda f,u:((.9,-9.6,3.6),(.05,-.1,1.15),36,(.1,-.4,1.1),2.4)))
