def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep024/w{s}.blend',N=n,lock_objs=('cloth','tin*'),lock=(1,n),pad=(30,30,30,30))
SHOTS=dict(
 A=dict(k('H',130),cam=lambda f,u:((-.8,-10.0,3.4),(0,-.3,1.35),29,(0,-.6,1.5),2.4)),
 B=dict(k('H',130),cam=lambda f,u:((-1.2,-3.7,2.7),(.05,0,2.25),38,(0,-.1,2.4),.9)),
 W=dict(k('T',150),cam=lambda f,u:((.5,-9.2,3.6),(.1,-.2,1.2),30,(0,-.4,1.3),2.4)),
 X=dict(k('T',150),cam=lambda f,u:((1.5,-5.0,1.5),(-.30,0,.95),32,(-.4,-.6,.5),1.3)),
 Y=dict(k('E',108),cam=lambda f,u:((-.9,-8.0,2.6),(-.1,-.3,1.3),30,(0,-.6,1.5),2.0)))
