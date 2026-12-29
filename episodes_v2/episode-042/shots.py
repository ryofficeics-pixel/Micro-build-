def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep042/w{s}.blend',N=n,lock_objs=('paper','fr?','ray*'),lock=(1,n))
SHOTS=dict(
 A=dict(k('H',130),cam=lambda f,u:((-.7,-8.9,2.6),(-.10,0,.95),31,(-.4,0,.8),2.4)),
 W=dict(k('T',160),cam=lambda f,u:((-.9,-8.7,2.8),(-.10,.1,.95),31,(-.4,0,.8),2.4)),
 X=dict(k('H',130),zoom=(1.07,1.13,1,0.45),cam=lambda f,u:((-1.35,-4.5,1.5),(-1.0,.6,.80),35,(-1.05,.75,.8),2.2)),
 C=dict(k('T',160),zoom=(1.16,1.24,1,0.45),cam=lambda f,u:((-1.75,-4.7,1.7),(-1.0,.5,.80),33,(-1.1,.8,.8),2.2)))
