def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=lambda s,*o:dict(tweak=soft,blend=f'v4/ep026/w{s}.blend',N=150,lock_objs=('string',)+o,lock=(1,150),pad=(30,30,30,30))
SHOTS=dict(
 A=dict(k('H'),zoom=(1,1.07,0.7,0.45),cam=lambda f,u:((-6.4,-9.0,3.6),(-.70,0,1.35),30,(-3.2,-.3,1.2),3.4)),
 B=dict(k('H'),cam=lambda f,u:((-3.0,-4.7,1.9),(-3.45,0,1.15),35,(-4.1,-.2,1.4),1.2)),
 X=dict(k('T'),cam=lambda f,u:((-1.7,-3.6,1.8),(.1,0,.95),31,(0,0,.95),1.6)),
 C=dict(k('T'),cam=lambda f,u:((3.0,-4.7,1.9),(3.45,0,1.15),35,(4.3,-.2,1.4),1.2)))
