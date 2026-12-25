def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,14); c.max_bounces=max(c.max_bounces,16)
k=dict(tweak=soft,blend='v4/ep062/wT.blend',N=240,lock_objs=('can','water','pad?','arm?','fork','rod'),lock=(1,240),grow=30)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-12.6,3.8),(.1,0,2.5),30,(0,-1.2,2.),2.8)),
 W=dict(k,cam=lambda f,u:((1.0,-11.8,3.4),(.05,0,2.05),31,(0,-1.2,1.9),2.8)),
 X=dict(k,cam=lambda f,u:((-.5,-6.6,2.6),(0,0,1.75),35,(0,-.7,1.8),2.4)),
 C=dict(k,cam=lambda f,u:((-2.0,-6.2,4.2),(.0,0,1.6),34,(0,-.6,1.9),2.4)))
