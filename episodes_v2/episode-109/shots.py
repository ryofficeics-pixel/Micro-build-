def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep109/w{s}.blend',N=n,lock_objs=('cup','bar','tab'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('P',150,((-.10,-3.5,1.60),(.06,0,1.14),45,(0,0,1.1),2.3)),              # hook: up comes the table
 P=k('P',150,((.35,-4.1,1.75),(.14,0,1.02),46,(0,0,1.0),2.7)),               # he pulls
 L=k('F',190,((.05,-3.5,1.70),(.16,0,1.16),46,(.1,0,1.1),2.4)),              # one finger
 C=k('F',190,((.55,-1.70,1.14),(.05,0,.88),45,(.1,0,.9),1.3)),               # close: pop
 D=k('F',190,((.35,-3.0,1.62),(.20,.1,1.32),46,(.2,.1,1.3),2.0)))            # easy

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(C=(0.74, 0.14)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
