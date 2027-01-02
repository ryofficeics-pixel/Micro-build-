def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep075/w{s}.blend',N=n,lock_objs=dict(P=('needle*','eye','corkdisc','water_'),M=('magA','magB','needle*'),C=('needle*','eye','corkdisc','water_'))[s],lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('C',255,((.25,-4.6,2.55),(0,-.05,1.10),48,(0,-.1,1.0),2.8)),              # hook: it turns by itself
 P=k('P',170,((.45,-4.3,2.45),(-.22,-.05,1.12),47,(-.1,0,1.1),2.8)),           # Bob spins it
 M=k('M',150,((-.5,-4.2,1.85),(-.10,.1,1.22),46,(0,.1,1.2),2.8)),              # Luna and the magnet
 C=k('C',255,((.10,-2.7,2.55),(0,-.22,.84),42,(0,-.2,.85),2.2)),               # from above: needle and compass
 B=k('C',255,((.45,-3.7,1.95),(-.42,0,1.40),44,(-.7,0,1.6),2.0)))              # Bob points north

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.94, 0.0),P=(0.82, 0.11),M=(0.96, -0.05),C=(0.98, 0.2)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
