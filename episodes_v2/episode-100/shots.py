def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep100/w{s}.blend',N=n,lock_objs=('plate','tick*','bar*','bell*'),lock=(1,n),grow=34,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('S',330,((.35,-4.9,1.75),(-.16,0,1.14),48,(0,0,1.1),3.0)),              # hook: in go the weights
 B=k('B',150,((-.40,-4.6,1.75),(.22,0,1.10),47,(0,0,1.1),2.8)),              # Bob only wiggles
 S=k('S',330,((-.55,-4.8,1.75),(-.22,0,1.12),48,(0,0,1.1),3.0)),             # one push, a slow turn
 C=k('S',330,((.20,-3.7,1.70),(-.03,0,1.26),46,(0,0,1.2),2.6)),              # three times as fast
 D=k('S',330,((-.15,-4.9,1.80),(-.20,0,1.14),48,(0,0,1.1),3.0)))             # arms out again

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(C=(0.88, -0.08)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
