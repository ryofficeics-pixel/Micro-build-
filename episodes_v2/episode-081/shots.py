def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep081/w{s}.blend',N=n,lock_objs=('wire',),lock=(1,n),grow=30,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('M',255,((-.35,-4.1,1.75),(.10,0,1.16),47,(.1,0,1.1),2.6)),              # hook: it spins
 P=k('P',170,((.45,-4.0,1.8),(-.10,0,1.16),47,(-.2,0,1.1),2.6)),              # no magnet: nothing
 M=k('M',255,((.10,-2.5,1.45),(.02,0,1.02),42,(0,0,1.0),1.8)),                # magnet under it, let go
 C=k('M',255,((-.55,-3.7,1.65),(.14,0,1.20),45,(.1,0,1.1),2.4)),              # both look
 B=k('M',255,((.60,-3.2,1.65),(-.22,0,1.36),43,(-.4,0,1.5),2.0)))             # Bob's motor
