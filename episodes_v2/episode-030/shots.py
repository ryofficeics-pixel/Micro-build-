def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep030/w{s}.blend',N=n,lock_objs=('jointP*','railP*','postP*','roofP'),lock=(1,n),pad=(30,30,30,30))
SHOTS=dict(
 A=dict(k('H',130),cam=lambda f,u:((-.4,-9.8,2.9),(.05,0,1.70),31,(0,-.3,1.8),2.6)),
 W=dict(k('T',150),cam=lambda f,u:((.6,-9.4,3.1),(.65,0,1.55),30,(1.0,-.3,1.6),2.4)),
 X=dict(k('T',150),cam=lambda f,u:((1.2,-5.6,1.5),(1.85,0,1.0),32,(1.6,-.6,.9),1.8)),
 C=dict(k('H',130),cam=lambda f,u:((-2.6,-5.6,2.5),(-1.45,0,1.50),35,(-1.4,-.5,1.5),1.8)),
 Y=dict(k('E',130),cam=lambda f,u:((.2,-10.4,3.0),(.55,0,1.45),30,(.6,-.3,1.4),2.6)))
