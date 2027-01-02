def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18); c.transparent_max_bounces=max(c.transparent_max_bounces,16)
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep072/w{s}.blend',N=n,lock_objs=dict(A=('balloon','knot','string','rod','grip','flame','scrap*'),W=('balloon','balloonwater','soot','knot','string','rod','grip','flame'))[s],lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('W',250,((-.5,-5.9,2.0),(0,0,1.22),49,(0,-.2,1.1),2.8)),                   # hook: it sits in the fire
 A=k('A',150,((.55,-4.9,2.0),(-.32,0,1.30),48,(-.3,0,1.3),2.8)),               # Bob's balloon pops
 W=k('W',250,((.3,-5.2,1.95),(.05,0,1.28),48,(0,0,1.2),2.8)),                  # Luna's balloon; Bob covers his ears
 C=k('W',250,((.5,-2.6,1.05),(.02,0,.86),38,(0,-.3,.8),2.2)),                  # close: flame, water, soot
 B=k('W',250,((.45,-3.5,1.75),(-.72,0,1.38),42,(-1.0,0,1.6),2.0)))             # Bob leans in

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.86, -0.01),A=(1.0, -0.01),W=(0.76, -0.03)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.98, 0.0),W=(0.98, 0.0)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
