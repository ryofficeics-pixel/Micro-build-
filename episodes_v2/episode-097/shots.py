def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
k=dict(tweak=soft,blend='v4/ep097/wT.blend',N=330,lock=(1,330))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-16.4,4.4),(.0,0,2.85),30,(0,-.7,3.0),2.8)),
 W=dict(k,cam=lambda f,u:((1.8,-14.6,4.0),(.0,0,2.75),31,(0,-.7,2.8),2.6)),
 X=dict(k,cam=lambda f,u:((-.6,-9.4,4.6),(.0,0,3.85),34,(0,-.2,3.9),2.4)),
 C=dict(k,cam=lambda f,u:((-1.9,-12.6,2.3),(.0,-.1,2.75),32,(0,-.6,2.8),2.4)))
