def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda n,cam,**q:dict(dict(tweak=soft,blend='v4/ep108/wS.blend',N=n,lock_objs=('snow','bits','shoe*','lc*','bar*','strap*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k(320,((.25,-4.5,2.20),(.05,0,1.50),46,(0,0,1.6),2.8)),                   # hook: down he goes
 S=k(320,((-.35,-4.9,2.35),(.04,0,1.48),46,(0,0,1.6),3.0)),                  # both on the snow
 C=k(320,((-.55,-3.1,2.00),(-.20,0,1.46),45,(-.3,0,1.5),2.0)),               # up to his hips
 L=k(320,((.75,-3.0,1.95),(.34,0,1.28),45,(.4,0,1.3),2.0)),                  # her snowshoes
 D=k(320,((.10,-3.9,2.15),(.05,0,1.66),46,(0,0,1.7),2.5)))                   # a hand

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(C=(0.82, 0.09),L=(0.72, -0.16),D=(0.98, -0.03)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
