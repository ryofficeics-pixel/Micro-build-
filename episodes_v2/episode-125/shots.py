def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda t,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep125/w{t}.blend',N=n,lock_objs=('cone*','tip*','roller*','mk*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('L',250,((-1.05,-1.95,1.62),(-.02,0,.93),45,(0,0,.9),1.25)),             # hook: the cone alone on the rails
 A=k('B',185,((-1.15,-3.35,1.62),(.02,0,1.08),46,(0,0,.95),2.3)),             # roller up, and back
 B=k('L',250,((-1.05,-3.35,1.60),(.02,0,1.10),46,(0,0,.95),2.3)),             # he only lets go
 C=k('L',250,((-1.25,-1.35,1.30),(-.05,-.01,.88),45,(0,0,.88),.95)),          # close: the middle sinks between the rails
 D=k('L',250,((-.55,-2.9,1.58),(.0,.1,1.16),46,(0,.1,1.1),1.95)))             # Luna has it; his face

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.94, -0.06),C=(0.84, -0.11)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
