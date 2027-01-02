def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda t,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep133/w{t}.blend',N=n,lock_objs=('wedge*','cube*','form*','weight*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('A',290,((.12,-2.5,1.34),(.02,0,1.00),45,(0,0,.95),1.55)),               # hook: the form slides out
 F=k('F',150,((.10,-3.4,1.44),(.10,0,1.08),46,(0,0,1.),2.25)),                # Bob's flat bridge
 A=k('A',290,((-.10,-3.5,1.46),(-.06,0,1.10),46,(0,0,1.),2.3)),               # Luna's arch
 C=k('A',290,((.30,-1.9,1.20),(.0,0,.95),45,(0,0,.95),1.15)),                 # close: weight on top
 D=k('A',290,((.05,-3.0,1.50),(-.10,.1,1.20),46,(-.1,.1,1.2),2.0)))           # Bob pushes

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.92, -0.07),C=(0.84, -0.1)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.98, -0.03),C=(0.98, -0.03)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
