def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep089/w{s}.blend',N=n,lock_objs=('wheel*','stripe*','arm','knob','pinwheel','mark*','loop'),lock=(1,n),grow=26,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('B',215,((.25,-4.5,1.7),(.12,0,1.14),48,(.1,0,1.1),2.8)),                # hook: both turn
 N=k('N',150,((-.25,-4.3,1.75),(.16,0,1.16),47,(.1,0,1.1),2.8)),              # no belt
 B=k('B',215,((.45,-3.2,1.5),(.12,0,1.14),45,(.1,0,1.1),2.2)),                # twice as fast
 C=k('C',215,((-.35,-4.0,1.7),(.16,0,1.16),47,(.1,0,1.1),2.6)),               # crossed: backward
 D=k('C',215,((.10,-2.1,1.30),(.10,0,1.07),42,(.1,0,1.05),1.6)))              # close: the crossing
