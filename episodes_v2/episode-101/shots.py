def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep101/w{s}.blend',N=n,lock_objs=('small*','big*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('S',215,((.30,-5.2,1.50),(.14,0,1.42),47,(.1,0,1.3),3.2)),              # hook: up it goes
 A=k('A',150,((-.35,-4.4,1.65),(.06,0,.98),47,(0,0,1.0),2.8)),               # alone: half way
 S=k('S',215,((-.20,-3.9,1.55),(.13,0,1.12),46,(.1,0,1.1),2.6)),             # one on top of the other
 C=k('S',215,((.45,-5.0,1.45),(.16,0,1.44),48,(.1,0,1.3),3.0)),              # let go
 D=k('S',215,((-.10,-3.1,1.70),(.26,0,1.55),47,(.3,0,1.5),2.2)))             # onto the hat

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(D=(1.0, -0.01)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
