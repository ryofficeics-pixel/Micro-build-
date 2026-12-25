def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep096/wT.blend',N=330,lock=(1,330))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.3,-16.4,4.5),(.12,0,2.35),30,(0,-.6,2.4),2.8)),
 W=dict(k,cam=lambda f,u:((-2.4,-14.4,4.6),(.05,0,2.45),31,(0,-.6,2.4),2.6)),
 X=dict(k,cam=lambda f,u:((.9,-7.6,2.9),(.0,0,2.20),36,(0,-.2,2.2),2.4)),
 C=dict(k,cam=lambda f,u:((2.0,-11.6,3.1),(.15,-.1,2.25),33,(.2,-.6,2.2),2.4)))
