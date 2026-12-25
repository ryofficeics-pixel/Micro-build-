def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep104/wT.blend',N=310,lock=(1,310))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.28,-12.05,3.94),(0.00,0.00,2.45),30,(0,-.8,2.4),2.8)),
 W=dict(k,cam=lambda f,u:((-2.02,-9.89,4.94),(-1.20,0.00,3.55),35,(-1.6,-.2,3.9),2.4)),
 X=dict(k,cam=lambda f,u:((1.19,-11.60,3.29),(0.00,0.00,2.40),32,(0,-.7,2.3),2.6)),
 C=dict(k,cam=lambda f,u:((-1.56,-13.04,2.23),(0.00,-0.10,2.45),33,(0,-.6,2.4),2.4)))
