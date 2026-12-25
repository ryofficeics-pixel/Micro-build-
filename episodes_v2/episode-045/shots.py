def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,14); c.max_bounces=max(c.max_bounces,16)
k=lambda n0,n1:dict(tweak=soft,blend='v4/ep045/wH.blend',N=230,lock_objs=('bead*','mist*'),lock=(n0,n1),grow=30)
SHOTS=dict(
 A=dict(k(1,230),cam=lambda f,u:((-.2,-13.6,4.0),(0,0,2.55),30,(0,-.4,2.6),2.8)),
 X=dict(k(1,230),cam=lambda f,u:((-1.0,-4.7,5.6),(-1.12,0,4.55),36,(-1.2,-.1,4.8),2.6)),
 Z=dict(k(1,230),cam=lambda f,u:((1.0,-4.7,5.6),(1.12,0,4.55),36,(1.2,-.1,4.8),2.6)),
 C=dict(k(1,230),cam=lambda f,u:((.3,-11.0,4.5),(0,0,3.15),31,(0,-.2,4.4),2.8)))
