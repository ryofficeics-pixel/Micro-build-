def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
C=('coin*','reed*','bead*','sun*','ray*','leaf*'); k=lambda s,n:dict(tweak=soft,blend=f'v4/ep016/w{s}.blend',N=n,lock_objs=C)
SHOTS=dict(
 A=dict(k('S',130),lock=(1,130),pad=(40,40,40,40),cam=lambda f,u:((-.4,-6.6,1.5),(0,-.1,1.05),32,(0,-.2,.6),1.8)),
 X=dict(k('S',130),lock=(1,130),pad=(40,40,40,40),cam=lambda f,u:((-.35,-3.1,.55),(0,0,.55),40,(0,-.2,.5),.7)),
 B=dict(k('S',130),lock=(1,130),pad=(30,30,40,30),cam=lambda f,u:((.45,-3.3,1.25),(1.45,-.3,1.35),38,(1.5,-.35,1.4),.8)),
 W=dict(k('F',130),lock=(1,130),pad=(40,40,40,40),cam=lambda f,u:((.4,-5.9,2.6),(0,-.05,.75),29,(0,-.2,.4),1.6)),
 C=dict(k('F',130),lock=(1,130),pad=(40,40,40,40),cam=lambda f,u:((.25,-2.6,.75),(0,0,.28),38,(0,-.2,.2),.7)),
 Y=dict(k('E',108),lock=(1,108),pad=(40,30,40,40),cam=lambda f,u:((-.6,-5.6,1.4),(.45,-.1,1.0),34,(.4,-.2,1.),1.4)))
