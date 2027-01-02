def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda t,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep130/w{t}.blend',N=n,lock_objs=('ball*','rope*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('L',250,((-.55,-3.6,1.56),(-.42,0,1.36),48,(-.6,0,1.4),2.1)),            # hook: it comes back at her face
 A=k('B',215,((-.10,-4.6,1.60),(-.08,0,1.32),46,(-.3,0,1.3),2.9)),            # Bob lets go
 B=k('B',215,((-.60,-2.5,1.58),(-.72,0,1.44),48,(-.8,0,1.45),1.5)),           # he leans away
 L=k('L',250,((-.10,-4.5,1.56),(-.08,0,1.30),46,(-.3,0,1.3),2.85)),           # Luna only lets go
 C=k('L',250,((-.62,-2.0,1.46),(-.68,0,1.38),48,(-.75,0,1.4),1.15)),          # close: just short of her nose
 D=k('L',250,((.10,-3.8,1.56),(-.14,.1,1.36),46,(-.2,.2,1.4),2.45)))          # both faces

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.86, 0.1),A=(0.92, -0.06),L=(0.98, -0.03),D=(0.92, -0.04)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
