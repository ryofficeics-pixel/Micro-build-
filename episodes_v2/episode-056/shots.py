def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,14); c.max_bounces=max(c.max_bounces,16)
k=dict(tweak=soft,blend='v4/ep056/wT.blend',N=240,lock_objs=('water','boat','ball*','drops','c?jaw*'),lock=(1,240),grow=30)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-15.6,4.2),(.1,0,2.2),30,(0,-.6,2.),2.8)),
 W=dict(k,cam=lambda f,u:((-1.8,-8.6,3.4),(-.35,0,1.75),32,(-.6,-.6,1.6),2.6)),
 X=dict(k,cam=lambda f,u:((1.9,-7.4,2.4),(.75,0,1.45),32,(1.1,-.5,1.3),2.6)),
 C=dict(k,cam=lambda f,u:((-2.6,-6.2,3.7),(-.85,0,1.6),32,(-.85,0,1.5),2.4)))
