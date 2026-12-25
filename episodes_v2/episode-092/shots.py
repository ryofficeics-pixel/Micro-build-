def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep092/wT.blend',N=310,lock=(1,310))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.23,-11.24,3.87),(0.00,0.00,2.45),31,(0,-.7,2.6),2.8)),
 W=dict(k,cam=lambda f,u:((1.33,-10.59,3.83),(0.05,0.00,2.55),32,(0,-.7,2.7),2.6)),
 X=dict(k,cam=lambda f,u:((-.2,-8.4,3.7),(.0,0,3.25),35,(0,-.7,3.4),2.4)),
 C=dict(k,cam=lambda f,u:((1.84,-10.19,2.97),(0.45,-0.20,2.25),32,(.4,-.7,2.6),2.4)))
