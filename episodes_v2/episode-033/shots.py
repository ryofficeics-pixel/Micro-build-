def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep033/w{s}.blend',N=n,lock_objs=('ball*','line*','eye*'),lock=(1,n),pad=(30,30,30,30))
SHOTS=dict(
 A=dict(k('H',150),cam=lambda f,u:((.3,-11.6,3.0),(0,-.1,1.35),31,(0,-.6,1.1),2.6)),
 W=dict(k('H',150),cam=lambda f,u:((.5,-7.0,1.7),(0,0,1.10),33,(0,-.2,.9),2.0)),
 X=dict(k('T',150),zoom=(1,1.05,0.5,0.45),cam=lambda f,u:((-.3,-10.6,2.8),(0,-.1,1.35),31,(0,-.6,1.1),2.6)),
 C=dict(k('T',150),cam=lambda f,u:((1.9,-5.6,1.7),(.75,0,1.05),33,(.6,-.2,1.),1.8)))
