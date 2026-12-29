def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep020/w{s}.blend',N=n,lock_objs=('band',))
SHOTS=dict(
 A=dict(k('H',130),lock=(1,130),pad=(30,30,30,30),cam=lambda f,u:((-.8,-12.4,2.9),(0,0,4.15),31,(0,-.4,3.6),2.4)),
 W=dict(k('D',150),lock=(1,150),pad=(30,30,30,30),cam=lambda f,u:((.9,-10.6,2.4),(.05,0,4.2),30,(0,-.3,4),2.4)),
 C=dict(k('D',150),lock=(1,150),pad=(30,30,30,30),zoom=(1.1,1.15,0.5,0),cam=lambda f,u:((-1.6,-5.6,3.2),(0,0,3.9),30,(0,0,3.8),1.3)),
 X=dict(k('H',130),lock=(1,130),pad=(30,30,30,30),cam=lambda f,u:((-1.0,-3.6,6.4),(0,0,6.9),36,(0,0,6.9),1.0)),
 B=dict(k('D',150),lock=(1,150),pad=(30,30,40,30),cam=lambda f,u:((-2.1,-3.7,1.3),(-1.45,-.75,1.45),42,(-1.5,-.85,1.45),.8)))
