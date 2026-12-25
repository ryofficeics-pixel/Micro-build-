def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=dict(tweak=soft,blend='v4/ep112/wT.blend',N=310)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-17.4,4.4),(.0,-.1,2.45),30,(0,-.8,2.3),2.8)),
 W=dict(k,cam=lambda f,u:((1.6,-15.0,3.8),(.05,-.1,2.40),32,(0,-.7,2.3),2.6)),
 X=dict(k,cam=lambda f,u:((1.5,-8.4,3.4),(1.15,0,2.65),35,(1.15,-.4,2.6),2.4)),
 C=dict(k,cam=lambda f,u:((-1.6,-8.4,3.3),(-1.15,0,2.55),35,(-1.15,-.4,2.5),2.4)))
