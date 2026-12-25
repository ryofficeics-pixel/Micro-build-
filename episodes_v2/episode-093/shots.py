def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep093/wT.blend',N=200,lock=(1,200))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-15.4,4.4),(.0,0,2.65),31,(0,-.6,2.8),2.8)),
 W=dict(k,cam=lambda f,u:((1.6,-13.6,4.0),(.05,0,2.70),32,(0,-.6,2.8),2.6)),
 X=dict(k,cam=lambda f,u:((-.7,-7.6,2.6),(.15,0,1.55),36,(.1,-.8,1.7),2.4)),
 C=dict(k,cam=lambda f,u:((.6,-9.8,4.4),(.05,-.1,3.70),36,(0,-.3,3.8),2.4)))
