def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,10); c.max_bounces=max(c.max_bounces,12)
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep021/w{s}.blend',N=n,lock_objs=('ice*','pool*'))
SHOTS=dict(
 A=dict(k('H',130),lock=(1,130),pad=(30,30,30,30),cam=lambda f,u:((-.3,-9.4,3.0),(-.05,.2,1.0),30,(0,-.3,.6),2.4)),
 W=dict(k('M',150),lock=(1,150),pad=(30,30,30,30),cam=lambda f,u:((.0,-5.6,3.9),(0,.1,.30),30,(0,-.2,.4),2.2)),
 X=dict(k('M',150),lock=(1,150),pad=(30,30,30,30),cam=lambda f,u:((XS-.5,-3.4,1.5),(XS+.05,.05,.32),36,(XS,-.3,.4),1.2)),
 C=dict(k('M',150),lock=(1,150),pad=(30,30,40,30),cam=lambda f,u:((1.75,-4.1,1.5),(2.15,-.1,1.05),36,(2.4,-.4,1.2),1.2)),
 Y=dict(k('S',130),lock=(1,130),pad=(30,30,30,30),cam=lambda f,u:((-2.4,-6.2,2.3),(-.55,-.2,.95),32,(XS,-.9,1.1),1.8)))
XS=-1.35
