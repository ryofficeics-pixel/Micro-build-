def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,12); c.max_bounces=max(c.max_bounces,14)
k=lambda s,n,*o:dict(tweak=soft,blend=f'v4/ep031/w{s}.blend',N=n,lock_objs=o or ('marble*','bowl','dome'),lock=(1,n),pad=(30,30,30,30))
SHOTS=dict(
 A=dict(k('H',130),cam=lambda f,u:((0,-12.2,4.0),(0,-.1,.95),31,(0,-.5,.8),2.6)),
 W=dict(k('T',150),cam=lambda f,u:((.3,-11.6,3.9),(.2,-.1,.95),31,(0,-.5,.8),2.6)),
 X=dict(k('T',150),cam=lambda f,u:((-1.9,-5.6,2.5),(-1.6,0,.70),33,(-1.5,-.3,.6),1.8)),
 C=dict(k('T',150),cam=lambda f,u:((1.3,-7.8,2.4),(1.60,-.3,.80),30,(2.2,-.6,.8),1.8)))
