def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
k=dict(tweak=soft,blend='v4/ep103/wT.blend',N=300,lock=(1,300))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.5,-17.8,4.8),(.0,0,2.95),31,(0,-.8,2.8),2.8)),
 W=dict(k,cam=lambda f,u:((1.9,-15.6,4.4),(.0,0,2.85),32,(0,-.7,2.7),2.6)),
 X=dict(k,cam=lambda f,u:((.9,-9.6,4.6),(.65,0,3.30),38,(.6,-.2,3.2),2.4)),
 C=dict(k,cam=lambda f,u:((-1.9,-13.8,2.4),(-.05,-.1,2.85),35,(0,-.7,2.8),2.4)))
