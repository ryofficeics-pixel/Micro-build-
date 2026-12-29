def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,12); c.max_bounces=max(c.max_bounces,14)
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep023/w{s}.blend',N=n,lock_objs=('water*','paper'),lock=(1,n),pad=(30,30,30,30))
SHOTS=dict(
 A=dict(k('H',130),cam=lambda f,u:((-.8,-10.6,2.7),(0,-.1,1.5),28,(0,-.6,1.3),2.4)),
 X=dict(k('T',150),cam=lambda f,u:((-1.5,-4.6,2.9),(-.25,0,2.10),36,(-.4,-.2,2.2),1.2)),
 W=dict(k('T',150),cam=lambda f,u:((.6,-7.0,2.4),(.05,0,1.40),31,(0,-.4,1.4),2.2)),
 C=dict(k('T',150),cam=lambda f,u:((1.0,-4.2,1.7),(1.95,-.2,1.05),32,(1.9,-.8,1.2),1.3)),
 Y=dict(k('E',108),zoom=(1,1.05,0.45,0.45),cam=lambda f,u:((.9,-9.2,2.4),(0,-.1,1.4),29,(0,-.6,1.3),2.2)))
