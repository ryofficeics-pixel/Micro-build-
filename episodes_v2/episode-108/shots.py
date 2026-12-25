def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
k=dict(tweak=soft,blend='v4/ep108/wT.blend',N=300,lock=(1,300))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-13.0,5.8),(.0,-.3,1.65),31,(0,-.6,1.8),2.8)),
 W=dict(k,cam=lambda f,u:((1.8,-11.8,5.4),(.05,-.3,1.65),32,(0,-.6,1.8),2.6)),
 X=dict(k,cam=lambda f,u:((-1.5,-6.8,4.4),(-.70,-.1,1.75),37,(-.9,-.3,1.8),2.4)),
 C=dict(k,cam=lambda f,u:((.6,-7.2,6.8),(.0,-.15,1.50),38,(0,-.2,1.5),2.4)))
