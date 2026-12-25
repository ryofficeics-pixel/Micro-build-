def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
k=dict(tweak=soft,blend='v4/ep114/wT.blend',N=310,lock=(1,310))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.96,-10.87,4.00),(-0.75,-0.20,1.25),31,(0,-.7,1.2),2.8)),
 W=dict(k,cam=lambda f,u:((-2.27,-8.88,3.54),(-1.30,-0.10,1.25),33,(-.9,-.6,1.2),2.6)),
 X=dict(k,cam=lambda f,u:((1.47,-5.29,2.46),(0.70,0.00,1.05),35,(.7,-.3,1.0),2.4)),
 C=dict(k,cam=lambda f,u:((0.85,-9.02,3.45),(0.05,-0.10,1.15),36,(.1,-.4,1.1),2.4)))
