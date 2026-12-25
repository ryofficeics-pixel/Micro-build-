def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep034/w{s}.blend',N=n,lock_objs=('egg*','pencil*'),lock=(1,n),pad=(30,30,30,30))
SHOTS=dict(
 A=dict(k('H',150),cam=lambda f,u:((.3,-11.0,3.3),(0,-.1,.95),31,(0,-.5,.8),2.6)),
 W=dict(k('H',150),cam=lambda f,u:((-.4,-6.6,3.2),(0,0,.65),33,(0,-.2,.6),2.0)),
 X=dict(k('T',150),cam=lambda f,u:((.2,-10.0,3.0),(0,-.1,1.15),31,(0,-.5,.8),2.6)),
 C=dict(k('T',150),cam=lambda f,u:((1.9,-5.8,2.5),(1.35,0,.75),33,(1.2,-.3,.7),1.8)))
