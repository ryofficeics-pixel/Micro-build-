def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep105/wT.blend',N=290,lock=(1,290))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-13.8,4.0),(.10,-.2,1.25),31,(0,-.8,1.2),2.8)),
 W=dict(k,cam=lambda f,u:((-2.6,-11.6,3.8),(-.45,-.2,1.25),33,(-.3,-.7,1.2),2.6)),
 X=dict(k,cam=lambda f,u:((1.5,-7.0,2.4),(.75,0,.95),36,(.7,-.2,.9),2.4)),
 C=dict(k,cam=lambda f,u:((1.9,-10.8,2.3),(.20,-.2,1.15),34,(.2,-.6,1.1),2.4)))
