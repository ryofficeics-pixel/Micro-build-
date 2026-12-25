def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,8); c.max_bounces=max(c.max_bounces,10)
k=lambda s:dict(tweak=soft,blend=f'v4/ep022/w{s}.blend',N=130,lock_objs=('water','pepper','bud*'),lock=(1,130),pad=(30,30,30,30))
SHOTS=dict(
 A=dict(k('H'),cam=lambda f,u:((-.7,-10.6,3.9),(0,-.1,1.0),27,(0,-1,.8),2.4)),
 W=dict(k('T'),cam=lambda f,u:((-.4,-6.6,5.6),(0,-.05,.55),31,(0,-.3,.6),2.6)),
 X=dict(k('T'),cam=lambda f,u:((-1.1,-3.1,1.75),(.05,.25,.72),32,(0,-.1,.65),.9)),
 C=dict(k('T'),cam=lambda f,u:((1.2,-4.6,1.8),(2.35,-.7,1.15),34,(2.8,-1.2,1.3),1.2)))
