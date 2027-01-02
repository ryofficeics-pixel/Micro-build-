def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep102/w{s}.blend',N=n,lock_objs=('egg*','sheet','knot*','stone','white','yolk','drops','suck','wire'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('T',235,((.25,-4.4,1.80),(.0,0,1.10),47,(0,0,1.0),2.8)),                # hook: into the sheet
 B=k('B',170,((-.30,-4.2,1.75),(.20,0,1.02),47,(0,0,1.0),2.8)),              # onto the stone
 F=k('B',170,((.05,-2.5,1.35),(.14,.1,1.22),45,(0,.1,1.2),1.7)),             # two sad faces
 T=k('T',235,((-.35,-4.3,1.85),(.0,0,1.10),47,(0,0,1.0),2.8)),               # the sheet
 C=k('T',235,((.10,-2.9,1.75),(.0,0,1.12),44,(0,0,1.0),1.9)))                # not even a crack

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(F=(0.9, 0.07),C=(0.82, 0.01)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
