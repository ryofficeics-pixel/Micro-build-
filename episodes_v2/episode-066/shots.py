def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18); c.transparent_max_bounces=48
k=dict(tweak=soft,blend='v4/ep066/wT.blend',N=250,lock_objs=('feathers','water','crumb','twjaw*'),lock=(1,250),grow=30)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-11.2,3.8),(.05,0,2.45),30,(0,-1.2,2.2),2.6)),
 V=dict(k,blend='v4/ep066/wH.blend',N=130,lock=(1,130),zoom=(1,1.07,0.4,0.45),cam=lambda f,u:((1.1,-8.7,3.3),(.05,0,2.25),31,(0,-1.2,2.2),2.6)),
 W=dict(k,zoom=(1,1.07,0.4,0.45),cam=lambda f,u:((1.1,-8.7,3.3),(.05,0,2.25),31,(0,-1.2,2.2),2.6)),
 X=dict(k,cam=lambda f,u:((-.5,-6.0,3.1),(0,0,2.05),35,(0,-1.2,2.1),2.4)),
 C=dict(k,cam=lambda f,u:((.6,-3.9,3.9),(.03,0,2.55),40,(.04,-.35,2.6),2.6)))
