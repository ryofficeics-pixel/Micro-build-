def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
mv=('rope','key*','w*','fl*','fk*'); H=dict(tweak=soft,blend='v4/ep015/wH.blend',N=130,lock_objs=()); L=dict(tweak=soft,blend='v4/ep015/wL.blend',N=130,lock_objs=mv); P=dict(tweak=soft,blend='v4/ep015/wK.blend',N=108)
SHOTS=dict(
 A=dict(H,lock=(1,130),pad=(40,30,40,40),cam=lambda f,u:((-.7,-11.6,2.3),(0,0,3.9),30,(0,-.8,3.),2.4)),
 X=dict(H,lock=(1,130),pad=(40,30,40,40),cam=lambda f,u:((3.2,-4.4,3.3),(1.85,0,3.95),36,(2,0,4),1.0)),
 W=dict(L,lock=(1,130),pad=(30,30,30,30),cam=lambda f,u:((.5,-11.2,2.6),(.2,0,3.8),31,(.2,-.5,3.),2.4)),
 C=dict(L,lock=(1,130),pad=(30,30,30,30),zoom=(1.05,1.12,0,0.45),cam=lambda f,u:((-2.5,-4.3,1.7),(-.35,-.1,1.35),31,(-.4,-.3,1.4),1.3)),
 Z=dict(L,lock=(1,130),pad=(30,30,30,30),zoom=(1.1,1.17,0,0.45),cam=lambda f,u:((-1.1,-4.8,6.2),(.25,0,6.75),36,(0,0,7),1.6)),
 Y=dict(P,lock=(1,108),pad=(40,30,40,40),zoom=(1,1.04,0,0.45),cam=lambda f,u:((-.8,-6.2,1.5),(0,-.2,1.45),33,(0,-.5,1.5),1.6)))
