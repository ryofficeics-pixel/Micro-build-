def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,14); c.max_bounces=max(c.max_bounces,16)
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep036/w{s}.blend',N=n,lock_objs=('diver*','membrane','pencil*'),lock=(1,n),grow=40)
SHOTS=dict(
 A=dict(k('H',130),cam=lambda f,u:((-.3,-9.8,2.6),(0,-.1,1.65),30,(0,-.4,1.5),2.4)),
 W=dict(k('T',160),cam=lambda f,u:((.3,-9.4,2.7),(0,-.1,1.85),30,(0,-.4,1.6),2.4)),
 X=dict(k('T',160),cam=lambda f,u:((-.8,-5.2,1.8),(-.1,0,1.55),33,(0,-.2,1.5),1.8)),
 C=dict(k('T',160),zoom=(1.2,1.28,0,0.45),cam=lambda f,u:((.9,-5.6,2.0),(.35,-.1,1.50),32,(.2,-.4,1.5),1.8)))
