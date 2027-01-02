def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda n,cam,**q:dict(dict(tweak=soft,blend='v4/ep141/wT.blend',N=n,lock_objs=('water*','jet','drops','clip*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k(330,((.10,-4.0,1.62),(-.06,0,1.14),46,(0,0,1.2),2.1)),                  # hook: he looks into the spout
 A=k(330,((.22,-3.2,1.50),(.02,0,1.30),46,(0,0,1.3),1.65)),                  # he leans over it; she opens the clip
 B=k(330,((.24,-1.9,1.56),(.06,0,1.42),50,(.03,.05,1.4),.95)),               # close: right in the face
 C=k(330,((-.10,-2.4,1.06),(.0,0,.86),46,(0,0,.85),1.15)),                   # the jars
 D=k(330,((.12,-4.0,1.62),(-.06,0,1.14),46,(0,0,1.2),2.1)))                  # both laugh

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(B=(0.76, -0.15),C=(0.9, -0.07)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(B=(0.92, 0.0),C=(1.0, -0.01)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
