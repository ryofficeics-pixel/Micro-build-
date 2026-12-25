def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,10); c.max_bounces=max(c.max_bounces,12)
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep018/w{s}.blend',N=n,lock_objs=('bulb',))
SHOTS=dict(
 A=dict(k('H',130),lock=(1,130),pad=(20,20,20,20),cam=lambda f,u:((0,-3.9,1.84),(0,0,1.36),52,(0,-1.2,1.4),2.2)),
 X=dict(k('H',130),lock=(1,130),pad=(30,30,30,30),cam=lambda f,u:((-2.6,-6.6,2.3),(-.1,1.0,1.35),29,(-.3,.4,1.3),4.)),
 W=dict(k('L',108),lock=(1,108),pad=(20,20,20,20),cam=lambda f,u:((0,-3.7,1.82),(0,0,1.34),52,(0,-1.2,1.4),2.2)),
 C=dict(k('F',130),lock=(1,130),pad=(30,30,40,30),cam=lambda f,u:((-.5,-3.5,1.70),(-.78,0,1.42),35,(-1.0,-.2,1.4),1.4)))
