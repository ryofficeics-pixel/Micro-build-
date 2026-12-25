def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep100/wT.blend',N=320,lock=(1,320))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.30,-10.28,3.67),(0.00,0.00,2.05),31,(0,-.6,2.1),2.8)),
 W=dict(k,cam=lambda f,u:((1.36,-9.53,3.82),(0.00,0.00,2.00),31,(0,-.6,2.0),2.6)),
 X=dict(k,cam=lambda f,u:((-0.73,-6.95,4.42),(0.00,0.00,2.45),35,(0,-.2,2.5),2.4)),
 C=dict(k,cam=lambda f,u:((-1.51,-9.09,2.51),(0.00,-0.10,2.05),33,(0,-.6,2.1),2.4)))
