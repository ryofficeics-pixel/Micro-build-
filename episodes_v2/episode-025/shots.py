def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,12); c.max_bounces=max(c.max_bounces,14)
k=lambda s:dict(tweak=soft,blend=f'v4/ep025/w{s}.blend',N=150,lock_objs=('raisins','bubbles','glass'),lock=(1,150),pad=(30,30,30,30))
SHOTS=dict(
 A=dict(k('H'),cam=lambda f,u:((-.6,-8.6,2.4),(0,-.1,1.65),30,(0,-.6,1.4),2.2)),
 X=dict(k('T'),cam=lambda f,u:((-.3,-4.0,1.7),(0,0,1.32),37,(0,-.4,1.3),1.4)),
 W=dict(k('T'),zoom=(1.17,1.25,0,0.45),cam=lambda f,u:((.9,-4.3,2.9),(.45,-.1,1.65),33,(.3,-.4,1.5),1.6)),
 C=dict(k('H'),zoom=(1,1.05,0,0.45),cam=lambda f,u:((-.6,-4.4,1.6),(-.95,-.2,1.35),34,(-1.2,-.7,1.4),1.3)))
