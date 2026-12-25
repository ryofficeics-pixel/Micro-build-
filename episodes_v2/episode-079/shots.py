def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep079/wT.blend',N=270,lock=(1,270))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-13.2,4.0),(.20,0,1.75),31,(.1,-.6,1.4),2.8)),
 W=dict(k,cam=lambda f,u:((1.5,-11.4,3.5),(.25,0,1.65),32,(.4,-.6,1.4),2.6)),
 X=dict(k,cam=lambda f,u:((-.5,-4.9,2.1),(.0,0,.95),36,(0,-.2,.9),2.4)),
 C=dict(k,cam=lambda f,u:((1.0,-6.4,2.9),(.75,-.1,1.05),35,(.6,-.3,.8),2.4)))
