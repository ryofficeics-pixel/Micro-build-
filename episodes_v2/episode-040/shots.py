def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,14); c.max_bounces=max(c.max_bounces,16)
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep040/w{s}.blend',N=n,lock_objs=('stream','ray*','beam*','spot'),lock=(1,n),grow=30)
SHOTS=dict(
 A=dict(k('H',130),cam=lambda f,u:((.1,-9.3,2.9),(-.25,0,1.55),30,(0,-.3,1.5),2.4)),
 W=dict(k('T',160),cam=lambda f,u:((-.5,-9.8,2.9),(-.25,0,1.6),30,(0,-.3,1.5),2.4)),
 X=dict(k('T',160),cam=lambda f,u:((.5,-4.9,1.9),(.35,0,1.45),33,(.3,-.1,1.4),1.8)),
 C=dict(k('H',130),cam=lambda f,u:((1.5,-4.4,2.6),(1.0,0,.85),34,(1.1,0,.8),1.8)))
