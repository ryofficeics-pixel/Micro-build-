def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,12); c.max_bounces=max(c.max_bounces,14)
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep027/w{s}.blend',N=n,lock_objs=('grains','cube','glass*'),lock=(1,n),pad=(30,30,30,30))
SHOTS=dict(
 A=dict(k('H',130),cam=lambda f,u:((0,-9.2,2.9),(0,-.1,1.05),31,(0,-.5,1.),2.2)),
 X=dict(k('T',150),zoom=(1.19,1.27,0,0.45),cam=lambda f,u:((1.5,-4.2,1.9),(1.12,-.1,.80),34,(1.0,-.4,.6),1.6)),
 W=dict(k('T',150),cam=lambda f,u:((0,-6.3,2.6),(0,0,.80),31,(0,-.2,.6),2.2)),
 C=dict(k('E',120),cam=lambda f,u:((-1.7,-4.2,1.7),(-1.35,-.1,.85),34,(-1.4,-.4,.7),1.6)))
