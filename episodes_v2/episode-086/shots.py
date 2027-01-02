def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep086/w{s}.blend',N=n,lock_objs=('screw','crank','cknob','ccap','nut','iron'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('L',285,((-.35,-4.0,1.75),(.02,0,1.16),47,(0,0,1.1),2.6)),               # hook: Luna lifts iron with one hand
 B=k('B',165,((.50,-4.1,1.75),(.04,0,1.14),47,(-.1,0,1.1),2.6)),              # Bob pulls
 L=k('L',285,((.35,-3.5,1.75),(.10,0,1.20),45,(.1,0,1.1),2.4)),               # she turns, it climbs
 C=k('L',285,((-.20,-1.9,1.28),(0,0,1.06),42,(0,0,1.05),1.4)),                # close: the thread
 P=k('L',285,((.50,-3.6,1.75),(-.06,0,1.24),44,(-.2,0,1.2),2.2)))             # he pushes, it stays

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(B=(0.9, 0.08),L=(0.98, -0.03),C=(1.0, 0.14)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
