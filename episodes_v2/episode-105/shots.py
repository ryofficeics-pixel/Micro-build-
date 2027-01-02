def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep105/w{s}.blend',N=n,lock_objs=('body*','head*','eye*','hat*','deck','ax*','wh*','hb*','dot*','bpost*','belt*','cushion'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('N',175,((.45,-4.3,1.55),(.20,0,1.10),46,(.2,0,1.0),2.8)),              # hook: bump
 N=k('N',175,((-.55,-5.7,1.75),(-.24,0,.98),46,(-.2,0,1.0),3.4)),            # down the ramp
 F=k('N',175,((.30,-2.9,1.45),(.50,0,1.22),46,(.5,0,1.2),2.0)),              # Bob can't believe it
 B=k('B',165,((.0,-5.5,1.75),(-.22,0,1.0),46,(-.2,0,1.0),3.4)),              # two belts
 C=k('B',165,((.55,-3.4,1.50),(.20,0,1.14),46,(.1,0,1.0),2.4)))              # both stay

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(N=(0.96, -0.02),B=(0.96, -0.04),C=(0.96, 0.04)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
