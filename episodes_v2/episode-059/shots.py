def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=dict(tweak=soft,blend='v4/ep059/wT.blend',N=250,lock_objs=('ball*','oil','c?jaw*'),lock=(1,250),grow=30)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-12.6,4.0),(.1,0,2.75),30,(0,-1.2,2.8),2.8)),
 W=dict(k,zoom=(1,1.07,0.75,0.45),cam=lambda f,u:((.5,-9.8,3.6),(0,0,2.75),32,(0,-.6,2.6),2.8)),
 X=dict(k,cam=lambda f,u:((-.3,-7.4,2.6),(.15,0,1.9),38,(0,-.5,2.),2.4)),
 C=dict(k,cam=lambda f,u:((1.2,-7.0,4.8),(.1,0,3.7),33,(.1,-.4,3.6),2.4)))
