def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=dict(tweak=soft,blend='v4/ep067/wT.blend',N=300,lock_objs=('iceblock','icebubbles','trail','wire','bar','hook','weight'),lock=(1,300),grow=30)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-12.6,3.9),(0,0,2.5),30,(0,-1.0,2.6),2.8)),
 W=dict(k,zoom=(1.14,1.22,1,0.45),cam=lambda f,u:((1.4,-9.4,3.5),(0,0,2.45),31,(0,-1.0,2.4),2.6)),
 X=dict(k,cam=lambda f,u:((1.3,-5.4,4.7),(0,0,3.45),38,(0,-.5,3.4),2.4)),
 C=dict(k,cam=lambda f,u:((-1.5,-7.2,2.6),(0,0,2.75),33,(0,-.6,2.8),2.6)))
