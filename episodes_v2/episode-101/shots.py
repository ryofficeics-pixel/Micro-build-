def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep101/wT.blend',N=408,lock=(1,408))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.37,-13.72,4.37),(0.00,0.00,3.15),31,(0,-.5,3.0),2.8)),
 W=dict(k,cam=lambda f,u:((-2.0,-11.4,3.4),(-.05,0,1.75),32,(0,-.6,1.6),2.6)),
 X=dict(k,zoom=(1.,1.07,0.848,.45),cam=lambda f,u:((1.6,-6.6,2.2),(.95,0,1.55),34,(.95,-.2,1.4),2.4)),
 C=dict(k,cam=lambda f,u:((1.57,-13.92,2.69),(0.10,-0.10,3.10),32,(.1,-.6,3.0),2.4)))
