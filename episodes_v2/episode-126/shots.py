def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda t,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep126/w{t}.blend',N=n,lock_objs=('ball*','ring*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('R',215,((.10,-2.5,1.50),(-.02,0,1.02),45,(0,0,1.),1.55)),               # hook: the race
 A=k('R',215,((-.05,-3.6,1.52),(-.10,0,1.14),46,(-.2,0,1.05),2.4)),           # both hold their ball
 B=k('R',215,((.20,-3.1,1.48),(-.08,0,1.12),46,(0,0,1.05),2.1)),              # she wins
 Q=k('Q',230,((.05,-3.5,1.54),(-.08,0,1.12),46,(-.1,0,1.05),2.35)),           # very steep
 C=k('Q',230,((.35,-2.0,1.34),(.06,0,.94),45,(.1,0,.9),1.25)),                # close race
 D=k('Q',230,((-.30,-2.7,1.54),(-.30,.1,1.26),46,(-.3,.1,1.3),1.8)))          # faces

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.86, -0.09),B=(1.0, -0.02),C=(0.74, -0.16)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
