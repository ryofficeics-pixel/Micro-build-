def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,14); c.max_bounces=max(c.max_bounces,16)
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep044/w{s}.blend',N=n,lock_objs=('pencil*',),lock=(1,n),grow=30)
SHOTS=dict(
 A=dict(k('H',130),cam=lambda f,u:((-.5,-11.6,3.3),(0,0,1.25),29,(0,-.4,1.1),2.8)),
 W=dict(k('S',170),cam=lambda f,u:((.5,-11.2,3.6),(0,0,1.25),29,(0,-.4,1.1),2.8)),
 X=dict(k('S',170),cam=lambda f,u:((2.1,-4.6,2.9),(1.65,0,1.25),34,(1.9,-.2,1.5),2.2)),
 C=dict(k('M',160),cam=lambda f,u:((-1.9,-7.6,2.6),(-.95,0,1.25),30,(-1.,-.4,1.2),2.4)))
