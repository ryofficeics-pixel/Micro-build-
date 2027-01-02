def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,12); c.max_bounces=max(c.max_bounces,14)
k=lambda n,cam,**q:dict(dict(tweak=soft,blend='v4/ep115/wS.blend',N=n,lock_objs=('sandm','rope','knot','lev','pool'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k(360,((-.25,-4.2,2.35),(.30,0,1.72),46,(.2,0,1.8),2.8)),                 # hook: down he goes
 A=k(360,((.10,-5.0,2.20),(.28,0,1.60),46,(.2,0,1.7),3.2)),                  # water on
 B=k(360,((.35,-3.6,2.20),(.48,0,1.76),46,(.4,0,1.8),2.4)),                  # pull
 C=k(360,((-.35,-4.3,2.45),(.05,0,1.46),46,(0,0,1.5),2.9)),                  # leans back, legs come up
 D=k(360,((-1.05,-3.0,2.25),(-.45,0,1.24),46,(-.5,0,1.3),2.0)))              # like a boat

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.98, 0.04),B=(0.98, 0.04),C=(0.78, 0.05),D=(0.8, 0.11)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
