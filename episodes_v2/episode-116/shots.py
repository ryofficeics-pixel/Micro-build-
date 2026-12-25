def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
k=dict(tweak=soft,blend='v4/ep116/wT.blend',N=310,lock=(1,310))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.19,-9.19,3.23),(0.00,-0.10,1.90),31,(0,-.7,1.8),2.8)),
 W=dict(k,cam=lambda f,u:((1.18,-8.65,3.59),(0.05,-0.10,1.85),33,(0,-.6,1.8),2.6)),
 X=dict(k,cam=lambda f,u:((0.59,-6.45,3.01),(0.00,0.00,1.95),35,(0,-.6,1.8),2.4)),
 C=dict(k,cam=lambda f,u:((-0.73,-5.82,4.11),(0.00,0.00,2.05),35,(0,-.5,2.0),2.4)))
