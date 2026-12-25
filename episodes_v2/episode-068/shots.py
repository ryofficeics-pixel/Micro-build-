def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=dict(tweak=soft,blend='v4/ep068/wT.blend',N=280,lock_objs=('coldwater','hotwater','colddrop*','hotdrop*'),lock=(1,280),grow=30)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.3,-14.2,5.0),(0,0,2.6),29,(0,-1.2,2.4),2.8)),
 W=dict(k,cam=lambda f,u:((1.2,-11.4,4.6),(0,0,2.3),31,(0,-1.2,2.3),2.6)),
 X=dict(k,cam=lambda f,u:((1.2,-7.4,3.6),(1.45,0,2.35),33,(1.5,-1.0,2.3),2.4)),
 C=dict(k,cam=lambda f,u:((-1.2,-7.4,3.6),(-1.45,0,2.35),33,(-1.5,-1.0,2.3),2.4)))
