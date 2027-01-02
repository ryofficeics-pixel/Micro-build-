def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=dict(tweak=soft,blend='v4/ep060/wT.blend',N=260,lock_objs=('blobs','gas','fizz'),lock=(1,260),grow=30)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-11.4,3.9),(0,0,2.35),30,(0,-1.2,2.4),2.8)),
 W=dict(k,zoom=(1,1.03,0.5,0.45),cam=lambda f,u:((1.2,-9.2,3.0),(0,0,2.45),32,(0,-1.2,2.4),2.8)),
 X=dict(k,cam=lambda f,u:((-.5,-6.6,3.9),(0,0,3.45),34,(0,-1.1,3.4),2.4)),
 C=dict(k,cam=lambda f,u:((.6,-6.8,1.9),(.05,0,1.45),34,(.05,-1.1,1.3),2.4)))
