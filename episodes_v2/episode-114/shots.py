def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep114/w{s}.blend',N=n,lock_objs=('goo','tub'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('P',190,((-.05,-3.3,1.72),(.12,0,1.20),46,(.1,0,1.2),2.3)),             # hook: bang, bang
 A=k('P',190,((.45,-3.9,1.70),(.20,0,1.08),46,(.1,0,1.1),2.6)),              # he hits it
 C=k('P',190,((.35,-1.95,1.42),(.0,0,1.00),45,(0,0,.95),1.5)),               # close: down it goes
 S=k('Q',175,((.10,-3.1,1.58),(.16,0,1.18),46,(.1,0,1.2),2.2)),              # stuck
 D=k('Q',175,((-.35,-2.4,1.46),(.06,0,1.08),45,(0,0,1.),1.8)))               # slowly out

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(C=(0.72, 0.19),D=(0.9, 0.07)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
