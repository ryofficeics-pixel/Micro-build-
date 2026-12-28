def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
k=dict(tweak=soft,blend='v4/ep113/wT.blend',N=310,lock=(1,310))
SHOTS=dict(
 A=dict(k,zoom=(1.,1.07,0.891,.45),cam=lambda f,u:((-0.22,-11.34,3.45),(0.10,-0.10,2.05),31,(0,-.7,2.1),2.8)),
 W=dict(k,zoom=(1.,1.033,1.000,.45),cam=lambda f,u:((1.47,-10.71,3.19),(0.15,-0.10,2.00),32.2,(.1,-.6,2.1),2.6)),
 X=dict(k,cam=lambda f,u:((1.11,-5.64,2.32),(0.25,0.00,2.55),34,(.3,-.3,2.5),2.4)),
 C=dict(k,cam=lambda f,u:((-0.68,-7.50,3.21),(0.45,-0.10,1.85),35,(.5,-.3,1.9),2.4)))
