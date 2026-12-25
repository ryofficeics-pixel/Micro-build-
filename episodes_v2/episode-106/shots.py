def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
k=dict(tweak=soft,blend='v4/ep106/wT.blend',N=300,lock=(1,300))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.6,-14.2,4.6),(.15,-.2,1.75),31,(0,-.7,1.8),2.8)),
 W=dict(k,cam=lambda f,u:((1.6,-11.8,5.0),(.30,-.1,1.80),33,(.2,-.6,1.9),2.6)),
 X=dict(k,cam=lambda f,u:((-1.6,-6.6,3.9),(-.70,0,1.65),35,(-.9,-.3,1.8),2.4)),
 C=dict(k,cam=lambda f,u:((-.9,-8.8,5.2),(.05,0,2.00),35,(-.2,-.2,2.2),2.4)))
