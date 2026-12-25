def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep115/wT.blend',N=310)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.2,-15.6,4.6),(.10,-.1,2.15),31,(0,-.7,1.9),2.8)),
 W=dict(k,cam=lambda f,u:((1.8,-13.4,4.4),(.15,-.1,2.05),33,(.1,-.6,1.9),2.6)),
 X=dict(k,cam=lambda f,u:((.9,-6.8,3.3),(.02,0,2.00),35,(0,-.3,1.8),2.4)),
 C=dict(k,cam=lambda f,u:((-1.3,-8.6,4.3),(-.05,0,1.75),36,(0,-.3,1.6),2.4)))
