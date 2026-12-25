def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep113/wT.blend',N=310)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.3,-14.2,3.8),(.10,-.1,2.05),31,(0,-.7,2.1),2.8)),
 W=dict(k,cam=lambda f,u:((1.7,-12.6,3.4),(.15,-.1,2.00),33,(.1,-.6,2.1),2.6)),
 X=dict(k,cam=lambda f,u:((1.2,-6.2,2.3),(.25,0,2.55),34,(.3,-.3,2.5),2.4)),
 C=dict(k,cam=lambda f,u:((-1.0,-9.6,3.6),(.45,-.1,1.85),35,(.5,-.3,1.9),2.4)))
