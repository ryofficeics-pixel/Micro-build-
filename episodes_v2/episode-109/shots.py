def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
k=dict(tweak=soft,blend='v4/ep109/wT.blend',N=300,lock=(1,300))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-14.8,3.4),(.0,-.2,2.15),31,(0,-.8,2.1),2.8)),
 W=dict(k,cam=lambda f,u:((1.4,-12.4,2.6),(-.15,-.1,2.20),33,(-.2,-.6,2.2),2.6)),
 X=dict(k,cam=lambda f,u:((-2.0,-6.6,2.7),(-1.10,0,2.45),36,(-1.12,-.6,2.6),2.4)),
 C=dict(k,cam=lambda f,u:((-.6,-7.6,5.4),(-.55,.05,2.75),36,(-.7,-.4,3.2),2.4)))
