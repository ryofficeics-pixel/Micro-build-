def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
k=dict(tweak=soft,blend='v4/ep115/wT.blend',N=310,lock=(1,310))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.09,-10.08,3.73),(0.10,-0.10,2.15),31,(0,-.7,1.9),2.8)),
 W=dict(k,cam=lambda f,u:((1.34,-9.66,3.74),(0.15,-0.10,2.05),33,(.1,-.6,1.9),2.6)),
 X=dict(k,cam=lambda f,u:((0.80,-6.06,3.16),(0.02,0.00,2.00),35,(0,-.3,1.8),2.4)),
 C=dict(k,zoom=(1.,1.07,0.000,.45),cam=lambda f,u:((-1.18,-7.77,4.05),(-0.05,0.00,1.75),36,(0,-.3,1.6),2.4)))
