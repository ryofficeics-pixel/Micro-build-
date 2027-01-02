def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep041/w{s}.blend',N=n,lock_objs=('film','drop*'),lock=(1,n))
SHOTS=dict(
 A=dict(k('H',130),cam=lambda f,u:((-.2,-8.6,2.4),(0,0,1.62),31,(0,-.1,1.7),2.4)),
 W=dict(k('T',220),cam=lambda f,u:((.25,-8.9,2.5),(0,0,1.60),31,(0,-.1,1.7),2.4)),
 X=dict(k('T',220),cam=lambda f,u:((.1,-4.9,2.2),(0,0,1.95),36,(0,0,1.95),2.4)),
 C=dict(k('T',220),zoom=(1.04,1.1,0.05,0.45),cam=lambda f,u:((-.3,-6.4,2.3),(0,0,1.85),33,(0,0,1.95),2.4)))
