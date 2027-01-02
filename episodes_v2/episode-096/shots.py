def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep096/w{s}.blend',N=n,lock_objs=('ball',),lock=(1,n),grow=20,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('L',190,((.30,-4.9,1.75),(.0,0,1.14),48,(0,0,1.0),3.0)),                # hook: all the way round
 H=k('H',190,((-.35,-4.7,1.70),(-.02,0,1.12),48,(0,0,1.0),3.0)),             # as high as the loop: no
 L=k('L',190,((-.60,-4.3,1.75),(-.10,0,1.16),47,(0,0,1.0),2.8)),             # higher
 C=k('L',190,((.35,-2.4,1.25),(.03,0,.98),44,(0,0,.95),1.7)),                # close: upside down
 D=k('H',190,((.45,-4.2,1.70),(.06,0,1.14),47,(0,0,1.0),2.8)))               # she points higher

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.82, 0.0),H=(0.82, 0.01),D=(0.78, 0.0),L=(0.74, 0.02)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
