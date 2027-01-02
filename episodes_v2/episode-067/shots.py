def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep067/w{s}.blend',N=n,lock_objs=dict(A=('tog*','wire'),T=('wire','nut*','trail'),C=('wire',))[s],lock=(1,n),grow=20,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('T',230,((.38,-6.1,2.1),(.04,0,1.25),44.5,(0,-.3,1.3),2.8)),                  # hook: the last of the ice, the wire falls out
 A=k('A',150,((-.6,-5.6,2.15),(0,0,1.32),47,(0,0,1.4),2.8)),                   # both pull
 T=k('T',230,((-1.5,-3.4,1.95),(.21,0,1.28),42.3,(0,-.3,1.3),2.8)),               # one hour: the wire walks down
 C=k('C',230,((.55,-3.7,2.25),(-.52,0,1.58),43,(-.6,-.1,1.7),2.3)),             # Bob feels for the cut
 B=k('C',230,((.15,-3.9,2.0),(-.72,0,1.66),40,(-1.0,0,1.9),2.0)))               # Bob pushes, gives up

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(A=(0.98, -0.01),T=(0.92, 0.06)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
