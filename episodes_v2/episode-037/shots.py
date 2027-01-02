def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,10); c.max_bounces=max(c.max_bounces,14); c.transparent_max_bounces=80
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep037/w{s}.blend',N=n,lock_objs=('ray*','prism','table'),lock=(1,n))
SHOTS=dict(
 A=dict(k('H',130),cam=lambda f,u:((-.7,-8.9,3.7),(.28,.3,.85),31,(.2,.4,.8),2.8)),
 W=dict(k('T',150),cam=lambda f,u:((-.3,-8.2,4.0),(.35,.3,.80),31,(.2,.4,.8),2.8)),
 X=dict(k('T',150),cam=lambda f,u:((.45,-5.4,3.1),(.55,.5,.72),31,(.3,.5,.6),2.4)),
 C=dict(k('H',130),zoom=(1,1.02,1,0.45),cam=lambda f,u:((.3,-4.6,1.9),(1.55,1.4,.95),36,(1.6,1.9,.8),2.4)))
