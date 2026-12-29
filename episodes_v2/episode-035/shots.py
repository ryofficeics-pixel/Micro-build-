def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,14); c.max_bounces=max(c.max_bounces,16)
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep035/w{s}.blend',N=n,lock_objs=('waterL','waterR','stream','clip*','bub*'),lock=(1,n),pad=(30,30,30,30))
SHOTS=dict(
 A=dict(k('H',130),cam=lambda f,u:((-.5,-11.4,3.2),(0,-.1,1.95),30,(0,-.5,1.7),2.6)),
 W=dict(k('T',150),zoom=(1,1.035,0.4,0.45),cam=lambda f,u:((.4,-10.2,3.1),(.10,-.1,1.90),30,(0,-.4,1.7),2.4)),
 X=dict(k('T',150),cam=lambda f,u:((2.0,-6.0,2.3),(1.70,0,1.10),31,(1.2,-.3,1.),1.6)),
 C=dict(k('T',150),cam=lambda f,u:((-1.9,-5.4,3.4),(-.75,0,2.55),33,(-.8,-.2,2.6),1.6)),
 Y=dict(k('E',108),cam=lambda f,u:((.5,-10.4,3.0),(0,-.1,1.90),30,(0,-.5,1.7),2.4)))
