def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep032/w{s}.blend',N=n,lock_objs=('ball*','line*','eye*'),lock=(1,n),pad=(30,30,30,30))
SHOTS=dict(
 A=dict(k('H',160),cam=lambda f,u:((.2,-11.2,2.6),(0,-.1,1.50),31,(0,-.6,1.3),2.6)),
 W=dict(k('H',160),zoom=(1.21,1.26,0.7,0.45),cam=lambda f,u:((-.3,-7.4,1.5),(0,0,1.25),33,(0,-.1,1.1),2.0)),
 X=dict(k('T',150),cam=lambda f,u:((.2,-10.2,2.6),(0,-.1,1.50),31,(0,-.6,1.4),2.6)),
 C=dict(k('T',150),cam=lambda f,u:((1.4,-5.8,2.1),(1.2,-.1,1.75),34,(1.2,-.3,1.8),1.8)))
