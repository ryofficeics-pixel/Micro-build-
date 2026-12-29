def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,10); c.max_bounces=max(c.max_bounces,12)
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep028/w{s}.blend',N=n,lock_objs=('ketchup','pile','bottle','blabel','bband*'),lock=(1,n),pad=(30,30,30,30))
SHOTS=dict(
 A=dict(k('H',130),cam=lambda f,u:((-.7,-12.0,3.2),(0,-.1,2.85),31,(0,-.6,2.0),2.6)),
 B=dict(k('H',130),cam=lambda f,u:((-1.2,-5.0,2.0),(0,0,2.25),38,(0,-.2,2.35),1.6)),
 W=dict(k('T',150),cam=lambda f,u:((.6,-11.0,3.2),(0,-.1,2.55),29,(0,-.4,2.0),2.6)),
 X=dict(k('T',150),cam=lambda f,u:((-1.0,-5.2,1.9),(0,0,1.15),35,(0,-.3,1.0),1.6)),
 C=dict(k('T',150),cam=lambda f,u:((1.2,-5.4,1.7),(1.85,-.6,1.0),33,(2.2,-1.0,1.3),1.4)),
 Y=dict(k('E',130),zoom=(1,1.05,0.3,0.45),cam=lambda f,u:((-.5,-9.6,2.5),(0,-.2,1.55),30,(0,-.8,1.2),2.4)))
