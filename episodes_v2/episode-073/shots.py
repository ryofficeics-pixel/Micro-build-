def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep073/w{s}.blend',N=n,lock_objs=dict(H=('brassstrip','invarstrip'),C=('brassstrip','invarstrip','flame','flamem','matchstick','matchhead'))[s],lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('C',285,((.45,-4.9,1.85),(.28,0,1.22),48,(.3,0,1.15),2.8)),               # hook: it curls up and the lamp lights
 H=k('H',150,((-.25,-4.6,1.95),(.55,0,1.30),47,(.8,0,1.3),2.8)),               # Bob bends it with his hands
 L=k('C',285,((.55,-4.8,1.95),(-.30,0,1.25),48,(-.4,-.2,1.2),2.8)),            # Luna and the match
 C=k('C',285,((.55,-2.7,1.40),(.40,.2,1.26),42,(.5,0,1.15),2.2)),              # close: the gap closes, click
 B=k('C',285,((.55,-3.6,1.80),(1.02,0,1.46),42,(1.3,-.1,1.6),2.0)))            # Bob: it wasn't me

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.84, 0.1),L=(0.9, -0.08),C=(1.0, -0.09)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(L=(1.0, -0.01)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
