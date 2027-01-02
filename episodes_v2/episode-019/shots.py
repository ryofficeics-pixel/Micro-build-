def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
C=('pg*','cov*','spine*','clip*','cord*','loop*','weight','eye','mark'); k=lambda s,n:dict(tweak=soft,blend=f'v4/ep019/w{s}.blend',N=n,lock_objs=C)
SHOTS=dict(
 A=dict(k('H',130),lock=(1,130),pad=(30,30,30,30),cam=lambda f,u:((-1.3,-13.4,3.4),(-.15,0,4.4),29,(0,-.3,4),2.4)),
 X=dict(k('H',130),lock=(1,130),pad=(30,30,30,30),cam=lambda f,u:((-2.7,-4.4,7.7),(.1,0,7.25),36,(-.2,-.2,7.2),1.2)),
 W=dict(k('N',130),lock=(1,130),pad=(30,30,30,30),cam=lambda f,u:((1.0,-6.4,2.5),(-.35,-.1,2.35),30,(0,-.4,2.4),1.6)),
 C=dict(k('N',130),lock=(1,130),pad=(30,30,30,30),cam=lambda f,u:((4.3,-3.6,7.6),(.35,0,7.2),36,(.6,0,7.2),1.2)),
 B=dict(k('N',130),lock=(1,130),pad=(30,30,40,30),cam=lambda f,u:((-2.3,-3.7,1.3),(-1.7,-.75,1.45),42,(-1.75,-.85,1.45),.8)))
