def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep102/wT.blend',N=300,lock=(1,300))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.28,-13.00,5.12),(0.00,-0.20,2.65),30,(0,-.8,2.4),2.8)),
 W=dict(k,cam=lambda f,u:((1.61,-12.49,4.88),(0.00,-0.20,2.90),31,(0,-.8,2.6),2.6)),
 X=dict(k,cam=lambda f,u:((2.6,-8.0,4.8),(1.55,0,2.20),34,(1.55,-.3,2.2),2.4)),
 C=dict(k,cam=lambda f,u:((-2.4,-8.6,4.6),(-1.55,-.2,2.35),34,(-1.55,-.6,2.2),2.4)))
