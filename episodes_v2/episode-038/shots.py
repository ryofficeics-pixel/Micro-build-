def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,14); c.max_bounces=max(c.max_bounces,16)
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep038/w{s}.blend',N=n,lock_objs=('pencil*','stream'),lock=(1,n),grow=40)
SHOTS=dict(
 A=dict(k('H',130),cam=lambda f,u:((-.2,-9.6,2.5),(.05,-.1,2.05),30,(.2,-.4,1.9),2.4)),
 W=dict(k('T',130),cam=lambda f,u:((.2,-9.4,2.6),(.05,-.1,2.05),30,(.2,-.4,1.9),2.4)),
 X=dict(k('T',130),cam=lambda f,u:((-.35,-5.4,1.75),(.15,0,1.55),33,(.3,-.2,1.6),1.8)),
 C=dict(k('L',130),zoom=(1.12,1.2,1,0.45),cam=lambda f,u:((.4,-7.4,2.3),(.35,-.1,2.35),30,(.4,-.3,2.),2.2)))
