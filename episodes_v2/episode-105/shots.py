def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep105/wT.blend',N=290,lock=(1,290))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.29,-10.87,6.11),(0.10,-0.50,0.85),31,(0,-.8,1.2),2.8)),
 W=dict(k,cam=lambda f,u:((-1.99,-10.24,5.90),(-0.45,-0.50,0.85),33,(-.3,-.7,1.2),2.6)),
 X=dict(k,cam=lambda f,u:((1.14,-6.13,3.77),(0.75,-0.10,0.75),36,(.7,-.2,.9),2.4)),
 C=dict(k,cam=lambda f,u:((1.61,-10.17,5.31),(0.20,-0.50,0.85),34,(.2,-.6,1.1),2.4)))
