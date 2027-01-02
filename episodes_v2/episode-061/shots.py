def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,14); c.max_bounces=max(c.max_bounces,16); c.volume_bounces=1
k=dict(tweak=soft,blend='v4/ep061/wT.blend',N=250,lock_objs=('fog','skin','rod','knob','knobt'),lock=(1,250),grow=30)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-12.8,4.0),(.1,0,3.1),30,(0,-1.4,2.6),2.8)),
 W=dict(k,cam=lambda f,u:((1.1,-11.2,3.2),(.05,0,2.7),32,(0,-1.4,2.4),2.8)),
 X=dict(k,cam=lambda f,u:((-.5,-7.0,2.8),(.1,0,2.5),34,(0,-1.4,2.4),2.4)),
 C=dict(k,cam=lambda f,u:((1.0,-7.2,5.4),(.05,0,4.0),33,(.05,-1.0,4.2),2.4)))
