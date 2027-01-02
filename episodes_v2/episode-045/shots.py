def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,14); c.max_bounces=max(c.max_bounces,16)
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep045/w{s}.blend',N=n,lock_objs=('bottle*','waterb*','bead*','mist*','block'),lock=(1,n),pad=(30,30,30,30),cam=lambda f,u:cam),**q)
SHOTS=dict(
 X=k('A',150,((.75,-5.6,1.65),(1.08,0,1.08),50,(1.0,-.1,1.4),2.4)),        # hook: Bob blows and blows: nothing
 L=k('T',225,((-.55,-4.3,1.75),(-1.05,0,1.30),54,(-1.0,-.1,1.45),2.2)),    # Luna across the top: it sings
 M=k('T',225,((-.86,-2.1,1.75),(-.86,0,1.30),50,(-.86,0,1.3),1.6)),        # the plug of air bounces
 W=k('T',225,((0,-9.0,1.75),(0,0,1.02),50,(0,-.1,1.3),3.0)),               # Bob joins, lower
 Z=k('T',225,((.55,-4.3,1.75),(1.02,0,1.30),54,(1.0,-.1,1.45),2.2)))       # Bob sings at last
