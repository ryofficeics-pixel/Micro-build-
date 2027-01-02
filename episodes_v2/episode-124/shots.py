def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda t,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep124/w{t}.blend',N=n,lock_objs=('pole*','head*','bristle*','cap*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('L',290,((.02,-4.0,1.50),(.02,0,1.16),46,(.2,0,1.1),2.6)),               # hook: eyes shut, hands sliding
 A=k('P',190,((.12,-4.0,1.46),(.14,0,1.00),46,(0,0,1.),2.6)),                 # Bob's guess
 B=k('P',190,((-.02,-2.4,1.56),(.10,0,1.34),46,(0,.1,1.3),1.7)),              # his face
 L=k('L',290,((.06,-3.6,1.50),(.06,0,1.18),46,(.2,0,1.1),2.4)),               # eyes shut
 C=k('L',290,((.20,-1.9,1.36),(.21,0,1.12),45,(.2,0,1.12),1.25)),             # close: in turns
 D=k('L',290,((.10,-3.1,1.50),(.06,0,1.22),46,(.2,0,1.15),2.1)))              # on one hand

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(B=(0.9, 0.08),C=(1.0, 0.1),D=(1.0, -0.02)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
