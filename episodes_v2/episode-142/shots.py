def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda t,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep142/w{t}.blend',N=n,lock_objs=('pool*','stream','screw','shaft','hub','knob','arm','cupw*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('B',330,((.10,-4.5,1.66),(.14,0,1.20),46,(.1,0,1.2),2.45)),             # hook: water climbs, glass fills
 A=k('A',170,((.10,-4.5,1.66),(.14,0,1.20),46,(.1,0,1.2),2.45)),             # the wrong way: nothing
 B=k('B',330,((.02,-4.3,1.66),(.16,0,1.20),46,(.1,0,1.2),2.40)),             # the other way
 C=k('B',330,((-.10,-2.2,1.24),(-.05,0,.98),46,(0,0,.95),1.10)),             # close: a pool in every turn
 D=k('B',330,((.50,-2.5,1.44),(.50,.05,1.24),48,(.45,0,1.1),1.15)))          # it fills her glass

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.94, 0.05),A=(0.94, 0.06),B=(0.92, 0.06),C=(0.84, 0.11),D=(0.84, 0.11)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
