def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep092/w{s}.blend',N=n,lock_objs=('pg*','cb*','ct*','cs*','lab*'),lock=(1,n),grow=26,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('S',340,((.15,-4.4,1.65),(.22,0,1.10),48,(.1,.2,1.1),2.8)),             # hook: the stack hangs over
 P=k('P',150,((.50,-4.2,1.75),(.24,0,1.06),47,(.2,.2,1.0),2.8)),              # one book falls
 S=k('S',340,((-.45,-4.0,1.75),(.16,0,1.10),46,(.1,.2,1.1),2.6)),             # half, quarter
 C=k('S',340,((.25,-2.7,1.35),(.06,0,1.10),45,(.0,.1,1.05),1.9)),             # close: sixth, eighth, tenth
 D=k('S',340,((.40,-4.3,1.75),(.26,0,1.06),47,(.2,.2,1.0),2.8)))              # one nudge

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(C=(0.76, 0.04)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
