def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,14); c.max_bounces=max(c.max_bounces,16)
k=dict(tweak=soft,blend='v4/ep057/wT.blend',N=260,lock_objs=('water?','stream?','egg?'),lock=(1,260),grow=30)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.3,-14.8,4.4),(0,0,2.35),30,(0,-.6,2.2),2.8)),
 W=dict(k,cam=lambda f,u:((.6,-10.4,3.2),(.05,0,2.1),31,(0,-.4,2.),2.8)),
 X=dict(k,cam=lambda f,u:((2.1,-8.4,3.0),(1.3,0,2.15),32,(1.35,-.4,2.1),2.4)),
 C=dict(k,cam=lambda f,u:((.7,-7.6,2.5),(.15,-.6,1.0),32,(.1,-1.0,.9),2.2)))
