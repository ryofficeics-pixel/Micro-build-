def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep116/wT.blend',N=310)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.3,-14.4,4.0),(0,-.1,1.90),31,(0,-.7,1.8),2.8)),
 W=dict(k,cam=lambda f,u:((1.7,-12.6,4.4),(.05,-.1,1.85),33,(0,-.6,1.8),2.6)),
 X=dict(k,cam=lambda f,u:((.7,-7.6,3.2),(.0,0,1.95),35,(0,-.6,1.8),2.4)),
 C=dict(k,cam=lambda f,u:((-.9,-7.2,4.6),(.0,0,2.05),35,(0,-.5,2.0),2.4)))
